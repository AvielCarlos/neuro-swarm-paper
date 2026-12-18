"""What-works-with-what ledger, carried across research batches.

After every batch each hall-of-fame genome votes with its validation score (positive or
negative): neural genomes vote for the signals their attention gates open, formula genomes
vote for the signals and the signal PAIRS they combine. Old votes fade (x0.85 per batch).
New random genomes are then drawn biased toward signals with a good record, so the swarm
learns across runs which ingredients work, which work together, and which didn't.
"""
import json
import os

import numpy as np

DECAY = 0.85


def load(path):
    if os.path.exists(path):
        with open(path) as f:
            return json.load(f)
    return {"runs": 0, "features": {}, "pairs": {}}


def vector(led, names):
    """z-scored preference per signal (None before the first batch)."""
    if not led.get("runs"):
        return None
    v = np.array([led["features"].get(n, 0.0) for n in names])
    sd = v.std()
    return ((v - v.mean()) / sd).tolist() if sd > 0 else None


def update(led, res, names, H, decode, pairs_fn):
    led["features"] = {k: v * DECAY for k, v in led["features"].items()}
    led["pairs"] = {k: v * DECAY for k, v in led["pairs"].items()}
    vote = lambda m: float(np.clip(m["val_score"], -3, 3))
    by = res["by_val"]
    if by:
        gates = decode(res["G"][[m["idx"] for m in by]], H)["gate"]
        for m, g in zip(by, gates):
            for n, gi in zip(names, g):
                led["features"][n] = led["features"].get(n, 0.0) + vote(m) * float(gi) / len(by)
    fby = res.get("f_by_val", [])
    for m in fby:
        for a, b, w, op in pairs_fn(res["GF"][m["idx"]], len(names)):
            for n in {names[a], names[b]}:
                led["features"][n] = led["features"].get(n, 0.0) + vote(m) * w / max(len(fby), 1)
            if a != b:
                key = " + ".join(sorted([names[a], names[b]]))
                led["pairs"][key] = led["pairs"].get(key, 0.0) + vote(m) * w
    led["runs"] = led.get("runs", 0) + 1
    return led


def save(led, path):
    with open(path, "w") as f:
        json.dump(led, f, indent=1)
