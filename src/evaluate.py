"""Offline evaluation and artifact publication for FraudShield."""

from time import monotonic
import json
import os
import pytest
import numpy as np
import pandas as pd
from sklearn.metrics import average_precision_score
from threadpoolctl import threadpool_limits
from .bank import Bank, pseudonymize
from .cross_bank import Receiver, detect_cross_bank_patterns, TIME_WINDOW_HOURS
from .privacy import attack
from .prepare_data import ROOT, BANKS, OUTPUT_DIR, prepare
from .scoring import make_features, sigmoid, apply_network_score
from .server import federate

RESULTS = ROOT / "results/cfin"
LEVELS = tuple(
    sorted(
        set(
            float(v) for v in os.getenv("CFIN_NOISE", "0,.025,.1,.25,.5,1,2").split(",")
        )
    )
)
if len(LEVELS) < 4 or LEVELS[0] != 0 or not np.isfinite(LEVELS).all():
    raise ValueError(
        "CFIN_NOISE requires zero and at least three distinct positive levels"
    )


def metrics(y, p):
    hit = p >= 0.5
    tp = int(y[hit].sum())
    precision = tp / max(1, int(hit.sum()))
    recall = tp / max(1, int(y.sum()))
    return dict(
        precision=precision,
        recall=recall,
        f1=2 * precision * recall / max(precision + recall, 1e-12),
        pr_auc=float(average_precision_score(y, p)),
        accuracy=float((hit == y).mean()),
    )


def audit(test, p):
    groups = []
    for label, select in [
        ("Zero opening balance", test.oldbalanceOrg == 0),
        ("Positive opening balance", test.oldbalanceOrg > 0),
    ]:
        negatives = select & (test.isFraud == 0)
        groups.append(
            dict(
                group=label,
                n=int(negatives.sum()),
                fpr=float((p[negatives] >= 0.5).mean()),
            )
        )
    fraud = test.isFraud == 1
    split = test.step.median()
    early = p[fraud & (test.step <= split)]
    late = p[fraud & (test.step > split)]
    drift = dict(
        early=float((early >= 0.5).mean()),
        late=float((late >= 0.5).mean()),
        split=int(split),
    )
    drift["alert"] = abs(drift["early"] - drift["late"]) > 0.05
    return groups, drift


def collect_alerts(banks, model, receiver):
    alerts = []
    for bank in banks:
        for payload, detail in bank.flagged(model):
            token = receiver.accept(bank.name, "fingerprint", payload)
            alerts.append(dict(token=token, **detail))
    rings = detect_cross_bank_patterns(receiver.events)
    for row in alerts:
        banks_seen = {
            name
            for hour, name in receiver.events[row["token"]]
            if 0 <= row["hour"] - hour <= TIME_WINDOW_HOURS
        }
        apply_network_score(row, banks_seen)
    return sorted(alerts, key=lambda r: -r["score"]), rings


