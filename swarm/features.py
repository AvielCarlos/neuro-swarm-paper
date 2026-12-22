"""Causal features: the value at bar t uses only data available at bar t."""
import numpy as np

from . import alt, edges, ext, flow, mathx, ta

WARMUP = 340  # bars needed before features are valid
BASE_NAMES = ["Return 1h", "Return 4h", "Return 12h", "Return 1d", "Return 3d", "Return 7d",
              "Volatility regime", "Distance from 1d mean", "Distance from 7d mean", "RSI",
              "Volume surprise", "BTC 1d move", "Hour sin", "Hour cos",
              "Relative strength 1d", "Relative strength 7d"]
NAMES = BASE_NAMES + ta.NAMES + mathx.NAMES + ext.NAMES + edges.NAMES + alt.NAMES + flow.NAMES
N_FEATURES = len(NAMES)


def _roll_mean(x, w):
    c = np.cumsum(np.vstack([np.zeros((1,) + x.shape[1:]), x]), 0)
    out = np.full_like(x, np.nan, dtype=float)
    out[w - 1:] = (c[w:] - c[:-w]) / w
    return out


def _roll_std(x, w):
    m = _roll_mean(x, w)
    m2 = _roll_mean(x * x, w)
    return np.sqrt(np.maximum(m2 - m * m, 1e-12))


