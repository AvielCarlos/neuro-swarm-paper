"""All-coins team: four slow, fixed rules on every Binance USDT perpetual, dead ones included. PAPER ONLY.

Rules (frozen 23 Dec 2026, chosen on 2020-23, judged once on 2024-26):
  momentum     long the coins that rose most over 2 weeks to 2 months, short the ones that fell most
  low beta     long coins that move less than the market, short the wild ones, sized to cancel the market
  trend        long coins whose own 10 to 120 day trend is up, otherwise cash
  funding      long coins whose traders are paid to hold, short coins whose traders overpay
Each rule is the plain average of all its settings. They get equal risk; the book aims for 8% volatility a year.

Data: Binance's public archive only (daily files, published about 10:00 UTC the next day; no key).
Timing: a target made from day t is written to state/allcoins.json before day t+1 ends, is traded at the
close of t+1 and earns from t+2. A day whose target was not saved in time keeps the old positions.
"""
import io
import json
import os
import re
import sys
import threading
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timezone

import numpy as np

BASE = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
UM = "data/futures/um"
SKIP = {"USDCUSDT", "BUSDUSDT", "FDUSDUSDT", "TUSDUSDT", "BTCDOMUSDT", "DEFIUSDT", "FOOTBALLUSDT", "BLUEBIRDUSDT",
        "USD1USDT", "USDEUSDT"}
COST, TARGET_VOL, MAX_GROSS, KILL_DD, START_EQ = 0.001, 0.08, 2.0, 0.20, 10000.0
NAMES = ["momentum", "low beta", "trend", "funding"]


# ---------- data ----------
_loc, _lost = threading.local(), []


def _get(url):
    import requests
    for i in range(8):
        try:
            if not hasattr(_loc, "s"):
                _loc.s = requests.Session()
            q = _loc.s.get(url, timeout=20)
            if q.status_code == 404:
                return b""
            if q.status_code == 200:
                return q.content
        except requests.RequestException:
            _loc.s = requests.Session()
        time.sleep(0.5 + i)
    _lost.append(url)
    return b""


def _list(prefix, tag, marker=""):
    out = []
    while True:
        s = _get(f"{BASE}?delimiter=/&prefix={prefix}&marker={marker}").decode()
        got = re.findall(tag, s)
        out += got
        if "<IsTruncated>true" not in s or not got:
            return out
        nxt = re.findall("<NextMarker>([^<]*)", s)
        marker = nxt[0] if nxt else got[-1]