@threadpool_limits.wrap(limits=1)
def run(rebuild=False, progress=print):
    started = monotonic()
    if rebuild or not (OUTPUT_DIR / "truth.npy").exists():
        progress("Preparing PaySim silos")
        prepare()
    RESULTS.mkdir(parents=True, exist_ok=True)
    test = pd.read_csv(OUTPUT_DIR / "test.csv")
    valid = pd.read_csv(OUTPUT_DIR / "validation.csv")
    x = make_features(test)
    y = test.isFraud.to_numpy()
    v = make_features(valid)
    progress("Training stand-alone models")
    banks = [Bank(name) for name in BANKS]
    cohort = banks[:-1]
    summaries = [
        dict(**b.summary(), local=metrics(y, sigmoid(x @ b.local))) for b in banks
    ]
    receiver = Receiver()
    models = {b.name: b.local for b in banks}
    experiments = []
    for i, sigma in enumerate(LEVELS):
        rounds = []
        for j, w in enumerate(federate(cohort, sigma, receiver), 1):
            progress(f"Noise {sigma:g} · round {j}")
            models[f"run{i}_{j}"] = w
            rounds.append(dict(round=j, **metrics(y, sigmoid(x @ w))))
        models[f"run{i}"] = w
        quality = metrics(valid.isFraud.to_numpy(), sigmoid(v @ w))
        experiments.append(
            dict(
                sigma=sigma,
                rounds=rounds,
                **rounds[-1],
                **attack(cohort, v, w),
                validation=quality["f1"],
            )
        )
    candidates = [
        i for i, e in enumerate(experiments) if e["sigma"] > 0 and e["attack"] <= 0.6
    ]
    best = max(
        candidates or range(len(experiments)),
        key=lambda i: experiments[i]["validation"],
    )
    model = models[f"run{best}"]
    chosen = experiments[best]
    progress("Measuring contributions")
    for i, b in enumerate(cohort):
        start = len(receiver.log)
        alternative = list(
            federate([k for k in cohort if k != b], chosen["sigma"], receiver)
        )[-1]
        for entry in receiver.log[start:]:
            entry["without"] = b.name
        summaries[i]["contribution"] = (
            chosen["recall"] - metrics(y, sigmoid(x @ alternative))["recall"]
        )
    groups, drift = audit(test, sigmoid(x @ model))
    progress("Matching suspicious fingerprints")
    alerts, rings = collect_alerts(banks, model, receiver)
    truth = {
        pseudonymize(r, (OUTPUT_DIR / "bank-only.key").read_bytes()).hex()
        for r in np.load(OUTPUT_DIR / "truth.npy")
    }
    hits = len(truth & {r["token"] for r in rings})
    result = dict(
        banks=summaries,
        chosen=best,
        runs=experiments,
        groups=groups,
        drift=drift,
        test=len(test),
        fraud=int(y.sum()),
        validation=len(valid),
        planted=len(truth),
        detected=hits,
        rings=rings,
        alerts=alerts,
        log=receiver.log,
        seconds=round(monotonic() - started, 2),
    )
    np.savez(RESULTS / "registry.tmp.npz", **models)
    (RESULTS / "report.tmp").write_text(
        json.dumps(result, allow_nan=False), encoding="utf8"
    )
    (RESULTS / "registry.tmp.npz").replace(RESULTS / "registry.npz")
    (RESULTS / "report.tmp").replace(RESULTS / "report.json")
    return result


def report(result):
    run = result["runs"][result["chosen"]]
    print(
        "Test", result["test"], "fraud", result["fraud"], "elapsed", result["seconds"]
    )
    for b in result["banks"]:
        print(
            b["name"],
            b["local"],
            "recall change",
            round(run["recall"] - b["local"]["recall"], 4),
        )
    for exp in result["runs"]:
        print(
            "*" if exp == run else " ",
            {
                k: round(exp[k], 5)
                for k in (
                    "sigma",
                    "precision",
                    "recall",
                    "f1",
                    "pr_auc",
                    "attack",
                    "risk",
                    "validation",
                )
            },
        )
    print(
        "Mules",
        result["detected"],
        "/",
        result["planted"],
        "alerts",
        len(result["alerts"]),
    )


if __name__ == "__main__":
    import sys

    report(run("--rebuild" in sys.argv, lambda msg: None))

# Explicit pytest target keeps verification in the existing project files.


@pytest.fixture(scope="module")
def result():
    return json.loads((RESULTS / "report.json").read_text(encoding="utf8"))


@pytest.fixture(scope="module")
def client():
    from fastapi.testclient import TestClient
    from prototype import create_app

    return TestClient(create_app())


@pytest.mark.parametrize("name", BANKS)
def test_bank(name, result):
    b = next(b for b in result["banks"] if b["name"] == name)
    assert b["count"] > 0
    with np.load(RESULTS / "registry.npz") as registry:
        assert np.isfinite(registry[name]).all()
    for value in b["local"].values():
        assert 0 <= value <= 1


def test_isolation():
    with pytest.raises(ValueError):
        Bank("../Alpha")
    seen = set()
    for path in [
        OUTPUT_DIR / "test.csv",
        OUTPUT_DIR / "validation.csv",
        *(OUTPUT_DIR / n / "private.csv" for n in BANKS),
    ]:
        source = pd.read_csv(path, usecols=["source"]).source
        assert source.is_unique and seen.isdisjoint(source)
        seen.update(source)
    assert len(seen) == 250000


def test_non_iid(result):
    a, b, g, d = result["banks"]
    assert a["count"] > b["count"] > g["count"] > d["count"] == 500
    assert a["mix"]["TRANSFER"] > g["fraud"]
    assert b["mix"]["CASH_OUT"] > g["fraud"]


