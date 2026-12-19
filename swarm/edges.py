"""Documented edges from the trading literature, as causal signals the swarm can choose to use.

- Cross-sectional momentum and short-term reversal (Jegadeesh & Titman 1993; Liu, Tsyvinski & Wu
  2022 "Common risk factors in cryptocurrency"): ranks of 1-day and 30-day returns across coins.
- Time-series trend (Moskowitz, Ooi & Pedersen 2012): 30-day return scaled by volatility.
- Lead-lag: BTC moves first, alts catch up (how much of BTC's last 4h an alt has not yet followed).
- Intraday seasonality: crypto returns cluster by hour of day (e.g. around US and Asian opens);
  here the asset's own average return for the coming hour slot over the past 60 days.
- Liquidation cascades: >3 sigma hourly moves on heavy volume tend to overshoot; a decaying
  shock signal lets genomes learn to fade (or ride) them.
- Funding carry (perpetual futures funding, Hyperliquid public API): crowded longs pay shorts;
  high funding has predicted weak forward returns, and the cross-sectional carry spread is a
  classic carry trade.
Every value at bar t uses only data available at bar t.
"""
import json
import os
import time
import urllib.request

import numpy as np
from swarm import clock

NAMES = ["XS rank 1d return", "XS rank 30d return", "Trend 30d (vol-scaled)", "BTC 1h move",
         "Lag gap vs BTC 4h", "Same-hour seasonality 60d", "Cascade shock (decaying)",
         "Funding rate", "Funding 7d avg", "Funding carry vs market"]
FUNDING = ["Funding rate", "Funding 7d avg", "Funding carry vs market"]
HL = "https://api.hyperliquid.xyz/info"


def _roll_mean(x, w):
    c = np.cumsum(np.vstack([np.zeros((1,) + x.shape[1:]), np.nan_to_num(x)]), 0)
    out = np.full(x.shape, np.nan)
    out[w - 1:] = (c[w:] - c[:-w]) / w
    return out


def _rank(x, av=None):
    """cross-sectional rank per row scaled to [-1.7, 1.7] (NaN rows -> 0).
    With `av` (T, A) bool, only listed coins are ranked (among themselves); the rest get 0."""
    A = x.shape[1]
    if av is None or av.all():
        r = np.argsort(np.argsort(np.nan_to_num(x), 1), 1).astype(float)
        return (r / max(A - 1, 1) - 0.5) * 3.4
    x = np.where(av, np.nan_to_num(x), np.inf)          # unlisted sort last
    r = np.argsort(np.argsort(x, 1), 1).astype(float)
    n = np.maximum(av.sum(1, keepdims=True) - 1, 1)
    return np.where(av, (r / n - 0.5) * 3.4, 0.0)


def _lagret(lc, k):
    out = np.full_like(lc, np.nan)
    out[k:] = lc[k:] - lc[:-k]
    return out