def _rows(key):
    b = _get(f"{BASE}/{key}")
    if not b:
        return []
    z = zipfile.ZipFile(io.BytesIO(b))
    out = []
    for line in z.read(z.namelist()[0]).decode().split("\n"):
        c = line.split(",")
        if len(c) > 2 and c[0].isdigit():
            t = int(c[0])
            out.append((t // 1000 if t < 1e14 else t // 1000000, c))
    return out


def bars_from_trades(sym, date, secs=86400):
    """Candles rebuilt from the archive's own trade file, for days when Binance leaves a candle file out.
    Same 11 columns and time format (ms) as a candle file; empty if there is no trade file either."""
    b = _get(f"{BASE}/{UM}/daily/aggTrades/{sym}/{sym}-aggTrades-{date}.zip")
    if not b:
        return []
    z = zipfile.ZipFile(io.BytesIO(b))
    x = np.array([[float(v) for v in q.split(",")[1:6]] + [q.split(",")[6][:1] in "tT"]
                  for q in z.read(z.namelist()[0]).decode().split("\n") if q[:1].isdigit()])
    if not len(x):
        return []
    p, q, n, t, sell = x[:, 0], x[:, 1], x[:, 3] - x[:, 2] + 1, x[:, 4] / (1000 if x[0, 4] > 1e14 else 1), x[:, 5] > 0
    k, day0, last, out = (t // (secs * 1000)).astype(int), int(np.datetime64(date, "D").astype(int)) * 86400 // secs, None, []
    for h in range(day0, day0 + 86400 // secs):
        i = np.flatnonzero(k == h)
        if len(i):
            v, w = q[i], ~sell[i]
            last = p[i[-1]]
            out.append([h * secs * 1000, p[i[0]], p[i].max(), p[i].min(), last, v.sum(), (h + 1) * secs * 1000 - 1,
                        (p[i] * v).sum(), n[i].sum(), v[w].sum(), (p[i] * v)[w].sum()])
        elif last is not None:                            # a candle without trades repeats the last price
            out.append([h * secs * 1000, last, last, last, last, 0, (h + 1) * secs * 1000 - 1, 0, 0, 0, 0])
    return out


def funding_from_premium(prem, hours):
    """Estimated funding paid over the day whose payments cover these 24 hourly premiums (Binance's formula:
    time-weighted average premium, pulled to 0.01% interest by at most 0.05%, scaled to the payment interval)."""
    p, w, out = np.asarray(prem, float), np.arange(1, hours + 1), 0.0
    for i in range(0, 24, hours):
        q = (p[i:i + hours] * w).sum() / w.sum()
        out += (q + np.clip(0.0001 - q, -0.0005, 0.0005)) * hours / 8
    return float(out)


def fetch(months=14, today=None, log=print):
    """-> syms, day numbers, close (T,N), dollar volume (T,N), funding paid (T,N). 0 = not trading."""
    now = today or datetime.now(timezone.utc)
    ym = [(now.year * 12 + now.month - 1 - k) for k in range(months, 0, -1)]
    ym = [f"{m // 12}-{m % 12 + 1:02d}" for m in ym]
    this = f"{now.year}-{now.month:02d}"
    syms = [p.split("/")[-2] for p in _list(f"{UM}/monthly/klines/", "<Prefix>([^<]*/)</Prefix>") if p.endswith("USDT/")]
    syms = sorted(s for s in set(syms) | {p.split("/")[-2] for p in _list(f"{UM}/daily/klines/", "<Prefix>([^<]*/)</Prefix>")
                                         if p.endswith("USDT/")} if s not in SKIP)
    jobs = []
    for s in syms:
        jobs += [(s, "k", f"{UM}/monthly/klines/{s}/1d/", f"{s}-1d-{ym[0]}", ym[0]),
                 (s, "f", f"{UM}/monthly/fundingRate/{s}/", f"{s}-fundingRate-{ym[0]}", ym[0]),
                 (s, "kd", f"{UM}/daily/klines/{s}/1d/", f"{s}-1d-{ym[-1]}", ym[-1]),
                 (s, "pd", f"{UM}/daily/premiumIndexKlines/{s}/1h/", f"{s}-1h-{ym[-1]}", ym[-1])]
    with ThreadPoolExecutor(32) as ex:
        found = list(ex.map(lambda j: _list(j[2], "<Key>([^<]*\\.zip)</Key>", j[2] + j[3]), jobs))
        keys = [(j[0], j[1], k) for j, g in zip(jobs, found) for k in g]
        # daily files only where no monthly file exists yet (this month, and last month in its first days)
        have = {(s, kd, k[-11:-4]) for s, kd, k in keys if kd in ("k", "f")}
        twin = {"kd": "k", "pd": "f"}
        keys = [(s, kd, k) for s, kd, k in keys if kd in ("k", "f") or (s, twin[kd], k[-14:-7]) not in have]
        log(f"all-coins data: {len(syms)} symbols, {len(keys)} files, {this}")
        data = list(ex.map(lambda q: _rows(q[2]), keys))
    # the archive sometimes leaves candle files out: rebuild those days from its trade files
    got = {}
    for s, kd, k in keys:
        if kd == "kd":
            got.setdefault(k[-14:-4], set()).add(s)
    dates = sorted(got)
    holes = [(s, b) for a, b in list(zip(dates, dates[1:]))[-3:] if len(got[b]) > 0.5 * len(got[a]) for s in sorted(got[a] - got[b])]
    with ThreadPoolExecutor(4) as ex:
        fixed = list(ex.map(lambda q: [(int(c[0]) // 1000, c) for c in bars_from_trades(*q)], holes))
    keys += [(s, "kd", "") for s, _ in holes]
    data += fixed
    if holes:
        log(f"candle files missing: {len(holes)}, rebuilt from trades: {sum(map(bool, fixed))}")
    if _lost:
        raise RuntimeError(f"{len(_lost)} archive files could not be read, e.g. {_lost[0]}")
    ix = {s: i for i, s in enumerate(syms)}
    days = [t // 86400 for (s, kd, k), r in zip(keys, data) if kd in ("k", "kd") for t, _ in r]
    d0, T = min(days), max(days) - min(days) + 1
    C, V, F = (np.zeros((T, len(syms))) for _ in range(3))
    hours = {}
    for (s, kd, k), r in zip(keys, data):
        j = ix[s]
        for t, c in r:
            d = t // 86400 - d0
            if not 0 <= d < T:
                continue
            if kd in ("k", "kd"):
                C[d, j], V[d, j] = float(c[4]), float(c[7])
            elif kd == "f":
                F[d, j] += float(c[2])
                hours[s] = int(c[1])
    prem = {}
    for (s, kd, k), r in zip(keys, data):
        if kd == "pd":
            prem.setdefault(s, {}).update({t // 3600: (float(c[1]) + float(c[4])) / 2 for t, c in r})
    for s, q in prem.items():
        h = hours.get(s, 8)
        for d in {t // 24 for t in q}:                    # payments at 00:00, h:00, ... each cover the h hours before
            if 0 <= d - d0 < T:
                F[d - d0, ix[s]] = funding_from_premium([q.get(d * 24 + i - h, q.get(d * 24 + i, 0.0)) for i in range(24)], h)
    return syms, np.arange(T) + d0, C, V, F


# ---------- rules ----------
def roll(x, n):
    c = np.concatenate([np.zeros((1,) + x.shape[1:]), np.cumsum(x, 0)])
    o = np.full(x.shape, np.nan)
    o[n - 1:] = (c[n:] - c[:-n]) / n
    return o


def _stagger(W, k):
    """k books, one rebalanced each day, so no single start day matters."""
    return np.stack([W[max(0, t - k + 1):t + 1].mean(0) for t in range(len(W))])


def _long_short(sig, ok, vol, q=0.2):
    W = np.zeros(sig.shape)
    v = np.where(np.isfinite(vol), vol, 0.08)
    for t in range(len(W)):
        i = np.where(ok[t] & np.isfinite(sig[t]))[0]
        if len(i) < 15:
            continue
        k = max(3, int(len(i) * q))
        o = i[np.argsort(sig[t][i], kind="stable")]
        for s, g in ((-1, o[:k]), (1, o[-k:])):
            w = 1 / v[t][g]
            W[t, g] = s * 0.5 * w / w.sum()
    return W


def _low_beta(beta, ok):
    W = np.zeros(beta.shape)
    for t in range(len(W)):
        i = np.where(ok[t] & np.isfinite(beta[t]))[0]
        if len(i) < 15:
            continue
        o = i[np.argsort(beta[t][i])]
        q = len(i) // 5
        W[t, o[:q]] = 0.5 / q / beta[t][o[:q]].mean()
        W[t, o[-q:]] = -0.5 / q / beta[t][o[-q:]].mean()
    return W


def _trend(l, ok, spans, vol):
    s = np.clip(np.mean([np.sign(np.nan_to_num(roll(l, n))) for n in spans], 0), 0, 1)
    W = np.nan_to_num(s / vol) * ok * 0.8 / 365 ** 0.5 / np.maximum(ok.sum(1, keepdims=True), 1)
    return _stagger(W / np.maximum(np.abs(W).sum(1, keepdims=True) / 1.5, 1), 5)


# the frozen team's day counts and list sizes. swarm/fib.py runs the same four rules with other numbers
NUMBERS = dict(vol=30, hold=7, mom=(14, 30, 60), mom_n=(50, 150), beta=60, beta_n=(50, 100, 200), beta_h=(7, 21),
               trend=((10, 20, 40), (20, 40, 80), (30, 60, 120)), trend_n=(20, 50, 150), fund=(3, 7, 30), fund_n=(50, 150))


def targets(C, V, F, q=NUMBERS):
    """Target weights at every daily close, from data up to that close only. -> W (T,N), next-day returns, funding"""
    T, N = C.shape
    on = C > 0
    r = np.zeros((T, N))
    both = on[1:] & on[:-1]
    r[1:][both] = C[1:][both] / C[:-1][both] - 1
    r = np.where((r > 9) | (r < -0.9999), 0, r)          # renamed or re-based contracts
    l = np.log1p(np.clip(r, -0.95, None))
    fwd, paid = np.vstack([r[1:], np.zeros((1, N))]), np.vstack([F[1:], np.zeros((1, N))])
    age = np.cumsum(on, 0)
    v30 = roll(V, 30)
    v30[:30] = roll(V, 7)[:30]
    rank = np.full((T, N), 9999)
    for t in range(T):
        i = np.where(on[t] & (V[t] > 0))[0]
        rank[t, i[np.argsort(-np.nan_to_num(v30[t, i]))]] = np.arange(len(i))
    vol = np.maximum(np.sqrt(roll(l * l, q["vol"])), 0.005)
    u = (rank < 100) & (age >= 30)
    m = ((l * u).sum(1) / np.maximum(u.sum(1), 1))[:, None]
    b = q["beta"]
    beta = (roll(l * m, b) - roll(l, b) * roll(m, b)) / np.maximum(roll(m * m, b) - roll(m, b) ** 2, 1e-9)
    beta = np.where(np.isfinite(beta), np.clip(0.6 * beta + 0.4, 0.3, 3), np.nan)
    uni = lambda k, a: (rank < k) & (age >= a)
    books = [
        np.mean([_stagger(_long_short(roll(l, n), uni(k, n + 2), vol), q["hold"]) for n in q["mom"] for k in q["mom_n"]], 0),
        np.mean([_stagger(_low_beta(beta, uni(k, b)), h) for k in q["beta_n"] for h in q["beta_h"]], 0),
        np.mean([_trend(l, uni(k, max(s)), s, vol) for s in q["trend"] for k in q["trend_n"]], 0),
        np.mean([_stagger(_long_short(-roll(F, n), uni(k, n + 2), vol), q["hold"]) for n in q["fund"] for k in q["fund_n"]], 0)]

    def pnl(W):
        W = np.nan_to_num(W) * on
        prev = np.vstack([np.zeros((1, N)), (W * (1 + fwd))[:-1]])
        return (W * (fwd - paid)).sum(1) - COST * np.abs(W - prev).sum(1)

    past = lambda x: np.sqrt(np.nan_to_num(roll(np.r_[0, x[:-1]] ** 2, 90), nan=1) + 1e-8)   # through yesterday's result
    parts = [b / past(pnl(b))[:, None] * 0.01 / len(books) for b in books]
    W = sum(parts)
    s = np.clip(TARGET_VOL / 365 ** 0.5 / past(pnl(W)), 0, 20)[:, None]
    g = np.maximum(np.abs(W * s).sum(1, keepdims=True) / MAX_GROSS, 1)
    return np.nan_to_num(W * s / g) * on, r, [np.nan_to_num(p * s / g) for p in parts]


# ---------- the paper book ----------
def new_state():
    return dict(status="live", eq=START_EQ, peak=START_EQ, start_day=None, last_day=None, pos={}, targets={}, hist=[], late=0)


def iso(d):
    return str(np.datetime64(int(d), "D"))


def step(st, syms, days, C, F, W, r, now, kill=False):
    """Book every finished day once, then save the newest target. now = unix seconds."""
    ix = {s: i for i, s in enumerate(syms)}
    first = days[-1] if st["last_day"] is None else st["last_day"] + 1
    for d in range(int(first), int(days[-1]) + 1) if st["last_day"] is not None else []:
        t = d - int(days[0])
        tgt = st["targets"].get(str(d - 2))
        pos, cost = dict(st["pos"]), 0.0
        in_time = tgt is not None and tgt["saved"] < d * 86400
        if st["status"] != "live" or kill:
            tgt, in_time = dict(w={}), True
        if in_time:                                       # traded at the close of d-1
            new = {s: w for s, w in tgt["w"].items() if t > 0 and s in ix and C[t - 1, ix[s]] > 0}
            cost = COST * sum(abs(new.get(s, 0) - pos.get(s, 0)) for s in set(new) | set(pos))
            pos = new
        elif st["start_day"] is not None:
            st["late"] += 1
        g = {s: w * (r[t, ix[s]] - F[t, ix[s]]) for s, w in pos.items() if s in ix}
        ret = sum(g.values()) - cost
        if pos and st["start_day"] is None:
            st["start_day"] = d
        st["eq"] *= 1 + ret
        st["peak"] = max(st["peak"], st["eq"])
        st["pos"] = {s: round(w * (1 + r[t, ix[s]]) / (1 + ret), 7) for s, w in pos.items() if s in ix and C[t, ix[s]] > 0}
        mk = r[t][(C[t] > 0)]
        st["hist"].append([d, round(st["eq"], 2), round(ret, 6), round(float(r[t, ix["BTCUSDT"]]), 6), round(float(mk.mean()), 6)])
        if st["eq"] < st["peak"] * (1 - KILL_DD) and st["status"] == "live":
            st["status"] = "stopped"
    st["last_day"] = int(days[-1])
    st["targets"][str(int(days[-1]))] = dict(saved=int(now), w={s: round(float(w), 6) for s, w in zip(syms, W[-1]) if abs(w) > 1e-5})
    for k in sorted(st["targets"], key=int)[:-5]:
        del st["targets"][k]
    return st


def report(st, back=None):
    h = [x for x in st["hist"] if st["start_day"] is not None and x[0] >= st["start_day"]]
    w = st["targets"][max(st["targets"], key=int)]["w"]
    top = sorted(w.items(), key=lambda x: -abs(x[1]))[:10]
    ret = lambda k: (np.prod([1 + x[k] for x in h]) - 1) * 100 if h else 0.0
    md = ["# All-coins team (paper)", "",
          "Four fixed rules on every Binance perpetual coin. Rules were frozen on 23 Dec 2026, before the first live paper day.", "",
          f"- Status: **{st['status']}**" + ("" if h else ", first live day is still to come"),
          f"- Live days: {len(h)}. Team {ret(2):+.2f}%, BTC {ret(3):+.2f}%, average coin {ret(4):+.2f}%.",
          f"- Account ${st['eq']:,.2f}, worst drop {100 * (1 - st['eq'] / st['peak']):.1f}% below its peak now, stops at {KILL_DD:.0%}.",
          f"- Holding {sum(v > 0 for v in w.values())} longs ({100 * sum(v for v in w.values() if v > 0):.0f}%) and {sum(v < 0 for v in w.values())} shorts ({-100 * sum(v for v in w.values() if v < 0):.0f}%).",
          f"- Days a target was saved too late to trade: {st['late']}.", "",
          "Biggest positions: " + ", ".join(f"{'long' if v > 0 else 'short'} {s[:-4]} {abs(v):.1%}" for s, v in top) + ".", "",
          "Costs: 0.1% a side plus funding (estimated from the hourly premium until Binance publishes the month).",
          "Backtest and how it was attacked: [experiments.md](experiments.md).", ""]
    return "\n".join(md)


def main(root):
    p = os.path.join(root, "state", "allcoins.json")
    st = json.load(open(p)) if os.path.exists(p) else new_state()
    syms, days, C, V, F = fetch()
    if (C[-1] > 0).sum() < 0.97 * (C[-2] > 0).sum():       # today's files are still being published
        C, V, F, days = C[:-1], V[:-1], F[:-1], days[:-1]
    new = st["last_day"] is None or days[-1] > st["last_day"]
    tp = os.path.join(root, "state", "trials.json")
    tr = json.load(open(tp)) if os.path.exists(tp) else {}
    done = all(tr.get(k, {}).get("last_day") == int(days[-1]) for k in ("brake", "supply", "crowd", "joint", "coins", "fib", "fibplain"))
    if not new and "rules" in st and done:
        print("nothing new", iso(days[-1]))
        return
    W, r, parts = targets(C, V, F)
    if new:
        step(st, syms, days, C, F, W, r, time.time(), os.path.exists(os.path.join(root, "KILL_SWITCH")))
    st["rules"] = [dict(name=n, long=round(float(p[-1][p[-1] > 0].sum()), 4), short=round(float(-p[-1][p[-1] < 0].sum()), 4),
                        top=[[syms[j], round(float(p[-1][j]), 5)] for j in np.argsort(-np.abs(p[-1]))[:5]])
                   for n, p in zip(NAMES, parts)]       # what each rule wants now, for the HUD
    json.dump(st, open(p, "w"), separators=(",", ":"))
    try:                                                  # separate trial books; a failure there never touches the team
        sys.path.insert(0, root)
        from swarm import trials
        trials.run(root, syms, days, C, V, F, W, r, os.path.exists(os.path.join(root, "KILL_SWITCH")))
    except Exception as ex:
        print("trials skipped:", type(ex).__name__, ex)
    open(os.path.join(root, "docs", "allcoins.md"), "w").write(report(st))
    print(report(st))


if __name__ == "__main__":
    main(os.path.dirname(os.path.dirname(os.path.abspath(sys.argv[0]))))