@pytest.mark.parametrize("i", range(len(LEVELS)))
def test_sweep(result, i):
    from .server import ROUNDS

    e = result["runs"][i]
    assert len(e["rounds"]) == ROUNDS and e["sigma"] == LEVELS[i]
    assert e["risk"] == pytest.approx(max(0, (e["attack"] - 0.5) * 200))
    with np.load(RESULTS / "registry.npz") as models:
        for step in range(1, ROUNDS + 1):
            assert np.isfinite(models[f"run{i}_{step}"]).all()


def test_targets(result):
    m = result["runs"][result["chosen"]]
    gains = [m["recall"] - b["local"]["recall"] for b in result["banks"]]
    assert (
        min(gains) > 0
        and gains[2] >= 0.15
        and np.mean(gains[:3]) >= 0.10
        and gains[3] >= 0.30
    )
    assert (
        m["precision"] >= max(b["local"]["precision"] for b in result["banks"]) - 0.05
    )
    assert m["attack"] <= 0.60 and result["detected"] >= 0.9 * result["planted"]
    assert result["seconds"] < 900


def test_ring_ground_truth(result):
    assert result["planted"] == 20
    assert all(
        len(r["banks"]) >= 2
        and max(r["banks"].values()) - min(r["banks"].values()) <= 6
        for r in result["rings"]
    )


def test_log_policy(result):
    from .scoring import FEATURES

    for r in result["log"]:
        assert (
            r["size"]
            == {"masked update": 8 * len(FEATURES), "fingerprint": 36}[r["kind"]]
        )
    assert len([r for r in result["log"] if r["kind"] == "fingerprint"]) == len(
        result["alerts"]
    )


@pytest.mark.parametrize(
    "kind,data",
    [
        ("raw", bytes(36)),
        ("fingerprint", b"customer"),
        ("masked update", bytes(1)),
        ("masked update", np.full(15, np.nan).tobytes()),
    ],
)
def test_reject_invalid_transfers(kind, data):
    with pytest.raises(ValueError):
        Receiver().accept("Alpha", kind, data)


def test_masks_cancel():
    from .bank import pair_masks
    from .scoring import FEATURES
    from types import SimpleNamespace

    banks = [SimpleNamespace(mask=np.zeros(len(FEATURES))) for _ in range(3)]
    pair_masks(banks)
    assert all(np.any(b.mask) for b in banks)
    assert np.allclose(sum(b.mask for b in banks), 0)


def test_clipping():
    from .bank import protect

    delta = np.ones(12) * 100
    rng = np.random.default_rng(42)
    assert np.linalg.norm(protect(delta, 0, rng)) == pytest.approx(2)
    assert not np.allclose(protect(delta, 0.1, rng), protect(delta, 0.1, rng))


@pytest.mark.parametrize("hours,n", [(0, 1), (6, 1), (7, 0)])
def test_window(hours, n):
    assert len(detect_cross_bank_patterns({"a": [(0, "Alpha"), (hours, "Beta")]})) == n
    assert not detect_cross_bank_patterns({"a": [(0, "Alpha"), (hours, "Alpha")]})


def test_alerts(result):
    rows = result["alerts"]
    assert all(
        0 <= a["base"] <= a["score"] <= 1 and len(a["reasons"]) >= 3 for a in rows
    )
    assert all(a["score"] >= b["score"] for a, b in zip(rows, rows[1:]))
    assert all(len(a["token"]) == 64 for a in rows)


@pytest.mark.parametrize(
    "url", ["/", "/app.js", "/api/status", "/api/overview", "/api/alerts", "/api/log"]
)
def test_routes(client, url):
    assert client.get(url).status_code == 200


def test_filter(client):
    first = client.get("/api/alerts?linked=true&limit=1").json()["items"][0]
    response = client.get(
        "/api/alerts",
        params={
            "q": first["id"],
            "bank": first["bank"],
            "start": first["date"],
            "end": first["date"],
        },
    )
    assert first in response.json()["items"]
    assert client.get("/api/alerts?limit=1000").status_code == 422


def payment():
    return dict(
        bank="Alpha",
        type="TRANSFER",
        nameDest="synthetic-receiver",
        amount=15000,
        oldbalanceOrg=15000,
        newbalanceOrig=0,
    )


