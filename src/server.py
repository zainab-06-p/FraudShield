"""FedAvg coordinator. Only the masked sum is meaningful for a full cohort."""

import numpy as np
from .bank import pair_masks
from .scoring import FEATURES

ROUNDS = 8


def federate(banks, sigma, receiver, progress=lambda n: None):
    weights = np.zeros(len(FEATURES))
    total = sum(b.count for b in banks)
    for number in range(1, ROUNDS + 1):
        pair_masks(banks)
        change = np.zeros_like(weights)
        for bank in banks:
            payload = bank.send_update(weights, total, number, sigma)
            change += receiver.accept(
                bank.name, "masked update", payload, number, sigma
            )
        weights = weights + change
        progress(number)
        yield weights


def detect_outliers(updates):
    center = np.median(updates, axis=0)
    distances = np.linalg.norm(updates - center, axis=1)
    limit = max(3 * np.median(distances), 1e-6)
    return distances, limit


def simulate_poison(banks):
    # Separate, unmasked diagnostic using only the public demonstration model copies.
    updates = np.stack([b.local for b in banks])
    updates[-1] += 10 * max(np.linalg.norm(updates, axis=1))
    distances, limit = detect_outliers(updates)
    return [
        dict(
            bank=b.name, distance=float(d), limit=float(limit), rejected=bool(d > limit)
        )
        for b, d in zip(banks, distances)
    ]
