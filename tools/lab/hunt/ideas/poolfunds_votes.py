import sys, os, importlib.util, numpy as np
sys.path.insert(0, "/home/user/hunt"); import hm as h
np.seterr(all="ignore"); T, N = h.T, h.N
NAME = "Slowly learned votes of every fund idea tried so far"; TEAM = "poolfunds"; BENCH = "markets"
WHY = "Savers, hedgers and small speculators repeat habits for years, so an idea that has paid keeps paying a while. Many weak bets netted against each other cost less to trade and swing less than one. Same recipe as the crypto vote, which nearly passed; fixed before any result here."
MARKET = "any"
LIVE = "Yahoo fund prices, CFTC positions, FRED rates: free, keyless, next day"
# members: all 21 ideas scored on this bench, losers included, original signs. Each member = plain average of its own settings.
MEM = {"stocks": ("lib", ["levels", "volprice", "residmom", "longrev", "lowbeta"]), "rates": ("ideas_r", ["curve", "auction", "late", "credit"]), "commod": ("ideas", ["crowd", "hedgers", "rush", "roll"]),
       "fx": ("lib", ["carry", "dollar", "change", "carryvalue"]), "volcal": ("lib", ["dates", "rebal", "vrp", "same"]), "weird": ("lib", ["own", "world", "locked", "driven"])}
def load(team, mod):
    p = f"/home/user/hunt/teams/{team}"; sys.path.insert(0, p); sys.modules.pop("lib", None)
    s = importlib.util.spec_from_file_location("lib" if mod == "lib" else f"{team}_{mod}", f"{p}/{mod}.py"); m = importlib.util.module_from_spec(s); s.loader.exec_module(m); sys.path.remove(p); sys.modules.pop("lib", None); return m
def member(team, f):
    m = load(team, MEM[team][0]); W = m.settings("markets", f) if team == "weird" else getattr(m, f)()
    return np.mean([np.nan_to_num(w) for w in W.values()], 0).astype(np.float32)
def _job(a): return member(*a)
def members():
    J = [(t, f) for t, (_, L) in MEM.items() for f in L]
    from multiprocessing import get_context
    with get_context("fork").Pool(4) as p: return ["/".join(j) for j in J], p.map(_job, J, chunksize=1)
def weights(M, prior, half):
    """yearly Sharpe of 0.5 assumed for all at the start; fee-free paper returns known by the close of day t; never below zero"""
    n = len(M); y = np.zeros((T, n)); risk = np.zeros((T, n))
    for i, W in enumerate(M):
        e = np.r_[0, (W[:-1] * h.x[1:]).sum(1)]; sd = np.sqrt(np.maximum(h.nroll(e[:, None] ** 2, 60, 30)[:, 0], 1e-10)); live = np.abs(W).sum(1) > 0; seen = np.r_[False, live[:-1]]
        sdl = np.r_[np.nan, sd[:-1]]; y[:, i] = np.where(seen & np.isfinite(sdl) & (sdl > 1.1e-5), np.clip(e / sdl, -4, 4), 0); risk[:, i] = np.where(np.isfinite(sd) & (sd > 1e-4), 1 / np.maximum(sd, 1e-4), 0)
    d = .5 ** (1 / half) if half else 1.; s = np.zeros(n); c = np.zeros(n); w = np.zeros((T, n))
    for t in range(T): s = s * d + y[t]; c = c * d + (y[t] != 0); w[t] = np.maximum(0, (prior * .5 / 252 ** .5 + s) / (prior + c))
    return w, risk
def settings(cache=None):
    n, M = cache or members(); M = [h.hold(W, 10) for W in M]; o = {}
    for prior in (252, 756):
        for half in (0, 252):
            w, k = weights(M, prior, half); G = sum(W * (w[:, i] * k[:, i])[:, None] for i, W in enumerate(M)); G = G / np.maximum(np.abs(G).sum(1, keepdims=True), 1e-12)
            for q in (10, 20): o[f"prior {prior}d, {'fade 1y' if half else 'all past'}, hold {q}"] = h.scale(h.hold(G, q))
    return o
