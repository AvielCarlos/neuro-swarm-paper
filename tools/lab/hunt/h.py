"""Shared bench for the idea hunt. PAPER RESEARCH ONLY.

Hunters see prices up to 31 Dec 2023 (data/). The judge alone uses sealed/ (everything) by setting HUNT=judge.
import h  ->  arrays of shape (T days, N coins):
  C close, V dollar volume, HI, LO, F funding paid that day, SC/SV spot close/volume (0 = none), on (trading), r (return of day t),
  l log return, fwd / ff (NEXT day's return / funding, only for pnl, never for signals), age (days listed), rank (0 = most traded, 30d volume),
  M metrics (T,N,5): open interest coins, open interest $, top-trader accounts long/short, top-trader money long/short, all accounts long/short (nan = none; starts late 2021)
  S symbols, date (datetime64[D]), mkt (next-day return of the average top-100 coin), btc column index
A weight matrix W[t] is decided with data up to and including the close of day t and earns fwd[t].
"""
import hashlib, json, os, sys, time
import numpy as np
from statistics import NormalDist
ROOT = "/home/user/hunt"
JUDGE = os.environ.get("HUNT") == "judge"
DIR = f"{ROOT}/{'sealed' if JUDGE else 'data'}"
END = os.environ.get("HUNT_END")                       # judge only: cut the world at this date (look-ahead test)
BAD = {'USDCUSDT','BUSDUSDT','FDUSDUSDT','TUSDUSDT','BTCDOMUSDT','DEFIUSDT','FOOTBALLUSDT','BLUEBIRDUSDT','USD1USDT','USDEUSDT'}
_z = np.load(f"{DIR}/perp.npz")
d0 = int(_z["day0"]); _k = [i for i, s in enumerate(_z["syms"]) if s not in BAD]
S = [str(_z["syms"][i]) for i in _k]; IX = {s: i for i, s in enumerate(S)}
_A = _z["A"][:, _k]
T = len(_A) if not END else int((np.datetime64(END) - np.datetime64("1970-01-01")).astype(int)) - d0 + 1
_A = _A[:T]; N = len(S)
day = np.arange(T) + d0; date = day.astype("datetime64[D]")

def align(syms, day0, A, fill=0.0):
    """Put any (days, coins, ...) table on our days and coins."""
    A = np.asarray(A, float); o = np.full((T, N) + A.shape[2:], fill); a = int(day0) - d0
    lo, hi = max(0, a), min(T, a + len(A))
    if hi > lo:
        for j, s in enumerate(syms):
            if str(s) in IX: o[lo:hi, IX[str(s)]] = A[lo - a:hi - a, j]
    return o
def _load(k, fill=0.0):
    z = np.load(f"{DIR}/{k}.npz"); return align(z["syms"], z["day0"], z["A"], fill)

C, HI, LO, V = (_A[:, :, i] for i in range(4))
F = _load("fund")[:, :, 0]
_s = _load("spot"); SC, SV = _s[:, :, 0], _s[:, :, 3]
_m = _load("metrics"); M = np.where(_m > 0, _m, np.nan); del _m, _s
on = C > 0
r = np.zeros((T, N)); _b = on[1:] & on[:-1]; r[1:][_b] = C[1:][_b] / C[:-1][_b] - 1
r = np.where((r > 9) | (r < -.9999), 0, r)
fwd = np.vstack([r[1:], np.zeros((1, N))]); ff = np.vstack([F[1:], np.zeros((1, N))])
age = np.cumsum(on, 0); l = np.log1p(np.clip(r, -.95, None)); btc = IX["BTCUSDT"]

def roll(x, n):
    """mean of the last n rows (nan if any is nan or fewer than n)"""
    c = np.concatenate([np.zeros((1,) + x.shape[1:]), np.cumsum(x, 0)]); o = np.full(x.shape, np.nan); o[n-1:] = (c[n:] - c[:-n]) / n; return o
