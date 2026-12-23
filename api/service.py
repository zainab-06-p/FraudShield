"""Vercel ASGI entry. All private mutable state belongs to one signed browser session."""

from contextvars import ContextVar
from datetime import datetime, timezone, timedelta
import gzip
import hmac
import json
import os
from pathlib import Path
import secrets
import time
import numpy as np
from fastapi import HTTPException
from itsdangerous import URLSafeTimedSerializer, BadData
from threadpoolctl import threadpool_limits

from prototype import Network, create_app
from src.bank import Bank
from src.cross_bank import Receiver
from src.prepare_data import BANKS
from src.scoring import TYPES, sigmoid
from src.server import federate

ROOT = Path(__file__).resolve().parent
SECRET = os.environ["CFIN_SESSION_KEY"].strip()
sessions = URLSafeTimedSerializer(SECRET, salt="fraudshield-demo-v1")
with gzip.open(ROOT / "benchmark.json.gz", "rt", encoding="utf8") as file:
    baseline = json.load(file)
history = baseline.pop("alerts")
logs = baseline.pop("log")
rings = baseline.pop("rings")
weights = baseline.pop("weights")
anchor = max(r["hour"] for r in history) + 7
with np.load(ROOT / "features.npz", allow_pickle=False) as file:
    vectors = {k: file[k].astype(float) for k in file.files}


class OnlineBank(Bank):
    def __init__(self, name, key, model, confirmed, run_seed):
        self.name = name
        self._key = key
        self.watchlist = {t for t, r in confirmed.items() if name in r["recipients"]}
        self.local = np.array(weights[name])
        self.model = model
        self._x = vectors[name][:, :-1]
        self._y = vectors[name][:, -1]
        self.count = len(self._y)
        self.mask = np.zeros_like(model)
        self.run_seed = run_seed

    def replay(self, index):
        i = index % self.count
        vector = self._x[i]
        return dict(
            _vector=vector,
            type=TYPES[int(vector[5:10].argmax())],
            nameDest="replay-" + self.name + "-" + str(i),
        )


class Session(Network):
    def __init__(self, state):
        self.saved = state
        self.identity = state.get("identity") or secrets.token_hex(12)
        self.model = state.get("model")
        self.training = state.get("training")
        super().__init__()

    def load(self):
        saved = self.saved
        self.history = history
        self.data = baseline
        self.rings = rings
        self.log = logs
        self.receiver = Receiver()
        self.live = saved.get("live", [])
        self.confirmed = saved.get("confirmed", {})
        self.cursor = saved.get("cursor", 0)
        self.replayed = saved.get("replayed", 0)
        self.version = saved.get("version", 1)
        self.playing = saved.get("playing", False)
        self.last = saved.get("last")
        self.started = saved.get("started", time.time())
        self.anchor = anchor
        self.start = datetime.now(timezone.utc).date() - timedelta(
            days=(anchor - 7) // 24
        )
        key = hmac.digest(SECRET.encode(), self.identity.encode(), "sha256")
        model = np.asarray(self.model or weights["global"])
        seed = secrets.randbits(32)
        self.banks = {n: OnlineBank(n, key, model, self.confirmed, seed) for n in BANKS}
        for row in reversed(self.live):
            self.receiver.events[row["token"]].append((row["hour"], row["bank"]))
        self.receiver.log = saved.get("messages", [])
        if self.last is None and self.live:
            self.last = self.live[0]
        self.by_id = {}

    def hydrate(self):
        self.reindex()

    def next_payment(self):
        bank = BANKS[self.replayed % len(BANKS)]
        self.inspect(bank, self.banks[bank].replay(self.replayed // len(BANKS)))
        self.replayed += 1

    def train_live(self):
        start = time.monotonic()
        self.live = []
        self.confirmed = {}
        self.cursor = self.replayed = 0
        self.last = None
        self.playing = False
        self.receiver = Receiver()
        rounds = []
        test = vectors["test"]
        sigma = baseline["runs"][baseline["chosen"]]["sigma"]
        with threadpool_limits(limits=1):
            for number, w in enumerate(
                federate(list(self.banks.values())[:-1], sigma, self.receiver), 1
            ):
                hits = sigmoid(test[:, :-1] @ w) >= 0.5
                tp = int(test[hits, -1].sum())
                rounds.append(
                    dict(
                        round=number,
                        recall=round(tp / max(int(test[:, -1].sum()), 1), 6),
                        precision=round(tp / max(int(hits.sum()), 1), 6),
                    )
                )
        self.training = dict(
            rounds=rounds, seconds=round(time.monotonic() - start, 2), **rounds[-1]
        )
        self.model = w.tolist()
        self.version += 1
        return self.training

    def dump(self):
        # A bounded, signed cookie keeps sessions independent of function instance lifetime.
        state = {
            k: getattr(self, k)
            for k in (
                "identity",
                "model",
                "training",
                "live",
                "confirmed",
                "cursor",
                "replayed",
                "version",
                "started",
                "playing",
                "last",
            )
        }
        if self.last and self.live and self.last["id"] == self.live[0]["id"]:
            state["last"] = None
        state["messages"] = self.receiver.log[-64:]
        token = sessions.dumps(state)
        while len(token) > 3650:
            if len(state["live"]) > 1:
                state["live"].pop()
            elif len(state["confirmed"]) > 1:
                state["confirmed"].pop(next(iter(state["confirmed"])))
            elif state["messages"]:
                state["messages"].pop(0)
            else:
                raise ValueError("Invalid session size")
            token = sessions.dumps(state)
        return token


current = ContextVar("session")


class Proxy:
    def __getattr__(self, key):
        return getattr(current.get(), key)

    def __setattr__(self, key, value):
        setattr(current.get(), key, value)


app = create_app(Proxy(), hosted=True)


@app.middleware("http")
async def session_scope(request, call_next):
    try:
        state = sessions.loads(request.cookies.get("cfin", ""), max_age=86400)
    except BadData:
        state = {}
    n = Session(state)
    path = request.url.path
    if path in ("/api/overview", "/api/alerts") or path.startswith("/api/confirm/"):
        n.hydrate()
    handle = current.set(n)
    try:
        response = await call_next(request)
        if request.method == "POST" and response.status_code < 400:
            response.set_cookie(
                "cfin",
                n.dump(),
                httponly=True,
                secure=True,
                samesite="strict",
                path="/api",
                max_age=86400,
            )
        response.headers["Cache-Control"] = "private, no-store"
        return response
    finally:
        current.reset(handle)


@app.post("/api/step")
def advance_replay():
    n = current.get()
    if not n.playing:
        raise HTTPException(409, "Replay paused")
    n.next_payment()
    return n.last