def build(ts, close, vol, data_dir=None, products=None, avail=None):
    """Returns X (T, A, F) float32. Rows before WARMUP are zeros, and so is every (bar, coin)
    where the coin isn't listed (avail False): an all-zero row means "not tradable" to the
    simulator, so a coin can't be traded before it exists."""
    T, A = close.shape
    av = np.ones((T, A), bool) if avail is None else np.asarray(avail, bool)
    lc = np.log(close)
    r1 = np.vstack([np.zeros((1, A)), np.diff(lc, axis=0)])
    v24 = _roll_std(r1, 24) + 1e-6
    v168 = _roll_std(r1, 168) + 1e-6
    feats = []
    for k in (1, 4, 12, 24, 72, 168):
        rk = np.full_like(lc, np.nan)
        rk[k:] = lc[k:] - lc[:-k]
        feats.append(rk / (v24 * np.sqrt(k)))
    feats.append(np.log(v24 / v168))
    for w in (24, 168):
        ma = _roll_mean(lc, w)
        feats.append((lc - ma) / (v24 * np.sqrt(w)))
    up = _roll_mean(np.maximum(r1, 0), 14)
    dn = _roll_mean(np.maximum(-r1, 0), 14)
    rsi = 100 * up / (up + dn + 1e-12)
    feats.append((rsi - 50) / 25)
    lv = np.log(vol + 1.0)
    feats.append((lv - _roll_mean(lv, 168)) / (_roll_std(lv, 168) + 1e-6))
    # market factor: asset 0 (BTC) 24h move, broadcast to all assets
    m24 = np.full((T, 1), np.nan)
    m24[24:, 0] = (lc[24:, 0] - lc[:-24, 0]) / (v24[24:, 0] * np.sqrt(24))
    feats.append(np.repeat(m24, A, 1))
    hour = (ts // 3600) % 24
    feats.append(np.repeat(np.sin(2 * np.pi * hour / 24)[:, None], A, 1))
    feats.append(np.repeat(np.cos(2 * np.pi * hour / 24)[:, None], A, 1))
    # cross-sectional relative strength (asset vs the average of all assets)
    for k in (24, 168):
        rk = np.full_like(lc, np.nan)
        rk[k:] = lc[k:] - lc[:-k]
        xs = np.where(av, rk, np.nan)
        with np.errstate(all="ignore"):
            mu = np.nanmean(xs, 1, keepdims=True) if (~av).any() else rk.mean(1, keepdims=True)
        feats.append((rk - mu) / (v24 * np.sqrt(k)))
    # every block goes to float32 as soon as it exists (values end up clipped to +-4 in float32
    # anyway); at 50 coins x 5 years the old float64 concatenate/clip copies peaked near 8 GB
    f32 = np.float32
    X = np.stack(feats, -1).astype(f32)
    del feats
    T_ = np.stack([ta.build_asset(ts, close[:, j], vol[:, j], v24[:, j]).astype(f32) for j in range(A)], 1)
    T_[..., ta.NAMES.index("Ichimoku cloud distance")] /= 2.5
    T_[..., ta.NAMES.index("Regression projection 14d->3d")] /= 2.5
    T_[..., ta.NAMES.index("Kaufman efficiency")] = (T_[..., ta.NAMES.index("Kaufman efficiency")] + 0.68) * 2.5
    if data_dir is not None:
        E = ext.build(data_dir, ts)
    else:
        E = np.zeros((T, len(ext.NAMES)))
    E = np.repeat(np.asarray(E, f32)[:, None, :], A, 1)
    M = mathx.build(ts, lc, r1, v24).astype(f32)
    D = edges.build(ts, lc, r1, v24, vol, data_dir, products, None if avail is None else av).astype(f32)
    Z = (alt.build(ts, data_dir, products or [], r1, v24) if products else np.zeros((T, A, len(alt.NAMES)))).astype(f32)
    O = flow.build(ts, close, data_dir, products, None if avail is None else av).astype(f32)
    X = np.concatenate([X, T_, M, E, D, Z, O], -1)
    del T_, M, E, D, Z, O
    np.clip(X, -4, 4, out=X)
    np.nan_to_num(X, copy=False)
    X[:WARMUP] = 0
    X[~av] = 0
    assert X.shape[-1] == N_FEATURES
    return X


def next_returns(close, avail=None):
    """R[t] = return from close t to close t+1 (NaN-free; last row 0). Zero while a coin isn't
    listed, so a relisting price jump never counts as a return."""
    R = np.zeros_like(close)
    R[:-1] = close[1:] / close[:-1] - 1
    if avail is not None:
        R[~np.asarray(avail, bool)] = 0.0
    return R


def listed(X):
    """(T, A) or (A,) bool: True where the coin is tradable (its feature row isn't all zero)."""
    return np.asarray(X).any(-1)


def mirror(ts, close, vol, X_real):
    """Upside-down market: every price path inverted (rallies become crashes and vice versa).
    Training on real + mirrored history means a permanent long (or short) bias scores zero,
    so genomes must learn WHEN to be long or short. Directional context (sentiment, VIX,
    stocks, dollar, yields) is flipped too; attention (Wikipedia views) is not directional."""
    cm = close[0] ** 2 / close
    av = listed(X_real)
    av[:WARMUP] = True
    Xm = build(ts, cm, vol, None, avail=av)
    k0 = len(BASE_NAMES) + len(ta.NAMES) + len(mathx.NAMES)
    for j, name in enumerate(ext.NAMES):
        col = k0 + j
        Xm[..., col] = X_real[..., col] if name.startswith("Wikipedia") else -X_real[..., col]
    k1 = k0 + len(ext.NAMES)
    for j, name in enumerate(edges.NAMES):
        if name in edges.FUNDING:      # crowded longs become crowded shorts in the upside-down market
            Xm[..., k1 + j] = -X_real[..., k1 + j]
    k2 = k1 + len(edges.NAMES)
    for j, name in enumerate(alt.NAMES):   # good news reads as bad news upside down; attention stays attention
        Xm[..., k2 + j] = -X_real[..., k2 + j] if name in alt.DIRECTIONAL else X_real[..., k2 + j]
    k3 = k2 + len(alt.NAMES)
    for j, name in enumerate(flow.NAMES):  # buyers become sellers; how much was traded stays the same
        Xm[..., k3 + j] = X_real[..., k3 + j] if name in flow.UNSIGNED else -X_real[..., k3 + j]
    # Returns are the exact opposite of the real ones. Returns of the inverted price path (1/p) are
    # not: volatility adds a drift to both, so holding every coin forever "won" in the real AND the
    # mirrored market (+19% and +77% a year) and always-long genomes passed the both-ways test.
    Rm = np.maximum(-next_returns(close, av), -0.95)
    return Xm, Rm