def nroll(x, n, least=None):
    """mean of the last n rows ignoring nan; needs `least` values (default half)"""
    g = np.isfinite(x); k = roll(g * 1., n) * n; s = roll(np.where(g, x, 0), n) * n
    return np.where(np.nan_to_num(k) >= (least or n / 2), s / np.maximum(np.nan_to_num(k), 1), np.nan)
def lagd(x, n):
    """x today minus x n days ago"""
    return x - np.vstack([np.full((n,) + x.shape[1:], np.nan), x[:-n]])
_v30 = roll(V, 30); _v30[:30] = roll(V, 7)[:30]
_key = np.where(on & (V > 0), -np.nan_to_num(_v30), np.inf)
rank = np.argsort(np.argsort(_key, 1, kind="stable"), 1); rank = np.where(np.isfinite(_key), rank, 9999)
ti = lambda s: int((np.datetime64(s) - date[0]).astype(int))
A0, A1, A2 = ti("2020-07-01"), min(ti("2024-01-01"), T - 1), T - 1
VOL = np.maximum(np.sqrt(roll(l * l, 30)), .005); _vv = np.where(np.isfinite(VOL), VOL, .08)
_u = (rank < 100) & (age >= 30); mkt = np.where(_u.sum(1) > 0, (fwd * _u).sum(1) / np.maximum(_u.sum(1), 1), 0)
MK = np.r_[0, mkt[:-1]]                                # the average coin's return of day t itself (safe in signals)
EQ = np.where((rank < 20) & (age >= 60), 1., 0); EQ /= np.maximum(EQ.sum(1, keepdims=True), 1)   # equal weight in the 20 biggest

def every(W, k):
    """k staggered books, each rebalanced every k days: slow, cheap, no lucky start day"""
    if k <= 1: return W
    c = np.vstack([np.zeros((1, W.shape[1])), np.cumsum(np.nan_to_num(W), 0)]); n = np.minimum(np.arange(1, len(W) + 1), k)
    return (c[1:] - c[np.arange(1, len(W) + 1) - n]) / n[:, None]
def xs(sig, el, q=.2):
    """long the top fifth of sig, short the bottom fifth, among eligible coins; dollar neutral, gross 1, less in wilder coins"""
    g = el & np.isfinite(sig); n = g.sum(1); k = np.where(n >= 15, np.maximum(3, (n * q).astype(int)), 0)[:, None]
    p = np.argsort(np.argsort(np.where(g, sig, np.inf), 1, kind="stable"), 1); W = np.zeros((T, N))
    for s, m in ((-1, g & (p < k)), (1, g & (p >= n[:, None] - k) & (k > 0))):
        w = m / _vv; W += s * .5 * w / np.maximum(w.sum(1, keepdims=True), 1e-12)
    return W
def timer(sig):
    """one number per day (-1..1) times the 20 biggest coins, equal weight"""
    return EQ * np.nan_to_num(sig)[:, None]
def pnl(W, cost=.001, lag=0):
    """daily return after trading cost (0.1% per side) and funding"""
    W = np.nan_to_num(W) * on
    if lag: W = np.vstack([np.zeros((lag, N)), W[:-lag]]) * on
    prev = np.vstack([np.zeros((1, N)), (W * (1 + fwd))[:-1]])
    return (W * fwd).sum(1) - (W * ff).sum(1) - cost * np.abs(W - prev).sum(1)
def sh(x): return float(x.mean() / (x.std() + 1e-12) * 365 ** .5) if len(x) > 30 else 0.
def tt(x): return float(x.mean() / (x.std() + 1e-12) * len(x) ** .5) if len(x) > 30 else 0.
def dd(x): q = np.cumprod(1 + x); return float(1 - (q / np.maximum.accumulate(q)).min())
def years(x, a, b):
    y = date[a:b].astype("datetime64[Y]").astype(int) + 1970; return {int(k): round(100 * float(np.prod(1 + x[a:b][y == k]) - 1), 1) for k in np.unique(y)}

