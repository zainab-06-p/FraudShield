# FraudShield · Collaborative Fraud Intelligence Network

This project runs a four-bank PaySim simulation, a FastAPI service and a React investigation dashboard on one computer. Use only synthetic transactions. All application and test source stays in the original files.

## Public deployment

[Live application](https://fraudshield-swart.vercel.app) · [Interactive API](https://fraudshield-swart.vercel.app/api/docs) · [Service status](https://fraudshield-swart.vercel.app/api/status)

The Vercel deployment serves the prebuilt React bundle in public/ and runs FastAPI through api/service.py. The API performs actual inference. Replay advances with browser requests. A retraining request runs eight new federated rounds with fresh noise and returns a model for the current browser. Network admin shows the live round results. The dashboard comparison charts and historical feed retain the original evaluation benchmark.

Only use simulated values. Submitted fields are processed by a hosted function. Signed browser cookies hold a bounded history of session results, model weights and confirmations. Oldest entries roll off as the cookie fills. The cookie expires after 24 hours without a write. Separate browser sessions do not share watchlists. Clearing site data resets a session.

The repository includes rounded, shuffled numeric features with class labels from public synthetic PaySim data and a pseudonymous benchmark. These are public demo assets. Do not use this exporter with customer data. Raw data, the original bank key and local results are excluded. To reproduce full local training from a fresh clone, supply the original PaySim CSV at `data/raw/PS_20174392719_1491204439457_log.csv`.

To deploy a copy, set a random sensitive environment variable named `CFIN_SESSION_KEY` on Vercel. With an existing local evaluation and the dependencies below installed, rebuild the public assets after edits with `py -3.11 -c "from src.evaluate import export_vercel; export_vercel()"`. Then deploy from the repository root with `vercel deploy --prod`. The checked-in bundle and synthetic features let Vercel serve the demo without the original dataset.

## Run on Windows

From the folder containing prototype.py, use Python 3.11 and Node 22. The original .venv points to another computer. Use the Python launcher directly or create a fresh virtual environment under a different name. The local installation already has the required packages.

```powershell
py -3.11 prototype.py
```

Open [FraudShield](http://127.0.0.1:8000) or [the API reference](http://127.0.0.1:8000/docs). Stop with Ctrl+C. On first launch with no report the service builds the simulation. Later launches use saved results. React is bundled from dashboard/app.py in memory at startup. No CDN or Streamlit is required.

For a fresh machine install these dependencies first.

```powershell
py -3.11 -m pip install -r requirements.txt
npm.cmd install --prefix dashboard --no-save --no-package-lock --no-fund --no-audit react@18.3.1 react-dom@18.3.1 lucide-react@0.468.0 recharts@2.15.4 esbuild@0.25.12 playwright-core@1.56.1 prettier@3.6.2 three@0.174.0
```

## Reproduce and test

Stop the running server before a full rebuild. Run the commands from the same directory.

```powershell
py -3.11 -m src.evaluate --rebuild
py -3.11 -m pytest -q src/evaluate.py
py -3.11 -c "from src.evaluate import browser_test; browser_test()"
```

The first command samples the raw CSV and rebuilds all metrics, models and historical alerts. Without --rebuild it reuses the prepared split. Chrome checks require Google Chrome and run against a separate temporary local server. Tests include quantitative PRD targets for the supplied dataset. A changed sample or model can legitimately fail these gates.

To compare a different set of noise levels, set `$env:CFIN_NOISE = '0,0.025,0.1,0.25,0.5,1,2'` before launching Python. Include zero and at least three distinct positive levels. Run `py -3.11 -m src.evaluate` to regenerate the report.

## Home and navigation

Home opens by default. Drag the 3D shield to rotate it or select it to see fraud rings. Pause the animation from its lower corner. The animation respects reduced motion and falls back to a shield icon if WebGL 2 is unavailable. Home shortcuts and the sidebar open the same views. You can bookmark routes such as [Overview](http://127.0.0.1:8000/#overview) and [Privacy lab](http://127.0.0.1:8000/#privacy-lab).

## Try it

1. Open Overview and start PaySim replay. The session scores one stored transaction per second, rotating through the four banks. Pause it to stop. This is replay of historical input, separate from the benchmark.
2. Select **Score transaction**. Use Alpha, TRANSFER, a synthetic receiver alias, amount and opening balance 15000, closing balance 0. Submit again with Beta and the same alias. Inspect the network boost and timeline. A positive score of 0.5 or more generates a fingerprint report. Confirm an alert to publish its fingerprint to the other simulated banks. The bell lists broadcasts. Later payments to a confirmed alias at any receiving bank are raised to at least the alert threshold for the rest of this session.
3. Filter Alerts by institution, simulated date, transaction ID, type or fingerprint. Drag the Fraud rings graph to rotate it. Select a receiver to inspect its matching window and related transactions.
4. Compare models in Performance. Preview the cold start. In Privacy lab, change the noise slider to compare actual experimental runs. The active scorer remains on the validation-selected model.
5. Network admin shows the wire log, contribution study, drift and false positive checks. Simulate a malicious update in the isolated diagnostic. Retrain to run all rounds again with progress updates. Retraining clears live session data.

## Results and data

The original data/banks, data/banks_backup, results/models and results/metrics are preserved as legacy artifacts. The dashboard uses data/cfin and results/cfin. The raw PaySim input path is set in src/prepare_data.py. Keep bank-only.key and the private folders local. The registry contains stand-alone models and all global checkpoints. The JSON report contains computed metrics, audit metadata and pseudonymous alerts. Never publish private data folders.

See [architecture](docs/architecture.md) and [assumptions, limitations and measured results](docs/assumptions_and_limitations.md).
