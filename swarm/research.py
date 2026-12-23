"""Overnight research: several independent evolution 'islands', then one honest final exam.

Data split (oldest -> newest):
  train (~18 monthly folds)  |  validation (45 days)  |  test (last 60 days)
Islands evolve on train only and keep a hall of fame chosen by validation score.
The finalize step scores every hall-of-fame genome ONCE on the test window, which
no island ever saw, and reports those numbers next to buy-and-hold.
"""
import json
import os
import time

import numpy as np
from swarm import clock

from . import evolve, features
from .brain import Book, apply, decide, decode, genome_len, metrics, random_genomes, simulate
from .features import NAMES

TEST_DAYS = 60


def split(T, cfg):
    """Returns (train_blocks, val_blocks, test_slice). Blocks index into X[:test.start]."""
    from .features import WARMUP
    end = T - 1
    te0 = end - cfg.get("test_days", TEST_DAYS) * clock.BPD
    start = max(WARMUP, te0 - (cfg["evolution"]["train_days"] + cfg["evolution"]["validation_days"]) * clock.BPD)
    tr, va = evolve.interleaved_blocks(te0, start, cfg["evolution"]["fold_days"] * clock.BPD)
    return tr, va, slice(te0, end)


def concat(rets, blocks):
    return np.concatenate([rets[a:b] for a, b in blocks], 0)


def block_dd(rets, blocks):
    return np.max([metrics(rets[a:b])[1] for a, b in blocks], 0)


def _args(cfg, max_dd=None):
    lim = cfg["limits"]
    return (cfg["cost_per_side"], cfg["financing_per_hour"], lim["max_gross_leverage"],
            lim["agent_max_drawdown"] if max_dd is None else max_dd)


def val_score(s, d):
    return s - 3.0 * np.maximum(d - 0.10, 0)


# (Xm, Rm): the mirrored market for ALL coins, built once per runner by run.py and memory-mapped,
# so parallel islands don't each rebuild it (that build peaks near 8 GB with 50 coins). Islands
# take their coin columns from it, so mirrored cross-coin signals match the real ones (which are
# also computed over all coins before an island picks its columns).
MIRROR = None


def augmented(X, R, blocks, ts, close, vol, cfg, mir=None):
    """Training arrays: real history, plus (if enabled) the mirrored history appended after it."""
    if not cfg["evolution"].get("mirror_training") or ((close is None or vol is None) and mir is None):
        return X, R, blocks
    T = len(X)
    Xm, Rm = (mir[0][:T], mir[1][:T]) if mir is not None else features.mirror(ts[:T], close[:T], vol[:T], X)
    return Stacked(X, Xm), np.concatenate([R, Rm]), blocks + [(a + T, b + T) for a, b in blocks]


class Stacked:
    """[real history, mirrored history] read as one array without copying either (4 islands share
    one memory-mapped market per runner). Slices must stay inside one half; blocks always do."""
    def __init__(self, X, Xm):
        self.X, self.Xm, self.T = X, Xm, len(X)
        self.shape = (len(X) + len(Xm),) + X.shape[1:]

    def __len__(self):
        return self.shape[0]

    def __getitem__(self, s):
        a, b, _ = s.indices(len(self))
        if a >= self.T:
            return self.Xm[a - self.T:b - self.T]
        assert b <= self.T
        return self.X[a:b]


def compact(X, R, blocks):
    """Concatenate blocks into one short array; each block restarts as a fresh account."""
    Xc = np.concatenate([X[a:b] for a, b in blocks])
    Rc = np.concatenate([R[a:b] for a, b in blocks])
    cb, k = [], 0
    for a, b in blocks:
        cb.append((k, k + b - a))
        k += b - a
    return Xc, Rc, cb


def regimes(R, blocks):
    """Label each block bull / bear / sideways by the equal-weight market move in it."""
    out = []
    for a, b in blocks:
        m = float(np.prod(1 + R[a:b].mean(1)) - 1)
        out.append("bull" if m > 0.08 else "bear" if m < -0.08 else "chop")
    return out


