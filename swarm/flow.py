"""Fine-grained data: 1-minute Binance candles squeezed into hourly signals. Free, no keys.

Every 1-minute candle says how much was bought aggressively (taker buys), so an hour of them shows
who was in a hurry, when in the hour, and how rough the path was. Trading stays hourly: published
minute-scale patterns are smaller than fees, while order flow is reported to matter for hours.

History: monthly files from data.binance.vision -> data/flow/hist_COIN.npz (built once by the
flow-history workflow). New hours: data-api.binance.vision (same exchange, public market-data mirror)
appended to data/flow/new_COIN.csv. Bitfinex margin longs/shorts (BTC) -> data/flow/margin.csv.

Raw hourly columns (COLS), all known when the hour closes:
  close  last Binance price            qv    dollars traded (log)
  ofi    (taker buys - sells) / volume  qofi  same, only minutes 0/15/30/45 (algos trade on them)
  size   log average trade size         skew  (up variance - down variance) / total, 1-min returns
  last15 return of the last 15 minutes, in units of the hour's own 1-min volatility
"""
import csv
import io
import json
import os
import time
import urllib.error
import urllib.request
import zipfile

import numpy as np

from . import clock

COLS = ["close", "qv", "ofi", "qofi", "size", "skew", "last15"]
NAMES = ["Buying pressure 1h", "Buying pressure 4h", "Buying pressure 24h", "Buying pressure vs market 24h",
         "BTC buying pressure 4h", "Quarter-hour buying pressure 4h", "Trade size surprise",
         "Binance volume surprise", "Up vs down volatility 24h", "Last 15 min push",
         "Coinbase premium vs market", "Coinbase premium shift", "Margin longs vs shorts 7d change"]
UNSIGNED = {"Trade size surprise", "Binance volume surprise"}      # not flipped in the mirrored market
BULK = "https://data.binance.vision/data/spot/monthly/klines/{s}/1m/{s}-1m-{m}.zip"
LIVE = "https://data-api.binance.vision/api/v3/klines?symbol={s}&interval=1m&startTime={a}&endTime={b}&limit=1000"
MARGIN = "https://api-pub.bitfinex.com/v2/stats1/pos.size:1m:tBTCUSD:{side}/hist?start={a}&end={b}&limit=10000&sort=1"
STALE = 6 * 3600               # older than this = unknown


def _get(url, tries=4):
    for i in range(tries):
        try:
            with urllib.request.urlopen(urllib.request.Request(url, headers={"User-Agent": "paper-swarm/1.0"}), timeout=60) as r:
                return r.read()
        except urllib.error.HTTPError as ex:
            if ex.code in (400, 404) or i == tries - 1:
                raise
            time.sleep(65 if ex.code in (418, 429) else 1.5 * (i + 1))
        except Exception:
            if i == tries - 1:
                raise
            time.sleep(1.5 * (i + 1))


def hourly(t, close, qv, n, buy):
    """1-minute arrays (t = open time in seconds, ascending) -> (hours, rows of COLS)."""
    if not len(t):
        return np.zeros(0, np.int64), np.zeros((0, len(COLS)), np.float32)
    r = np.zeros(len(t))
    r[1:] = np.where(np.diff(t) == 60, np.log(close[1:] / close[:-1]), 0.0)
    h = t // 3600
    st = np.flatnonzero(np.r_[True, np.diff(h) > 0])
    add = lambda x: np.add.reduceat(x, st)
    m = t // 60 % 60
    q = (m % 15 == 0)
    V, B, N = add(qv), add(buy), add(n)
    Vq, Bq = add(qv * q), add(buy * q)
    up, dn = add(np.where(r > 0, r * r, 0)), add(np.where(r < 0, r * r, 0))
    vol = np.sqrt((up + dn) / 60) + 1e-6
    end = np.r_[st[1:], len(t)] - 1
    out = np.stack([close[end], np.log1p(V), (2 * B - V) / (V + 1e-9), (2 * Bq - Vq) / (Vq + 1e-9),
                    np.log((V + 1) / (N + 1)), (up - dn) / (up + dn + 1e-12),
                    add(np.where(m >= 45, r, 0)) / (vol * np.sqrt(15))], 1)
    ok = (V > 0) & (np.r_[st[1:], len(t)] - st >= 45)            # an hour with most of its minutes missing is unknown
    return h[st][ok] * 3600, out[ok].astype(np.float32)