def build(ts, lc, r1, v24, vol, data_dir=None, products=None, avail=None):
    T, A = lc.shape
    v168 = np.sqrt(np.maximum(_roll_mean(r1 * r1, 168) - _roll_mean(r1, 168) ** 2, 1e-12)) + 1e-6
    f = []
    f.append(_rank(_lagret(lc, 24), avail))
    f.append(_rank(_lagret(lc, 720), avail))
    f.append(_lagret(lc, 720) / (v168 * np.sqrt(720)) * 1.5)
    f.append(np.repeat((r1[:, :1] / v24[:, :1]), A, 1))
    r4 = _lagret(lc, 4)
    cov = _roll_mean(r1 * r1[:, :1], 168) - _roll_mean(r1, 168) * _roll_mean(r1[:, :1], 168)
    var = _roll_mean(r1[:, :1] ** 2, 168) - _roll_mean(r1[:, :1], 168) ** 2
    beta = np.clip(cov / np.maximum(var, 1e-12), 0, 3)
    f.append((beta * r4[:, :1] - r4) / (v24 * 2))
    # same coming-hour slot over the past 60 days: mean of r1[t+1-24k], k = 1..60
    D = clock.BPD
    C = np.nan_to_num(r1).copy()
    for t in range(D, T):
        C[t] += C[t - D]
    s = np.zeros((T, A))
    n = 60 if D <= 24 else 20
    for t in range(D - 1 + D * n + 1, T):
        s[t] = (C[t - D + 1] - C[t - D + 1 - D * n]) / n
    f.append(s / (v168 / np.sqrt(n)) / 2)
    z = r1 / v168
    lv = np.log(vol + 1.0)
    vs = (lv - _roll_mean(lv, 168)) / (np.sqrt(np.maximum(_roll_mean(lv * lv, 168) - _roll_mean(lv, 168) ** 2, 1e-12)) + 1e-6)
    shock = np.where((np.abs(np.nan_to_num(z)) > 3) & (np.nan_to_num(vs) > 1.5), np.nan_to_num(z), 0.0)
    e = np.zeros((T, A))
    for t in range(1, T):
        e[t] = 0.89 * e[t - 1] + shock[t]
    f.append(e / 3)
    F = funding(data_dir, ts, products) if data_dir and products else np.zeros((T, A))
    ann = F * 24 * 365                                   # hourly rate -> annualised
    f.append(ann * 3)
    a7 = np.nan_to_num(_roll_mean(ann, 168))
    f.append(a7 * 3)
    f.append((a7 - a7.mean(1, keepdims=True)) * 3)
    X = np.stack(f, -1)
    return np.nan_to_num(np.clip(X, -4, 4))


# ---------- funding data (Hyperliquid public info API; no key, paper research only) ----------

def _post(body, timeout=30):
    req = urllib.request.Request(HL, data=json.dumps(body).encode(),
                                 headers={"Content-Type": "application/json",
                                          "User-Agent": "paper-swarm-research/1.0"})
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return json.loads(r.read().decode())


def _read(fp):
    rows = []
    if os.path.exists(fp):
        with open(fp) as fh:
            for line in fh:
                a, _, b = line.strip().partition(",")
                if a.isdigit():
                    rows.append((int(a), float(b)))
    return rows


def update_funding(data_dir, products, start_ts):
    """Incrementally cache hourly funding per coin (append-only CSV data/ext/funding_COIN.csv).
    Failures keep the cache; a coin Hyperliquid doesn't list simply stays at 0."""
    d = os.path.join(data_dir, "ext")
    os.makedirs(d, exist_ok=True)
    status = {}
    for p in products:
        coin = p.split("-")[0]
        fp = os.path.join(d, f"funding_{coin}.csv")
        rows = _read(fp)
        t0 = rows[-1][0] + 1 if rows else int(start_ts)
        new = []
        now = int(time.time())
        try:
            for _ in range(80):
                if t0 >= now - 3600:
                    break
                got = _post({"type": "fundingHistory", "coin": coin, "startTime": t0 * 1000})
                got = sorted((int(g["time"]) // 1000, float(g["fundingRate"])) for g in got or [])
                got = [g for g in got if g[0] >= t0]
                if not got:
                    break
                new += got
                t0 = got[-1][0] + 1
                time.sleep(0.15)
            status[coin] = len(rows) + len(new)
        except Exception as ex:
            status[coin] = f"error {type(ex).__name__} ({len(rows) + len(new)} cached)"
        if new:
            with open(fp, "a") as fh:
                if not rows:
                    fh.write("ts,rate\n")
                fh.writelines(f"{t},{r:.8g}\n" for t, r in new)
    return status


def funding(data_dir, ts, products):
    """(T, A) latest known hourly funding rate at each bar (0 where unknown or stale > 6h)."""
    T, A = len(ts), len(products)
    out = np.zeros((T, A))
    for j, p in enumerate(products):
        rows = _read(os.path.join(data_dir, "ext", f"funding_{p.split('-')[0]}.csv"))
        if not rows:
            continue
        ft = np.array([r[0] for r in rows])
        fv = np.array([r[1] for r in rows])
        i = np.searchsorted(ft, ts, side="right") - 1
        ok = i >= 0
        good = np.zeros(T, bool)
        good[ok] = ts[ok] - ft[i[ok]] <= 6 * 3600
        out[good, j] = fv[i[good]]
    return out
