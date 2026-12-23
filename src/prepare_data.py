"""Stream PaySim into a fixed, stratified evaluation set and private silos."""

from pathlib import Path
import secrets


import numpy as np


ROOT = Path(__file__).resolve().parents[1]
RAW_FILE = ROOT / "data/raw/PS_20174392719_1491204439457_log.csv"
OUTPUT_DIR = ROOT / "data/cfin"
RANDOM_STATE = 42
BANKS = ("Alpha", "Beta", "Gamma", "Delta")
COLUMNS = [
    "step",
    "type",
    "amount",
    "oldbalanceOrg",
    "newbalanceOrig",
    "nameDest",
    "isFraud",
]


def sample_payments(path, size=250_000):
    import pandas as pd

    rng = np.random.default_rng(RANDOM_STATE)
    fraud_parts, reservoir, delta = [], pd.DataFrame(), pd.DataFrame()
    for chunk in pd.read_csv(path, usecols=COLUMNS, chunksize=200_000):
        chunk["priority"] = rng.random(len(chunk))
        delta = pd.concat([delta, chunk]).nsmallest(500, "priority")
        fraud_parts.append(chunk[chunk.isFraud == 1])
        normal = chunk[chunk.isFraud == 0].copy()
        normal["priority"] = rng.random(len(normal))
        reservoir = pd.concat([reservoir, normal]).nsmallest(size, "priority")
    fraud = pd.concat(fraud_parts)
    if len(fraud) >= size:
        raise ValueError("Increase sample size to retain all fraud.")
    fraud = fraud.drop(delta.index, errors="ignore")
    normal = reservoir.drop(delta.index, errors="ignore").iloc[
        : size - 500 - len(fraud)
    ]
    return pd.concat([fraud, normal]).drop(columns="priority"), delta.drop(
        columns="priority"
    )


def prepare(path=RAW_FILE, root=OUTPUT_DIR, size=250_000):
    import pandas as pd
    from sklearn.model_selection import train_test_split

    root.mkdir(exist_ok=True, parents=True)
    data, delta = sample_payments(path, size)
    train, test = train_test_split(
        data, random_state=RANDOM_STATE, test_size=0.2, stratify=data.isFraud
    )
    # Reserve validation data before assignment. No tuning on the final test.
    train, valid = train_test_split(
        train, random_state=RANDOM_STATE, test_size=0.1, stratify=train.isFraud
    )
    for name, frame in (("test", test), ("validation", valid)):
        frame.drop(columns="nameDest").to_csv(
            root / f"{name}.csv", index_label="source"
        )
    rng = np.random.default_rng(RANDOM_STATE)
    remaining = train
    normal = remaining[remaining.isFraud == 0]
    fraud = remaining[remaining.isFraud == 1]
    # Deliberate specialist silos. Gamma has sparse transfer history.
    owners = pd.Series(
        rng.choice(BANKS[:3], size=len(normal), p=[0.5, 0.3, 0.2]), index=normal.index
    )
    transfers = fraud[fraud.type == "TRANSFER"]
    gamma = transfers.sample(n=min(30, len(transfers) // 4), random_state=RANDOM_STATE)
    cases = [transfers.drop(gamma.index), fraud[fraud.type != "TRANSFER"], gamma]
    count = min(20, *(len(group) for group in cases))
    if count == 0:
        raise ValueError("Need more fraud cases to simulate a ring.")
    receivers = rng.choice(fraud.nameDest.unique(), size=count, replace=False)
    hours = rng.integers(
        int(train.step.min()), max(2, int(train.step.max()) - 5), count
    )
    keyfile = root / "bank-only.key"
    if not keyfile.exists():
        keyfile.write_bytes(secrets.token_bytes(32))
    for i, name in enumerate(BANKS):
        folder = root / name
        folder.mkdir(exist_ok=True)
        if name == "Delta":
            rows = delta
        else:
            rows = pd.concat([normal.loc[owners == name], cases[i]]).copy()
            planted = cases[i].sample(n=count, random_state=RANDOM_STATE).index
            rows.loc[planted, "nameDest"] = receivers
            rows.loc[planted, "step"] = hours + 2 * i
        rows.sort_values("step").to_csv(folder / "private.csv", index_label="source")
        print(name, len(rows), "rows,", rows.isFraud.sum(), "fraud", flush=True)
    # Ground truth stays on the simulator/evaluation side.
    np.save(root / "truth.npy", np.asarray(receivers, dtype=str))


if __name__ == "__main__":
    prepare()
