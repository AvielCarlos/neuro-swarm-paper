"""Neuroevolution with walk-forward scoring.

Fitness is risk-adjusted, never raw PnL: per 30-day fold we take Sharpe minus a
drawdown penalty, then blend the mean with the WORST fold so a genome has to work
in every regime, not just one lucky month. Validation uses a later window that
evolution never sees; the real out-of-sample test is the live paper run after deploy.
"""
import numpy as np
from swarm import clock

from .brain import decode, genome_len, metrics, random_genomes, simulate

FOLD_DD_FREE = 0.10   # drawdown tolerated before penalty
FOLD_DD_PENALTY = 3.0
PARSIMONY = 0.15
EMBARGO = 72 if clock.BAR >= 3600 else 144   # bars purged between training and validation blocks
MIN_EXPOSURE = 0.3   # genomes must actually take risk: near-flat books score noise Sharpes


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


def block_scores(rets, blocks):
    S = []
    for a, b in blocks:
        s, mdd, _ = metrics(rets[a:b])
        S.append(s - FOLD_DD_PENALTY * np.maximum(mdd - FOLD_DD_FREE, 0))
    S = np.stack(S)
    k = max(1, len(S) // 4)
    return 0.5 * S.mean(0) + 0.5 * np.sort(S, 0)[:k].mean(0)


def interleaved_blocks(T, start, block, every=3):
    """Cut [start, T) into blocks; every `every`-th block is validation, the rest train.
    Validation then spans bull, bear and chop regimes instead of one recent stretch."""
    tr, va = [], []
    k = 0
    for a in range(start, T - block // 2, block):
        b = min(a + block, T)
        (va if k % every == every - 1 else tr).append((a, b))
        k += 1
    # purge + embargo: training blocks lose EMBARGO hours on any edge that touches a validation
    # block, so slow features (30-day lookbacks) and positions can't carry information across
    vs = {a for a, _ in va} | {b for _, b in va}
    tr = [(a + (EMBARGO if a in vs else 0), b - (EMBARGO if b in vs else 0)) for a, b in tr]
    return [(a, b) for a, b in tr if b - a > EMBARGO], va


ROBUST_W = dict(tstat=0.25, trades=1.0, coins=1.0, months=1.0, sides=0.5)
MIN_BETS_PER_MONTH = 5


def robustness(rets, blocks, trades, coin_pnl, sides=None):
    """The deploy gate's luck checks, as soft fitness terms, so evolution aims at robust wins:
    returns clearly above zero (daily t-stat), enough separate bets to judge, profit spread over
    many coins (not one lucky coin), most months positive, and earning in both real and
    upside-down markets. Returns a (P,) bonus/penalty in Sharpe-like units."""
    w = ROBUST_W
    r = np.concatenate([rets[a:b] for a, b in blocks])
    n = len(r) // clock.BPD * clock.BPD
    d = r[:n].reshape(-1, clock.BPD, r.shape[1]).sum(1)
    t = d.mean(0) / (d.std(0) + 1e-12) * np.sqrt(len(d))
    months = sum(b - a for a, b in blocks) / (30 * clock.BPD)
    need = MIN_BETS_PER_MONTH * max(months, 1)
    bets = np.minimum(trades / need, 1.0)
    pos_coins = (coin_pnl > 0).mean(1)                       # share of coins that made money
    bs = np.stack([r_.sum(0) for r_ in (rets[a:b] for a, b in blocks)])
    frac_pos = (bs > 0).mean(0)
    bonus = (w["tstat"] * np.clip(t, -4, 4) - w["trades"] * (1 - bets)
             + w["coins"] * (pos_coins - 0.5) + w["months"] * (frac_pos - 0.5))
    if sides is not None and any(sides) and not all(sides):
        up = [blk for blk, m in zip(blocks, sides) if not m]
        dn = [blk for blk, m in zip(blocks, sides) if m]
        su = metrics(np.concatenate([rets[a:b] for a, b in up]))[0]
        sd = metrics(np.concatenate([rets[a:b] for a, b in dn]))[0]
        bonus = bonus + w["sides"] * np.clip(np.minimum(su, sd), -4, 4)   # the weaker direction counts
    return bonus


def scrambled(X, shift):
    """The same signals from another time: X rolled by `shift` bars, with today's coin listings kept
    (coins not listed then read as "no signal", 1e-9, because all-zero means untradable)."""
    Xs = np.roll(np.asarray(X), shift, axis=0)
    now, then = np.asarray(X).any(-1), Xs.any(-1)
    Xs[~now] = 0
    Xs[now & ~then] = 1e-9
    return Xs


def skill(rets, twin):
    """(P,) yearly Sharpe-like measure of what the signals added: return above the genome's own
    scrambled-signal twin, per unit of the genome's risk. The twin has the same habits (bias,
    leverage, stops, costs), so always-long, always-short and lucky risk settings score zero."""
    ex = rets - twin
    return ex.mean(0) / np.maximum(np.maximum(ex.std(0), rets.std(0)), 1e-9) * np.sqrt(clock.BPY)


def fitness(G, H, X, R, cfg, blocks=None, sides=None):
    lim = cfg["limits"]
    resets = [a for a, _ in blocks] + [b for _, b in blocks] if blocks else ()
    rets = simulate(G, H, X, R, cfg["cost_per_side"], cfg["financing_per_hour"],
                    lim["max_gross_leverage"], lim["agent_max_drawdown"], resets, cfg.get("decide_every", 1))
    if blocks:
        fit = block_scores(rets, blocks)
        fitness.last_base = fit.copy()                 # plain Sharpe-style score (for the train/val gap)
        if cfg["evolution"].get("twin_test", True):    # paid only for what reading the market adds
            shift = int(np.random.default_rng().integers(len(X) // 6, 5 * len(X) // 6 + 1))
            expo, ntr, cp = simulate.last_expo.copy(), simulate.last_trades.copy(), simulate.last_coin_pnl.copy()
            twin = simulate(G, H, scrambled(X, shift), R, cfg["cost_per_side"], cfg["financing_per_hour"],
                            lim["max_gross_leverage"], lim["agent_max_drawdown"], resets, cfg.get("decide_every", 1))
            simulate.last_expo, simulate.last_trades, simulate.last_coin_pnl = expo, ntr, cp
            S = np.stack([skill(rets[a:b], twin[a:b]) for a, b in blocks])
            q = max(1, len(S) // 4)
            fit = np.minimum(fit, 0.5 * S.mean(0) + 0.5 * np.sort(S, 0)[:q].mean(0))
        if cfg["evolution"].get("robust_fitness", True):
            fit = fit + robustness(rets, blocks, simulate.last_trades, simulate.last_coin_pnl, sides)
        mask = np.zeros(len(rets), bool)
        for a, b in blocks:
            mask[a:b] = True
        active = (np.abs(rets[mask]) > 0).mean(0)
    else:
        fit = fold_scores(rets, cfg["evolution"]["fold_days"] * clock.BPD)
        fitness.last_base = fit.copy()
        active = (np.abs(rets) > 0).mean(0)
    fit = np.where(active < 0.05, np.minimum(fit, 0.0), fit)  # do-nothing genomes can't win
    net = decode(G, H)
    if "gate" in net:
        fit = fit - PARSIMONY * net["gate"].mean(1)               # prefer agents using fewer signals
    fit = fit - 3 * np.maximum(MIN_EXPOSURE - simulate.last_expo, 0)
    fit = fit - crowding(fit, rets)
    return fit, rets


def crowding(fit, rets, thresh=0.97, penalty=1.0):
    """Behaviour diversity: a genome whose hour-by-hour P&L is a near copy of a fitter
    genome's is penalised, so the swarm keeps exploring different strategies."""
    order = np.argsort(-fit)
    r = rets[:, order]
    sd = r.std(0)
    z = (r - r.mean(0)) / np.where(sd > 0, sd, 1)
    C = (z.T @ z) / len(r)
    pen = np.zeros(len(fit))
    kept = []
    for k in range(len(order)):
        if sd[k] == 0:
            continue
        if kept and C[k, kept].max() > thresh:
            pen[order[k]] = penalty
        else:
            kept.append(k)
    return pen


def next_generation(rng, G, sig, fit, ev, ledger=None):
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
    from . import formula, styles
    species = "formula" if L == formula.LEN else "style" if L == styles.LEN else "neural"
    newG.append(random_genomes(rng, ev["immigrants"], ev["hidden"], species=species, ledger=ledger))
    newS.append(np.full(ev["immigrants"], 0.2))
    return np.vstack(newG), np.concatenate(newS)


def run(G, sig, X, R, cfg, generations, rng, log=print, blocks=None):
    ev = cfg["evolution"]
    H = ev["hidden"]
    if G is None:
        G = random_genomes(rng, ev["population"], H)
        sig = np.full(ev["population"], 0.2)
    assert G.shape[1] == genome_len(H)
    history = []
    for g in range(generations):
        fit, rets = fitness(G, H, X, R, cfg, blocks)
        history.append([float(fit.max()), float(np.median(fit))])
        if g % 10 == 0 or g == generations - 1:
            log(f"  gen {g:3d}  best {fit.max():+.2f}  median {np.median(fit):+.2f}")
        if g < generations - 1:
            G, sig = next_generation(rng, G, sig, fit, ev)
    run.last_rets = rets
    return G, sig, fit, history


def validate(G, idx, X, R, cfg):
    lim = cfg["limits"]
    rets = simulate(G[idx], cfg["evolution"]["hidden"], X, R, cfg["cost_per_side"],
                    cfg["financing_per_hour"], lim["max_gross_leverage"], lim["agent_max_drawdown"])
    s, mdd, tot = metrics(rets)
    return s, mdd, tot
