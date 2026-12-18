"""Past-year walk-forward replay: the honest way to get a year of track record today.

For each of the last 12 months: evolve using ONLY data before that month (specialist
islands + a crossbred island, no hall of fame from later runs), pick the team by
validation, trade that month on paper, then move on. Stitch the 12 traded months into
one equity curve vs buy-and-hold. The forward cross-test also trades every month's
champion team on all LATER months, showing how quickly an edge decays.
"""
import json
import os
import time

import numpy as np

from . import research
from .brain import metrics

MONTH = 30 * 24


def fold_end(T, m, n_folds=12):
    """Index (exclusive of the final no-return bar) where fold m's traded month ends."""
    end = T - 1
    return end - (n_folds - 1 - m) * MONTH


def run_fold(m, minutes, X, R, ts, close, vol, cfg, out_dir, log=print, procs=4):
    import multiprocessing as mp
    e = fold_end(len(X), m)
    cut = e + 1                               # arrays end right after the fold month
    c2 = dict(cfg)
    c2["test_days"] = 30
    Xm, Rm = X[:cut], R[:cut].copy()
    Rm[-1] = 0
    os.makedirs(out_dir, exist_ok=True)
    spec = minutes * 0.75
    kinds = ["bull", "bear", "chop", None]
    jobs = []
    for j in range(procs):
        f = os.path.join(out_dir, f"fold{m}_island{j}.npz")
        pr = mp.Process(target=research.island, args=(m * 10 + j, spec, Xm, Rm, c2, f),
                        kwargs=dict(log=log, ts=ts[:cut], close=close[:cut], vol=vol[:cut],
                                    regime_only=kinds[j % 4]))
        pr.start()
        jobs.append((pr, f))
    for pr, _ in jobs:
        pr.join()
    files = [f for _, f in jobs if os.path.exists(f)]
    halls = [np.load(f)["G"][:16] for f in files]
    fx = os.path.join(out_dir, f"fold{m}_island{procs}.npz")
    research.island(m * 10 + procs, minutes - spec, Xm, Rm, c2, fx, log=log, ts=ts[:cut],
                    close=close[:cut], vol=vol[:cut], hall=np.vstack(halls), force_seed=True)
    files.append(fx)
    res = research.finalize(files, Xm, Rm, ts[:cut], c2, cfg["products"])
    tr, va, te = res["windows"]
    team = res["G"][[t["idx"] for t in res["team"]]]
    out = dict(m=m, start=int(ts[te.start]), end=int(ts[min(te.stop, len(ts) - 1)]),
               cons=res["cons"].tolist(), bh=Rm[te].mean(1).tolist(),
               passed=len(res["passed"]), team_val=[t["val_score"] for t in res["team"]])
    with open(os.path.join(out_dir, f"fold{m}.json"), "w") as fh:
        json.dump(out, fh)
    np.save(os.path.join(out_dir, f"fold{m}_team.npy"), team)
    s, d, t = metrics(res["cons"])
    log(f"fold {m}: {time.strftime('%Y-%m-%d', time.gmtime(out['start']))} swarm {t:+.1%} (DD {d:.1%}) "
        f"vs buy&hold {metrics(np.array(out['bh']))[2]:+.1%}")


def stitch(in_dir, X, R, ts, cfg, docs, log=print):
    folds = []
    for m in range(12):
        f = os.path.join(in_dir, f"fold{m}.json")
        if os.path.exists(f):
            with open(f) as fh:
                folds.append(json.load(fh))
    if not folds:
        log("no folds found")
        return
    cons = np.concatenate([np.array(f["cons"]) for f in folds])
    bh = np.concatenate([np.array(f["bh"]) for f in folds])
    btc_parts = []
    for f in folds:
        a = int(np.searchsorted(ts, f["start"]))
        btc_parts.append(R[a:a + len(f["cons"]), 0])
    btc = np.concatenate(btc_parts)
    H = cfg["evolution"]["hidden"]
    # forward cross-test: each month's team traded on every later month
    grid = np.full((len(folds), len(folds)), np.nan)
    for i, fi in enumerate(folds):
        tf = os.path.join(in_dir, f"fold{fi['m']}_team.npy")
        if not os.path.exists(tf):
            continue
        team = np.load(tf)
        for j, fj in enumerate(folds):
            if j < i:
                continue
            a = int(np.searchsorted(ts, fj["start"]))
            b = a + len(fj["cons"])
            r = research.consensus_returns(team, H, X[a:b], R[a:b], cfg)
            grid[i, j] = metrics(r)[2]
    md = ["# Past-year walk-forward replay", "",
          "Each month was traded by a swarm evolved only on data before that month "
          "(4 regime specialists + 1 crossbred island, validation-picked top 5, 0.2% costs). "
          "Nothing from a later month leaked in. This is the closest thing to a year of live paper trading.", "",
          "| Strategy | 12-month return | Sharpe | Max drawdown |", "|---|---:|---:|---:|"]
    for name, r in [("**Swarm (walk-forward)**", cons), (f"Buy & hold, all {R.shape[1]} coins", bh), ("Buy & hold, BTC", btc)]:
        s, d, t = metrics(r)
        md.append(f"| {name} | {t:+.1%} | {s:.2f} | {d:.1%} |")
    md += ["", "## Month by month", "", "| Month | Swarm | Buy & hold | Genomes passing gate |", "|---|---:|---:|---:|"]
    wins = 0
    for f in folds:
        sw, bb = metrics(np.array(f["cons"]))[2], metrics(np.array(f["bh"]))[2]
        wins += sw > bb
        md.append(f"| {time.strftime('%b %Y', time.gmtime(f['start']))} | {sw:+.1%} | {bb:+.1%} | {f['passed']} |")
    md += ["", f"Swarm beat buy-and-hold in {wins} of {len(folds)} months.", "",
           "## Forward cross-test (row = month the team was born, column = month traded)", "",
           "Shows whether an evolved team keeps working in later months or decays.", "",
           "| Born \\ Traded | " + " | ".join(time.strftime('%b', time.gmtime(f['start'])) for f in folds) + " |",
           "|---|" + "---:|" * len(folds)]
    for i, f in enumerate(folds):
        row = " | ".join("" if np.isnan(grid[i, j]) else f"{grid[i, j]:+.0%}" for j in range(len(folds)))
        md.append(f"| {time.strftime('%b', time.gmtime(f['start']))} | {row} |")
    with open(os.path.join(docs, "replay.md"), "w") as fh:
        fh.write("\n".join(md) + "\n")
    # equity chart
    from .report import svg, C_SWARM, C_BH, C_BTC
    t0 = folds[0]["start"]
    tt = [t0 + 3600 * k for k in range(len(cons))]
    eq = lambda r: (10000 * np.cumprod(1 + r)).tolist()
    chart = svg([("Swarm", C_SWARM, 2.5, list(zip(tt, eq(cons)))),
                 ("Buy & hold", C_BH, 2, list(zip(tt, eq(bh)))),
                 ("BTC only", C_BTC, 2, list(zip(tt, eq(btc))))])
    with open(os.path.join(docs, "replay.svg"), "w") as fh:
        fh.write(chart)
    log("\n".join(md[:12]))
