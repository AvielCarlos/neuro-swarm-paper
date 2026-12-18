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
from .brain import Book, apply, decide, decode, genome_len, metrics, random_genomes, simulate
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
    rets = simulate(G, H, Xv, Rv, *_args(cfg), resets=[a for a, _ in vb], every=cfg.get("decide_every", 1))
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


MAJORS = ["BTC", "ETH", "SOL", "XRP", "DOGE", "ADA"]
# Parallel swarms: same data with different seeds/brains, and different data
# (coin universe, decision timeframe, history length, mirrored training on/off).
# Every swarm's genomes are then judged on the same common exam and cross-tested on the others' data.
SWARMS = [
    dict(name="Core 1h", coins="all", every=1, recent=None, islands=["bull", "bear", "chop", "style"]),
    dict(name="Core 1h twin", coins="all", every=1, recent=None, islands=["formula", "style", "all", "bear"]),
    dict(name="Core 1h triplet", coins="all", every=1, recent=None, islands=["style", "formula", "bull", "chop"]),
    dict(name="Bot styles", coins="all", every=1, recent=None, islands=["style", "style", "style", "formula"]),
    dict(name="4h swing", coins="all", every=4, recent=None, islands=["bull", "bear", "chop", "style"]),
    dict(name="4h swing twin", coins="all", every=4, recent=None, islands=["formula", "style", "all", "chop"]),
    dict(name="Majors 1h", coins="majors", every=1, recent=None, islands=["bull", "bear", "chop", "style"]),
    dict(name="Majors 4h", coins="majors", every=4, recent=None, islands=["formula", "style", "all", "bull"]),
    dict(name="Alts 1h", coins="alts", every=1, recent=None, islands=["bull", "bear", "chop", "style"]),
    dict(name="Alts 4h", coins="alts", every=4, recent=None, islands=["formula", "style", "all", "bear"]),
    dict(name="Recent year 1h", coins="all", every=1, recent=365, islands=["bull", "bear", "chop", "style"]),
    dict(name="Recent year 4h", coins="all", every=4, recent=365, islands=["formula", "style", "all", "chop"]),
    dict(name="Recent majors", coins="majors", every=1, recent=365, islands=["style", "formula", "all", "bear"]),
    dict(name="Recent alts", coins="alts", every=1, recent=365, islands=["style", "formula", "all", "bull"]),
    dict(name="No mirror 1h", coins="all", every=1, recent=None, mirror=False, islands=["bull", "bear", "style", "formula"]),
    dict(name="No mirror 4h", coins="all", every=4, recent=None, mirror=False, islands=["all", "chop", "style", "formula"]),
]


def coin_cols(coins, products):
    syms = [p.split("-")[0] for p in products]
    if coins == "majors":
        return [i for i, s in enumerate(syms) if s in MAJORS]
    if coins == "alts":
        return [i for i, s in enumerate(syms) if s not in MAJORS]
    return list(range(len(syms)))


def island(seed, minutes, X, R, cfg, out_path, log=print, ts=None, close=None, vol=None, hall=None,
           per_regime=2, regime_only=None, force_seed=False, species="neural", ledger=None, lens=None):
    rng = np.random.default_rng(int(time.time()) % 100000 * 10 + seed)
    lens = lens or SWARMS[0]
    cols = coin_cols(lens["coins"], cfg["products"])
    X, R = X[:, cols], R[:, cols]
    close = close[:, cols] if close is not None else None
    vol = vol[:, cols] if vol is not None else None
    cfg = dict(cfg, decide_every=lens["every"],
               evolution=dict(cfg["evolution"], mirror_training=lens.get("mirror", True) and cfg["evolution"].get("mirror_training")))
    ev = cfg["evolution"]
    H = ev["hidden"]
    tr, va, te = split(len(X), cfg)
    if lens.get("recent"):
        tr = [b for b in tr if b[0] >= te.start - lens["recent"] * 24] or tr[-4:]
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
            hall_meta.append(dict(island=seed, gen=gens, seeded=seeded, swarm=lens["name"],
                                  kind=(species if species in ("formula", "style") else regime_only or ("crossbred" if force_seed else "all"))))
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
                        meta=json.dumps(hall_meta), curve=json.dumps(curve), swarm=lens["name"])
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


def cross_test(Gs, top, X, R, te, H, cfg, products):
    """Each swarm's top 3 genomes traded on every swarm's kind of data over the unseen test window."""
    ctx = [("All coins 1h", "all", 1), ("All coins 4h", "all", 4), ("Majors 1h", "majors", 1), ("Alts 1h", "alts", 1)]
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
        rows.append(dict(swarm=sw["name"], native=f"{sw['coins']} {sw['every']}h" + (" recent" if sw.get("recent") else ""),
                         vals=vals, n=len(ms), best_val=float(ms[0]["val_score"])))
    return dict(cols=[c[0] for c in ctx], rows=rows)


def finalize(files, X, R, ts, cfg, products, prior_hall=None, prior_formulas=None, prior_styles=None):
    from . import formula, styles
    H = cfg["evolution"]["hidden"]
    tr, va, te = split(len(X), cfg)
    sp_of = lambda g: "formula" if g.shape[1] == formula.LEN else "style" if g.shape[1] == styles.LEN else "neural"
    groups = {"neural": ([], []), "formula": ([], []), "style": ([], [])}
    pops, curves, kinds, swarms = [], {}, {}, {}
    for f in files:
        z = np.load(f, allow_pickle=False)
        if z["G"].ndim != 2:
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
    gate = cfg["deploy_gate"]
    ok = lambda m: (m["val_sharpe"] >= gate["min_val_sharpe"] and m["val_dd"] <= gate["max_val_drawdown"]
                    and m["hist_expo"] >= evolve.MIN_EXPOSURE and m["val_frac_pos"] >= 0.6)
    Gs, ranked, teams = {}, {}, {}
    for sp, (gl, ml) in groups.items():
        if not gl:
            continue
        Gx, mx = _dedupe(np.vstack(gl), ml)
        for m in mx:
            m["species"] = sp
        Gs[sp] = Gx
        ranked[sp] = _score_group(Gx, mx, X, R, va, te, H, cfg)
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
               cross=cross_test(Gs, everyone, X, R, te, H, cfg, products))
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
            tgt = decide(net, X[t], b.pos, lim["max_gross_leverage"], b.mem, (1 - b.eq / b.peak, SIG[t], R24[t]))
            apply(b, tgt, R[t], cfg["cost_per_side"], cfg["financing_per_hour"], lim["agent_max_drawdown"])
            tg.append(tgt[b.alive])
        tg = np.vstack(tg)
        r, _ = apply(cb, tg.mean(0, keepdims=True) if len(tg) else np.zeros((1, A)), R[t],
                     cfg["cost_per_side"], cfg["financing_per_hour"], 1.01)
        out.append(r[0])
    return np.array(out)
