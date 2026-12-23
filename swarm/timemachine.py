"""Time machine: 20 honest forward tests across 5 years, run in parallel in a few hours.

The normal research batches all grade themselves on the same last 60 days, so they can only learn
about one kind of market. Here fold m stands at a past date, evolves all three species using ONLY
data before it, and its candidates then trade the hours that came next, unseen. Twenty start dates,
90 days apart, give 20 separate unseen quarters (bull, bear and sideways).

Nothing is seeded from the hall of fame, ledger or bench: those hold knowledge from later years.
The control is each candidate's own twin: same genome, same prices and costs, but signals from
another part of the quarter. A candidate that can't beat its twin isn't reading the market. (Random
genomes were the first control and a bad one: they overtrade and simply bleed fees.)
The stitch step answers, over all folds:
  - does the evolved swarm make money, and does it beat holding the coins and its own twins?
  - does the practice (validation) score predict unseen results?
  - does a good live record predict the next months? (the Learner's whole premise)
  - what would the Learner have done over five years?
PAPER ONLY. Known flattery: the coin list is today's survivors, and the signals were chosen by
people who had already seen these years.
"""
import json
import os
import time

import numpy as np

from . import evolve, forward, research
from .brain import metrics, random_genomes, simulate

FOLDS = 20
DAYS = 90
TOP = 20                      # candidates kept per species
KINDS = [("neural", None), ("neural", "chop"), ("formula", None), ("style", None)]
SPECIES = forward.SPECIES


def window(T, m, folds=FOLDS):
    """(first bar, end bar) of fold m's unseen quarter."""
    end = T - 1 - (folds - 1 - m) * DAYS * 24
    return end - DAYS * 24, end