def score_val(G, H, Xv, Rv, vb, cfg):
    rets = simulate(G, H, Xv, Rv, *_args(cfg), resets=[a for a, _ in vb], every=cfg.get("decide_every", 1))
    expo = simulate.last_expo.copy()
    s, _, tot = metrics(rets)
    d = block_dd(rets, vb)
    bs = np.stack([metrics(rets[a:b])[0] for a, b in vb])     # Sharpe in each validation month
    half = max(1, len(vb) // 2)          # earlier vs later validation months
    early = metrics(np.concatenate([rets[a:b] for a, b in vb[:half]]))[0]
    late = metrics(np.concatenate([rets[a:b] for a, b in vb[half:]]))[0] if len(vb) > 1 else early
    score_val.last = dict(frac_pos=(bs > 0).mean(0), worst=bs.min(0), rets=rets, trades=simulate.last_trades.copy(),
                          early=early, late=late, skill=s)
    if cfg["evolution"].get("twin_test", True):      # against the genome's own scrambled-signal twins
        tw = np.mean([simulate(G, H, evolve.scrambled(Xv, len(Xv) * k // 3), Rv, *_args(cfg), resets=[a for a, _ in vb],
                               every=cfg.get("decide_every", 1)) for k in (1, 2)], 0)
        score_val.last["skill"] = evolve.skill(rets, tw)
    return s, d, tot, expo


def val_sets(X, R, va, te_start, ts=None, close=None, vol=None, Xm=None, Rm=None):
    """Validation months as they happened, plus the same months upside down (mirrored prices).
    A genome that only profits from falling (or only rising) markets scores well on one and badly
    on the other, so scoring both forces skill in up AND down markets."""
    sets = [compact(X[:te_start], R[:te_start], va)]
    if Xm is None and close is not None and vol is not None:
        Xm, Rm = features.mirror(ts[:te_start], close[:te_start], vol[:te_start], X[:te_start])
    if Xm is not None:
        sets.append(compact(Xm, Rm, va))
    return sets


def score_both(G, H, sets, cfg):
    """score_val over real and mirrored validation. Sharpe = average of the two, worst month and
    drawdown = worst of the two; score_both.last keeps each side for the both-ways check."""
    out = [score_val(G, H, *vs, cfg) + (dict(score_val.last),) for vs in sets]
    s = np.mean([o[0] for o in out], 0)
    d = np.max([o[1] for o in out], 0)
    worst = np.min([o[4]["worst"] for o in out], 0)
    score_both.last = dict(frac_pos=np.mean([o[4]["frac_pos"] for o in out], 0), worst=worst,
                           s_real=out[0][0], s_mirror=out[-1][0], rets=out[0][4]["rets"],
                           skill=np.mean([o[4]["skill"] for o in out], 0),
                           skill_worst=np.min([o[4]["skill"] for o in out], 0),
                           trades=out[0][4]["trades"], early=out[0][4]["early"], late=out[0][4]["late"])
    return s, d, out[0][2], out[0][3]


def consistent_score(s, d, worst, both=None):
    """Validation score: overall Sharpe, the worst single month and (if given) the weaker of the
    up-market and down-market sides."""
    if both is None:
        return 0.5 * s + 0.5 * worst - 3.0 * np.maximum(d - 0.10, 0)
    return 0.35 * s + 0.35 * worst + 0.3 * both - 3.0 * np.maximum(d - 0.10, 0)


def initial_population(rng, cfg, hall, species="neural", ledger=None, seeds=None):
    """Half the islands start from the all-time hall of fame (plus mutants), half from scratch.
    `seeds` (formula islands): the signal screen's single-signal rules take the last slots."""
    ev = cfg["evolution"]
    P, H = ev["population"], ev["hidden"]
    G = random_genomes(rng, P, H, species=species, ledger=ledger)
    if seeds is not None and len(seeds) and seeds.shape[1] == G.shape[1]:
        k = min(len(seeds), P // 4)
        G[P - k:] = seeds[:k]
    if hall is not None and len(hall) and hall.shape[1] == G.shape[1]:
        n = min(len(hall), P // 2)
        G[:n] = hall[:n]
        m = min(P - n, P // 4)
        G[n:n + m] = hall[rng.integers(0, n, m)] + rng.normal(0, 0.1, (m, G.shape[1]))
    return G, np.full(P, 0.2)


MAJORS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA"]
# Parallel swarms: same data with different seeds/brains, and different data
# (coin universe, decision timeframe, history length, mirrored training on/off).
# Every swarm's genomes are then judged on the same common exam and cross-tested on the others' data.
# "null" islands are controls: they evolve on history scrambled in time (no real signal). Their best
# validation score is what luck alone reaches, and a real genome must beat it to go live.
SWARMS = [
    dict(name="Core 1h", coins="all", every=1, recent=None, islands=["bull", "bear", "chop", "style"]),
    dict(name="Core 1h twin", coins="all", every=1, recent=None, islands=["formula", "style", "all", "bear"],
         wildcard="all"),      # this swarm's "all" island ignores the signal screen and sees every signal
    dict(name="Core 1h triplet", coins="all", every=1, recent=None, islands=["style", "formula", "bull", "null"]),
    dict(name="Bot styles", coins="all", every=1, recent=None, islands=["style", "style", "style", "formula"]),
    dict(name="4h swing", coins="all", every=4, recent=None, islands=["bull", "bear", "chop", "style"]),
    dict(name="4h swing twin", coins="all", every=4, recent=None, islands=["formula", "style", "all", "null"]),
    dict(name="Majors 1h", coins="majors", every=1, recent=None, islands=["bull", "bear", "null", "style"]),
    dict(name="Majors 4h", coins="majors", every=4, recent=None, islands=["formula", "style", "all", "bull"]),
    dict(name="Alts 1h", coins="alts", every=1, recent=None, islands=["bull", "bear", "chop", "style"]),
    dict(name="Alts 4h", coins="alts", every=4, recent=None, islands=["formula", "style", "all", "bear"]),
    dict(name="Recent year 1h", coins="all", every=1, recent=365, islands=["bull", "bear", "chop", "style"]),
    dict(name="Recent year 4h", coins="all", every=4, recent=365, islands=["formula", "style", "all", "null"]),
    dict(name="Recent majors", coins="majors", every=1, recent=365, islands=["style", "formula", "all", "bear"]),
    dict(name="Recent alts", coins="alts", every=1, recent=365, islands=["style", "formula", "all", "bull"]),
    dict(name="No mirror 1h", coins="all", every=1, recent=None, mirror=False, islands=["bull", "bear", "style", "formula"]),
    dict(name="No mirror 4h", coins="all", every=4, recent=None, mirror=False, islands=["all", "chop", "style", "formula"]),
]

# high-frequency lab (5-minute bars, every=3 means a 15-minute decision clock)
HF_SWARMS = [
    dict(name="HF 5m", coins="all", every=1, recent=None, islands=["bull", "bear", "chop", "formula"]),
    dict(name="HF 5m styles", coins="all", every=1, recent=None, islands=["style", "all", "formula", "null"]),
    dict(name="HF 15m", coins="all", every=3, recent=None, islands=["bull", "bear", "chop", "style"]),
    dict(name="HF 15m formulas", coins="all", every=3, recent=None, islands=["formula", "all", "formula", "null"]),
]
if clock.BAR < 3600:
    SWARMS = HF_SWARMS


def coin_cols(coins, products):
    syms = [p.split("-")[0] for p in products]
    if coins == "majors":
        return [i for i, s in enumerate(syms) if s in MAJORS]
    if coins == "alts":
        return [i for i, s in enumerate(syms) if s not in MAJORS]
    return list(range(len(syms)))


def _min_clock(G, every, F):
    """Slow swarms (4h): nobody decides more often than `every` bars; slower is up to evolution."""
    if every <= 1:
        return G
    from .brain import clock_gene, genome_len
    col = G.shape[1] - 1 - (0 if G.shape[1] < 200 else F)      # last behaviour gene (neural: gates follow it)
    G = G.copy()
    G[:, col] = np.maximum(G[:, col], clock_gene(every))
    return G


def island(seed, minutes, X, R, cfg, out_path, log=print, ts=None, close=None, vol=None, hall=None,
           per_regime=2, regime_only=None, force_seed=False, species="neural", ledger=None, lens=None,
           keep=None, seeds=None):
    """`keep`: signal indices that passed the screen (swarm.screen); genomes are restricted to them
    every generation. None = every signal (the wildcard island)."""
    from . import screen, styles
    rng = np.random.default_rng(int(time.time()) % 100000 * 10 + seed)
    lens = lens or SWARMS[0]
    cols = coin_cols(lens["coins"], cfg["products"])
    mir = None
    if MIRROR is not None and MIRROR[0].shape[:2] == X.shape[:2]:
        mir = (MIRROR[0], MIRROR[1]) if len(cols) == X.shape[1] else (MIRROR[0][:, cols], MIRROR[1][:, cols])
    X, R = (X, R) if len(cols) == X.shape[1] else (X[:, cols], R[:, cols])
    close = close[:, cols] if close is not None else None
    vol = vol[:, cols] if vol is not None else None
    cfg = dict(cfg, decide_every=1,            # the clock is a gene now; a slow swarm only sets its minimum
               evolution=dict(cfg["evolution"], mirror_training=lens.get("mirror", True) and cfg["evolution"].get("mirror_training")))
    ev = cfg["evolution"]
    H = ev["hidden"]
    tr, va, te = split(len(X), cfg)
    if lens.get("recent"):
        tr = [b for b in tr if b[0] >= te.start - lens["recent"] * clock.BPD] or tr[-4:]
    null_shift = None
    if regime_only == "null":
        # control island: identical evolution on history whose returns were rotated in time, so
        # no signal can predict anything. Its best validation score is the bar luck alone reaches.
        regime_only = None
        null_shift = int(rng.integers(te.start // 4, 3 * te.start // 4))
        cfg = dict(cfg, evolution=dict(cfg["evolution"], mirror_training=True))
        Xp, Rp, tr_aug = augmented(X[:te.start], null_returns(R, te.start, null_shift)[:te.start], tr, ts, close, vol, cfg, mir)
        if len(Xp) > te.start:
            Rp = Rp.copy()
            Rp[te.start:] = np.roll(Rp[te.start:], null_shift, axis=0)
        vsets = val_sets(X, null_returns(R, te.start, null_shift), va, te.start,
                         *((None, None, None, Xp[te.start:], Rp[te.start:]) if len(Xp) > te.start else (None, None, None)))
    else:
        Xp, Rp, tr_aug = augmented(X[:te.start], R[:te.start], tr, ts, close, vol, cfg, mir)
        vsets = val_sets(X, R, va, te.start, ts, close, vol,
                         *((Xp[te.start:], Rp[te.start:]) if len(Xp) > te.start else (None, None)))
    labels = regimes(Rp, tr_aug)
    by = {r: [b for b, l in zip(tr_aug, labels) if l == r] for r in ("bull", "bear", "chop")}
    if regime_only:   # specialist island: trains on one kind of market only
        by = {regime_only: by[regime_only]} if by[regime_only] else by
        per_regime = 6
    log(f"island {seed}: train blocks by regime " + ", ".join(f"{k} {len(v)}" for k, v in by.items()))
    seeded = hall is not None and (force_seed or seed % 2 == 0)
    G, sig = initial_population(rng, cfg, hall if seeded else None, species, ledger,
                                seeds if species == "formula" else None)
    F = X.shape[-1]
    if species == "style" and ev.get("known_bots", True):
        kb = styles.known_bots()
        G[-len(kb):] = kb
    slow = lambda G: _min_clock(G, lens["every"], F)
    G = slow(screen.restrict(G, keep, F))
    log(f"island {seed}: " + ("every signal (wildcard)" if keep is None else f"{len(keep)} of {F} signals"))
    hall_G, hall_s, hall_meta = [], [], []
    t_end = time.time() + minutes * 60
    gens, curve = 0, []
    while time.time() < t_end:
        for _ in range(10):
            # mini-batch: a fresh regime-balanced sample of months every generation
            pick = []
            for r, bl in by.items():
                if bl:
                    pick += [bl[i] for i in rng.choice(len(bl), min(per_regime, len(bl)), replace=False)]
            Xc, Rc, cb = compact(Xp, Rp, pick)
            sides = [a >= te.start for a, _ in pick]           # True = upside-down (mirrored) month
            fit, _ = evolve.fitness(G, H, Xc, Rc, cfg, cb, sides)
            gens += 1
            last_fit = fit
            G, sig = evolve.next_generation(rng, G, sig, fit, ev, ledger)
            G = slow(screen.restrict(G, keep, F))
        # judge the current population (pre-reproduction ranking approximated by last fitness)
        fit, _ = evolve.fitness(G, H, Xc, Rc, cfg, cb, sides)
        base = evolve.fitness.last_base
        top = np.argsort(-fit)[:16]
        s, d, tot, expo = score_both(G[top], H, vsets, cfg)
        lb = score_both.last
        vs = (consistent_score(np.minimum(s, lb["skill"]), d, lb["worst"],
                               np.minimum(np.minimum(lb["s_real"], lb["s_mirror"]), lb["skill_worst"]))
              - 10 * np.maximum(evolve.MIN_EXPOSURE - expo, 0)
              - GAP_PENALTY * np.maximum(base[top] - s, 0))       # training skill that didn't carry over
        curve.append([gens, float(fit.max()), float(np.median(fit)), float(vs.max())])
        for k, i in enumerate(top):
            if any(np.linalg.norm(G[i] - g) < 0.5 for g in hall_G):
                continue
            hall_G.append(G[i].copy())
            hall_s.append(float(vs[k]))
            hall_meta.append(dict(island=seed, gen=gens, seeded=seeded, swarm=lens["name"], train_fit=float(base[i]),
                                  arm="without" if keep is not None else "with",
                                  kind="null" if null_shift is not None else
                                  (species if species in ("formula", "style") else regime_only or ("crossbred" if force_seed else "all"))))
        if len(hall_G) > 60:
            # `order`, not `keep`: reusing that name made restrict() above shut most signals (Dec 20-22 bug)
            order = np.argsort(-np.array(hall_s))[:40]
            hall_G = [hall_G[i] for i in order]
            hall_s = [hall_s[i] for i in order]
            hall_meta = [hall_meta[i] for i in order]
        if len(curve) % 5 == 1:
            log(f"island {seed} gen {gens}: sample best {fit.max():+.2f} median {np.median(fit):+.2f} | "
                f"val best {vs.max():+.2f} | hall {len(hall_G)}")
    order = np.argsort(-np.array(hall_s))[:40]
    hall_G = [hall_G[i] for i in order]
    hall_meta = [hall_meta[i] for i in order]
    extra = {} if null_shift is None else dict(null_shift=null_shift)
    np.savez_compressed(out_path, G=np.array(hall_G), pop=G, sig=sig, island=seed,
                        meta=json.dumps(hall_meta), curve=json.dumps(curve), swarm=lens["name"], **extra)
    log(f"island {seed} done: {gens} generations, {'NULL (scrambled)' if null_shift is not None else regime_only or 'all'} markets, "
        f"{'seeded' if seeded else 'fresh start'}")


def consensus_returns(Gs, H, X, R, cfg):
    """Swarm consensus: average the live agents' target weights each bar."""
    lim = cfg["limits"]
    net = decode(Gs, H)
    A = R.shape[1]
    b, cb = Book(len(Gs), A), Book(1, A)
    out = []
    for t in range(len(X)):
        tgt = decide(net, X[t], b.pos, lim["max_gross_leverage"], b.mem, age=t)
        apply(b, tgt, R[t], cfg["cost_per_side"], cfg["financing_per_hour"], lim["agent_max_drawdown"])
        tg = tgt[b.alive].mean(0, keepdims=True) if b.alive.any() else np.zeros((1, A))
        r, _ = apply(cb, tg, R[t], cfg["cost_per_side"], cfg["financing_per_hour"], 1.01)
        out.append(r[0])
    return np.array(out)


GAP_PENALTY = 0.2


def _phi(x):
    from math import erf, sqrt
    return 0.5 * (1 + erf(x / sqrt(2)))


def _phi_inv(p):
    """Acklam's inverse-normal approximation (no scipy needed)."""
    import math
    a = [-3.969683028665376e+01, 2.209460984245205e+02, -2.759285104469687e+02, 1.383577518672690e+02, -3.066479806614716e+01, 2.506628277459239e+00]
    b = [-5.447609879822406e+01, 1.615858368580409e+02, -1.556989798598866e+02, 6.680131188771972e+01, -1.328068155288572e+01]
    c = [-7.784894002430293e-03, -3.223964580411365e-01, -2.400758277161838e+00, -2.549732539343734e+00, 4.374664141464968e+00, 2.938163982698783e+00]
    d = [7.784695709041462e-03, 3.224671290700398e-01, 2.445134137142996e+00, 3.754408661907416e+00]
    p = min(max(p, 1e-10), 1 - 1e-10)
    if p < 0.02425:
        q = math.sqrt(-2 * math.log(p))
        return (((((c[0]*q+c[1])*q+c[2])*q+c[3])*q+c[4])*q+c[5]) / ((((d[0]*q+d[1])*q+d[2])*q+d[3])*q+1)
    if p > 1 - 0.02425:
        return -_phi_inv(1 - p)
    q = p - 0.5
    r = q * q
    return (((((a[0]*r+a[1])*r+a[2])*r+a[3])*r+a[4])*r+a[5])*q / (((((b[0]*r+b[1])*r+b[2])*r+b[3])*r+b[4])*r+1)


def deflated_sharpe(rets, n_trials):
    """Bailey & Lopez de Prado deflated Sharpe ratio for each column of hourly returns rets (T, P):
    the probability that the true Sharpe is above zero after accounting for picking the best of
    n_trials candidates, fat tails and skew. Near 1 = robust, near 0 = likely luck.
    The luck bar uses the sampling error of a zero-edge Sharpe (1/T). It used to use the spread of
    Sharpes across all genomes, which mixes in genuinely bad ones and set an unreachable bar."""
    T = len(rets)
    mu, sd = rets.mean(0), rets.std(0) + 1e-12
    sr = mu / sd
    z = (rets - mu) / sd
    skew, kurt = (z ** 3).mean(0), (z ** 4).mean(0)
    g = 0.5772156649
    N = max(int(n_trials), 2)
    sr0 = np.sqrt(1 / max(T - 1, 1)) * ((1 - g) * _phi_inv(1 - 1 / N) + g * _phi_inv(1 - 1 / (N * np.e)))
    den = np.sqrt(np.maximum(1 - skew * sr + (kurt - 1) / 4 * sr ** 2, 1e-6))
    return np.array([_phi(v) for v in (sr - sr0) * np.sqrt(T - 1) / den])


def daily(rets):
    """Hourly (or 5-minute) returns (T, P) -> daily returns (days, P); a partial last day is dropped."""
    n = len(rets) // clock.BPD * clock.BPD
    return rets[:n].reshape(-1, clock.BPD, *rets.shape[1:]).sum(1)


def t_stat(rets):
    """t-statistic of the mean daily return (about 2 = 95% confidence it isn't zero)."""
    d = daily(rets)
    return d.mean(0) / (d.std(0) + 1e-12) * np.sqrt(len(d))


def coin_groups(products):
    """Two disjoint coin groups for the breadth check: majors vs alts, or two halves of the list."""
    ma, al = coin_cols("majors", products), coin_cols("alts", products)
    if len(ma) >= 2 and len(al) >= 2:
        return ma, al
    n = len(products)
    return list(range(0, n, 2)), list(range(1, n, 2))


def reality_check(D, n_boot=1000, block=5, seed=0):
    """White's reality check / Romano-Wolf single-step p-values for many strategies at once.
    D (days, M): daily validation returns of every candidate tried. For each candidate, p = how often
    the BEST of all M candidates does at least as well on data with no real edge (each series
    demeaned, resampled with a stationary block bootstrap). It corrects for having tried M genomes."""
    rng = np.random.default_rng(seed)
    n, M = D.shape
    if n < 10 or M == 0:
        return np.ones(M)
    sd = D.std(0) + 1e-12
    stat = np.sqrt(n) * D.mean(0) / sd
    Z = (D - D.mean(0)) / sd
    mx = np.empty(n_boot)
    for b in range(n_boot):
        idx = np.empty(n, dtype=int)
        i = rng.integers(n)
        for k in range(n):        # stationary bootstrap: blocks of random length, mean `block` days
            if k == 0 or rng.random() < 1.0 / block:
                i = rng.integers(n)
            else:
                i = (i + 1) % n
            idx[k] = i
        mx[b] = (np.sqrt(n) * Z[idx].mean(0)).max()
    return np.array([(mx >= s_).mean() for s_ in stat])


def null_returns(R, te_start, shift):
    """The 'no signal' market: history before the test window rotated in time by `shift` bars, so
    every feature now lines up with the wrong future. Same coins, same volatility, same trends and
    crashes, but nothing a genome sees can predict what comes next."""
    Rn = R.copy()
    Rn[:te_start] = np.roll(R[:te_start], shift, axis=0)
    return Rn


def _score_group(G, meta, X, R, va, te, H, cfg, vsets=None):
    vsets = vsets or [compact(X[:te.start], R[:te.start], va)]
    vs_, vd_, vt_, vexpo = score_both(G, H, vsets, cfg)
    lb = score_both.last
    dsr = deflated_sharpe(lb["rets"], len(G))
    tst = t_stat(lb["rets"])
    # breadth: the same genomes on two separate groups of coins (real validation months)
    ga, gb = coin_groups(cfg["products"]) if X.shape[1] == len(cfg["products"]) else (list(range(0, X.shape[1], 2)), list(range(1, X.shape[1], 2)))
    Xv, Rv, vb = vsets[0]
    sa = metrics(simulate(G, H, Xv[:, ga], Rv[:, ga], *_args(cfg), resets=[a for a, _ in vb], every=cfg.get("decide_every", 1)))[0]
    sb = metrics(simulate(G, H, Xv[:, gb], Rv[:, gb], *_args(cfg), resets=[a for a, _ in vb], every=cfg.get("decide_every", 1)))[0]
    _score_group.daily = daily(lb["rets"])
    rets = simulate(G, H, X[te], R[te], *_args(cfg))
    texpo = simulate.last_expo.copy()
    s, d, tot = metrics(rets)
    mk = R[te].mean(1)
    beta = ((rets - rets.mean(0)) * (mk - mk.mean())[:, None]).mean(0) / max(mk.var(), 1e-12)
    neut = decode(G, H)["neut"]
    for k, m in enumerate(meta):
        m.update(val_sharpe=float(vs_[k]), val_dd=float(vd_[k]), val_ret=float(vt_[k]),
                 train_fit=float(m.get("train_fit", 0.0)),
                 val_frac_pos=float(lb["frac_pos"][k]), val_worst=float(lb["worst"][k]),
                 val_up_side=float(lb["s_real"][k]), val_down_side=float(lb["s_mirror"][k]), dsr=float(dsr[k]),
                 val_skill=float(lb["skill"][k]), val_trades=int(lb["trades"][k]), val_tstat=float(tst[k]), val_early=float(lb["early"][k]),
                 val_late=float(lb["late"][k]), val_coins_a=float(sa[k]), val_coins_b=float(sb[k]),
                 test_sharpe=float(s[k]), test_dd=float(d[k]), test_ret=float(tot[k]), idx=k,
                 beta=float(beta[k]), neut=float(neut[k]), expo=float(texpo[k]), hist_expo=float(vexpo[k]))
        both = min(m["val_up_side"], m["val_down_side"], float(lb["skill_worst"][k])) if len(vsets) > 1 else None
        m["val_score"] = float(consistent_score(min(m["val_sharpe"], m["val_skill"]), m["val_dd"], m["val_worst"], both)
                               - 10 * max(evolve.MIN_EXPOSURE - m["hist_expo"], 0)
                               - (GAP_PENALTY * max(m["train_fit"] - m["val_sharpe"], 0) if m["train_fit"] else 0))
    return sorted(meta, key=lambda m: -m["val_score"])


def _flow_ab(ranked):
    """A/B: genomes from islands that could use the order-flow data vs islands blind to it.
    Test figures cover each arm's 40 best by validation, so neither arm is picked on the test."""
    out = {}
    for lab in ("with", "without"):
        ms = [m for v in ranked.values() for m in v if m.get("arm") == lab and m.get("kind") not in ("null", "crossbred")]
        best = sorted(ms, key=lambda m: -m["val_score"])[:40]
        if ms:
            out[lab] = dict(test_ret=round(float(np.median([m["test_ret"] for m in best])), 4),
                            test_pos=round(float(np.mean([m["test_ret"] > 0 for m in best])), 2),
                            n=len(ms), mean_failed=round(float(np.mean([len(m["failed"]) for m in ms])), 2),
                            beats_null=sum(1 for m in ms if "beats null" not in m["failed"]),
                            passed=sum(1 for m in ms if not m["failed"]),
                            best_val=round(float(max(m["val_score"] for m in ms)), 2))
    return out


def _dedupe(G, meta):
    uniq = []
    for k in range(len(G)):       # drop exact repeats (a hall-of-fame genome can survive in several places)
        if not any(np.abs(G[k] - G[j]).max() < 1e-6 for j in uniq):
            uniq.append(k)
    return G[uniq], [meta[k] for k in uniq]


def cross_test(Gs, top, X, R, te, H, cfg, products):
    """Each swarm's top 3 genomes traded on every swarm's kind of data over the unseen test window."""
    ctx = [("All coins 1h", "all", 1), ("All coins 4h", "all", 4), ("Majors 1h", "majors", 1), ("Alts 1h", "alts", 1)]
    if clock.BAR < 3600:
        ctx = [("5m", "all", 1), ("15m", "all", 3), ("30m", "all", 6), ("1h", "all", 12)]
    rows = []
    for sw in SWARMS:
        ms = [m for m in top if m.get("swarm") == sw["name"]][:3]
        if not ms:
            continue
        vals = []
        for _, coins, every in ctx:
            c = coin_cols(coins, products)
            r = [metrics(simulate(Gs[m["species"]][[m["idx"]]], H, X[te][:, c], R[te][:, c], *_args(cfg), every=every)[:, 0])[2]
                 for m in ms]
            vals.append(float(np.mean(r)))
        rows.append(dict(swarm=sw["name"], native=f"{sw['coins']} " + (f"{sw['every'] * clock.BAR // 60}m" if clock.BAR < 3600 else f"{sw['every']}h") + (" recent" if sw.get("recent") else ""),
                         vals=vals, n=len(ms), best_val=float(ms[0]["val_score"])))
    return dict(cols=[c[0] for c in ctx], rows=rows)


def finalize(files, X, R, ts, cfg, products, prior_hall=None, prior_formulas=None, prior_styles=None,
             close=None, vol=None):
    from . import formula, styles
    H = cfg["evolution"]["hidden"]
    tr, va, te = split(len(X), cfg)
    vsets = val_sets(X, R, va, te.start, ts, close, vol)
    sp_of = lambda g: "formula" if g.shape[1] == formula.LEN else "style" if g.shape[1] == styles.LEN else "neural"
    groups = {"neural": ([], []), "formula": ([], []), "style": ([], [])}
    pops, curves, kinds, swarms, nulls = [], {}, {}, {}, []
    for f in files:
        z = np.load(f, allow_pickle=False)
        if z["G"].ndim != 2:
            continue
        if "null_shift" in z.files:          # control island: evolved on scrambled history
            from .brain import migrate
            Gn = migrate(z["G"], H) if len(z["G"]) else None
            if Gn is not None and Gn.shape[1] == genome_len(H):
                nulls.append((Gn, int(z["null_shift"]), str(z["swarm"])))
            k = int(z["island"])
            curves[k] = json.loads(str(z["curve"]))
            kinds[k] = "null"
            swarms[k] = str(z["swarm"])
            continue
        from .brain import migrate
        Gz = migrate(z["G"], H) if len(z["G"]) else z["G"]      # islands that ran on the previous layout
        if Gz is None:
            continue
        sp = sp_of(Gz)
        mm = json.loads(str(z["meta"]))
        if len(Gz) and Gz.shape[1] in (formula.LEN, styles.LEN, genome_len(H)):
            groups[sp][0].append(Gz)
            groups[sp][1].extend(mm)
        pz = migrate(z["pop"], H)
        if sp == "neural" and pz is not None and pz.shape[1] == genome_len(H):
            pops.append(pz)
        k = int(z["island"])
        curves[k] = json.loads(str(z["curve"]))
        kinds[k] = mm[0].get("kind", sp) if mm else sp
        swarms[k] = str(z["swarm"]) if "swarm" in z.files else (mm[0].get("swarm", "Core 1h") if mm else "Core 1h")
    for sp, prior in (("neural", prior_hall), ("formula", prior_formulas), ("style", prior_styles)):
        if prior is not None and len(prior):
            groups[sp][0].append(prior)
            groups[sp][1].extend(dict(island=-1, gen=0, seeded=True, kind="past best", swarm="Past best")
                                 for _ in range(len(prior)))
    if not groups["neural"][0]:          # every neural island failed: score random brains as a baseline
        groups["neural"][0].append(random_genomes(np.random.default_rng(0), 16, H))
        groups["neural"][1].extend(dict(island=-3, gen=0, seeded=False, kind="all", swarm="Random baseline")
                                   for _ in range(16))
    Gs, ranked, teams, dailies = {}, {}, {}, []
    for sp, (gl, ml) in groups.items():
        if not gl:
            continue
        Gx, mx = _dedupe(np.vstack(gl), ml)
        for m in mx:
            m["species"] = sp
        Gs[sp] = Gx
        ranked[sp] = _score_group(Gx, mx, X, R, va, te, H, cfg, vsets)
        dailies.append((ranked[sp], _score_group.daily))
    # multiple-testing correction across EVERY genome scored this batch, all species together
    if dailies:
        D = np.concatenate([d for _, d in dailies], 1)
        p = reality_check(D)
        k0 = 0
        for ms, d in dailies:
            for m in ms:
                m["rc_p"] = float(p[k0 + m["idx"]])
            k0 += d.shape[1]
    # null benchmark: the best validation score evolution reached on scrambled history
    null_scores = []
    if nulls:
        Xm, Rm = features.mirror(ts[:te.start], close[:te.start], vol[:te.start], X[:te.start]) \
            if close is not None and vol is not None else (None, None)
        for Gn, shift, swn in nulls:
            Rn = null_returns(R, te.start, shift)
            vn = [compact(X[:te.start], Rn[:te.start], va)]
            if Xm is not None:
                vn.append(compact(Xm, np.roll(Rm, shift, axis=0), va))
            mn = _score_group(Gn, [dict(island=-2, swarm=swn) for _ in range(len(Gn))], X, Rn, va, te, H, cfg, vn)
            null_scores.append(dict(swarm=swn, best=float(mn[0]["val_score"]), sharpe=float(mn[0]["val_sharpe"]),
                                    tstat=float(mn[0]["val_tstat"]), rc_p=None))
    null_bar = max((n["best"] for n in null_scores), default=None)
    gate = cfg["deploy_gate"]
    checks = {
        "val Sharpe": lambda m: m["val_sharpe"] >= gate["min_val_sharpe"],
        "val drawdown": lambda m: m["val_dd"] <= gate["max_val_drawdown"],
        "exposure": lambda m: m["hist_expo"] >= evolve.MIN_EXPOSURE,
        "reads the market": lambda m: m["val_skill"] >= gate.get("min_skill", 0.3),
        "months won": lambda m: m["val_frac_pos"] >= 0.6,
        "up and down markets": lambda m: min(m["val_up_side"], m["val_down_side"]) > 0,
        "deflated Sharpe": lambda m: m["dsr"] >= gate.get("min_deflated_sharpe", 0.8),
        "enough trades": lambda m: m["val_trades"] >= gate.get("min_val_trades", 30),
        "t-stat": lambda m: m["val_tstat"] >= gate.get("min_tstat", 2.0),
        "both coin groups": lambda m: m["val_coins_a"] > 0 and m["val_coins_b"] > 0,
        "early and late": lambda m: m["val_early"] > 0 and m["val_late"] > 0,
        "reality check": lambda m: m.get("rc_p", 1.0) <= gate.get("max_reality_p", 0.10),
        "beats null": lambda m: null_bar is None or m["val_score"] > null_bar,
    }
    for ms in ranked.values():
        for m in ms:
            m["failed"] = [k for k, f in checks.items() if not f(m)]
    ok = lambda m: not m["failed"]
    for sp in ranked:
        teams[sp] = ([m for m in ranked[sp] if ok(m)] or ranked[sp])[:5]
    G, meta = Gs["neural"], [m for m in ranked["neural"]]
    by_val = ranked["neural"]
    everyone = sorted([m for v in ranked.values() for m in v], key=lambda m: -m["val_score"])
    passed = [m for m in everyone if ok(m)]
    team = (passed or everyone)[:5]
    cons = _mixed_consensus(Gs, team, H, X[te], R[te], cfg)
    bench = {f"Buy & hold, all {R.shape[1]} equal weight": R[te].mean(1), "Buy & hold, BTC": R[te][:, 0]}
    gates = decode(G[[m["idx"] for m in by_val[:10]]], H)["gate"].mean(0)
    sig_rank = sorted(zip(NAMES, gates.tolist()), key=lambda x: -x[1])
    out = dict(G=G, Gs=Gs, meta=meta, by_val=by_val, everyone=everyone, passed=passed, team=team, cons=cons,
               bench=bench, sig_rank=sig_rank, pops=pops, curves=curves, kinds=kinds, swarms=swarms,
               windows=(tr, va, te), ts=ts, val_bench=metrics(concat(R[:te.start].mean(1), va)),
               species_cons={sp: _mixed_consensus(Gs, t, H, X[te], R[te], cfg) for sp, t in teams.items()},
               cross=cross_test(Gs, everyone, X, R, te, H, cfg, products),
               news_impact=_news_impact(ts, X, R, te),
               router=regime_router(Gs, teams, X, R, va, H, cfg),
               null=dict(runs=null_scores, bar=null_bar),
               luck={k: sum(1 for ms in ranked.values() for m in ms if not f(m)) for k, f in checks.items()},
               n_scored=sum(len(ms) for ms in ranked.values()),
               flow_ab=_flow_ab(ranked))
    if "formula" in Gs:
        fby = ranked["formula"]
        for m in fby:
            m["rule"] = formula.describe(Gs["formula"][m["idx"]], NAMES)
        out.update(GF=Gs["formula"], f_by_val=fby, f_cons=out["species_cons"]["formula"])
    if "style" in Gs:
        sby = ranked["style"]
        for m in sby:
            m["rule"] = styles.describe(Gs["style"][m["idx"]])
        out.update(GS=Gs["style"], s_by_val=sby, s_cons=out["species_cons"]["style"])
    return out


def _news_impact(ts, X, R, te):
    from . import alt
    k = NAMES.index(alt.NAMES[0])
    return alt.event_study(ts[:te.start], R[:te.start], X[:te.start, :, k:k + len(alt.NAMES)])


def market_regime(R, t, days=30):
    """Causal regime at bar t from the equal-weight market's last 30 days (same thresholds as the
    training labels): bull (> +8%), bear (< -8%) or chop."""
    w = R[max(0, t - days * clock.BPD):t].mean(1)
    m = float(np.prod(1 + w) - 1) if len(w) else 0.0
    return "bull" if m > 0.08 else "bear" if m < -0.08 else "chop"


def regime_router(Gs, teams, X, R, va, H, cfg):
    """Which species to trust in which regime: each species' team is scored on the validation
    months of each regime; live consensus then weights agents of a species by its (positive)
    validation Sharpe in the regime the market is in now. Equal weights where nothing is known."""
    labels = regimes(R, va)
    table = {}
    for sp, team in teams.items():
        idx = [m["idx"] for m in team]
        table[sp] = {}
        for reg in ("bull", "bear", "chop"):
            bl = [b for b, l in zip(va, labels) if l == reg]
            if not bl or not idx:
                continue
            Xc, Rc, cb = compact(X, R, bl)
            rets = simulate(Gs[sp][idx], H, Xc, Rc, *_args(cfg), resets=[a for a, _ in cb])
            table[sp][reg] = float(np.mean(metrics(rets.mean(1))[0]))
    return table


def _mixed_consensus(Gs, team, H, X, R, cfg):
    """Consensus of a team that may mix species: average the members' target weights each bar."""
    lim = cfg["limits"]
    from .brain import risk_arrays
    SIG, R24 = risk_arrays(R)
    A = R.shape[1]
    parts = []
    for sp in {m["species"] for m in team}:
        idx = [m["idx"] for m in team if m["species"] == sp]
        parts.append((decode(Gs[sp][idx], H), Book(len(idx), A)))
    cb = Book(1, A)
    out = []
    for t in range(len(X)):
        tg = []
        for net, b in parts:
            tgt = decide(net, X[t], b.pos, lim["max_gross_leverage"], b.mem, (1 - b.eq / b.peak, SIG[t], R24[t]), age=t)
            apply(b, tgt, R[t], cfg["cost_per_side"], cfg["financing_per_hour"], lim["agent_max_drawdown"])
            tg.append(tgt[b.alive])
        tg = np.vstack(tg)
        r, _ = apply(cb, tg.mean(0, keepdims=True) if len(tg) else np.zeros((1, A)), R[t],
                     cfg["cost_per_side"], cfg["financing_per_hour"], 1.01)
        out.append(r[0])
    return np.array(out)
