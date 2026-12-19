"""Free public market data: Coinbase Exchange hourly candles (no API key, read-only).

Nothing here can place an order: it only calls the public /candles endpoint.
"""
import csv
import json
import os
import time
import urllib.request
from datetime import datetime, timezone

import numpy as np
from swarm import clock

API = "https://api.exchange.coinbase.com/products/{p}/candles?granularity={g}&start={s}&end={e}"
HOUR = 3600


def _iso(ts):
    return datetime.fromtimestamp(ts, tz=timezone.utc).strftime("%Y-%m-%dT%H:%M:%SZ")


def _get(url, tries=5):
    for i in range(tries):
        try:
            req = urllib.request.Request(url, headers={"User-Agent": "paper-swarm/1.0"})
            with urllib.request.urlopen(req, timeout=30) as r:
                return json.loads(r.read())
        except Exception as ex:  # rate limit or transient
            if i == tries - 1:
                raise
            time.sleep(1.5 * (i + 1))
    return []


def _path(data_dir, product):
    return os.path.join(data_dir, f"{product}.csv")


def load_csv(data_dir, product):
    p = _path(data_dir, product)
    if not os.path.exists(p):
        return {}
    rows = {}
    with open(p) as f:
        for r in csv.reader(f):
            if r and r[0] != "ts":
                rows[int(r[0])] = [float(x) for x in r[1:6]]
    return rows


def save_csv(data_dir, product, rows):
    p = _path(data_dir, product)
    with open(p, "w", newline="") as f:
        w = csv.writer(f)
        w.writerow(["ts", "open", "high", "low", "close", "volume"])
        for ts in sorted(rows):
            w.writerow([ts] + [f"{v:.8g}" for v in rows[ts]])


def update(data_dir, products, backfill_days, bar=3600):
    """Fetch any missing complete candles (hourly by default; bar=300 for the 5-minute lab).
    Returns {product: new_rows_count}."""
    HOUR = bar
    os.makedirs(data_dir, exist_ok=True)
    now = int(time.time())
    last_complete = (now // HOUR) * HOUR - HOUR  # open time of the last fully closed hour
    out = {}
    for prod in products:
        rows = load_csv(data_dir, prod)
        want = last_complete - backfill_days * 86400
        added = 0
        if rows and min(rows) > want + 48 * HOUR:   # extend history backwards
            s0, first = want, min(rows)
            while s0 < first:
                e0 = min(s0 + 299 * HOUR, first - HOUR)
                for c in _get(API.format(p=prod, g=bar, s=_iso(s0), e=_iso(e0))):
                    ts = int(c[0])
                    if ts not in rows:
                        rows[ts] = [c[3], c[2], c[1], c[4], c[5]]
                        added += 1
                s0 = e0 + HOUR
                time.sleep(0.25)
        start = (max(rows) + HOUR) if rows else want
        while start <= last_complete:
            end = min(start + 299 * HOUR, last_complete)
            data = _get(API.format(p=prod, g=bar, s=_iso(start), e=_iso(end)))
            for c in data:  # [time, low, high, open, close, volume]
                ts = int(c[0])
                if ts <= last_complete and ts not in rows:
                    rows[ts] = [c[3], c[2], c[1], c[4], c[5]]
                    added += 1
            start = end + HOUR
            time.sleep(0.25)
        save_csv(data_dir, prod, rows)
        out[prod] = added
    return out


def aligned(data_dir, products, bar=3600):
    """Return ts (T,), close (T,A), volume (T,A) on timestamps every product has.
    Single missing hours are forward-filled so the clock stays hourly."""
    HOUR = bar
    series = [load_csv(data_dir, p) for p in products]
    start = max(min(s) for s in series)
    end = min(max(s) for s in series)
    ts = np.arange(start, end + HOUR, HOUR, dtype=np.int64)
    close = np.full((len(ts), len(products)), np.nan)
    vol = np.zeros((len(ts), len(products)))
    for j, s in enumerate(series):
        for i, t in enumerate(ts):
            r = s.get(int(t))
            if r is not None:
                close[i, j] = r[3]
                vol[i, j] = r[4]
    for j in range(len(products)):  # forward-fill gaps (exchange outages)
        for i in range(1, len(ts)):
            if np.isnan(close[i, j]):
                close[i, j] = close[i - 1, j]
    for j, s in enumerate(series):
        have = np.array(sorted(t for t in s if start <= t <= end))
        gap = np.diff(have).max() // HOUR if len(have) > 1 else 0
        if gap > 48:
            raise RuntimeError(f"{products[j]}: data gap of {gap} hours, refusing to forward-fill it")
    keep = ~np.isnan(close).any(axis=1)
    return ts[keep], close[keep], vol[keep]


def synthetic(n_hours=24 * 400, n_assets=3, seed=0):
    """Regime-switching random walk, only for offline testing of the code."""
    rng = np.random.default_rng(seed)
    ts = np.arange(n_hours, dtype=np.int64) * HOUR + 1_700_000_000 // HOUR * HOUR
    mkt = np.zeros(n_hours)
    drift = 0.0
    for t in range(n_hours):
        if rng.random() < 1 / 500:
            drift = rng.normal(0, 0.0004)
        mkt[t] = drift + rng.normal(0, 0.006)
    rets = np.stack([0.8 * mkt + rng.normal(0, 0.005, n_hours) for _ in range(n_assets)], 1)
    close = 100 * np.exp(np.cumsum(rets, 0))
    vol = np.exp(rng.normal(10, 0.5, (n_hours, n_assets)))
    return ts, close, vol
