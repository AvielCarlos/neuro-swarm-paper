"""Team shapes: four trade shapes, all settings fixed before any profit number was seen (24 Dec 2026)."""
import sys; sys.path.insert(0, '/home/user/hunt'); import h, numpy as np
np.seterr(all="ignore")
OKD = h.on & np.vstack([np.zeros((1, h.N), bool), h.on[:-1]])          # has a real return that day
full = lambda n: np.nan_to_num(h.roll(OKD * 1., n)) > 1 - 1e-6        # traded every one of the last n days (keeps reused tickers out)
X = np.clip(h.l, -.4, .4)                                             # one wild day must not own a risk estimate
def past_mean(x, n, least):
    """mean of up to n last rows, from `least` values on (h.nroll needs all n rows to exist first)"""
    p = np.full((n,) + x.shape[1:], np.nan); return h.nroll(np.concatenate([p, x]), n, least)[n:]
nobtc = np.arange(h.N) != h.btc

def low_risk():
    """Long the long-only lowest-risk basket built from past co-movement, short enough of (bitcoin | the same coins in equal weight) to have zero market exposure"""
    o = {}
    for u in (30, 60):
        for L in (90, 180):
            A, B = np.zeros((h.T, h.N)), np.zeros((h.T, h.N)); el = (h.rank < u) & full(L) & nobtc; w0 = None
            for t in np.where(el.sum(1) >= 15)[0]:
                i = np.where(el[t])[0]; R = X[t-L+1:t+1][:, i]; R = R - R.mean(0); n = len(i)
                s = R.std(0) + 1e-4; c = (R / s).T @ (R / s) / L; m = (c.sum() - n) / (n * (n - 1))
                c = .7 * c + .3 * (m + (1 - m) * np.eye(n)); S = c * np.outer(s, s)      # shrink towards one common correlation
                w = 1 / s**2; w /= w.sum(); w = np.minimum(w, .1); w /= w.sum()           # deterministic start each day
                for _ in range(150):                                                      # multiplicative descent, cap 10% per coin
                    g = S @ w; w = w * np.sqrt((w @ g) / np.maximum(g, .2 * (w @ g))); w /= w.sum()
                    for _ in range(5): w = np.minimum(w, .1); w /= w.sum()
                p = R @ w; b = X[t-L+1:t+1, h.btc]; b = b - b.mean(); e = R.mean(1)
                k1 = np.clip((p @ b) / (b @ b), 0, 2); k2 = np.clip((p @ e) / (e @ e), 0, 2)
                A[t, i] = w / (1 + k1); A[t, h.btc] = -k1 / (1 + k1); B[t, i] = (w - k2 / n) / (1 + k2)
            o[f"top{u} {L}d, bitcoin hedge"] = h.every(A, 7); o[f"top{u} {L}d, equal-weight hedge"] = h.every(B, 7)
    return o

def fragile(always=False):
    """Only when coins move together more than usual for them: short the wildest fifth, long the bitcoin that offsets it; flat otherwise"""
    o = {}
    U0 = (h.rank < 50) & full(60)
    for n in (14, 30):
        z = np.where(U0, X, 0)
        co = np.full(h.T, np.nan)
        for t in range(60, h.T):
            i = np.where(U0[t])[0]
            if len(i) < 15: continue
            R = X[t-n+1:t+1][:, i]; R = (R - R.mean(0)) / (R.std(0) + 1e-6); c = R.T @ R / n; co[t] = (c.sum() - len(i)) / (len(i) * (len(i) - 1))
        for past in (90, 365):
            on_ = np.nan_to_num(co > past_mean(co, past, 60)) * 1. if not always else np.isfinite(past_mean(co, past, 60)) * 1.
            for u in (50, 100):
                el = (h.rank < u) & full(60) & nobtc; v = np.where(el, h.VOL, -np.inf); k = np.maximum(3, (el.sum(1) * .2).astype(int))
                p = np.argsort(np.argsort(-v, 1, kind="stable"), 1); a = (el & (p < k[:, None])) * 1.; a *= (el.sum(1) >= 15)[:, None]; a /= np.maximum(a.sum(1, keepdims=True), 1)
                W = np.zeros((h.T, h.N))
                for t in np.where(a.sum(1) > 0)[0]:
                    q = X[t-59:t+1] @ a[t]; b = X[t-59:t+1, h.btc]; k1 = np.clip(np.cov(q, b)[0, 1] / b.var(), 0, 2)
                    W[t] = -a[t] / (1 + k1); W[t, h.btc] += k1 / (1 + k1)
                o[f"co-movement {n}d vs {past}d, top{u}"] = h.every(W * on_[:, None], 7)
    return o

def calm_size(raw=False):
    """Hold more of the market when it has been calm and less when wild, minus holding it at the size this rule has averaged over the past year"""
    o = {}; m20 = np.r_[0, (h.EQ[:-1] * h.r[1:]).sum(1)]
    BT = np.zeros((h.T, h.N)); BT[:, h.btc] = 1
    for nm, base, x in (("20 biggest", h.EQ, m20), ("Bitcoin", BT, h.r[:, h.btc])):
        for n in (10, 30):
            s = np.maximum(np.sqrt(h.nroll(np.where(x != 0, x * x, np.nan), n)), .005)
            for pn, q in (("volatility", 1), ("variance", 2)):
                w = np.clip((past_mean(s, 365, 90) / s) ** q, 0, 2) / 2                     # 0 to 1, about 0.5 on an average day
                d = w if raw else w - past_mean(w, 365, 60)
                o[f"{nm} {n}d {pn}"] = h.every(base * np.nan_to_num(d)[:, None], 7)
    return o

def factor_drift():
    """Principal components 2.. of past returns (the first is the market, left out): long factors that rose, short those that fell"""
    o = {}; L = 120
    for u in (50, 100):
        el = (h.rank < u) & full(L); D = {(K, M): np.zeros((h.T, h.N)) for K in (3, 10) for M in (30, 90)}
        for t in np.where(el.sum(1) >= 20)[0]:
            i = np.where(el[t])[0]; R = X[t-L+1:t+1][:, i]; s = R.std(0) + 1e-4; Z = R / s; Zc = Z - Z.mean(0)
            _, V = np.linalg.eigh(Zc.T @ Zc / L); V = V[:, ::-1]
            for (K, M), W in D.items():
                f = Z[-M:] @ V[:, 1:K+1]; g = np.clip(f.mean(0) / (f.std(0) + 1e-9) * M ** .5, -2, 2)     # sign of a component cancels out
                w = (V[:, 1:K+1] @ g) / s; w -= w.mean(); W[t, i] = w / (np.abs(w).sum() + 1e-12)
        for (K, M), W in D.items(): o[f"top{u}, {K} factors, {M}d drift"] = h.every(W, 7)
    return o
ALL = dict(low_risk=low_risk, fragile=fragile, calm_size=calm_size, factor_drift=factor_drift)