def _parse(rows):
    a = np.array([[float(r[0]), float(r[4]), float(r[7]), float(r[8]), float(r[10])] for r in rows], float).reshape(-1, 5)
    t = a[:, 0]
    t = np.where(t > 1e14, t / 1e6, t / 1e3).astype(np.int64)    # files from 2025 on use microseconds
    return t, a[:, 1], a[:, 2], a[:, 3], a[:, 4]


def build_history(coin, months, d):
    """Download monthly 1-minute files for one coin and save its hourly history."""
    T, V = [], []
    for m in months:
        try:
            z = zipfile.ZipFile(io.BytesIO(_get(BULK.format(s=coin + "USDT", m=m))))
        except urllib.error.HTTPError as ex:
            if ex.code == 404:                                   # not listed that month
                continue
            raise
        rows = [x.split(",") for x in z.read(z.namelist()[0]).decode().splitlines() if x[:1].isdigit()]
        t, v = hourly(*_parse(rows))
        T.append(t)
        V.append(v)
    if not T:
        return 0
    os.makedirs(d, exist_ok=True)
    t = np.concatenate(T)
    np.savez_compressed(os.path.join(d, f"hist_{coin}.npz"), t=t.astype(np.int32), v=np.concatenate(V))
    return len(t)


def _new_path(d, coin):
    return os.path.join(d, f"new_{coin}.csv")


def load(d, coin):
    """All known hours of one coin: (t, values), ascending and unique."""
    T, V = [np.zeros(0, np.int64)], [np.zeros((0, len(COLS)))]
    f = os.path.join(d, f"hist_{coin}.npz")
    if os.path.exists(f):
        z = np.load(f)
        T.append(z["t"].astype(np.int64))
        V.append(z["v"].astype(float))
    f = _new_path(d, coin)
    if os.path.exists(f):
        with open(f) as fh:
            rows = [[float(x) for x in r] for r in csv.reader(fh) if len(r) == len(COLS) + 1 and r[0] != "ts"]
        if rows:
            a = np.array(rows)
            T.append(a[:, 0].astype(np.int64))
            V.append(a[:, 1:])
    t, v = np.concatenate(T), np.concatenate(V)
    t, i = np.unique(t, return_index=True)
    return t, v[i]


def update(data_dir, products, log=print):
    """Append the hours since the last stored one. Coins without a history file are skipped."""
    d = os.path.join(data_dir, "flow")
    now_h = int(time.time()) // 3600 * 3600
    st = {}
    for p in products:
        coin = p.split("-")[0]
        if not os.path.exists(os.path.join(d, f"hist_{coin}.npz")):
            continue
        try:
            t0 = int(load(d, coin)[0][-1]) + 3600
            rows, a = [], t0
            while a < now_h:
                b = min(a + 960 * 60, now_h)                     # whole hours only, 16 at a time
                rows += json.loads(_get(LIVE.format(s=coin + "USDT", a=a * 1000, b=b * 1000 - 1)))
                a = b
                time.sleep(0.05)
            t, v = hourly(*_parse(rows)) if rows else ([], [])
            if len(t):
                f = _new_path(d, coin)
                fresh = not os.path.exists(f)
                with open(f, "a") as fh:
                    if fresh:
                        fh.write("ts," + ",".join(COLS) + "\n")
                    fh.writelines(f"{int(x)}," + ",".join(f"{y:.7g}" for y in r) + "\n" for x, r in zip(t, v))
            st[coin] = len(t)
        except Exception as ex:                                  # never stops trading; the gap refills next run
            st[coin] = f"error {type(ex).__name__}"
    try:
        st["margin"] = update_margin(d, now_h)
    except Exception as ex:
        st["margin"] = f"error {type(ex).__name__}"
    return st


