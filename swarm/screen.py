"""Signal screen: test every signal on its own before evolution is allowed to use it.

Each of the signals is turned into the simplest possible strategy, twice:
  * "direction": hold each coin in proportion to the signal (long when high, short when low)
  * "cross":     the same, after removing the average across listed coins (market neutral)
held for a day at a time, unit gross, 0.2% per side on every change.

Only TRAINING months are used, so validation and the test window stay untouched:
the training blocks are split alternately into two halves, A and B. The sign (whether a high
value means buy or sell) is set on half A and must hold on half B. A signal survives when
  * its daily t-stat on B is >= MIN_T in the sign chosen on A, and A agrees (t >= 1), and
  * its combined t-stat beats the best moon-phase placebo, the bar pure noise reaches.
Evolution islands then see only the survivors (plus a few context signals that are never
traded on their own); one wildcard island keeps every signal, because some only work in
combination.
"""
import json
import os

import numpy as np

from . import clock

MIN_T = 2.0
DAY = 24          # bars per holding period on the hourly clock
COST = 0.002
MIN_KEEP = 5      # below this many strict passes, the consistent tier is used
CONTEXT = ["Hour sin", "Hour cos", "Volatility regime", "VIX level", "Fear & Greed level"]  # conditioners


def _daily(X, R, blocks, step):
    """Per block: day-start feature rows (D, A, F), next-day returns (D, A), listed mask (D, A)."""
    S, Y, M = [], [], []
    for a, b in blocks:
        t = np.arange(a, b - step + 1, step)
        if len(t) < 3:
            continue
        cs = np.vstack([np.zeros((1, R.shape[1])), np.cumsum(np.log1p(R[a:b]), 0)])
        S.append(X[t])
        Y.append(np.expm1(cs[t - a + step] - cs[t - a]))     # compounded holding-period return
        M.append(X[t].any(-1))
    return S, Y, M


def _strategy_returns(S, Y, M, cross, sign=None, cost=COST):
    """Daily NET returns (D_total, F) of the one-signal strategies over a list of blocks.
    `sign` (F,) +1/-1 flips the direction BEFORE costs (costs are paid either way)."""
    out = []
    for s, y, m in zip(S, Y, M):
        s = np.where(m[..., None], s.astype(np.float64), 0.0)
        if cross:
            n = np.maximum(m.sum(1, keepdims=True), 1)[..., None]
            s = np.where(m[..., None], s - s.sum(1, keepdims=True) / n, 0.0)
        g = np.abs(s).sum(1, keepdims=True)
        w = s / np.maximum(g, 1e-9)                                    # (D, A, F), unit gross
        if sign is not None:
            w = w * np.asarray(sign, float)[None, None, :]
        gross = (w * y[..., None]).sum(1)                              # (D, F)
        turn = np.abs(np.diff(np.concatenate([np.zeros_like(w[:1]), w]), axis=0)).sum(1)
        out.append(gross - cost * turn)
    return np.concatenate(out) if out else np.zeros((0, S[0].shape[-1] if S else 0))


def _t(r):
    n = len(r)
    if n < 10:
        return np.zeros(r.shape[1])
    return r.mean(0) / np.maximum(r.std(0, ddof=1), 1e-12) * np.sqrt(n)


