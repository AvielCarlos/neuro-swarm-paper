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

from . import evolve, features
from .brain import Book, apply, decide, decode, metrics, random_genomes, simulate
from .features import NAMES

TEST_DAYS = 60


def split(T, cfg):
    """Returns (train_blocks, val_blocks, test_slice). Blocks index into X[:test.start]."""
    from .features import WARMUP
    end = T - 1
    te0 = end - cfg.get("test_days", TEST_DAYS) * 24
    start = max(WARMUP, te0 - (cfg["evolution"]["train_days"] + cfg["evolution"]["validation_days"]) * 24)
    tr, va = evolve.interleaved_blocks(te0, start, cfg["evolution"]["fold_days"] * 24)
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


def augmented(X, R, blocks, ts, close, vol, cfg):
    """Training arrays: real history, plus (if enabled) the mirrored history appended after it."""
    if not cfg["evolution"].get("mirror_training") or close is None or vol is None:
        return X, R, blocks
    T = len(X)
    Xm, Rm = features.mirror(ts[:T], close[:T], vol[:T], X)
    return np.concatenate([X, Xm]), np.concatenate([R, Rm]), blocks + [(a + T, b + T) for a, b in blocks]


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
    rets = simulate(G, H, Xv, Rv, *_args(cfg), resets=[a for a, _ in vb])
    expo = simulate.last_expo.copy()
    s, _, tot = metrics(rets)
    d = block_dd(rets, vb)
    bs = np.stack([metrics(rets[a:b])[0] for a, b in vb])     # Sharpe in each validation month
    score_val.last = dict(frac_pos=(bs > 0).mean(0), worst=bs.min(0))
    return s, d, tot, expo


def consistent_score(s, d, worst):
    """Validation score: overall Sharpe and the worst single month count equally."""
    return 0.5 * s + 0.5 * worst - 3.0 * np.maximum(d - 0.10, 0)


