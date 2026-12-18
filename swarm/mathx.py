"""Mathematical / statistical-physics style signals (all causal, rolling windows).

Plus two cycle clocks: the Bitcoin halving cycle, and moon phase as a deliberate
PLACEBO. Nothing about the moon should predict crypto; if evolved genomes lean on it,
that is a visible warning that they are fitting noise.
"""
import numpy as np

NAMES = ["Variance ratio (Hurst proxy)", "Permutation entropy 2d", "Autocorrelation 3d",
         "Skewness 7d", "Kurtosis 7d", "Volatility of volatility", "Correlation to BTC 7d",
         "Market dispersion", "Halving cycle sin", "Halving cycle cos",
         "Moon phase sin (placebo)", "Moon phase cos (placebo)"]

HALVINGS = [1354060800, 1468022400, 1589155200, 1713571200, 1839801600]  # 2012..2028 (last estimated)
NEW_MOON = 947182440   # 2000-01-06 18:14 UTC
SYNODIC = 29.530588853 * 86400


def _rm(x, w):
    c = np.cumsum(np.vstack([np.zeros((1,) + x.shape[1:]), np.nan_to_num(x)]), 0)
    out = np.full(x.shape, np.nan)
    out[w - 1:] = (c[w:] - c[:-w]) / w
    return out


def build(ts, lc, r1, v24):
    """lc log close (T,A), r1 hourly log returns (T,A), v24 hourly vol (T,A) -> (T,A,len(NAMES))."""
    T, A = lc.shape
    f = []
    # variance ratio: var of 24h returns vs 24x var of 1h returns over a week (>0 trending, <0 mean reverting)
    r24 = np.full_like(lc, np.nan)
    r24[24:] = lc[24:] - lc[:-24]
    var1 = _rm(r1 * r1, 168) - _rm(r1, 168) ** 2
    var24 = _rm(r24 * r24, 168) - _rm(r24, 168) ** 2
    f.append(np.log2(np.maximum(var24, 1e-12) / np.maximum(24 * var1, 1e-12)))
    # permutation entropy (order 3) over 48h: 1 = pure noise, lower = structured
    a, b, c = r1[:-2], r1[1:-1], r1[2:]
    pat = (a < b).astype(int) * 4 + (b < c).astype(int) * 2 + (a < c).astype(int)
    pat = np.vstack([np.zeros((2, A), int), pat])
    ent = np.zeros((T, A))
    counts = [_rm((pat == k).astype(float), 48) for k in range(8)]
    for p in counts:
        p = np.nan_to_num(p)
        ent -= np.where(p > 0, p * np.log(np.maximum(p, 1e-12)), 0)
    f.append((ent / np.log(6) - 0.97) * 30)
    # lag-1 autocorrelation over 72h
    r_lag = np.vstack([np.zeros((1, A)), r1[:-1]])
    cov = _rm(r1 * r_lag, 72) - _rm(r1, 72) * _rm(r_lag, 72)
    f.append(cov / np.maximum(_rm(r1 * r1, 72) - _rm(r1, 72) ** 2, 1e-12) * 5)
    # skew and excess kurtosis over a week
    m1 = _rm(r1, 168)
    m2 = np.maximum(_rm(r1 ** 2, 168) - m1 ** 2, 1e-12)
    m3 = _rm(r1 ** 3, 168) - 3 * m1 * _rm(r1 ** 2, 168) + 2 * m1 ** 3
    m4 = _rm(r1 ** 4, 168) - 4 * m1 * _rm(r1 ** 3, 168) + 6 * m1 ** 2 * _rm(r1 ** 2, 168) - 3 * m1 ** 4
    f.append(m3 / m2 ** 1.5 / 2)
    f.append(np.log1p(np.maximum(m4 / m2 ** 2 - 3, -2.9) + 3) - 1.8)
    # volatility of volatility
    lv = np.log(np.maximum(v24, 1e-8))
    f.append((np.sqrt(np.maximum(_rm(lv ** 2, 168) - _rm(lv, 168) ** 2, 0)) - 0.3) * 4)
    # rolling correlation to BTC (asset 0)
    b0 = r1[:, :1]
    cv = _rm(r1 * b0, 168) - _rm(r1, 168) * _rm(b0, 168)
    sd = np.sqrt(np.maximum(_rm(r1 ** 2, 168) - _rm(r1, 168) ** 2, 1e-12))
    sb = np.sqrt(np.maximum(_rm(b0 ** 2, 168) - _rm(b0, 168) ** 2, 1e-12))
    f.append((cv / (sd * sb) - 0.7) * 3)
    # market dispersion: cross-sectional spread of 24h moves relative to typical volatility
    disp = np.nan_to_num(np.nanstd(np.nan_to_num(r24), 1, keepdims=True)) / (np.nanmean(v24, 1, keepdims=True) * np.sqrt(24) + 1e-9)
    f.append(np.repeat(np.log(np.maximum(disp, 1e-6)) + 1.3, A, 1))
    # halving cycle phase
    h = np.array(HALVINGS)
    idx = np.clip(np.searchsorted(h, ts, side="right") - 1, 0, len(h) - 2)
    ph = (ts - h[idx]) / (h[idx + 1] - h[idx])
    f.append(np.repeat(np.sin(2 * np.pi * ph)[:, None], A, 1))
    f.append(np.repeat(np.cos(2 * np.pi * ph)[:, None], A, 1))
    # moon phase (placebo)
    mp = ((ts - NEW_MOON) % SYNODIC) / SYNODIC
    f.append(np.repeat(np.sin(2 * np.pi * mp)[:, None], A, 1))
    f.append(np.repeat(np.cos(2 * np.pi * mp)[:, None], A, 1))
    out = np.stack(f, -1)
    assert out.shape[-1] == len(NAMES)
    return out
