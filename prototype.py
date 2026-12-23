"""Local FastAPI service for the existing FraudShield prototype."""

import json
import time
import uuid
from datetime import datetime, timezone, timedelta
from collections import Counter
from threading import Thread, RLock
from typing import Literal
import numpy as np
from fastapi import FastAPI, HTTPException, Query
from fastapi.responses import HTMLResponse, Response
from fastapi.middleware.trustedhost import TrustedHostMiddleware
from pydantic import BaseModel, ConfigDict, Field
from dashboard.app import page, bundle
from src.prepare_data import BANKS
from src.bank import Bank
from src.scoring import apply_network_score
from src.prepare_data import ROOT

from src.server import simulate_poison
from src.cross_bank import (
    Receiver,
    REPORT,
    TIME_WINDOW_HOURS,
    detect_cross_bank_patterns,
)


RESULTS = ROOT / "results/cfin"

class Transaction(BaseModel):
    model_config = ConfigDict(
        extra="forbid", str_strip_whitespace=True, allow_inf_nan=False
    )
    bank: Literal["Alpha", "Beta", "Gamma", "Delta"]
    type: Literal["TRANSFER", "PAYMENT", "CASH_IN", "CASH_OUT", "DEBIT"]
    nameDest: str = Field(min_length=1, max_length=100)
    amount: float = Field(gt=0, le=1e12)
    oldbalanceOrg: float = Field(ge=0, le=1e12)
    newbalanceOrig: float = Field(ge=0, le=1e12)