@pytest.mark.parametrize(
    "key,value",
    [
        ("amount", -1),
        ("type", "unknown"),
        ("nameDest", " "),
        ("bank", "Epsilon"),
        ("newbalanceOrig", -1),
        ("isFraud", 1),
    ],
)
def test_invalid_score(client, key, value):
    assert client.post("/api/score", json={**payment(), key: value}).status_code == 422


def test_online(client):
    first = client.post("/api/score", json=payment()).json()
    second = client.post("/api/score", json={**payment(), "bank": "Beta"}).json()
    assert first["token"] == second["token"] and first["score"] < second["score"] <= 1
    assert "synthetic-receiver" not in client.get("/api/overview").text
    endpoint = "/api/confirm/" + second["id"]
    sent = client.post(endpoint).json()
    assert sent["source"] == "Beta" and len(sent["recipients"]) == 3
    assert client.post(endpoint).json() == sent
    watch = client.post(
        "/api/score",
        json={**payment(), "bank": "Gamma", "type": "PAYMENT", "newbalanceOrig": 5500},
    ).json()
    assert watch["base"] < 0.5 <= watch["score"] and watch["token"] == second["token"]
    assert client.post("/api/confirm/unknown").status_code == 404


def test_poison(client):
    checks = client.post("/api/poison").json()
    assert [r["bank"] for r in checks if r["rejected"]] == ["Gamma"]


def browser_test():
    """Run the embedded Chrome checks against a disposable session on a free port."""
    import os
    import socket
    import subprocess
    import threading
    import time
    import uvicorn
    from prototype import create_app

    with socket.socket() as sock:
        sock.bind(("127.0.0.1", 0))
        url = f"http://127.0.0.1:{sock.getsockname()[1]}"
        server = uvicorn.Server(uvicorn.Config(create_app(), log_level="error"))
        worker = threading.Thread(
            target=server.run, kwargs={"sockets": [sock]}, daemon=True
        )
        worker.start()
        try:
            for _ in range(200):
                if server.started:
                    break
                time.sleep(0.05)
            subprocess.run(
                ["node", "-e", BROWSER_CHECKS],
                cwd=ROOT,
                check=True,
                env={**os.environ, "CFIN_URL": url},
            )
        finally:
            server.should_exit = True
            worker.join(timeout=5)


