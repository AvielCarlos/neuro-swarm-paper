"""Classic trend-analysis and projection methods, turned into causal numeric inputs.

Every value at bar t uses only bars <= t. Swing pivots (used for Fibonacci and the
Elliott-wave proxy) are only "known" once price has reversed by the zigzag threshold,
exactly as a chartist would see them live, so there is no hindsight repainting.
"""
import numpy as np

FIB = np.array([0.236, 0.382, 0.5, 0.618, 0.786])


def _ema(x, span):
    a = 2.0 / (span + 1)
    out = np.empty_like(x)
    out[0] = x[0]
    for t in range(1, len(x)):
        out[t] = a * x[t] + (1 - a) * out[t - 1]
    return out


def _roll(x, w, fn):
    from numpy.lib.stride_tricks import sliding_window_view
    out = np.full_like(x, np.nan)
    if len(x) >= w:
        out[w - 1:] = fn(sliding_window_view(x, w, axis=0), axis=-1)
    return out


def _slope_proj(lc, w, ahead):
    """Least-squares trend on the last w log-closes: slope per bar and the projected
    log-price `ahead` bars forward minus the current log-price."""
    from numpy.lib.stride_tricks import sliding_window_view
    T = len(lc)
    slope = np.full(T, np.nan)
    proj = np.full(T, np.nan)
    if T < w:
        return slope, proj
    x = np.arange(w) - (w - 1) / 2
    win = sliding_window_view(lc, w)
    b = (win * x).sum(1) / (x * x).sum()
    a = win.mean(1)
    slope[w - 1:] = b
    proj[w - 1:] = a + b * ((w - 1) / 2 + ahead) - lc[w - 1:]
    return slope, proj


def zigzag_features(c, vol_d):
    """Causal zigzag. Returns (T, 5): Fibonacci retracement gap, Elliott wave phase sin/cos,
    current-leg / previous-same-direction-leg ratio, current retracement of prior leg."""
    T = len(c)
    out = np.zeros((T, 5))
    pivots = []          # confirmed (index, price, type +1 high / -1 low)
    direction = 0
    ext_i, ext_p = 0, c[0]
    count = 0            # legs since the last confirmed major low that started an advance
    for t in range(1, T):
        th = max(3.0 * vol_d[t], 0.03) if np.isfinite(vol_d[t]) else 0.05
        p = c[t]
        if direction >= 0:
            if p > ext_p:
                ext_i, ext_p = t, p
            elif p < ext_p * (1 - th):           # high confirmed
                pivots.append((ext_i, ext_p, +1))
                direction, ext_i, ext_p = -1, t, p
                count += 1
        if direction < 0:
            if p < ext_p:
                ext_i, ext_p = t, p
            elif p > ext_p * (1 + th):           # low confirmed
                pivots.append((ext_i, ext_p, -1))
                direction, ext_i, ext_p = +1, t, p
                count += 1
        if len(pivots) >= 2:
            # reset the wave count when a low undercuts the previous low (new cycle)
            if pivots[-1][2] == -1 and len(pivots) >= 3 and pivots[-1][1] < pivots[-3][1] and count > 8:
                count = 0
            hi = max(pivots[-1][1], pivots[-2][1], ext_p)
            lo = min(pivots[-1][1], pivots[-2][1], ext_p)
            rng = max(hi - lo, 1e-9)
            r = (p - lo) / rng
            gaps = r - FIB
            out[t, 0] = gaps[np.argmin(np.abs(gaps))] * 4       # signed distance to nearest fib level
            ph = 2 * np.pi * (count % 8) / 8                     # 5 impulse + 3 corrective legs
            out[t, 1], out[t, 2] = np.sin(ph), np.cos(ph)
            cur = abs(p - pivots[-1][1])
            prev = abs(pivots[-1][1] - pivots[-2][1])
            out[t, 3] = np.log((cur + 1e-9) / (prev + 1e-9))     # extension vs 1.0 / 1.618
            if len(pivots) >= 3:
                prev_same = abs(pivots[-2][1] - pivots[-3][1])
                out[t, 4] = np.log((cur + 1e-9) / (prev_same + 1e-9))
    return out