class Network:
    def __init__(self, store=RESULTS):
        self.store = store
        self.lock = RLock()
        self.version = 0
        self.status = ""
        self.busy = False
        self.playing = False
        self.stream = 0
        self.load()

    def load(self):
        data = json.loads((self.store / "report.json").read_text(encoding="utf8"))
        with np.load(self.store / "registry.npz") as models:
            model = models["run" + str(data["chosen"])]
            self.banks = {n: Bank.online(n, model, models[n]) for n in BANKS}
        self.history = data.pop("alerts")
        self.log = data.pop("log")
        self.rings = data.pop("rings")
        self.data = data
        self.receiver = Receiver()
        self.live = []
        self.confirmed = {}
        self.cursor = 0
        self.replayed = 0
        last_hour = max((a["hour"] for a in self.history), default=0)
        self.start = datetime.now(timezone.utc).date() - timedelta(days=last_hour // 24)
        self.anchor = last_hour + TIME_WINDOW_HOURS + 1
        self.started = time.time()
        self.version += 1
        self.reindex()

    def reindex(self):
        self.alerts = sorted([*self.live, *self.history], key=lambda r: -r["score"])
        self.by_id = {a["id"]: a for a in self.alerts}
        bins = Counter()
        for a in self.alerts:
            a["date"] = (
                (self.start + timedelta(days=a["hour"] // 24)).isoformat()
                if "timestamp" not in a
                else a["timestamp"][:10]
            )
            bins[a["date"], "all"] += 1
            if a["score"] >= 0.9:
                bins[a["date"], "critical"] += 1
            if len(a["banks"]) >= 2:
                bins[a["date"], "linked"] += 1
        days = (datetime.now(timezone.utc).date() - self.start).days
        self.series = [
            dict(
                date=d,
                alerts=bins[d, "all"],
                critical=bins[d, "critical"],
                linked=bins[d, "linked"],
            )
            for d in (
                (self.start + timedelta(days=i)).isoformat() for i in range(days + 1)
            )
        ]

    def snapshot(self):
        logs = self.log + self.receiver.log
        raw = sum(
            row["kind"] not in ("masked update", "fingerprint", "broadcast")
            for row in logs
        )
        return {
            **self.data,
            "rings": detect_cross_bank_patterns(self.receiver.events) + self.rings,
            "series": self.series,
            "count": len(self.alerts),
            "logs": len(logs),
            "raw": raw,
            "bytes": sum(r["size"] for r in logs),
            "confirmed": self.confirmed,
            "recent": self.live[:8],
            "top": self.alerts[:6],
            "version": self.version,
        }

    def inspect(self, bank, fields):
        with self.lock:
            if self.busy:
                raise HTTPException(409, "Wait for training")
            now = datetime.now(timezone.utc)
            hour = self.anchor + int((time.time() - self.started) // 3600)
            result, payload, hit = self.banks[bank].inspect(fields, hour)
            token = None
            names = [bank]
            if payload:
                token = self.receiver.accept(bank, "fingerprint", payload)
                names = sorted(
                    {
                        name
                        for h, name in self.receiver.events[token]
                        if 0 <= hour - h <= TIME_WINDOW_HOURS
                    }
                )
            apply_network_score(result, names, hit)
            item = dict(
                id="L-" + uuid.uuid4().hex[:10],
                bank=bank,
                hour=hour,
                timestamp=now.isoformat(),
                date=now.date().isoformat(),
                kind=fields["type"],
                token=token,
                **result,
            )
            if payload:
                self.live.insert(0, item)
                self.reindex()
            self.cursor += 1
            self.last = item
            self.version += 1
            return item

    def broadcast(self, alert_id):
        with self.lock:
            if self.busy:
                raise HTTPException(409, "Wait for training")
            alert = self.by_id.get(alert_id)
            if not alert:
                raise HTTPException(404, "Unknown alert")
            token = alert["token"]
            if token not in self.confirmed:
                self.receiver.accept(
                    alert["bank"],
                    "broadcast",
                    REPORT.pack(alert["hour"], bytes.fromhex(token)),
                )
                self.confirmed[token] = dict(
                    source=alert["bank"],
                    at=datetime.now(timezone.utc).isoformat(),
                    recipients=[b for b in BANKS if b != alert["bank"]],
                )
                for name in self.confirmed[token]["recipients"]:
                    self.banks[name].watchlist.add(token)
                self.version += 1
            return self.confirmed[token]


def create_app(network=None, hosted=False):
    n = network or Network()
    app = FastAPI(
        title="FraudShield",
        docs_url="/api/docs" if hosted else "/docs",
        openapi_url="/api/openapi.json" if hosted else "/openapi.json",
        redoc_url=None,
    )
    app.add_middleware(
        TrustedHostMiddleware,
        allowed_hosts=["127.0.0.1", "localhost", "testserver"]
        + (["*.vercel.app"] if hosted else []),
    )
    javascript = b"" if hosted else bundle()

    @app.get("/", response_class=HTMLResponse)
    def home():
        return page

    @app.get("/app.js")
    def script():
        return Response(javascript, media_type="text/javascript")

    @app.get("/api/status")
    def status():
        with n.lock:
            return dict(
                hosted=hosted,
                training=n.training if hosted else None,
                version=n.version,
                progress=n.status,
                busy=n.busy,
                playing=n.playing,
                processed=n.cursor,
                last=getattr(n, "last", None),
            )

    @app.get("/api/overview")
    def overview():
        with n.lock:
            return n.snapshot()

    @app.get("/api/alerts")
    def alerts(
        bank: str = "",
        start: str = "",
        end: str = "",
        q: str = "",
        linked: bool = False,
        offset: int = Query(0, ge=0),
        limit: int = Query(12, ge=1, le=100),
    ):
        with n.lock:
            rows = [
                r
                for r in n.alerts
                if (not bank or r["bank"] == bank)
                and (not start or r["date"] >= start)
                and (not end or r["date"] <= end)
                and (not linked or len(r["banks"]) >= 2)
                and q.lower() in (r["id"] + " " + r["token"] + " " + r["kind"]).lower()
            ]
            return dict(count=len(rows), items=rows[offset : offset + limit])

    @app.get("/api/log")
    def log(kind: str = "", offset: int = Query(0, ge=0)):
        with n.lock:
            rows = [
                r
                for r in reversed(n.log + n.receiver.log)
                if not kind or r["kind"] == kind
            ]
            return dict(count=len(rows), items=rows[offset : offset + 20])

    @app.post("/api/score")
    def score(tx: Transaction):
        return n.inspect(tx.bank, tx.model_dump(exclude={"bank"}))

    @app.post("/api/confirm/{alert_id}")
    def confirm(alert_id: str):
        return n.broadcast(alert_id)

    @app.post("/api/poison")
    def poison():
        return simulate_poison(list(n.banks.values())[:-1])

    def replay(stream):
        while True:
            with n.lock:
                if not n.playing or stream != n.stream:
                    return
                name = BANKS[n.replayed % len(BANKS)]
                n.inspect(name, n.banks[name].replay(n.replayed // len(BANKS)))
                n.replayed += 1
            time.sleep(1)

    @app.post("/api/replay/{enabled}")
    def toggle(enabled: bool):
        if hosted:
            n.playing = enabled
            if enabled:
                n.next_payment()
            return enabled
        with n.lock:
            if enabled and n.busy:
                raise HTTPException(409, "Wait for training")
            if enabled and not n.playing:
                n.playing = True
                n.stream += 1
                Thread(target=replay, args=(n.stream,), daemon=True).start()
            n.playing = enabled
            return enabled

    def train():
        try:
            from src.evaluate import run

            run(progress=lambda s: setattr(n, "status", s))
            with n.lock:
                n.load()
                n.last = None
                n.status = "Training complete"
        except Exception as exc:
            n.status = f"Training failed · {exc}"
        finally:
            n.busy = False

    @app.post("/api/train")
    def retrain():
        if hosted:
            return n.train_live()
        with n.lock:
            if n.busy:
                raise HTTPException(409, "Already training")
            n.busy = True
            n.playing = False
            Thread(target=train, daemon=True).start()
            return {"started": True}

    return app


if __name__ == "__main__":
    import uvicorn
    from src.evaluate import run

    if not (RESULTS / "report.json").exists():
        run()
    uvicorn.run(create_app(), host="127.0.0.1", port=8000)