def update_margin(d, now_h, start=None, pause=0.0):
    """Hourly BTC margin longs and shorts on Bitfinex (coins), last value inside each hour."""
    f = os.path.join(d, "margin.csv")
    old = np.loadtxt(f, delimiter=",", skiprows=1, ndmin=2) if os.path.exists(f) else np.zeros((0, 3))
    if not len(old) and start is None:
        return 0
    a = int(old[-1, 0]) + 3600 if len(old) else int(start)
    n = 0
    os.makedirs(d, exist_ok=True)
    while a < now_h:
        b = min(a + 6 * 86400, now_h)
        side = []
        for s in ("long", "short"):
            r = json.loads(_get(MARGIN.format(side=s, a=a * 1000, b=b * 1000 - 1)))
            side.append({int(x[0]) // 3600000 * 3600: float(x[1]) for x in r})
            time.sleep(pause)
        fresh = not os.path.exists(f)
        with open(f, "a") as fh:                      # saved as it goes: a rate limit never loses progress
            if fresh:
                fh.write("ts,long,short\n")
            for h in sorted(side[0].keys() & side[1].keys()):
                fh.write(f"{h},{side[0][h]:.6g},{side[1][h]:.6g}\n")
                n += 1
        a = b
    return n


# ---------------------------------------------------------------- signals
def _asof(ts, t, v):
    """Value of the newest hour fully closed by the end of each bar (NaN if none or stale)."""
    out = np.full((len(ts),) + v.shape[1:], np.nan)
    if not len(t):
        return out
    end = ts + clock.BAR
    i = np.searchsorted(t + 3600, end, side="right") - 1
    ok = (i >= 0) & (end - (t[np.maximum(i, 0)] + 3600) <= STALE)
    out[ok] = v[i[ok]]
    return out


def _mean(x, w, frac=0.5):
    """Trailing NaN-aware mean over w bars; NaN where fewer than frac*w values are known."""
    ok = np.isfinite(x)
    pad = np.zeros((1,) + x.shape[1:])
    c = np.cumsum(np.concatenate([pad, np.where(ok, x, 0.0)]), 0)
    n = np.cumsum(np.concatenate([pad, ok.astype(float)]), 0)
    lo = np.maximum(np.arange(1, len(x) + 1) - w, 0)
    s, k = c[1:] - c[lo], n[1:] - n[lo]
    return np.where(k >= max(frac * w, 1), s / np.maximum(k, 1), np.nan)


def _z(x, w):
    m = _mean(x, w)
    sd = np.sqrt(np.maximum(_mean(x * x, w) - m * m, 0)) + 1e-6 * (1 + np.abs(m))
    return (x - m) / sd


def _scale(x, w):
    """x over its own trailing size (keeps the sign: steady buying stays positive)."""
    return x / (np.sqrt(_mean(x * x, w)) + 1e-6)


def build(ts, close, data_dir, products, avail=None):
    """(T, A, len(NAMES)); 0 wherever the fine-grained data isn't known."""
    T, A = close.shape
    out = np.zeros((T, A, len(NAMES)))
    d = os.path.join(data_dir, "flow") if data_dir else ""
    if not products or not os.path.isdir(d):
        return out
    raw = np.stack([_asof(ts, *load(d, p.split("-")[0])) for p in products], 1)       # (T, A, COLS)
    if avail is not None:
        raw[~avail] = np.nan
    H = clock.BPD // 24                                           # bars per hour
    c = {k: raw[..., i] for i, k in enumerate(COLS)}
    month = 720 * H
    f4, f24 = _mean(c["ofi"], 4 * H), _mean(c["ofi"], 24 * H)
    with np.errstate(all="ignore"):
        import warnings
        with warnings.catch_warnings():
            warnings.simplefilter("ignore")
            s24 = _scale(f24, month)
            rel = s24 - np.nanmean(s24, 1, keepdims=True)
            prem = np.log(close / c["close"]) * 1e4               # Coinbase over Binance, basis points
            mid = np.nanmedian(prem, 1, keepdims=True)            # shared part = USDT vs USD, not demand for the coin
        s4 = _scale(f4, month)
        btc = [p.split("-")[0] for p in products].index("BTC") if "BTC-USD" in products else None
        feats = [_scale(c["ofi"], month), s4, s24, rel,
                 np.repeat(s4[:, btc:btc + 1], A, 1) if btc is not None else np.zeros((T, A)),
                 _scale(_mean(c["qofi"], 4 * H), month), _z(c["size"], 168 * H), _z(c["qv"], 168 * H),
                 _scale(_mean(c["skew"], 24 * H), month), c["last15"],
                 _z(_mean(prem - mid, 6 * H), month), _z(np.repeat(_mean(mid, 6 * H), A, 1), 168 * H)]
    f = os.path.join(d, "margin.csv")
    m = np.full(T, np.nan)
    if os.path.exists(f):
        a = np.loadtxt(f, delimiter=",", skiprows=1, ndmin=2)
        lr = np.log((a[:, 1] + 100) / (a[:, 2] + 100))
        x = _asof(ts, a[:, 0].astype(np.int64), lr)
        m[168 * H:] = (x[168 * H:] - x[:-168 * H]) / 0.3
    feats.append(np.repeat(m[:, None], A, 1))
    for i, x in enumerate(feats):
        out[..., i] = np.nan_to_num(np.clip(x, -4, 4), nan=0.0)
    return out