def initial_population(rng, cfg, hall, species="neural", ledger=None):
    """Half the islands start from the all-time hall of fame (plus mutants), half from scratch."""
    ev = cfg["evolution"]
    P, H = ev["population"], ev["hidden"]
    G = random_genomes(rng, P, H, species=species, ledger=ledger)
    if hall is not None and len(hall) and hall.shape[1] == G.shape[1]:
        n = min(len(hall), P // 2)
        G[:n] = hall[:n]
        m = min(P - n, P // 4)
        G[n:n + m] = hall[rng.integers(0, n, m)] + rng.normal(0, 0.1, (m, G.shape[1]))
    return G, np.full(P, 0.2)


def island(seed, minutes, X, R, cfg, out_path, log=print, ts=None, close=None, vol=None, hall=None,
           per_regime=2, regime_only=None, force_seed=False, species="neural", ledger=None):
    rng = np.random.default_rng(int(time.time()) % 100000 * 10 + seed)
    ev = cfg["evolution"]
    H = ev["hidden"]
    tr, va, te = split(len(X), cfg)
    Xp, Rp, tr_aug = augmented(X[:te.start], R[:te.start], tr, ts, close, vol, cfg)
    labels = regimes(Rp, tr_aug)
    by = {r: [b for b, l in zip(tr_aug, labels) if l == r] for r in ("bull", "bear", "chop")}
    if regime_only:   # specialist island: trains on one kind of market only
        by = {regime_only: by[regime_only]} if by[regime_only] else by
        per_regime = 6
    log(f"island {seed}: train blocks by regime " + ", ".join(f"{k} {len(v)}" for k, v in by.items()))
    Xv, Rv, vb = compact(X[:te.start], R[:te.start], va)
    seeded = hall is not None and (force_seed or seed % 2 == 0)
    G, sig = initial_population(rng, cfg, hall if seeded else None, species, ledger)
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
            fit, _ = evolve.fitness(G, H, Xc, Rc, cfg, cb)
            gens += 1
            last_fit = fit
            G, sig = evolve.next_generation(rng, G, sig, fit, ev, ledger)
        # judge the current population (pre-reproduction ranking approximated by last fitness)
        fit, _ = evolve.fitness(G, H, Xc, Rc, cfg, cb)
        top = np.argsort(-fit)[:16]
        s, d, tot, expo = score_val(G[top], H, Xv, Rv, vb, cfg)
        vs = consistent_score(s, d, score_val.last["worst"]) - 10 * np.maximum(evolve.MIN_EXPOSURE - expo, 0)
        curve.append([gens, float(fit.max()), float(np.median(fit)), float(vs.max())])
        for k, i in enumerate(top):
            if any(np.linalg.norm(G[i] - g) < 0.5 for g in hall_G):
                continue
            hall_G.append(G[i].copy())
            hall_s.append(float(vs[k]))
            hall_meta.append(dict(island=seed, gen=gens, seeded=seeded, kind=("formula" if species == "formula" else regime_only or ("crossbred" if force_seed else "all"))))
        if len(hall_G) > 60:
            keep = np.argsort(-np.array(hall_s))[:40]
            hall_G = [hall_G[i] for i in keep]
            hall_s = [hall_s[i] for i in keep]
            hall_meta = [hall_meta[i] for i in keep]
        if len(curve) % 5 == 1:
            log(f"island {seed} gen {gens}: sample best {fit.max():+.2f} median {np.median(fit):+.2f} | "
                f"val best {vs.max():+.2f} | hall {len(hall_G)}")
    keep = np.argsort(-np.array(hall_s))[:40]
    hall_G = [hall_G[i] for i in keep]
    hall_meta = [hall_meta[i] for i in keep]
    np.savez_compressed(out_path, G=np.array(hall_G), pop=G, sig=sig, island=seed,
                        meta=json.dumps(hall_meta), curve=json.dumps(curve))
    log(f"island {seed} done: {gens} generations, {regime_only or 'all'} markets, "
        f"{'seeded' if seeded else 'fresh start'}")


def consensus_returns(Gs, H, X, R, cfg):
    """Swarm consensus: average the live agents' target weights each bar."""
    lim = cfg["limits"]
    net = decode(Gs, H)
    A = R.shape[1]
    b, cb = Book(len(Gs), A), Book(1, A)
    out = []
    for t in range(len(X)):
        tgt = decide(net, X[t], b.pos, lim["max_gross_leverage"], b.mem)
        apply(b, tgt, R[t], cfg["cost_per_side"], cfg["financing_per_hour"], lim["agent_max_drawdown"])
        tg = tgt[b.alive].mean(0, keepdims=True) if b.alive.any() else np.zeros((1, A))
        r, _ = apply(cb, tg, R[t], cfg["cost_per_side"], cfg["financing_per_hour"], 1.01)
        out.append(r[0])
    return np.array(out)


def _score_group(G, meta, X, R, va, te, H, cfg):
    Xv, Rv, vb = compact(X[:te.start], R[:te.start], va)
    vs_, vd_, vt_, vexpo = score_val(G, H, Xv, Rv, vb, cfg)
    vfp, vw = score_val.last["frac_pos"], score_val.last["worst"]
    rets = simulate(G, H, X[te], R[te], *_args(cfg))
    texpo = simulate.last_expo.copy()
    s, d, tot = metrics(rets)
    mk = R[te].mean(1)
    beta = ((rets - rets.mean(0)) * (mk - mk.mean())[:, None]).mean(0) / max(mk.var(), 1e-12)
    neut = decode(G, H)["neut"]
    for k, m in enumerate(meta):
        m.update(val_sharpe=float(vs_[k]), val_dd=float(vd_[k]), val_ret=float(vt_[k]), train_fit=0.0,
                 val_frac_pos=float(vfp[k]), val_worst=float(vw[k]),
                 test_sharpe=float(s[k]), test_dd=float(d[k]), test_ret=float(tot[k]), idx=k,
                 beta=float(beta[k]), neut=float(neut[k]), expo=float(texpo[k]), hist_expo=float(vexpo[k]))
        m["val_score"] = float(consistent_score(m["val_sharpe"], m["val_dd"], m["val_worst"])
                               - 10 * max(evolve.MIN_EXPOSURE - m["hist_expo"], 0))
    return sorted(meta, key=lambda m: -m["val_score"])


def _dedupe(G, meta):
    uniq = []
    for k in range(len(G)):       # drop exact repeats (a hall-of-fame genome can survive in several places)
        if not any(np.abs(G[k] - G[j]).max() < 1e-6 for j in uniq):
            uniq.append(k)
    return G[uniq], [meta[k] for k in uniq]


def finalize(files, X, R, ts, cfg, products, prior_hall=None, prior_formulas=None):
    from . import formula
    H = cfg["evolution"]["hidden"]
    tr, va, te = split(len(X), cfg)
    groups = {"neural": ([], []), "formula": ([], [])}
    pops, curves, kinds = [], {}, {}
    for f in files:
        z = np.load(f, allow_pickle=False)
        sp = "formula" if z["G"].ndim == 2 and z["G"].shape[1] == formula.LEN else "neural"
        if len(z["G"]):
            groups[sp][0].append(z["G"])
            groups[sp][1].extend(json.loads(str(z["meta"])))
        if sp == "neural":
            pops.append(z["pop"])
        curves[int(z["island"])] = json.loads(str(z["curve"]))
        mm = json.loads(str(z["meta"]))
        kinds[int(z["island"])] = mm[0].get("kind", sp) if mm else sp
    for sp, prior in (("neural", prior_hall), ("formula", prior_formulas)):
        if prior is not None and len(prior):
            groups[sp][0].append(prior)
            groups[sp][1].extend(dict(island=-1, gen=0, seeded=True, kind="past best") for _ in range(len(prior)))
    G, meta = _dedupe(np.vstack(groups["neural"][0]), groups["neural"][1])
    by_val = _score_group(G, meta, X, R, va, te, H, cfg)
    gate = cfg["deploy_gate"]
    ok = lambda m: (m["val_sharpe"] >= gate["min_val_sharpe"] and m["val_dd"] <= gate["max_val_drawdown"]
                    and m["hist_expo"] >= evolve.MIN_EXPOSURE and m["val_frac_pos"] >= 0.6)
    passed = [m for m in by_val if ok(m)]
    team = (passed or by_val)[:5]
    cons = consensus_returns(G[[m["idx"] for m in team]], H, X[te], R[te], cfg)
    bench = {f"Buy & hold, all {R.shape[1]} equal weight": R[te].mean(1), "Buy & hold, BTC": R[te][:, 0]}
    gates = decode(G[[m["idx"] for m in by_val[:10]]], H)["gate"].mean(0)
    sig_rank = sorted(zip(NAMES, gates.tolist()), key=lambda x: -x[1])
    out = dict(G=G, meta=meta, by_val=by_val, passed=passed, team=team, cons=cons, bench=bench,
               sig_rank=sig_rank, pops=pops, curves=curves, kinds=kinds, windows=(tr, va, te), ts=ts,
               val_bench=metrics(concat(R[:te.start].mean(1), va)))
    if groups["formula"][0]:
        GF, mf = _dedupe(np.vstack(groups["formula"][0]), groups["formula"][1])
        fby = _score_group(GF, mf, X, R, va, te, H, cfg)
        fteam = ([m for m in fby if ok(m)] or fby)[:5]
        for m in fby:
            m["rule"] = formula.describe(GF[m["idx"]], NAMES)
        out.update(GF=GF, f_by_val=fby, f_cons=consensus_returns(GF[[m["idx"] for m in fteam]], H, X[te], R[te], cfg))
    return out
