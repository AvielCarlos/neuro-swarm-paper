"""Paper trial "votes": 33 weak ideas vote on every big coin, and the ones that have paid count for more. PAPER ONLY, NOT PROVEN.

Tested on 2020-23, judged once on 2024-26 (Sharpe 1.02), and it missed the mark that rules out luck (t 2.74, needed 3.0).
It trades in its own book, state/votes.json, and touches nothing else. The rule is frozen: votes_rule.py is the tested
file, votes_bench.py the arrays it was tested on.

The rule needs years of daily tables. They live on the branch votes-data: base_*.npz up to 30 Nov 2026, then one small
file per day in days/. A day file is written once and never changed.
usage: votes.py STORE_DIR [--no-trade | --check]      --check only compares the live project and release figures with stored ones
"""
import glob
import io
import json
import os
import re
import sys
import tempfile
import time
import zipfile
from concurrent.futures import ThreadPoolExecutor
from datetime import datetime, timedelta, timezone
from urllib.parse import quote
from zoneinfo import ZoneInfo

import numpy as np

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from swarm import allcoins as A  # noqa: E402
from swarm import trials  # noqa: E402

D0, BASE_END = 18262, 20787                                # 1 Jan 2020, 30 Nov 2026
QUOTES = ("USDT BTC ETH BNB BUSD USDC FDUSD TUSD PAX DAI TRY EUR BRL GBP AUD RUB UAH NGN ZAR IDRT BIDR BKRW PLN RON ARS "
          "JPY MXN TRX XRP DOGE USD1 USDS").split()
ALL_QUOTES = QUOTES + "CZK COP VAI DOT AEUR EURI KZT BVND".split()
# table -> number of columns. perp: close, dollar volume. perp1h: 4 flow, 2 shape, 8 session columns.
TABLES = dict(perp=2, funding=1, spot=3, spotvol=1, metrics=5, perp1h=14, prem=3, premcm=1, quotevol=len(QUOTES), fund=2, released=1)


def strip(s):
    return re.sub(r"^(1000000|10000|1000|1M)(?=[A-Z])", "", s)


def pair(x, bases):
    for q in sorted(ALL_QUOTES, key=len, reverse=True):
        if x.endswith(q) and strip(x[:-len(q)]) in bases:
            return strip(x[:-len(q)]), q
    return None