BROWSER_CHECKS = r"""
const {chromium}=require('./dashboard/node_modules/playwright-core')
const assert=require('node:assert/strict')
;(async()=>{
 const browser=await chromium.launch({channel:'chrome',headless:true})
 try{
 const p=await browser.newPage({viewport:{width:1440,height:960}})
 const errors=[]
 p.setDefaultTimeout(7000)
 p.on('pageerror',e=>errors.push(e.message))
 const click=label=>p.getByRole('button',{name:label,exact:true}).first().click()
 const wait=label=>p.getByText(label,{exact:false}).first().waitFor()
 const start=Date.now()
 await p.goto(process.env.CFIN_URL||'http://127.0.0.1:8000')
 await wait('Catch fraud')
 assert.match(await p.title(),/PrismWatch/)
 console.log('Home ms',Date.now()-start)
 assert(Date.now()-start<3000)
 const model=p.locator('.model')
 const area=await model.boundingBox()
 let x=area.x+area.width/2,y=area.y+area.height/2
 if(await p.locator('.model canvas').count()){
  await click('Pause animation')
  await p.waitForTimeout(300)
  const first=await model.screenshot()
  await p.mouse.move(x,y)
  await p.mouse.down()
  await p.mouse.move(x+106,y+30,{steps:8})
  await p.mouse.up()
  await p.waitForTimeout(200)
  assert(!first.equals(await model.screenshot()),'Shield must rotate after dragging')
  await click('Resume animation')
 }
 await model.click()
 await wait('Pattern timeline')
 await p.goBack()
 await wait('Catch fraud')
 for(const [label,heading] of [['Investigate alerts','Ranked alerts'],['Explore fraud rings','Pattern timeline'],['Privacy lab','Privacy experiments'],['Model performance','Training rounds'],['Network admin','Institution status'],['Compliance','Privacy principles']]){
  await p.locator('.launchers button,.more button').filter({hasText:label}).first().click()
  await wait(heading)
  await click('Home')
 }
 await click('Score transaction')
 await wait('Score a transaction')
 await click('Close')
 const dashboard=Date.now()
 await click('Open dashboard')
 await wait('Network overview')
 console.log('Overview ms',Date.now()-dashboard)
 assert(Date.now()-dashboard<3000)
 await p.locator('.scene g[role]').first().click({force:true})
 if(!await p.getByText('Pattern timeline').isVisible())await click('Fraud rings')
 await wait('Pattern timeline')
 await click('Zoom in')
 await click('Inspect related alerts')
 await p.locator('tr.click').first().click()
 await wait('Score explanation')
 await click('Confirm and broadcast')
 await wait('Broadcast to')
 await click('Close')
 await click('Clear filters')
 await click('Next')
 await click('Previous')
 await click('Performance')
 await click('Join network demo')
 await wait('with shared model')
 await click('Privacy lab')
 let slider=p.getByRole('slider')
 let before=await p.locator('.num').first().innerText()
 let t=Date.now()
 await slider.press('End')
 assert.notEqual(await p.locator('.num').first().innerText(),before)
 console.log('Noise slider ms',Date.now()-t)
 assert(Date.now()-t<3000)
 await click('Recommended')
 await click('Network admin')
 await click('Simulate poisoned update')
 await wait('Rejected')
 await click('Compliance')
 await wait('Privacy principles')
 await click('Overview')
 await click('Toggle theme')
 await click('Toggle theme')
 await click('Replay PaySim')
 await wait('Inspect latest')
 await click('Pause replay')
 for(const bank of ['Alpha','Beta']){
 await click('Score transaction')
 await p.locator('[name=bank]').selectOption(bank)
 await p.locator('[name=nameDest]').fill('browser-test')
 await p.locator('[name=amount]').fill('75000')
 await p.locator('[name=oldbalanceOrg]').fill('75000')
 await p.locator('[name=newbalanceOrig]').fill('0')
 await click('Calculate risk')
 await wait('Score explanation')
 if(bank==='Beta')await wait('Receiver reported by 2 banks')
 await click('Close')
 }
 await p.setViewportSize({width:390,height:844})
 for(const name of ['Home','Overview','Alerts','Fraud rings','Performance','Privacy lab','Network admin','Compliance']){
 await click('Menu')
 await click(name)
 await p.waitForTimeout(150)
 assert(await p.evaluate(()=>document.documentElement.scrollWidth<=innerWidth),name+' horizontal overflow')
 assert(await p.evaluate(()=>Array.from(document.querySelectorAll('.scroll')).every(el=>el.scrollWidth<=el.clientWidth+1)),name+' table overflow')
 }
 assert.deepEqual(errors,[])
 console.log('Chrome desktop and mobile checks passed')
 }finally{await browser.close()}
})().catch(e=>{console.error(e);process.exitCode=1})
"""


def export_vercel():
    """Rebuild the public demo package locally. Never ship raw CSVs or the silo secret."""
    from dashboard.app import bundle, page
    import gzip
    import hashlib

    api = ROOT / "api"
    public = ROOT / "public"
    public.mkdir(exist_ok=True)
    (public / "index.html").write_text(page, encoding="utf8")
    (public / "app.js").write_bytes(bundle())
    data = json.loads((RESULTS / "report.json").read_text(encoding="utf8"))
    with np.load(RESULTS / "registry.npz") as models:
        data["weights"] = {bank: models[bank].tolist() for bank in BANKS}
        data["weights"]["global"] = models["run" + str(data["chosen"])].tolist()
    for row in data["rings"] + data["alerts"]:
        row["token"] = hashlib.sha256(("demo:" + row["token"]).encode()).hexdigest()
    for i, row in enumerate(data["alerts"]):
        row["id"] = f"{row['bank'][0]}-{i + 1:05d}"
    (api / "benchmark.json.gz").write_bytes(
        gzip.compress(json.dumps(data, separators=(",", ":")).encode(), mtime=0)
    )
    matrices = {}
    for name in (*BANKS, "test"):
        path = (
            OUTPUT_DIR / "test.csv"
            if name == "test"
            else OUTPUT_DIR / name / "private.csv"
        )
        frame = pd.read_csv(
            path,
            usecols=["type", "amount", "oldbalanceOrg", "newbalanceOrig", "isFraud"],
        )
        matrix = np.column_stack([make_features(frame), frame.isFraud.to_numpy()])
        np.random.default_rng(872).shuffle(matrix)
        matrices[name] = np.round(matrix, 3).astype(np.float32)
    np.savez_compressed(api / "features.npz", **matrices)
