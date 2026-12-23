"""Third species: classic trading-bot styles, mixed and tuned by evolution.

A style genome holds, for each classic bot style, a weight (how much of the book it drives)
and one tuning knob (sensitivity, threshold or grid step), plus a bias and the shared
behaviour/risk genes (leverage, dead-band, market neutrality, volatility targeting,
drawdown brake, stop). Output = tanh(sum of weighted style signals + bias), so a winner
reads like "0.9 x trend-following + 0.4 x funding carry". Same costs, limits, validation
and gate as the other species; crossover swaps whole styles and knobs between parents.
"""
import numpy as np

from .features import NAMES

NB = 8
STYLES = ["Trend-following", "Moving-average trend", "Mean reversion", "RSI reversion", "Breakout",
          "Grid", "DCA (buy the dip)", "Momentum rotation", "Short-term reversal", "Pairs / relative value",
          "Funding carry", "BTC lead-lag", "Hour-of-day seasonality", "Cascade fade"]
S = len(STYLES)
LEN = 2 * S + 1 + NB
_i = {n: NAMES.index(n) for n in NAMES}


def decode(G):
    from .brain import behaviour
    sg = lambda x: 1 / (1 + np.exp(-x))
    return dict(kind="style", w=G[:, :S], knob=sg(G[:, S:2 * S]), bias=G[:, 2 * S],
                **behaviour(G[:, 2 * S + 1:2 * S + 1 + NB]))


def signals(X_t, knob):
    """X_t (A, F), knob (P, S) in [0, 1] -> (P, S, A) style signals in about [-1, 1]."""
    f = lambda n: X_t[None, :, _i[n]]                       # (1, A)
    a = 0.5 + 2.5 * knob[..., None]                          # sensitivity (P, S, 1)
    th = lambda k: 0.5 + 0.45 * knob[:, k, None]             # threshold
    d7 = f("Distance from 7d mean")
    out = [
        np.tanh(a[:, 0] * f("Trend 30d (vol-scaled)")),
        np.tanh(a[:, 1] * d7),
        -np.tanh(a[:, 2] * f("Distance from 1d mean")),
        -np.tanh(a[:, 3] * f("RSI")),
        np.where(np.abs(f("Donchian position")) > th(4), np.sign(f("Donchian position")), 0.0),
        -np.clip(np.round(d7 / (0.25 + 1.5 * knob[:, 5, None])) * (0.25 + 1.5 * knob[:, 5, None]), -2, 2) / 2,
        0.5 + np.tanh(a[:, 6] * np.maximum(-d7, 0)),
        f("XS rank 30d return") / 1.7 * np.ones_like(a[:, 7]),
        -f("XS rank 1d return") / 1.7 * np.ones_like(a[:, 8]),
        -np.tanh(a[:, 9] * f("Relative strength 7d")),
        -np.tanh(a[:, 10] * (f("Funding carry vs market") + 0.5 * f("Funding 7d avg"))),
        np.tanh(a[:, 11] * f("Lag gap vs BTC 4h")),
        np.tanh(a[:, 12] * f("Same-hour seasonality 60d")),
        -np.tanh(a[:, 13] * f("Cascade shock (decaying)")),
    ]
    return np.stack(out, 1)


def raw_output_T(net, Xc):
    """Xc (n, A, F) -> (n, P, A), vectorised over hours (numpy's SIMD tanh beats a compiled loop here)."""
    knob = net["knob"]
    f = lambda n: Xc[:, None, :, _i[n]].astype(np.float64)          # (n, 1, A)
    a = (0.5 + 2.5 * knob)[None, :, :, None]                          # (1, P, S, 1)
    th = lambda k: (0.5 + 0.45 * knob[:, k])[None, :, None]
    st = lambda k: (0.25 + 1.5 * knob[:, k])[None, :, None]
    d7 = f("Distance from 7d mean")
    dc = f("Donchian position")
    one = np.ones((1, knob.shape[0], 1))
    sig = [
        np.tanh(a[:, :, 0] * f("Trend 30d (vol-scaled)")),
        np.tanh(a[:, :, 1] * d7),
        -np.tanh(a[:, :, 2] * f("Distance from 1d mean")),
        -np.tanh(a[:, :, 3] * f("RSI")),
        np.where(np.abs(dc) > th(4), np.sign(dc), 0.0),
        -np.clip(np.round(d7 / st(5)) * st(5), -2, 2) / 2,
        0.5 + np.tanh(a[:, :, 6] * np.maximum(-d7, 0)),
        f("XS rank 30d return") / 1.7 * one,
        -f("XS rank 1d return") / 1.7 * one,
        -np.tanh(a[:, :, 9] * f("Relative strength 7d")),
        -np.tanh(a[:, :, 10] * (f("Funding carry vs market") + 0.5 * f("Funding 7d avg"))),
        np.tanh(a[:, :, 11] * f("Lag gap vs BTC 4h")),
        np.tanh(a[:, :, 12] * f("Same-hour seasonality 60d")),
        -np.tanh(a[:, :, 13] * f("Cascade shock (decaying)")),
    ]
    out = sum(net["w"][None, :, k, None] * sig[k] for k in range(S))
    return np.tanh(out + net["bias"][None, :, None])


def raw_output(net, X_t):
    sig = signals(X_t, net["knob"])                          # (P, S, A)
    return np.tanh((net["w"][..., None] * sig).sum(1) + net["bias"][:, None])


def random(rng, P):
    """Each new bot starts as a blend of 1-3 styles with random tuning."""
    from .brain import random_behaviour
    G = np.zeros((P, LEN))
    G[:, :S] = rng.normal(0, 0.1, (P, S))
    for p in range(P):
        for s in rng.choice(S, rng.integers(1, 4), replace=False):
            G[p, s] = rng.normal(1.0, 0.5) * rng.choice([1, 1, 1, -1])
    G[:, S:2 * S] = rng.normal(0, 1.0, (P, S))
    G[:, 2 * S] = rng.normal(0, 0.2, P)
    G[:, 2 * S + 1:] = random_behaviour(rng, P)
    return G


def known_bots():
    """Plain slow trend and funding-carry bots: the steadiest of 468 simple bots over 2022-2026 (still
    unproven). Style islands start with them. The time machine must not: they were picked with hindsight."""
    from .brain import clock_gene
    G = []
    for mix in ({0: 2.0}, {0: 2.0, 10: 2.0}, {10: 2.0}, {1: 1.0, 0: 1.0}):
        for every in (24, 72):
            g = np.zeros(LEN)
            for s, w in mix.items():
                g[s] = w
            g[2 * S + 1:] = [0.0, 1.0, -3.0, -1.0, 0.0, -3.0, 3.0, clock_gene(every)]
            G.append(g)
    return np.array(G)


def describe(g):
    w = np.asarray(g)[:S]
    order = np.argsort(-np.abs(w))
    parts = [f"{w[k]:+.2f}·{STYLES[k]}" for k in order if abs(w[k]) >= 0.15][:5]
    from .brain import clock_text
    return (" ".join(parts) or "(flat)") + clock_text(decode(np.asarray(g)[None, :])["every"][0])
