import h, numpy as np
NAME = "Cheap against own past price-to-fees, recent return taken out"; TEAM = "earnings"
WHY = "Traders price coins on stories and attention and are slow to notice when a project's fee income rises or fades against its price; the late ones buy dear coins and sell cheap ones, and the gap closes over months."
MARKET = "any"
LIVE = "DefiLlama free API, keyless, daily fees per project (api.llama.fi), appears next day; used one day late. History is sometimes filled in or revised afterwards."
Q = .33

def _med(x, n, least):
    o = np.full(x.shape, np.nan)
    for t in range(n - 1, len(x)):
        w = x[t - n + 1:t + 1]; g = np.isfinite(w).sum(0) >= least
        if g.any(): o[t, g] = np.nanmedian(w[:, g], 0)
    return o
def _back(x, n): return np.vstack([np.full((n, x.shape[1]), np.nan), x[:-n]])
def _resid(y, x, el):
    """each day: ranks of y with ranks of x taken out"""
    g = el & np.isfinite(y) & np.isfinite(x); o = np.full(y.shape, np.nan)
    rk = lambda v: (np.argsort(np.argsort(v)) + .5) / len(v) - .5
    for t in np.where(g.sum(1) >= 15)[0]:
        i = np.where(g[t])[0]; A = np.c_[np.ones(len(i)), rk(x[t, i])]; q = rk(y[t, i])
        b, *_ = np.linalg.lstsq(A, q, rcond=None); o[t, i] = q - A @ b
    return o
def universe():
    """top 200 by volume, 60+ days listed; a ticker back after >20 missing days may be another coin: out for 400 days"""
    last = np.full(h.N, -1); rel = np.full(h.N, -9999); U = np.zeros(h.C.shape, bool)
    for t in range(h.T):
        rel = np.where(h.on[t] & (last >= 0) & (t - last > 20), t, rel); U[t] = t - rel >= 400; last = np.where(h.on[t], t, last)
    return U & (h.rank < 200) & (h.age >= 60)
def signals(fees=None):
    x = h.extra('fund')[:, :, 0] if fees is None else fees
    x = np.where(x > 0, x, np.nan); m = _med(x, 30, 10)
    x = np.where(np.isfinite(m), np.minimum(x, 5 * m), x)                    # single-day spikes capped at 5x the 30-day median
    m7 = _med(x, 7, 4); jump = np.abs(np.log(m7 / _back(m7, 7))) > np.log(5) # new version or adapter: out for 60 days
    c = np.vstack([np.zeros((1, h.N)), np.cumsum(jump, 0)]); i = np.arange(h.T); calm = c[i + 1] - c[np.maximum(0, i - 59)] == 0
    P = np.where(h.on, h.C, np.nan); U = universe()
    p7 = np.log(h.nroll(P, 7, 4)); ret30 = p7 - _back(p7, 30)
    a = np.log(h.nroll(x, 30, 20) / h.nroll(P, 30, 20)); el = U & (np.nan_to_num(m) > 1000) & calm
    return U, {L: _resid(a - h.nroll(a, L, L // 3), ret30, el) for L in (180, 365)}
def settings():
    U, s = signals()
    return {f"past {L}d, hold {k}": h.every(h.xs(s[L], U, Q), k) for L in (180, 365) for k in (7, 28)}
