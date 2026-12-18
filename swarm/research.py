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

from . import evolve
from .brain import Book, apply, decide, decode, metrics, simulate
from .features import NAMES

TEST_DAYS = 60


def split(T, cfg):
    """Returns (train_blocks, val_blocks, test_slice). Blocks index into X[:test.start]."""
    from .features import WARMUP
    end = T - 1
    te0 = end - TEST_DAYS * 24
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


def island(seed, minutes, X, R, cfg, out_path, log=print):
    rng = np.random.default_rng(1000 + seed)
    ev = cfg["evolution"]
    H = ev["hidden"]
    tr, va, te = split(len(X), cfg)
    Xp, Rp = X[:te.start], R[:te.start]
    G, sig = None, None
    hall_G, hall_s, hall_meta = [], [], []
    t_end = time.time() + minutes * 60
    gens, epoch, curve = 0, 0, []
    while time.time() < t_end:
        G, sig, fit, hist = evolve.run(G, sig, Xp, Rp, cfg, 25, rng, log=lambda *a: None, blocks=tr)
        rets_all = evolve.run.last_rets
        gens += 25
        epoch += 1
        top = np.argsort(-fit)[:16]
        s, _, tot = metrics(concat(rets_all[:, top], va))
        d = block_dd(rets_all[:, top], va)
        vs = val_score(s, d)
        curve.append([gens, float(fit.max()), float(np.median(fit)), float(vs.max())])
        for k, i in enumerate(top):
            if any(np.linalg.norm(G[i] - g) < 0.5 for g in hall_G):
                continue
            hall_G.append(G[i].copy())
            hall_s.append(float(vs[k]))
            hall_meta.append(dict(island=seed, gen=gens, train_fit=float(fit[i]), val_sharpe=float(s[k]),
                                  val_dd=float(d[k]), val_ret=float(tot[k])))
        if len(hall_G) > 40:
            keep = np.argsort(-np.array(hall_s))[:30]
            hall_G = [hall_G[i] for i in keep]
            hall_s = [hall_s[i] for i in keep]
            hall_meta = [hall_meta[i] for i in keep]
        log(f"island {seed} gen {gens}: train best {fit.max():+.2f} median {np.median(fit):+.2f} | "
            f"val best {vs.max():+.2f} | hall {len(hall_G)}")
    keep = np.argsort(-np.array(hall_s))[:30]
    hall_G = [hall_G[i] for i in keep]
    hall_meta = [hall_meta[i] for i in keep]
    np.savez_compressed(out_path, G=np.array(hall_G), pop=G, sig=sig, island=seed,
                        meta=json.dumps(hall_meta), curve=json.dumps(curve))
    log(f"island {seed} done: {gens} generations")


def consensus_returns(Gs, H, X, R, cfg):
    """Swarm consensus: average the live agents' target weights each bar."""
    lim = cfg["limits"]
    net = decode(Gs, H)
    A = R.shape[1]
    b, cb = Book(len(Gs), A), Book(1, A)
    out = []
    for t in range(len(X)):
        tgt = decide(net, X[t], b.pos, lim["max_gross_leverage"])
        apply(b, tgt, R[t], cfg["cost_per_side"], cfg["financing_per_hour"], lim["agent_max_drawdown"])
        tg = tgt[b.alive].mean(0, keepdims=True) if b.alive.any() else np.zeros((1, A))
        r, _ = apply(cb, tg, R[t], cfg["cost_per_side"], cfg["financing_per_hour"], 1.01)
        out.append(r[0])
    return np.array(out)


def finalize(files, X, R, ts, cfg, products):
    H = cfg["evolution"]["hidden"]
    tr, va, te = split(len(X), cfg)
    Gs, meta, pops, curves = [], [], [], {}
    for f in files:
        z = np.load(f, allow_pickle=False)
        if len(z["G"]):
            Gs.append(z["G"])
            meta += json.loads(str(z["meta"]))
        pops.append(z["pop"])
        curves[int(z["island"])] = json.loads(str(z["curve"]))
    G = np.vstack(Gs)
    resets = [a for a, _ in va] + [b for _, b in va]
    simulate(G, H, X[:te.start], R[:te.start], *_args(cfg), resets=resets)
    vexpo = simulate.last_expo.copy()
    rets = simulate(G, H, X[te], R[te], *_args(cfg))
    texpo = simulate.last_expo.copy()
    s, d, tot = metrics(rets)
    mk = R[te].mean(1)
    beta = ((rets - rets.mean(0)) * (mk - mk.mean())[:, None]).mean(0) / mk.var()
    neut = decode(G, H)["neut"]
    for k, m in enumerate(meta):
        m.update(test_sharpe=float(s[k]), test_dd=float(d[k]), test_ret=float(tot[k]), idx=k,
                 beta=float(beta[k]), neut=float(neut[k]), expo=float(texpo[k]), hist_expo=float(vexpo[k]))
        m["val_score"] = float(val_score(m["val_sharpe"], m["val_dd"]))
    by_val = sorted(meta, key=lambda m: -m["val_score"])
    gate = cfg["deploy_gate"]
    passed = [m for m in by_val if m["val_sharpe"] >= gate["min_val_sharpe"] and m["val_dd"] <= gate["max_val_drawdown"]
              and m["hist_expo"] >= evolve.MIN_EXPOSURE]
    team = (passed or by_val)[:5]
    cons = consensus_returns(G[[m["idx"] for m in team]], H, X[te], R[te], cfg)
    bench = {"Buy & hold, all 10 equal weight": R[te].mean(1), "Buy & hold, BTC": R[te][:, 0]}
    gates = decode(G[[m["idx"] for m in by_val[:10]]], H)["gate"].mean(0)
    sig_rank = sorted(zip(NAMES, gates.tolist()), key=lambda x: -x[1])
    return dict(G=G, meta=meta, by_val=by_val, passed=passed, team=team, cons=cons, bench=bench,
                sig_rank=sig_rank, pops=pops, curves=curves, windows=(tr, va, te), ts=ts,
                val_bench=metrics(concat(R[:te.start].mean(1), va)))
