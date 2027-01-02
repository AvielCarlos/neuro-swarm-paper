"""Fibonacci scaling, asked for by Avi on 2 January 2027. PAPER ONLY, not proven, apart from the frozen team.

Half of the account is the four rules with every day count and list size moved to the nearest Fibonacci number.
Half is a ladder. After a big swing (over 21 to 144 days) it waits for the pullback and steps in at 23.6, 38.2, 50 and 61.8% of
the swing with sizes 1, 2, 3 and 5. It sells a third back at the old high, a third at 127.2% and the rest at 161.8%. It gives up at
78.6%, or when the swing's own number of days has passed. Falling swings are traded the same way, upside down.

The twin does exactly the same with plain numbers (the team's own day counts, steps at 20, 35, 50 and 65%, equal sizes, 80%, 125%, 150%),
so the gap between the two shows what the Fibonacci numbers themselves add.
"""
import numpy as np

from . import allcoins as A

FIB = dict(
    numbers=dict(vol=34, hold=8, mom=(13, 34, 55), mom_n=(55, 144), beta=55, beta_n=(55, 89, 233), beta_h=(8, 21),
                 trend=((8, 21, 34), (21, 34, 89), (34, 55, 144)), trend_n=(21, 55, 144), fund=(3, 8, 34), fund_n=(55, 144)),
    steps=(0.236, 0.382, 0.5, 0.618), sizes=(1, 2, 3, 5), stop=0.786, exits=(1.0, 1.272, 1.618), swings=(21, 55, 89, 144), top=(55, 89))
PLAIN = dict(numbers=A.NUMBERS, steps=(0.2, 0.35, 0.5, 0.65), sizes=(1, 1, 1, 1), stop=0.8, exits=(1.0, 1.25, 1.5), swings=(20, 50, 90, 150), top=(50, 100))


def swing(P, n):
    """highest and lowest close of the last n days and how many days ago they were; nan before n days of trading"""
    T, N = P.shape
    hi, lo, ih, il = (np.full((T, N), np.nan) for _ in range(4))
    for t in range(n - 1, T):
        w = P[t - n + 1:t + 1]
        ok = np.isfinite(w).all(0)
        x = np.where(ok, w, 0)
        a, b = x.argmax(0), x.argmin(0)
        j = np.arange(N)
        hi[t], lo[t] = np.where(ok, x[a, j], np.nan), np.where(ok, x[b, j], np.nan)
        ih[t], il[t] = n - 1 - a, n - 1 - b
    return hi, lo, ih, il


def ladder(P, vol, n, steps, sizes, stop, exits, sw=None):
    """-> position of every coin at every close, -1 to 1. P = log price (nan = not trading)."""
    T, N = P.shape
    hi, lo, ih, il = sw or swing(P, n)
    steps, cum = np.array(steps), np.cumsum(sizes) / np.sum(sizes)
    out = np.zeros((T, N))
    on, up = np.zeros(N, bool), np.ones(N)
    a, b, last = np.zeros(N), np.ones(N), np.full(N, np.nan)          # swing start, swing end, end of the last swing used
    deep, far, age = np.zeros(N), np.zeros(N), np.zeros(N)
    for t in range(n - 1, T):
        p, live = P[t], np.isfinite(P[t])
        big = np.nan_to_num(hi[t] - lo[t]) > np.nan_to_num(vol[t], nan=9) * n ** 0.5
        rise = il[t] > ih[t]
        s, e = np.where(rise, lo[t], hi[t]), np.where(rise, hi[t], lo[t])
        with np.errstate(all="ignore"):
            x = (e - p) / (e - s)                                     # share of the swing given back
        new = ~on & live & big & (x >= steps[0]) & (x < stop) & ~(e == last)
        a, b, up = np.where(new, s, a), np.where(new, e, b), np.where(new, np.where(rise, 1, -1), up)
        deep, far, age = np.where(new, 0, deep), np.where(new, 0, far), np.where(new, 0, age + 1)
        last, on = np.where(new, e, last), on | new
        with np.errstate(all="ignore"):
            x = np.where(on & live, (b - p) / (b - a), 0)
        deep, far = np.maximum(deep, x), np.maximum(far, 1 - x)
        on &= live & (x < stop) & (far < exits[2]) & (age < n)
        k = (deep[:, None] >= steps).sum(1)
        size = np.where(k > 0, cum[np.maximum(k - 1, 0)], 0) * (1 - (far >= exits[0]) / 3 - (far >= exits[1]) / 3)
        out[t] = np.where(on, up * size, 0)
    return out


def ladders(C, V, kit, cache=None):
    """the ladder on every swing length and list size, less money in wilder coins, equal parts"""
    on = C > 0
    P = np.where(on, np.log(np.where(on, C, 1)), np.nan)
    l = np.vstack([np.zeros((1, C.shape[1])), np.nan_to_num(P[1:] - P[:-1])])
    vol = np.maximum(np.sqrt(A.roll(l * l, 30)), 0.005)
    v = A.roll(V, 30)
    key = np.where(on & (V > 0), -np.nan_to_num(v), np.inf)
    rank = np.where(np.isfinite(key), np.argsort(np.argsort(key, 1, kind="stable"), 1), 9999)
    G = 0
    for n in kit["swings"]:
        if cache is not None and n not in cache:
            cache[n] = swing(P, n)
        q = ladder(P, vol, n, kit["steps"], kit["sizes"], kit["stop"], kit["exits"], cache[n] if cache is not None else None)
        for k in kit["top"]:
            G = G + np.where(rank < k, np.nan_to_num(q / vol), 0) * 0.04 / k
    return G / len(kit["swings"]) / len(kit["top"]) * on


def book(C, V, F, r, kit, parts=False):
    """half four rules, half ladder, each at the team's 8% yearly swing, together scaled back to 8%"""
    from .trials import scaled
    a, b = A.targets(C, V, F, kit["numbers"])[0], scaled(ladders(C, V, kit), C, F, r)
    w = scaled((a + b) / 2, C, F, r)
    return (w, a, b) if parts else w
