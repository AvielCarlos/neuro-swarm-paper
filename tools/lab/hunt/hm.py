"""Shared bench for markets outside crypto. PAPER RESEARCH ONLY. Same rules as h.py (read RULES.md and RULES_MARKETS.md).

Hunters see up to 30 Dec 2016 (mdata/). The judge alone sees msealed/ (HUNT=judge).
Rows are US stock-market trading days. Arrays (T days, N funds):
  P adjusted close (dividends and splits in), O/HI/LO/CL/VOL raw open, high, low, close, volume when the data has them (else nan)
  on (trades that day), r return of the day, x return above cash, rf cash return of the day, age (days since first price), VOLA 60-day volatility per day
  S symbols, IX symbol -> column, date
A weight matrix W[t] uses data up to and including the close of day t, is traded at the close of t+1 and earns from then on.
Costs: COST per side (0.05% for the most traded funds, 0.10% others) and 0.5% a year for borrowing what you short. Longs pay the cash rate, shorts receive it.
"""
import json, os, time
import numpy as np
from statistics import NormalDist
ROOT = "/home/user/hunt"; JUDGE = os.environ.get("HUNT") == "judge"; DIR = f"{ROOT}/{'msealed' if JUDGE else 'mdata'}"; END = os.environ.get("HUNT_END")
CUT = 17165                                            # 30 Dec 2016
_z = np.load(f"{DIR}/funds.npz"); _A = _z["A"].astype(float); day = _z["days"]; S = [str(s) for s in _z["syms"]]
if END: _n = int((day <= int((np.datetime64(END) - np.datetime64("1970-01-01")).astype(int))).sum()); _A, day = _A[:_n], day[:_n]
IX = {s: i for i, s in enumerate(S)}; T, N = _A.shape[:2]; date = day.astype("datetime64[D]")
O, HI, LO, CL, P, VOL = (_A[:, :, i] for i in range(6)); on = np.isfinite(P)

def ffill(x):
    x = np.array(x, float); i = np.where(np.isfinite(x), np.arange(len(x)).reshape((-1,) + (1,) * (x.ndim - 1)), 0); np.maximum.accumulate(i, 0, out=i)
    return np.take_along_axis(x, i, 0)
_f = ffill(P); r = np.zeros((T, N)); r[1:] = np.where(np.isfinite(_f[:-1]) & np.isfinite(_f[1:]), _f[1:] / _f[:-1] - 1, 0)
age = np.cumsum(on, 0)
_c = "BIL" if "BIL" in IX else None
def _cash():
    z = np.load(f"{DIR}/cash.npz"); d = z["days"]; v = z["v"]; i = np.searchsorted(d, day, "right") - 1; y = np.where(i >= 0, v[np.maximum(i, 0)], v[0])
    g = np.r_[1, np.diff(day)]; return y / 100 / 365 * g
rf = _cash(); x = np.where(age > 1, r - rf[:, None], 0); l = np.log1p(np.clip(r, -.95, None))
CHEAP = set("SPY QQQ IWM DIA EFA EEM TLT IEF SHY LQD HYG GLD SLV USO XLF XLE XLK XLV XLI XLP XLY XLU XLB VNQ GDX AGG BND EWJ EWZ FXI TIP VWO JNK IVV VTV VUG SMH IEI EMB UUP FXE".split())
COST = np.array([.0005 if s in CHEAP else .001 for s in S]); BORROW = .005 / 252

def roll(a, n):
    c = np.concatenate([np.zeros((1,) + a.shape[1:]), np.cumsum(a, 0)]); o = np.full(a.shape, np.nan); o[n-1:] = (c[n:] - c[:-n]) / n; return o
def nroll(a, n, least=None):
    g = np.isfinite(a); k = np.nan_to_num(roll(g * 1., n) * n); s = roll(np.where(g, a, 0), n) * n; return np.where(k >= (least or n / 2), s / np.maximum(k, 1), np.nan)
def lagd(a, n): return a - np.concatenate([np.full((n,) + a.shape[1:], np.nan), a[:-n]])
VOLA = np.where(age > 60, np.maximum(np.sqrt(roll(l * l, 60)), .0003), np.nan)
def ti(s): return int(np.searchsorted(date, np.datetime64(s)))
A0, A1, A2 = ti("2005-01-03"), min(ti("2017-01-01"), T - 2), T - 2
MONTHEND = np.r_[date[1:].astype("datetime64[M]") != date[:-1].astype("datetime64[M]"), False]   # last trading day of its month (the calendar is known in advance)

def hold(W, k):
    """k staggered books, each rebalanced every k trading days"""
    if k <= 1: return W
    c = np.vstack([np.zeros((1, W.shape[1])), np.cumsum(np.nan_to_num(W), 0)]); i = np.arange(1, T + 1); n = np.minimum(i, k); return (c[1:] - c[i - n]) / n[:, None]
def xs(sig, el, q=.3, least=6):
    """long the top q, short the bottom q of the eligible funds, dollar neutral, gross 1, less in wilder funds"""
    g = el & np.isfinite(sig) & np.isfinite(VOLA); n = g.sum(1); k = np.where(n >= least, np.maximum(1, np.round(n * q).astype(int)), 0)[:, None]
    p = np.argsort(np.argsort(np.where(g, sig, np.inf), 1, kind="stable"), 1); W = np.zeros((T, N))
    for s, m in ((-1, g & (p < k)), (1, g & (p >= n[:, None] - k) & (k > 0))):
        w = np.where(m, 1 / np.nan_to_num(VOLA, nan=1.), 0); W += s * .5 * w / np.maximum(w.sum(1, keepdims=True), 1e-12)
    return W