def run_fold(m, minutes, X, R, ts, close, vol, cfg, out_dir, log=print, folds=FOLDS):
    import multiprocessing as mp
    a, e = window(len(X), m, folds)
    cut = e + 1
    c2 = dict(cfg, test_days=DAYS, evolution=dict(cfg["evolution"], known_bots=False))   # those were picked with hindsight
    Xm, Rm = X[:cut], np.array(R[:cut])
    Rm[-1] = 0
    full_mirror = research.MIRROR
    if full_mirror is not None:
        research.MIRROR = tuple(z[:cut] for z in full_mirror)
    os.makedirs(out_dir, exist_ok=True)
    kw = dict(log=log, ts=ts[:cut], close=close[:cut], vol=vol[:cut])
    f = lambda j: os.path.join(out_dir, f"tm{m}_island{j}.npz")
    spec, jobs = minutes * 0.75, []
    for j, (sp, reg) in enumerate(KINDS):
        pr = mp.Process(target=research.island, args=(m * 10 + j, spec, Xm, Rm, c2, f(j)),
                        kwargs=dict(kw, species=sp, regime_only=reg))
        pr.start()
        jobs.append(pr)
    for pr in jobs:
        pr.join()
    files = [f(j) for j in range(len(KINDS)) if os.path.exists(f(j))]
    if len(files) < len(KINDS):
        raise SystemExit(f"fold {m}: only {len(files)} of {len(KINDS)} islands finished")
    halls = [np.load(f(j))["G"][:16] for j, (sp, _) in enumerate(KINDS) if sp == "neural"]
    research.island(m * 10 + 9, minutes - spec, Xm, Rm, c2, f(9), hall=np.vstack(halls), force_seed=True, **kw)
    res = research.finalize(files + [f(9)], Xm, Rm, ts[:cut], c2, cfg["products"], close=close[:cut], vol=vol[:cut])
    te = res["windows"][2]
    assert (te.start, te.stop) == (a, e)
    # every candidate keeps trading from its birth to today, like on the live bench
    H, rng = cfg["evolution"]["hidden"], np.random.default_rng(m)
    out = {}
    for sp in SPECIES:
        ms = [q for q in res["everyone"] if q["species"] == sp][:TOP]
        out[f"r_{sp}"] = research.daily(simulate(res["Gs"][sp][[q["idx"] for q in ms]], H, X[a:-1], R[a:-1], *research._args(cfg)))
        out[f"v_{sp}"] = np.array([q["val_score"] for q in ms])
        out[f"G_{sp}"] = res["Gs"][sp][[q["idx"] for q in ms]]
        Gt = res["Gs"][sp][[q["idx"] for q in ms]]
        out[f"r_twin_{sp}"] = np.mean([research.daily(simulate(Gt, H, evolve.scrambled(X[a:e], (e - a) * k // 6), R[a:e], *research._args(cfg)))
                                       for k in range(1, 6)], 0)
        out[f"r_random_{sp}"] = research.daily(simulate(random_genomes(rng, TOP, H, species=sp), H, X[a:e], R[a:e], *research._args(cfg)))
    allm = res["everyone"]
    np.savez_compressed(os.path.join(out_dir, f"timemachine_{m}.npz"), m=m, start=int(ts[a]), folds=folds,
                        team=research.daily(res["cons"]), market=research.daily(R[a:e].mean(1)), btc=research.daily(R[a:e, 0]),
                        all_val=np.array([q["val_score"] for q in allm]), all_test=np.array([q["test_sharpe"] for q in allm]),
                        all_species=np.array([q["species"] for q in allm]), passed=len(res["passed"]), **out)
    research.MIRROR = full_mirror
    log(f"fold {m} from {time.strftime('%Y-%m-%d', time.gmtime(int(ts[a])))}: top-5 team {metrics(res['cons'])[2]:+.1%} vs market "
        f"{np.prod(1 + R[a:e].mean(1)) - 1:+.1%}, {len(res['passed'])} passed the luck filter")


def evidence(d):
    """Same shrunk t-statistic as forward.live_evidence, for a (days, P) block of daily returns."""
    n = len(d)
    if n < 3:
        return np.zeros(d.shape[1])
    d = d[-forward.HIST_DAYS:]
    k = len(d)
    return np.clip(d.mean(0) / np.maximum(d.std(0, ddof=1), 0.002) * np.sqrt(k), -4, 4) * k / (k + forward.TRUST_DAYS)


def rank_corr(a, b):
    if len(a) < 5 or np.std(a) < 1e-12 or np.std(b) < 1e-12:
        return np.nan
    r = lambda x: np.argsort(np.argsort(x)).astype(float)
    return float(np.corrcoef(r(a), r(b))[0, 1])


def alive(r, d):
    """(P,) still trading at day d: an account frozen by its drawdown limit returns exactly 0 after."""
    return np.ones(r.shape[1], bool) if d < 5 else (np.abs(r[d - 5:d]) > 0).any(0)


def learner(folds, learn=True):
    """Five years of the live bench: each quarter adds its candidates, the worst live records make
    room, and weights use only days already traded. learn=False = same bench, equal votes."""
    q = forward.BENCH // len(SPECIES)
    n_days = len(folds[0]["market"]) * len(folds)
    bench, out = [], []                       # bench rows: (birth day, species, returns column)
    for day in range(n_days):
        i, k = divmod(day, DAYS)
        ev = lambda b: float(evidence(b[2][:day - b[0]][:, None])[0])
        bench = [b for b in bench if alive(b[2][:, None], day - b[0])[0]]
        if k == 0:
            for sp in SPECIES:
                new = [(day, sp, folds[i][f"r_{sp}"][:, j]) for j in range(folds[i][f"r_{sp}"].shape[1])]
                old = sorted([b for b in bench if b[1] == sp], key=ev, reverse=True)[:q - len(new)]
                bench = [b for b in bench if b[1] != sp] + old + new
        if not bench:
            out.append(0.0)
            continue
        cnt = {sp: sum(b[1] == sp for b in bench) for sp in SPECIES}
        w = np.array([(np.exp(ev(b)) if learn else 1.0) / cnt[b[1]] for b in bench])
        out.append(float((w / w.sum()) @ np.array([b[2][day - b[0]] for b in bench])))
    return np.array(out)


def _stats(d):
    eq = np.cumprod(1 + d)
    dd = float((1 - eq / np.maximum.accumulate(np.r_[1.0, eq])[1:]).max())
    return dict(ret=float(eq[-1] - 1), sharpe=float(d.mean() / (d.std() + 1e-12) * np.sqrt(365)), dd=dd,
                t=float(d.mean() / (d.std() + 1e-12) * np.sqrt(len(d))))


def _over_folds(x):
    """Mean of a per-fold number and its t-stat across folds (each fold = one independent test)."""
    x = np.array([v for v in x if np.isfinite(v)])
    return (float(x.mean()), float(x.mean() / (x.std(ddof=1) + 1e-12) * np.sqrt(len(x))), len(x)) if len(x) > 2 else (float("nan"), 0.0, len(x))


def stitch(in_dir, docs, log=print):
    fs = []
    for m in range(FOLDS):
        f = os.path.join(in_dir, f"timemachine_{m}.npz")
        if os.path.exists(f):
            fs.append(dict(np.load(f)))
    if len(fs) < 3:
        raise SystemExit(f"only {len(fs)} folds found")
    n = len(fs[0]["market"])
    whole = [int(f["m"]) for f in fs] == list(range(int(fs[0]["m"]), int(fs[0]["m"]) + len(fs)))
    cat = lambda fn: np.concatenate([fn(f) for f in fs])
    rows = {"**Evolved swarm (top 5 by practice score)**": cat(lambda f: f["team"])}
    if whole:                                 # these carry candidates across quarters, so no gaps allowed
        rows["**Learner (weights from live results only)**"] = learner(fs)
        rows["Same bench, equal votes (no learning)"] = learner(fs, learn=False)
    for sp in SPECIES:
        rows[f"Evolved {sp}, all {TOP} averaged"] = cat(lambda f: f[f"r_{sp}"][:n].mean(1))
    twins = all("r_twin_neural" in f for f in fs)
    if twins:
        rows["Same agents, scrambled signals (control)"] = cat(lambda f: np.mean([f[f"r_twin_{sp}"].mean(1) for sp in SPECIES], 0))
    rows["Random genomes (never evolved)"] = cat(lambda f: np.mean([f[f"r_random_{sp}"].mean(1) for sp in SPECIES], 0))
    rows["Hold all coins equally"] = cat(lambda f: f["market"])
    rows["Hold BTC"] = cat(lambda f: f["btc"])
    st = {k: _stats(v) for k, v in rows.items()}
    quarter = lambda r: [float(np.prod(1 + r[i * n:(i + 1) * n]) - 1) for i in range(len(fs))]
    qs = {k: quarter(v) for k, v in rows.items()}
    mk = qs["Hold all coins equally"]
    kind = ["up" if x > 0.15 else "down" if x < -0.15 else "flat" for x in mk]
    day = lambda t: time.strftime("%b %Y", time.gmtime(int(t)))
    md = ["# Time machine: honest forward tests across five years", "",
          f"{len(fs)} separate {DAYS}-day tests, {day(fs[0]['start'])} to now. Each swarm evolved only on data from before its test, "
          "then traded the next quarter unseen, after costs. No knowledge from later years was carried back. "
          "It still flatters a little: the coins are today's survivors, and people chose the signals after seeing these years.", "",
          "| Strategy | Total return | Sharpe | Max drawdown | t-stat | Quarters positive |", "|---|---:|---:|---:|---:|---:|"]
    for k, s in st.items():
        md.append(f"| {k} | {s['ret']:+.1%} | {s['sharpe']:.2f} | {s['dd']:.1%} | {s['t']:.1f} | {sum(x > 0 for x in qs[k])} of {len(fs)} |")
    md += ["", "A t-stat of 2 or more is the usual bar for \"probably not luck\".", "", "## By kind of market", "",
           "Average quarter return. Up = coins gained over 15% that quarter, down = lost over 15%.", "",
           "| Strategy | " + " | ".join(f"{g} ({kind.count(g)})" for g in ("up", "flat", "down")) + " |", "|---|---:|---:|---:|"]
    for k in rows:
        md.append(f"| {k} | " + " | ".join(f"{np.mean([x for x, g in zip(qs[k], kind) if g == gg]):+.1%}" if gg in kind else "-"
                                             for gg in ("up", "flat", "down")) + " |")
    # what predicts what
    pred = {"Practice score -> unseen quarter, all genomes": [rank_corr(f["all_val"], f["all_test"]) for f in fs]}
    for sp in SPECIES:
        pred[f"Practice score -> unseen quarter, {sp}"] = [rank_corr(f["all_val"][f["all_species"] == sp], f["all_test"][f["all_species"] == sp]) for f in fs]
    pool = lambda f, a, b: np.concatenate([f[f"r_{sp}"][a:b] for sp in SPECIES], 1)
    for a, b in ((30, 60), (45, 45), (90, 90)):
        v = []
        for f in fs:
            if len(f["r_neural"]) >= a + b:
                past, nxt = pool(f, 0, a), pool(f, a, a + b)
                ok = (np.abs(nxt[:5]) > 0).any(0)
                v.append(rank_corr(evidence(past)[ok], nxt.mean(0)[ok]))
        pred[f"First {a} live days -> next {b} days"] = v
    corr = {k: _over_folds(v) for k, v in pred.items()}
    md += ["", "## What predicts what", "",
           "Rank correlation inside each test, averaged over tests: 0 = useless, 1 = perfect. "
           "The t-stat is across tests.", "", "| Predictor | Correlation | t-stat | Tests |", "|---|---:|---:|---:|"]
    md += [f"| {k} | {c:+.2f} | {t:.1f} | {k_} |" for k, (c, t, k_) in corr.items()]
    edge = [a - b for a, b in zip(*(np.array([np.mean([f[p + sp][:n].mean() for sp in SPECIES]) for f in fs])
                                    for p in ("r_", "r_twin_" if twins else "r_random_")))]
    ec, et, _ = _over_folds(edge)
    md += ["", f"**What reading the market added:** {ec * 365:+.1%} a year over the same agents with scrambled signals, "
           f"t-stat {et:.1f} across {len(fs)} tests. This is the plainest test of whether evolution learned anything."
           if twins else "",
           "", "## Quarter by quarter", "", "| Start | " + " | ".join(k.replace("*", "") for k in rows) + " |", "|---|" + "---:|" * len(rows)]
    for i, f in enumerate(fs):
        md.append(f"| {time.strftime('%d %b %Y', time.gmtime(int(f['start'])))} | " + " | ".join(f"{qs[k][i]:+.0%}" for k in rows) + " |")
    with open(os.path.join(docs, "timemachine.md"), "w") as fh:
        fh.write("\n".join(md) + "\n")
    with open(os.path.join(docs, "timemachine.json"), "w") as fh:
        json.dump(dict(stats=st, quarters=qs, market_kind=kind, predictors=corr, evolved_minus_control=[ec * 365, et],
                       starts=[int(f["start"]) for f in fs], passed=[int(f["passed"]) for f in fs]), fh)
    log("\n".join(md[:60]))