def extra(name, fill=np.nan):
    """a table saved with save_extra, on our days and coins: (T,N) or (T,N,K); a series saved with syms=['ALL'] comes back as (T,)"""
    z = np.load(f"{DIR}/x_{name}.npz")
    if list(z["syms"]) == ["ALL"]:
        o = np.full(T, fill); a = int(z["day0"]) - d0; A = z["A"].reshape(len(z["A"]), -1)[:, 0]; lo, hi = max(0, a), min(T, a + len(A))
        if hi > lo: o[lo:hi] = A[lo - a:hi - a]
        return o
    return align(z["syms"], z["day0"], z["A"], fill)
def save_extra(name, syms, day0, A):
    """row t must hold only what was public by 23:59 UTC of that day. Full table goes to sealed/, the part up to 2023 to data/."""
    A = np.asarray(A, np.float32); cut = max(0, 19722 - int(day0) + 1)          # 19722 = 31 Dec 2023
    np.savez_compressed(f"{ROOT}/sealed/x_{name}.npz", syms=np.array(syms), day0=int(day0), A=A)
    np.savez_compressed(f"{ROOT}/data/x_{name}.npz", syms=np.array(syms), day0=int(day0), A=A[:cut])
    print("saved", name, "coins", len(syms), "days to end of 2023", cut)

def known():
    """daily returns of the rules already running: momentum, low beta, trend, funding, supply, crowd"""
    z = np.load(f"{DIR}/known.npz"); X = np.zeros((T, z["A"].shape[1])); a = int(z["day0"]) - d0; n = min(T - a, len(z["A"])); X[a:a+n] = z["A"][:n]; return [str(q) for q in z["names"]], X
def leftover(x, a, b):
    """x with the part the running rules explain taken out (keeps its own mean)"""
    _, K = known(); K = K[a:b]; K = K[:, K.std(0) > 0]
    if not K.shape[1]: return x[a:b]
    B, *_ = np.linalg.lstsq(np.c_[np.ones(b - a), K], x[a:b], rcond=None); return x[a:b] - K @ B[1:]

def score(name, settings, team, note=""):
    """Judge an idea on 2020-23: the plain average of ALL its settings is what counts. Every call is logged and raises the pass mark for everyone."""
    R = {k: pnl(w) for k, w in settings.items()}
    G = np.mean([np.nan_to_num(w) * on for w in settings.values()], 0); x = pnl(G); late = pnl(G, .002, 1)
    act = np.where(np.abs(G).sum(1) > 0)[0]; a = max(A0, int(act[0])) if len(act) else A0; b = A1; mid = (a + b) // 2
    c = (G * fwd - G * ff)[a:b].sum(0); w = G.copy(); w[:, np.argsort(-c)[:10]] = 0
    o = dict(idea=name, team=team, settings=len(R), start=str(date[a]), sharpe=round(sh(x[a:b]), 2), t=round(tt(x[a:b]), 2), late_double_fees=round(sh(late[a:b]), 2),
             halves=[round(sh(x[a:mid]), 2), round(sh(x[mid:b]), 2)], leftover_t=round(tt(leftover(x, a, b)), 2), per_year=years(x, a, b), worst_drop=round(100 * dd(x[a:b]), 1),
             gross=round(float(np.abs(G[a:b]).sum(1).mean()), 2), turnover=round(float(np.abs(np.diff(G[a:b], axis=0)).sum(1).mean()), 3), without_best10=round(sh(pnl(w)[a:b]), 2),
             each={k: round(sh(v[a:b]), 2) for k, v in R.items()}, note=note, at=int(time.time()))
    if not JUDGE:
        with open(f"{ROOT}/ledger.jsonl", "a") as f: f.write(json.dumps(o) + "\n")
    print(json.dumps(o, indent=1)); return o
