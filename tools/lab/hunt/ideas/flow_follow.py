"""Exact opposite of the flow team's idea 1, same 8 settings. Sign taken from 2020-23, so this is an exception to the hunt's no-flip rule: it counts as an extra look."""
import h, numpy as np
np.seterr(all="ignore")
NAME = "Follow buyers in a hurry (taker buying the price has not shown yet)"; TEAM = "flow"
WHY = "Large buyers split orders over weeks, so buying at the asking price tends to continue; those who sell to them early lose out."
MARKET = "any"; LIVE = "Binance's daily futures candles (taker-buy volume column), free and keyless, about 10:00 UTC the next day"
def _rank(a, g):
    n = g.sum(1, keepdims=True); q = np.argsort(np.argsort(np.where(g, a, np.inf), 1, kind="stable"), 1); return np.where(g, 2 * (q + .5) / np.maximum(n, 1) - 1, np.nan)
def _less(a, b, g):
    g = g & np.isfinite(a) & np.isfinite(b); A, B = np.nan_to_num(_rank(a, g)), np.nan_to_num(_rank(b, g))
    return np.where(g, A - (A * B).sum(1, keepdims=True) / np.maximum((B * B).sum(1, keepdims=True), 1e-9) * B, np.nan)
def settings():
    p = h.extra("flow_perp"); o = {}
    for n in (14, 30):
        i = h.nroll(2 * p[..., 2] - p[..., 0], n) / h.nroll(p[..., 0], n)
        for u in (50, 100):
            for nm, z in (("level", i), ("change", i - h.nroll(i, 90))):
                s = _less(z, h.roll(h.l, n) * n, (h.rank < u) & (h.age >= 100)); o[f"{n}d top{u} {nm}"] = h.every(h.xs(s, np.isfinite(s)), 7)
    return o
