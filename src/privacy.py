"""Confidence threshold attack with independent calibration and evaluation."""

import numpy as np
from .scoring import sigmoid
from .prepare_data import RANDOM_STATE


def membership_attack_accuracy(member_scores, nonmember_scores, seed=RANDOM_STATE):
    rng = np.random.default_rng(seed)
    n = min(len(member_scores), len(nonmember_scores))
    if n < 4:
        raise ValueError("Insufficient attack samples")
    m = rng.permutation(member_scores)[:n]
    h = rng.permutation(nonmember_scores)[:n]
    split = n // 2
    # Choose threshold and direction only on the calibration halves.
    grid = np.linspace(0.5, 1, 501)
    gap = np.searchsorted(np.sort(h[:split]), grid) - np.searchsorted(
        np.sort(m[:split]), grid
    )
    i = np.argmax(abs(gap))
    t = grid[i]
    acc = ((m[split:] >= t).mean() + (h[split:] < t).mean()) / 2
    return float(acc if gap[i] >= 0 else 1 - acc), float(t)


def attack(banks, validation, weights):
    # Only confidence scores enter this offline diagnostic.
    counts = [
        int(len(validation) * b.count / sum(k.count for k in banks)) for b in banks
    ]
    members = np.concatenate([b.confidence(weights, n) for b, n in zip(banks, counts)])
    acc, threshold = membership_attack_accuracy(
        members, sigmoid(abs(validation @ weights))
    )
    return dict(
        attack=acc,
        risk=max(0, (acc - 0.5) * 200),
        threshold=threshold,
        samples=len(members),
    )
