"""Causal features: the value at bar t uses only data available at bar t."""
import numpy as np

from . import alt, edges, ext, mathx, ta

WARMUP = 340  # bars needed before features are valid
BASE_NAMES = ["Return 1h", "Return 4h", "Return 12h", "Return 1d", "Return 3d", "Return 7d",
              "Volatility regime", "Distance from 1d mean", "Distance from 7d mean", "RSI",
              "Volume surprise", "BTC 1d move", "Hour sin", "Hour cos",
              "Relative strength 1d", "Relative strength 7d"]
NAMES = BASE_NAMES + ta.NAMES + mathx.NAMES + ext.NAMES + edges.NAMES + alt.NAMES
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


def build(ts, close, vol, data_dir=None, products=None):
    """Returns X (T, A, F) float32. Rows before WARMUP are zeros."""
    T, A = close.shape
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
        feats.append((rk - rk.mean(1, keepdims=True)) / (v24 * np.sqrt(k)))
    X = np.stack(feats, -1)
    T_ = np.stack([ta.build_asset(ts, close[:, j], vol[:, j], v24[:, j]) for j in range(A)], 1)
    T_[..., ta.NAMES.index("Ichimoku cloud distance")] /= 2.5
    T_[..., ta.NAMES.index("Regression projection 14d->3d")] /= 2.5
    T_[..., ta.NAMES.index("Kaufman efficiency")] = (T_[..., ta.NAMES.index("Kaufman efficiency")] + 0.68) * 2.5
    if data_dir is not None:
        E = ext.build(data_dir, ts)
    else:
        E = np.zeros((T, len(ext.NAMES)))
    E = np.repeat(E[:, None, :], A, 1)
    M = mathx.build(ts, lc, r1, v24)
    D = edges.build(ts, lc, r1, v24, vol, data_dir, products)
    Z = alt.build(ts, data_dir, products or [], r1, v24) if products else np.zeros((T, A, len(alt.NAMES)))
    X = np.concatenate([X, T_, M, E, D, Z], -1)
    X = np.nan_to_num(np.clip(X, -4, 4))
    X[:WARMUP] = 0
    assert X.shape[-1] == N_FEATURES
    return X.astype(np.float32)


def next_returns(close):
    """R[t] = return from close t to close t+1 (NaN-free; last row 0)."""
    R = np.zeros_like(close)
    R[:-1] = close[1:] / close[:-1] - 1
    return R


def mirror(ts, close, vol, X_real):
    """Upside-down market: every price path inverted (rallies become crashes and vice versa).
    Training on real + mirrored history means a permanent long (or short) bias scores zero,
    so genomes must learn WHEN to be long or short. Directional context (sentiment, VIX,
    stocks, dollar, yields) is flipped too; attention (Wikipedia views) is not directional."""
    cm = close[0] ** 2 / close
    Xm = build(ts, cm, vol, None)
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
    return Xm, next_returns(cm)
