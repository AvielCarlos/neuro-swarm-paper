"""Neuroevolution with walk-forward scoring.

Fitness is risk-adjusted, never raw PnL: per 30-day fold we take Sharpe minus a
drawdown penalty, then blend the mean with the WORST fold so a genome has to work
in every regime, not just one lucky month. Validation uses a later window that
evolution never sees; the real out-of-sample test is the live paper run after deploy.
"""
import numpy as np

from .brain import decode, genome_len, metrics, random_genomes, simulate

FOLD_DD_FREE = 0.10   # drawdown tolerated before penalty
FOLD_DD_PENALTY = 3.0
PARSIMONY = 0.15


def fold_scores(rets, fold_len):
    T, P = rets.shape
    n = max(1, T // fold_len)
    scores = []
    for k in range(n):
        seg = rets[T - (k + 1) * fold_len: T - k * fold_len] if n > 1 else rets
        s, mdd, _ = metrics(seg)
        scores.append(s - FOLD_DD_PENALTY * np.maximum(mdd - FOLD_DD_FREE, 0))
    S = np.stack(scores)  # (folds, P)
    k = max(1, len(S) // 4)
    worst = np.sort(S, 0)[:k].mean(0)
    return 0.5 * S.mean(0) + 0.5 * worst   # average month and the worst quarter of months


def fitness(G, H, X, R, cfg):
    lim = cfg["limits"]
    rets = simulate(G, H, X, R, cfg["cost_per_side"], cfg["financing_per_hour"],
                    lim["max_gross_leverage"], lim["agent_max_drawdown"])
    fit = fold_scores(rets, cfg["evolution"]["fold_days"] * 24)
    active = (np.abs(rets) > 0).mean(0)
    fit = np.where(active < 0.05, np.minimum(fit, 0.0), fit)  # do-nothing genomes can't win
    fit = fit - PARSIMONY * decode(G, H)["gate"].mean(1)      # prefer agents using fewer signals
    return fit, rets


def next_generation(rng, G, sig, fit, ev):
    P, L = G.shape
    order = np.argsort(-fit)
    newG = [G[order[:ev["elite"]]]]
    newS = [sig[order[:ev["elite"]]]]
    n_child = P - ev["elite"] - ev["immigrants"]

    def pick():
        c = rng.integers(0, P, ev["tournament"])
        return c[np.argmax(fit[c])]

    kids, ks = np.empty((n_child, L)), np.empty(n_child)
    for i in range(n_child):
        a, b = pick(), pick()
        mask = rng.random(L) < 0.5
        child = np.where(mask, G[a], G[b])
        s = np.clip(0.5 * (sig[a] + sig[b]) * np.exp(0.2 * rng.normal()), 0.01, 0.5)
        child = child + rng.normal(0, s, L) * (rng.random(L) < 0.5)
        kids[i], ks[i] = child, s
    newG.append(kids)
    newS.append(ks)
    newG.append(random_genomes(rng, ev["immigrants"], ev["hidden"]))
    newS.append(np.full(ev["immigrants"], 0.2))
    return np.vstack(newG), np.concatenate(newS)


def run(G, sig, X, R, cfg, generations, rng, log=print):
    ev = cfg["evolution"]
    H = ev["hidden"]
    if G is None:
        G = random_genomes(rng, ev["population"], H)
        sig = np.full(ev["population"], 0.2)
    assert G.shape[1] == genome_len(H)
    history = []
    for g in range(generations):
        fit, _ = fitness(G, H, X, R, cfg)
        history.append([float(fit.max()), float(np.median(fit))])
        if g % 10 == 0 or g == generations - 1:
            log(f"  gen {g:3d}  best {fit.max():+.2f}  median {np.median(fit):+.2f}")
        if g < generations - 1:
            G, sig = next_generation(rng, G, sig, fit, ev)
    return G, sig, fit, history


def validate(G, idx, X, R, cfg):
    lim = cfg["limits"]
    rets = simulate(G[idx], cfg["evolution"]["hidden"], X, R, cfg["cost_per_side"],
                    cfg["financing_per_hour"], lim["max_gross_leverage"], lim["agent_max_drawdown"])
    s, mdd, tot = metrics(rets)
    return s, mdd, tot
