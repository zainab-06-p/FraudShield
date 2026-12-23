"""One shared, label-free feature schema for training and online scoring."""

import numpy as np

TYPES = ("CASH_IN", "CASH_OUT", "DEBIT", "PAYMENT", "TRANSFER")
FEATURES = [
    "Amount",
    "Opening balance",
    "Closing balance",
    "Account drained",
    "Amount / balance",
    *TYPES,
    "Exact transfer of balance",
    "Exact cash-out of balance",
    "Transfer emptied account",
    "Cash-out emptied account",
    "Intercept",
]


def sigmoid(z):
    return 1 / (1 + np.exp(-np.clip(z, -30, 30)))


def make_features(data):
    amount, before, after = (
        np.asarray(data[k], dtype=float)
        for k in ("amount", "oldbalanceOrg", "newbalanceOrig")
    )
    drained = (before > 0) & (after == 0)
    exact = drained & (abs(amount - before) < 0.005)
    ratio = np.minimum(2, amount / np.maximum(before, 1))
    categories = [np.asarray(data["type"]) == k for k in TYPES]
    cash, transfer = categories[1], categories[-1]
    return np.column_stack(
        [
            np.log1p(amount) / 15,
            np.log1p(before) / 15,
            np.log1p(after) / 15,
            drained,
            ratio,
            *categories,
            3 * (exact & transfer),
            3 * (exact & cash),
            drained & transfer,
            drained & cash,
            np.ones(len(amount)),
        ]
    )


def score(row, model, local):
    terms = row * model
    base = float(sigmoid(terms.sum()))
    reasons = sorted(zip(FEATURES[:-1], terms[:-1]), key=lambda pair: -abs(pair[1]))[:3]
    return dict(
        score=base, base=base, alone=float(sigmoid(row @ local)), reasons=reasons
    )


def apply_network_score(result, reporters, confirmed=False):
    """Mutate a freshly computed base score once, using only current contextual evidence."""
    result["banks"] = sorted(reporters)
    extra = 0.12 * max(0, len(reporters) - 1)
    if confirmed:
        # A confirmed broadcast acts as a watchlist hit even after a window ends.
        extra = max(extra, 0.5 - result["base"])
    boost = min(1 - result["base"], extra)
    result["score"] = result["base"] + boost
    if boost > 0:
        reason = (
            "Confirmed network watchlist"
            if confirmed
            else f"Receiver reported by {len(reporters)} banks"
        )
        result["reasons"].append((reason, boost))
    return result