def klines(path, day):
    """all bars of one daily archive file as floats; empty if the file does not exist"""
    b = A._get(f"{A.BASE}/{quote(path)}")
    if not b:
        m = re.match(r"data/futures/um/daily/klines/([^/]+)/(1d|1h)/.*-(\d{4}-\d\d-\d\d)\.zip$", path)
        r = A.bars_from_trades(m[1], m[3], 86400 if m[2] == "1d" else 3600) if m else []
        return np.array(r, float) if len(r) else np.zeros((0, 11))
    z = zipfile.ZipFile(io.BytesIO(b))
    r = [[float(v) for v in q.split(",")[:11]] for q in z.read(z.namelist()[0]).decode().split("\n") if q[:1].isdigit()]
    x = np.array(r) if r else np.zeros((0, 11))
    x[:, 0] = np.where(x[:, 0] > 1e14, x[:, 0] / 1000, x[:, 0])
    return x[(x[:, 0] // 86400000).astype(int) == day]


def hourly(R, day, before=0.0):
    """who trades and when, from the day's hourly candles (same sums as the research tables). before = yesterday's close"""
    o = np.full(14, np.nan)
    if not len(R):
        return o
    O, C, q, n, tq = R[:, 1], R[:, 4], R[:, 7], R[:, 8], R[:, 10]
    pc = np.r_[O[0], C[:-1]]
    pc = np.where(np.r_[True, np.diff(R[:, 0]) != 3600000], O, pc)
    if before > 0 and R[0, 0] % 86400000 == 0:
        pc[0] = before
    y = np.log(np.maximum(C, 1e-30) / np.maximum(pc, 1e-30))
    o[:6] = q.sum(), n.sum(), tq.sum(), len(R), (y * y).sum(), (y * y * (y < 0)).sum()
    noon = datetime(1970, 1, 1, 15, tzinfo=timezone.utc) + timedelta(days=int(day))
    us = 9 - int(noon.astimezone(ZoneInfo("America/New_York")).utcoffset().total_seconds() / 3600)
    h = (R[:, 0] / 3.6e6).round().astype(int) % 24
    s = np.select([h < 8, h < us, h < us + 7], [0, 1, 2], 3)
    g = O > 0
    if g.sum() >= 20:
        ret = np.where(g, np.log(np.where(g, C, 1) / np.where(g, O, 1)), 0)
        o[6:] = [(ret * (s == k)).sum() for k in range(4)] + [(np.where(g, q, 0) * (s == k)).sum() for k in range(4)]
    return o


def fetch_day(day, um, cm, spot, before, say=print):
    """every table for one finished day -> {table: (symbols, values)}"""
    t0, d = time.time(), str(np.datetime64(int(day), "D"))
    fu = lambda s, kind, iv, mk="um": f"data/futures/{mk}/daily/{kind}/{s}/{iv}/{s}-{iv}-{d}.zip"
    out = {k: {} for k in TABLES}
    with ThreadPoolExecutor(48) as ex:
        for s, x in zip(um, ex.map(lambda s: klines(fu(s, "klines", "1d"), day), um)):
            if len(x):
                out["perp"][s] = x[0, [4, 7]]
        live = list(out["perp"])
        sp = lambda x: klines(f"data/spot/daily/klines/{x}/1d/{x}-1d-{d}.zip", day)

        def metrics(s):
            b = A._get(f"{A.BASE}/data/futures/um/daily/metrics/{s}/{s}-metrics-{d}.zip")
            if not b:
                return None
            z = zipfile.ZipFile(io.BytesIO(b))
            c = z.read(z.namelist()[0]).decode().strip().split("\n")[-1].split(",")
            return [float(v.strip('"') or 0) for v in c[2:7]] if len(c) >= 7 else None

        def prem(s, mk="um"):
            x = klines(fu(s, "premiumIndexKlines", "1h", mk), day)
            return [x[:, 4].mean(), x[:, 3].min(), x[:, 2].max()] if len(x) >= 20 else None

        jobs = [("perp1h", s, ex.submit(lambda s: hourly(klines(fu(s, "klines", "1h"), day), day, before.get(s, 0.0)), s)) for s in live]
        jobs += [("metrics", s, ex.submit(metrics, s)) for s in live] + [("prem", s, ex.submit(prem, s)) for s in live]
        jobs += [("premcm", s, ex.submit(prem, s, "cm")) for s in cm]
        bases = {}
        for s in filter(str.isascii, um):
            bases.setdefault(strip(s[:-4]), []).append(s)
        pairs = {x: p for x in spot if x.isascii() and (p := pair(x, bases)) and p[1] in QUOTES}
        want = sorted(set(pairs) | {x for s in live for x in (s, strip(s)) if x in set(spot)})
        vol = dict(zip(want, ex.map(sp, want)))
        for k, s, f in jobs:
            v = f.result()
            if v is not None:
                out[k][s.replace("USD_PERP", "USDT") if k == "premcm" else s] = v[:1] if k == "premcm" else v
    for x, (b, q) in pairs.items():
        if len(vol[x]):
            for s in bases[b]:
                out["quotevol"].setdefault(s, np.zeros(len(QUOTES)))[QUOTES.index(q)] = vol[x][0, 5]
    for s in um:
        x = vol.get(strip(s))
        if x is not None and len(x):
            out["spot"][s] = x[0, [7, 8, 10]]
        x = vol.get(s)                                       # the bench's spot volume goes by the exact name
        if x is not None and len(x):
            out["spotvol"][s] = x[0, [7]]
    say(d, {k: len(v) for k, v in out.items()}, f"{time.time() - t0:.0f}s", flush=True)
    return out


def llama(path):
    import requests
    for i in range(4):
        try:
            q = requests.get("https://api.llama.fi" + path, headers={"User-Agent": "research-script"}, timeout=60)
            if q.status_code == 200:
                return q.json()
            if q.status_code in (400, 404):
                return None
        except (requests.RequestException, ValueError):
            pass
        time.sleep(2 + 3 * i)
    return None


def fetch_projects(sources, days):
    """project fees and value locked, each known the day after -> {day: {symbol: [fees, locked]}}"""
    fees = sorted({s for v in sources.values() for s in v.get("fees", [])})
    tvl = sorted({s for v in sources.values() for s in v.get("chaintvl", [])})
    with ThreadPoolExecutor(4) as ex:
        a = list(ex.map(lambda s: (llama(f"/summary/fees/{quote(s)}?dataType=dailyFees") or {}).get("totalDataChart") or [], fees))
        b = list(ex.map(lambda s: [(q["date"], q["tvl"]) for q in llama(f"/v2/historicalChainTvl/{quote(s)}") or []], tvl))
    series = [{s: {int(t) // 86400 + 1: float(v) for t, v in r if v is not None} for s, r in zip(n, g)} for n, g in ((fees, a), (tvl, b))]
    got = sum(bool(r) for r in a) + sum(bool(r) for r in b)
    if got < 0.7 * (len(fees) + len(tvl)):
        raise RuntimeError(f"only {got} of {len(fees) + len(tvl)} project series could be read")
    out = {}
    for d in days:
        for u, v in sources.items():
            x = [[series[i][s][d] for s in v.get(k, []) if d in series[i][s]] for i, k in enumerate(("fees", "chaintvl"))]
            x = [sum(q) if q else np.nan for q in x]
            x[0] = x[0] if x[0] >= 0 else np.nan
            if np.isfinite(x).any():
                out.setdefault(d, {})[u] = x
    return out


def save_day(store, day, tables):
    o = {}
    for k, v in tables.items():
        o[k + "_s"] = np.array(list(v), dtype="U20")
        o[k] = np.array([v[s] for s in v], np.float64 if k in ("perp", "funding") else np.float32).reshape(len(v), TABLES[k])
    p = os.path.join(store, "days", str(np.datetime64(int(day), "D")))
    np.savez_compressed(p + ".tmp.npz", **o)
    os.replace(p + ".tmp.npz", p + ".npz")


def load(store):
    """base plus day files -> symbols, last day, {table: array days x coins x columns}. nan = nothing known"""
    files = sorted(glob.glob(os.path.join(store, "days", "*.npz")))
    num = lambda f: int((np.datetime64(os.path.basename(f)[:10]) - np.datetime64("1970-01-01")).astype(int))
    if [num(f) for f in files] != list(range(BASE_END + 1, BASE_END + 1 + len(files))):
        raise RuntimeError("a day is missing from the store")
    add = [np.load(f) for f in files]
    base = {k: np.load(os.path.join(store, f"base_{k}.npz")) for k in TABLES}
    syms = [str(s) for s in base["perp"]["syms"]]
    new = sorted({str(s) for z in add for s in z["perp_s"]} - set(syms) - A.SKIP)
    syms, T = syms + new, BASE_END - D0 + 1 + len(files)
    ix, out = {s: i for i, s in enumerate(syms)}, {}
    for k, n in TABLES.items():
        X = np.full((T, len(syms), n), np.nan, np.float64 if k in ("perp", "funding") else np.float32)
        z = base[k]
        j = [ix.get(str(s), -1) for s in z["syms"]]
        g = [i for i, q in enumerate(j) if q >= 0]
        a = z["A"]
        X[:len(a), [j[i] for i in g]] = a[:, g]
        for t, q in enumerate(add):
            s = [ix.get(str(x), -1) for x in q[k + "_s"]]
            g = [i for i, x in enumerate(s) if x >= 0]
            X[BASE_END - D0 + 1 + t, [s[i] for i in g]] = q[k][g]
        out[k] = X
    return syms, D0 + T - 1, out


def bench(syms, X, folder):
    """write the tables the way the research bench reads them, then load rule and bench"""
    z = lambda name, a: np.savez(os.path.join(folder, name + ".npz"), syms=np.array(syms), day0=D0, A=a)
    zero, T, N = np.nan_to_num, len(X["perp"]), len(syms)
    p = np.zeros((T, N, 4))
    p[:, :, 0], p[:, :, 3] = zero(X["perp"][:, :, 0]), zero(X["perp"][:, :, 1])
    z("perp", p)
    z("fund", zero(X["funding"]))
    s = np.zeros((T, N, 4))
    s[:, :, 3] = zero(X["spotvol"][:, :, 0])
    z("spot", s)
    z("metrics", zero(X["metrics"]))
    h1 = X["perp1h"]
    z("x_flow_perp", h1[:, :, :4])
    shape = np.zeros((T, N, 4), np.float32)
    shape[:, :, 0], shape[:, :, 3] = h1[:, :, 4], h1[:, :, 5]
    z("x_flow_shape", shape)
    z("x_sessions", h1[:, :, 6:])
    z("x_flow_spot", X["spot"])
    z("x_prem", X["prem"])
    z("x_premcm", X["premcm"])
    z("x_ev_quotevol", zero(X["quotevol"]))
    f = np.full((T, N, 5), np.nan, np.float32)
    f[:, :, 0], f[:, :, 4] = X["fund"][:, :, 0], X["fund"][:, :, 1]
    z("x_fund", f)
    z("x_released", X["released"][:, :, 0])
    np.save(os.path.join(folder, "quotes.npy"), np.array(QUOTES))
    os.environ["VOTES_DIR"] = folder
    from swarm import votes_bench
    sys.modules["h"] = votes_bench
    from swarm import votes_rule
    return votes_bench, votes_rule


def update(store, last, mk):
    """fetch the days the store lacks. mk = (syms, days, C, V, F) from the all-coins team's own fetch"""
    os.makedirs(os.path.join(store, "days"), exist_ok=True)
    have = BASE_END + len(glob.glob(os.path.join(store, "days", "*.npz")))
    todo = list(range(have + 1, int(last) + 1))
    if not todo:
        return
    names = lambda p: [q.split("/")[-2] for q in A._list(p, "<Prefix>([^<]*/)</Prefix>")]
    um = sorted(s for s in names("data/futures/um/daily/klines/") if s.endswith("USDT") and s not in A.SKIP)
    cm = [s for s in names("data/futures/cm/daily/premiumIndexKlines/") if s.endswith("USD_PERP")]
    spot = names("data/spot/daily/klines/")
    late = [d for d in todo if d > 20810]                    # the base holds projects and releases up to 23 Dec 2026
    proj = fetch_projects(json.load(open(os.path.join(store, "fund_sources.json"))), late) if late else {}
    syms, days = mk[0], mk[1]
    sup = trials.fetch_supply(syms, days) if late else None
    if late and np.isfinite(sup[len(days) - 1]).sum() < 80:
        raise RuntimeError("release schedules could not be read")
    old = np.load(os.path.join(store, "extra_dec.npz"))
    b = np.load(os.path.join(store, "base_perp.npz"))
    before = {str(s): float(v) for s, v in zip(b["syms"], b["A"][-1, :, 0])}
    if have > BASE_END:
        z = np.load(os.path.join(store, "days", A.iso(have) + ".npz"))
        before = {str(s): float(v) for s, v in zip(z["perp_s"], z["perp"][:, 0])}
    for d in todo:
        x = fetch_day(d, um, cm, spot, before)
        before = {s: float(v[0]) for s, v in x["perp"].items()}
        if A._lost:
            raise RuntimeError(f"{len(A._lost)} archive files could not be read, e.g. {A._lost[0]}")
        if min(len(x["perp"]), len(x["perp1h"]), len(x["metrics"]), len(x["prem"])) < 300 or len(x["quotevol"]) < 200:
            raise RuntimeError(f"the files of day {d} are not complete yet")
        if d in late:
            x["fund"] = proj.get(d, {})
            r = sup[d - int(days[0])]
            x["released"] = {s: [v] for s, v in zip(syms, r) if np.isfinite(v)}
        else:
            for k in ("fund", "released"):
                r = old[k][d - BASE_END - 1]
                x[k] = {str(s): v for s, v in zip(old[k + "_s"], r) if np.isfinite(v).any()}
        save_day(store, d, x)


def check(store):
    day, old = 20810, np.load(os.path.join(store, "extra_dec.npz"))
    new = fetch_projects(json.load(open(os.path.join(store, "fund_sources.json"))), [day])[day]
    a = {str(s): v for s, v in zip(old["fund_s"], old["fund"][-1]) if np.isfinite(v).any()}
    for i, k in enumerate(("fees", "value locked")):
        both = [(a[s][i], new[s][i]) for s in a if s in new and a[s][i] > 0 and np.isfinite(new[s][i])]
        r = np.array([y / x for x, y in both])
        print(k, "stored", sum(v[i] > 0 for v in a.values()), "live", sum(v[i] > 0 for v in new.values()), "both", len(r),
              "within 5%", int((np.abs(r - 1) < 0.05).sum()))
    syms = [str(s) for s in old["released_s"]]
    sup, x = trials.fetch_supply(syms, np.arange(day - 30, day + 1))[30], old["released"][-1, :, 0]
    g = np.isfinite(sup) & np.isfinite(x)
    print("releases stored", int(np.isfinite(x).sum()), "live", int(np.isfinite(sup).sum()), "within 5%", int((np.abs(sup[g] / x[g] - 1) < 0.05).sum()))


def main(store, trade=True):
    mk = A.fetch()
    syms, days, C, V, F = mk
    if (C[-1] > 0).sum() < 0.97 * (C[-2] > 0).sum():       # today's files are still being published
        C, V, F, days = C[:-1], V[:-1], F[:-1], days[:-1]
    p = os.path.join(ROOT, "state", "votes.json")
    st = json.load(open(p)) if os.path.exists(p) else A.new_state()
    if st["last_day"] is not None and days[-1] <= st["last_day"]:
        print("nothing new", A.iso(days[-1]))
        return
    update(store, days[-1], (syms, days, C, V, F))
    S, last, X = load(store)
    if last != days[-1]:
        raise RuntimeError("store and market end on different days")
    ix = {s: i for i, s in enumerate(syms)}                 # funding after the base: the same figures the team uses
    a = BASE_END + 1 - int(days[0])
    for j, s in enumerate(S):
        if s in ix:
            X["funding"][BASE_END + 1 - D0:, j, 0] = F[a:, ix[s]]
    with tempfile.TemporaryDirectory() as folder:
        h, rule = bench(S, X, folder)
        W = np.mean([np.nan_to_num(w) for w in rule.settings().values()], 0) * h.on
        W = trials.scaled(W, h.C, h.F, h.r)
    w = W[-1]
    print(f"votes: {(w > 0).sum()} long {w[w > 0].sum():.2f}, {(w < 0).sum()} short {-w[w < 0].sum():.2f}")
    if (np.abs(w) > 1e-5).sum() < 20:
        raise RuntimeError("too few positions, something is missing")
    if trade:
        A.step(st, h.S, h.day, h.C, h.F, W, h.r, time.time(), os.path.exists(os.path.join(ROOT, "KILL_SWITCH")))
        json.dump(st, open(p, "w"), separators=(",", ":"))
        print("saved", A.iso(st["last_day"]), round(st["eq"], 2), len(st["hist"]))
    return h, W


if __name__ == "__main__":
    check(sys.argv[1]) if "--check" in sys.argv else main(sys.argv[1], "--no-trade" not in sys.argv)