def run(X, R, train_blocks, names):
    step = max(1, int(round(DAY * 3600 / clock.BAR)))
    A_bl, B_bl = train_blocks[0::2], train_blocks[1::2]
    SA, YA, MA = _daily(X, R, A_bl, step)
    SB, YB, MB = _daily(X, R, B_bl, step)
    rows = []
    F = len(names)
    for cross in (False, True):
        # the direction is chosen on half A from the gross (cost-free) result, then both halves are
        # scored net of costs in that direction: costs can never be flipped into a profit
        ga = _strategy_returns(SA, YA, MA, cross, sign=None, cost=0.0)
        sign = np.where(ga.mean(0) >= 0, 1.0, -1.0)
        ra = _strategy_returns(SA, YA, MA, cross, sign=sign)
        rb = _strategy_returns(SB, YB, MB, cross, sign=sign)
        ta, tb = _t(ra), _t(rb)
        for f, name in enumerate(names):
            rows.append(dict(signal=name, f=f, variant="cross" if cross else "direction",
                             sign=int(sign[f]), t_a=round(float(ta[f]), 2), t_b=round(float(tb[f]), 2),
                             t_all=round(float((ta[f] + tb[f]) / np.sqrt(2)), 2),
                             ann_b=round(float(rb[:, f].mean() * 365), 4)))
    placebo = max([r["t_all"] for r in rows if "placebo" in r["signal"].lower()] + [0.0])
    for r in rows:
        r["passed"] = bool(r["t_b"] >= MIN_T and r["t_a"] >= 1.0 and r["t_all"] > placebo)
        # weaker tier: profitable after costs on BOTH halves (direction held), above the placebo
        r["consistent"] = bool(r["t_a"] > 0 and r["t_b"] > 0 and r["t_all"] > placebo)
    strict = {r["f"] for r in rows if r["passed"]}
    tier = "strict"
    use = strict
    if len(strict) < MIN_KEEP:          # too few clear winners: fall back to the consistent ones
        use = strict | {r["f"] for r in rows if r["consistent"]}
        tier = "consistent"
    keep = sorted(use | {names.index(c) for c in CONTEXT if c in names})
    rows.sort(key=lambda r: -r["t_all"])
    return dict(placebo_t=round(placebo, 2), min_t=MIN_T, n_tests=len(rows), tier=tier,
                n_passed=len(strict), n_consistent=len({r["f"] for r in rows if r["consistent"]}),
                keep=keep, keep_names=[names[f] for f in keep], rows=rows)


def save(res, path):
    os.makedirs(os.path.dirname(path), exist_ok=True)
    with open(path, "w") as f:
        json.dump(res, f, indent=1)


def load(path):
    if not os.path.exists(path):
        return None
    with open(path) as f:
        return json.load(f)


def restrict(G, keep, F):
    """Bake the screen into genomes so they behave the same everywhere (finalize, bench, live):
    neural gates of screened-out signals are shut, formula terms are moved onto kept signals.
    Bot styles use fixed textbook signals and are left alone."""
    from . import brain, formula
    if keep is None or not len(G):
        return G
    keep = np.asarray(sorted(keep))
    drop = np.setdiff1d(np.arange(F), keep)
    G = G.copy()
    if G.shape[1] == formula.LEN:
        for k in range(formula.K):
            for j in (0, 1):
                col = k * 4 + j
                idx = formula._idx(G[:, col], F)
                bad = ~np.isin(idx, keep)
                if bad.any():
                    G[bad, col] = (keep[idx[bad] % len(keep)] + 0.5) / 10
        return G
    if _hidden(G) > 0:
        G[:, G.shape[1] - F + drop] = -5.0
    return G


def _hidden(G):
    from . import brain
    for H in range(4, 65):
        if brain.genome_len(H) == G.shape[1]:
            return H
    return -1


def seed_formulas(res, n, rng):
    """Single-signal formula genomes for the screen's survivors (one per passed test), so the
    formula islands start from the simple rules that already work and evolution refines them."""
    from . import brain, formula
    tier = (res or {}).get("tier", "strict")
    rows = [r for r in (res or {}).get("rows", []) if r.get("passed") or (tier == "consistent" and r.get("consistent"))][:n]
    if not rows:
        return None
    G = np.zeros((len(rows), formula.LEN))
    for i, r in enumerate(rows):
        G[i, 0] = G[i, 1] = (r["f"] + 0.5) / 10           # term 1: the signal itself (op 0 = "{a}")
        G[i, 2] = 0.05
        G[i, 3] = 2.0 * r["sign"]                          # weight: buy high or sell high
        for k in range(1, formula.K):                      # other terms start switched off
            G[i, k * 4:k * 4 + 3] = G[i, :3]
            G[i, k * 4 + 3] = 0.0
        B = brain.random_behaviour(rng, 1)[0]
        B[2] = 3.0 if r["variant"] == "cross" else -3.0    # market-neutral book for cross-coin rules
        B[1] = -1.0                                        # modest dead-band
        G[i, formula.K * 4 + 1:] = B
    return G
