"""The coordinator accepts digests and model vectors through a narrow wire format."""

from collections import defaultdict
import struct
import numpy as np
from .scoring import FEATURES
from .prepare_data import BANKS

TIME_WINDOW_HOURS = 6
MIN_BANKS = 2
REPORT = struct.Struct("!I32s")


class Receiver:
    def __init__(self):
        self.log = []
        self.events = defaultdict(list)

    def accept(self, bank, kind, payload, round_no=0, sigma=None):
        if bank not in BANKS or type(payload) is not bytes:
            raise ValueError("Unexpected sender or payload")
        if kind == "masked update" and len(payload) == 8 * len(FEATURES):
            result = np.frombuffer(payload, dtype="<f8")
            if not np.isfinite(result).all():
                raise ValueError("Invalid update")
        elif kind in ("fingerprint", "broadcast") and len(payload) == REPORT.size:
            hour, digest = REPORT.unpack(payload)
            result = digest.hex()
            if kind == "fingerprint":
                self.events[result].append((hour, bank))
        else:
            raise ValueError("Rejected by transfer policy")
        self.log.append(
            dict(bank=bank, kind=kind, size=len(payload), round=round_no, sigma=sigma)
        )
        return result


def detect_cross_bank_patterns(events):
    """Find every qualifying window, including later sightings of the same receiver."""
    matches = []
    for token, sightings in events.items():
        ordered = sorted(set(sightings))
        previous = set()
        for i, (hour, bank) in enumerate(ordered):
            first = {}
            for time, name in reversed(ordered[: i + 1]):
                if time < hour - TIME_WINDOW_HOURS:
                    break
                first[name] = time
            if len(first) >= MIN_BANKS:
                if (
                    not previous
                    or set(first) != previous
                    or hour - matches[-1]["hour"] > TIME_WINDOW_HOURS
                ):
                    matches.append(dict(token=token, hour=hour, banks=first.copy()))
                previous = set(first)
            else:
                previous = set()
    return sorted(matches, key=lambda r: -r["hour"])