def scale(W, target=.08, cap=3.):
    """size the book to about `target` volatility a year from its own past 60 days (known the day before); gross at most cap"""
    e = np.r_[0, (np.nan_to_num(W)[:-1] * x[1:]).sum(1)]; v = np.sqrt(np.nan_to_num(roll(e * e, 60), nan=1.)) * 252 ** .5
    W = np.nan_to_num(W) * np.clip(target / np.maximum(v, 1e-4), 0, 50)[:, None]; return W / np.maximum(np.abs(W).sum(1, keepdims=True) / cap, 1)
def pnl(W, cost=1., lag=1):
    """daily return above cash after costs. Row t is the return of day t+1; lag=1 trades at the next close."""
    W = np.nan_to_num(W) * (age > 0)
    if lag: W = np.vstack([np.zeros((lag, N)), W[:-lag]])
    fx = np.vstack([x[1:], np.zeros((1, N))]); fr = np.vstack([r[1:], np.zeros((1, N))])
    prev = np.vstack([np.zeros((1, N)), (W * (1 + fr))[:-1]])
    return (W * fx).sum(1) - (np.abs(W - prev) * COST * cost).sum(1) - np.where(W < 0, -W, 0).sum(1) * BORROW
def sh(a): return float(a.mean() / (a.std() + 1e-12) * 252 ** .5) if len(a) > 30 else 0.
def tt(a): return float(a.mean() / (a.std() + 1e-12) * len(a) ** .5) if len(a) > 30 else 0.
def dd(a): q = np.cumprod(1 + a); return float(1 - (q / np.maximum.accumulate(np.r_[1, q])[1:]).min())
def years(a, i, j):
    y = date[i:j].astype("datetime64[Y]").astype(int) + 1970; return {int(k): round(100 * float(np.prod(1 + a[i:j][y == k]) - 1), 1) for k in np.unique(y)}

def table(name, fill=False):
    """extra tables (see RULES_MARKETS.md): (T,) or (T,K) on our days, only what was public by that day's close; fill=True carries the last value forward"""
    z = np.load(f"{DIR}/t_{name}.npz", allow_pickle=False); d, v = z["days"], z["v"].astype(float); o = np.full((T,) + v.shape[1:], np.nan)
    i = np.searchsorted(d, day, "right") - 1; ok = (i >= 0) & (fill | (d[np.maximum(i, 0)] == day)); o[ok] = v[i[ok]]; return ffill(o) if fill else o
def columns(name): return [str(s) for s in np.load(f"{DIR}/t_{name}.npz")["cols"]]

def plain():
    """what anyone can hold or already knows: stocks, bonds, gold, and a simple 12-month trend across all funds"""
    K = np.zeros((T, 4))
    for i, s in enumerate(("SPY", "IEF", "GLD")): K[:, i] = np.r_[x[1:, IX[s]], 0]
    m = roll(l, 252) * 252; core = [IX[s] for s in "SPY IWM EFA EEM TLT IEF GLD SLV DBC USO UUP FXE FXY VNQ".split() if s in IX]
    W = np.zeros((T, N)); W[:, core] = np.nan_to_num(np.sign(m[:, core]) / VOLA[:, core]); W /= np.maximum(np.abs(W).sum(1, keepdims=True), 1e-9); K[:, 3] = pnl(hold(W, 21)); return ["stocks", "bonds", "gold", "plain trend"], K
def leftover(a, i, j):
    """what is left after taking out plain() (own mean kept)"""
    K = plain()[1][i:j]; B, *_ = np.linalg.lstsq(np.c_[np.ones(j - i), K], a[i:j], rcond=None); return a[i:j] - K @ B[1:]

def score(name, settings, team, note=""):
    """Judge an idea on 2005-2016: the plain average of ALL its settings. Logged; every call raises the pass mark for everyone."""
    R = {k: pnl(w) for k, w in settings.items()}; G = np.mean([np.nan_to_num(w) for w in settings.values()], 0); a = pnl(G); late = pnl(G, 2., 2)
    act = np.where(np.abs(G).sum(1) > 0)[0]; i = max(A0, int(act[0])) if len(act) else A0; j = A1; m = (i + j) // 2
    c = (np.vstack([np.zeros((1, N)), G[:-1]]) * np.vstack([x[1:], np.zeros((1, N))]))[i:j].sum(0); w = G.copy(); best = np.argsort(-c)[:3]; w[:, best] = 0
    o = dict(idea=name, team=team, settings=len(R), start=str(date[i]), sharpe=round(sh(a[i:j]), 2), t=round(tt(a[i:j]), 2), late_double_fees=round(sh(late[i:j]), 2), halves=[round(sh(a[i:m]), 2), round(sh(a[m:j]), 2)],
             leftover_t=round(tt(leftover(a, i, j)), 2), per_year=years(a, i, j), worst_drop=round(100 * dd(a[i:j]), 1), yearly=round(100 * float(a[i:j].mean()) * 252, 1), gross=round(float(np.abs(G[i:j]).sum(1).mean()), 2),
             turnover=round(float(np.abs(np.diff(G[i:j], axis=0)).sum(1).mean()), 3), without_best3=round(sh(pnl(w)[i:j]), 2), best3=[S[q] for q in best], each={k: round(sh(v[i:j]), 2) for k, v in R.items()}, note=note, bench="markets", at=int(time.time()))
    if not JUDGE:
        with open(f"{ROOT}/ledger.jsonl", "a") as f: f.write(json.dumps(o) + "\n")
    print(json.dumps(o, indent=1)); return o
