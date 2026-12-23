"""Bank-local training, privacy layer and reporting. Silo separation is simulated."""

import hmac
import secrets
import numpy as np

from .prepare_data import BANKS, OUTPUT_DIR, RANDOM_STATE
from .scoring import make_features, sigmoid, FEATURES, score
from .cross_bank import REPORT


def pseudonymize(account_id, key):
    return hmac.digest(key, str(account_id).encode(), "sha256")


def train_local_model(X, y, starting_weights, epochs=3):
    weights = starting_weights.copy()
    positive_count = max(y.sum(), 1)
    sw = np.where(y == 1, min((len(y) - positive_count) / positive_count, 30), 1.0)
    rng = np.random.default_rng(RANDOM_STATE)
    for _ in range(epochs):
        indices = rng.permutation(len(y))
        for start in range(0, len(indices), 2048):
            batch = indices[start : start + 2048]
            xb = X[batch]
            gradient = (
                xb.T @ ((sigmoid(xb @ weights) - y[batch]) * sw[batch]) / len(batch)
            )
            weights -= 0.28 * gradient
    return weights


def protect(delta, sigma, rng, limit=2.0):
    clipped = delta * min(1.0, limit / max(np.linalg.norm(delta), 1e-12))
    return clipped + rng.normal(0, sigma * limit, size=delta.shape)


def pair_masks(banks):
    """Fresh pairwise additive masks on already weighted updates, canceled in the sum."""
    for i, left in enumerate(banks):
        for right in banks[i + 1 :]:
            mask = np.random.default_rng(secrets.randbits(128)).normal(
                0, 100, len(FEATURES)
            )
            left.mask += mask
            right.mask -= mask


class Bank:
    def __init__(self, name, root=OUTPUT_DIR):
        import pandas as pd

        if name not in BANKS:
            raise ValueError("Unknown institution")
        self.name = name
        self._key = (root / "bank-only.key").read_bytes()
        self._data = pd.read_csv(root / name / "private.csv")
        self._x = make_features(self._data)
        self._y = self._data.isFraud.to_numpy(float)
        self.count = len(self._y)
        self.mask = np.zeros(len(FEATURES))
        self.local = train_local_model(self._x, self._y, np.zeros(len(FEATURES)), 24)

    def summary(self):
        return dict(
            name=self.name,
            count=self.count,
            fraud=int(self._y.sum()),
            mix=self._data[self._data.isFraud == 1].type.value_counts().to_dict(),
        )

    def send_update(self, weights, total, number, sigma):
        delta = train_local_model(self._x, self._y, weights) - weights
        rng = np.random.default_rng(
            [getattr(self, "run_seed", RANDOM_STATE), BANKS.index(self.name), number]
        )
        masked = protect(delta, sigma, rng) * self.count / total + self.mask
        self.mask.fill(0)
        return masked.astype("<f8").tobytes()

    def confidence(self, weights, n):
        sample = np.random.default_rng(RANDOM_STATE).choice(
            self.count, n, replace=False
        )
        return sigmoid(abs(self._x[sample] @ weights))

    def fingerprint(self, receiver, hour):
        return REPORT.pack(int(hour), pseudonymize(receiver, self._key))

    def flagged(self, model):
        probabilities = sigmoid(self._x @ model)
        for i in np.flatnonzero(probabilities >= 0.5):
            row = self._data.iloc[i]
            yield (
                self.fingerprint(row.nameDest, row.step),
                dict(
                    id=f"{self.name[0]}-{int(row.source)}",
                    bank=self.name,
                    hour=int(row.step),
                    kind=row.type,
                    **score(self._x[i], model, self.local),
                ),
            )

    @classmethod
    def online(cls, name, model, local, root=OUTPUT_DIR):
        import pandas as pd

        if name not in BANKS:
            raise ValueError("Unknown institution")
        instance = cls.__new__(cls)
        instance.name = name
        instance.local = local
        instance._key = (root / "bank-only.key").read_bytes()
        instance.model = model
        instance.watchlist = set()
        instance._data = pd.read_csv(root / name / "private.csv")
        return instance

    def replay(self, index):
        row = self._data.iloc[index % len(self._data)]
        return row[
            ["amount", "oldbalanceOrg", "newbalanceOrig", "type", "nameDest"]
        ].to_dict()

    def inspect(self, transaction, hour):
        if "_vector" in transaction:
            row = transaction["_vector"]
        else:
            row = make_features(
                {key: np.asarray([value]) for key, value in transaction.items()}
            )[0]
        result = score(row, self.model, self.local)
        payload = self.fingerprint(transaction["nameDest"], hour)
        hit = payload[4:].hex() in self.watchlist
        return result, payload if hit or result["base"] >= 0.5 else None, hit
