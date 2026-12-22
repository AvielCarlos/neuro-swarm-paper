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
        try:
            out[prod] = _update_one(data_dir, prod, backfill_days, bar, last_complete)
        except Exception as ex:          # unknown / delisted product: skip it, the rest still update
            out[prod] = f"error {type(ex).__name__}"
    return out


def _searched(data_dir, prod, want, done=False):
    """Remember how far back a coin was already searched, so its pre-listing years aren't asked for again."""
    f = os.path.join(data_dir, "searched_back.json")
    seen = {}
    if os.path.exists(f):
        with open(f) as fh:
            seen = json.load(fh)
    if done:
        seen[prod] = min(int(want), seen.get(prod, int(want)))
        with open(f, "w") as fh:
            json.dump(seen, fh, sort_keys=True)
    return seen.get(prod, 1 << 60) <= want


def _update_one(data_dir, prod, backfill_days, bar, last_complete):
    HOUR = bar
    rows = load_csv(data_dir, prod)
    want = last_complete - backfill_days * 86400
    n0 = len(rows)
    try:
        if rows and min(rows) > want + 48 * HOUR and not _searched(data_dir, prod, want):   # extend history backwards
            s0, first = want, min(rows)
            while s0 < first:
                e0 = min(s0 + 299 * HOUR, first - HOUR)
                for c in _get(API.format(p=prod, g=bar, s=_iso(s0), e=_iso(e0))):
                    ts = int(c[0])
                    if ts not in rows:
                        rows[ts] = [c[3], c[2], c[1], c[4], c[5]]
                s0 = e0 + HOUR
                time.sleep(0.25)
            _searched(data_dir, prod, want, done=True)
        start = (max(rows) + HOUR) if rows else want
        while start <= last_complete:
            end = min(start + 299 * HOUR, last_complete)
            for c in _get(API.format(p=prod, g=bar, s=_iso(start), e=_iso(end))):  # [time, low, high, open, close, volume]
                ts = int(c[0])
                if ts <= last_complete and ts not in rows:
                    rows[ts] = [c[3], c[2], c[1], c[4], c[5]]
            start = end + HOUR
            time.sleep(0.25)
    finally:                                         # keep what arrived even if a later page failed
        if len(rows) > n0:
            save_csv(data_dir, prod, rows)
    return len(rows) - n0


def tradable(data_dir, products, min_days=365, fresh_hours=72):
    """The products worth researching: real (volume > 0) candles on file, listed for at least
    min_days, and still trading within fresh_hours of the newest candle on file. A delisted or
    unknown product would otherwise end the shared clock early or add a coin that never trades."""
    span = {}
    for p in products:
        tr = [t for t, r in load_csv(data_dir, p).items() if r[4] > 0]
        if tr:
            span[p] = (min(tr), max(tr))
    if not span:
        return []
    last = max(b for a, b in span.values())
    return [p for p in products if p in span and span[p][1] >= last - fresh_hours * 3600
            and span[p][1] - span[p][0] >= min_days * 86400]


def aligned(data_dir, products, bar=3600, with_avail=False, max_days=None):
    """Return ts (T,), close (T,A), volume (T,A) on one hourly clock.
    The clock starts once at least half the coins trade, so a long history isn't cut short by the
    newest listing. A coin is "not listed" before its first candle and during any outage longer
    than 48 bars (e.g. XRP's 2021-2023 suspension on Coinbase): its price is held flat there,
    its volume is 0, and with_avail=True also returns the (T,A) bool mask so nothing trades it.
    Short gaps (<= 48 bars) are forward-filled as before."""
    HOUR = bar
    series = [load_csv(data_dir, p) for p in products]
    firsts = sorted(min(t for t, r in s.items() if r[4] > 0) for s in series)
    start = firsts[min(len(firsts) - 1, 9)]     # once 10 coins trade (= the median of the 20-coin
                                                # live list, so a wider list never shortens history)
    end = min(max(s) for s in series)
    if max_days:                                # files may hold more history than this caller wants
        start = max(start, end - max_days * 86400)
    ts = np.arange(start, end + HOUR, HOUR, dtype=np.int64)
    close = np.full((len(ts), len(products)), np.nan)
    vol = np.zeros((len(ts), len(products)))
    idx = {int(t): i for i, t in enumerate(ts)}
    for j, s in enumerate(series):
        for t, r in s.items():
            i = idx.get(int(t))
            if i is not None and r[4] > 0:      # zero-volume bars are placeholders, not trades
                                                 # (Coinbase fills XRP's 2021-23 suspension with them)
                close[i, j] = r[3]
                vol[i, j] = r[4]
    avail = np.zeros(close.shape, bool)
    for j in range(len(products)):
        have = np.flatnonzero(~np.isnan(close[:, j]))
        if not len(have):
            continue
        avail[have[0]:, j] = True
        gaps = np.diff(have)
        for k in np.flatnonzero(gaps > 48):      # long outage: delisted / suspended, not a blip
            avail[have[k] + 1:have[k + 1], j] = False
        for i in range(have[0] + 1, len(ts)):    # forward-fill (short gaps and outages alike)
            if np.isnan(close[i, j]):
                close[i, j] = close[i - 1, j]
        close[:have[0], j] = close[have[0], j]   # before listing: flat at the first price
    keep = ~np.isnan(close).any(axis=1)
    if with_avail:
        return ts[keep], close[keep], vol[keep], avail[keep]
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