NAMES = ["MACD hist", "Bollinger %B", "ADX trend strength", "DI+ minus DI-", "Donchian position",
         "Ichimoku cloud distance", "Ichimoku tenkan-kijun", "Fibonacci level gap",
         "Elliott phase sin", "Elliott phase cos", "Elliott leg extension", "Elliott leg vs prior same-dir",
         "Regression slope 3d", "Regression projection 3d->1d", "Regression slope 14d",
         "Regression projection 14d->3d", "Kaufman efficiency", "OBV trend", "Daily pivot distance",
         "Weekday sin", "Weekday cos"]


def build_asset(ts, c, v, v24):
    """One asset: c, v (T,), v24 hourly vol (T,). Returns (T, len(NAMES))."""
    T = len(c)
    lc = np.log(c)
    nv = c * np.maximum(v24, 1e-6) * np.sqrt(24)    # one 'daily move' in price units
    f = []
    macd = _ema(c, 48) - _ema(c, 104)
    f.append((macd - _ema(macd, 36)) / nv)
    m = _roll(c, 48, np.mean)
    s = _roll(c, 48, np.std)
    f.append((c - m) / (2 * s + 1e-9))
    hi = np.maximum.accumulate(c) * 0  # placeholder for shape
    # ADX on closes (high/low not needed for a robust proxy)
    up = np.r_[0, np.maximum(np.diff(c), 0)]
    dn = np.r_[0, np.maximum(-np.diff(c), 0)]
    tr = np.abs(np.r_[0, np.diff(c)]) + 1e-12
    pdi = _ema(up, 27) / _ema(tr, 27)
    mdi = _ema(dn, 27) / _ema(tr, 27)
    dx = np.abs(pdi - mdi) / (pdi + mdi + 1e-12)
    f.append(_ema(dx, 27) * 4 - 1)
    f.append((pdi - mdi) * 3)
    hh = _roll(c, 168, np.max)
    ll = _roll(c, 168, np.min)
    f.append(2 * (c - ll) / (hh - ll + 1e-9) - 1)
    mid = lambda w: (_roll(c, w, np.max) + _roll(c, w, np.min)) / 2
    tenkan, kijun, senb = mid(36), mid(104), mid(208)
    sena = (tenkan + kijun) / 2
    # cloud plotted 104 bars ahead -> the cloud *now* was computed 104 bars ago
    cloud = np.full(T, np.nan)
    cloud[104:] = ((sena + senb) / 2)[:-104]
    f.append((c - cloud) / nv)
    f.append((tenkan - kijun) / nv)
    vol_d = v24 * np.sqrt(24)
    f.extend(zigzag_features(c, vol_d).T)
    for w, ahead in ((72, 24), (336, 72)):
        sl, pr = _slope_proj(lc, w, ahead)
        f.append(sl * 24 / np.maximum(vol_d, 1e-6))
        f.append(pr / np.maximum(vol_d, 1e-6))
    ch = np.abs(np.r_[np.zeros(48), lc[48:] - lc[:-48]])
    path = _roll(np.abs(np.r_[0, np.diff(lc)]), 48, np.sum)
    f.append(ch / (path + 1e-9) * 2 - 1)
    obv = np.cumsum(np.sign(np.r_[0, np.diff(c)]) * v)
    f.append((obv - _roll(obv, 72, np.mean)) / (_roll(obv, 72, np.std) + 1e-9) / 2)
    # previous UTC day's pivot point (H+L+C)/3 from closes
    day = ts // 86400
    piv = np.full(T, np.nan)
    starts = np.r_[0, np.where(np.diff(day) != 0)[0] + 1]
    for k in range(1, len(starts)):
        a, b = starts[k - 1], starts[k]
        seg = c[a:b]
        e = starts[k + 1] if k + 1 < len(starts) else T
        piv[b:e] = (seg.max() + seg.min() + seg[-1]) / 3
    f.append((c - piv) / nv)
    wd = (day + 4) % 7
    f.append(np.sin(2 * np.pi * wd / 7))
    f.append(np.cos(2 * np.pi * wd / 7))
    out = np.stack(f, 1)
    assert out.shape[1] == len(NAMES)
    return out
