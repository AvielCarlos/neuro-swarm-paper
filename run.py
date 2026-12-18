"""Entry point.  PAPER TRADING ONLY: there is no broker, key or order code in this repo.

  python run.py step              fetch new candles, step live agents, evolve daily, redraw dashboard
  python run.py backtest          one-off honesty test on history (writes docs/backtest.md)
  python run.py step --synthetic  offline test on made-up data (writes to ./_synthetic)
"""
import json
import os
import sys
import time

import numpy as np

from swarm import data, evolve, features, live, report

ROOT = os.path.dirname(os.path.abspath(__file__))


def log(*a):
    print(*a, flush=True)


def load_cfg():
    with open(os.path.join(ROOT, "config.json")) as f:
        return json.load(f)


def paths(synthetic):
    base = os.path.join(ROOT, "_synthetic") if synthetic else ROOT
    p = {k: os.path.join(base, v) for k, v in
         dict(data="data", state="state", docs="docs", kill="KILL_SWITCH").items()}
    for k in ("data", "state", "docs"):
        os.makedirs(p[k], exist_ok=True)
    return p


def market(cfg, p, synthetic, upto=None):
    if synthetic:
        ts, close, vol = data.synthetic(seed=1)
        if upto is not None:
            k = np.searchsorted(ts, upto, side="right")
            ts, close, vol = ts[:k], close[:k], vol[:k]
    else:
        added = data.update(p["data"], cfg["products"], cfg["backfill_days"])
        log("new candles:", added)
        ts, close, vol = data.aligned(p["data"], cfg["products"])
    X = features.build(ts, close, vol)
    R = features.next_returns(close)
    return ts, close, X, R


def load_state(p):
    f = os.path.join(p["state"], "swarm.json")
    if os.path.exists(f):
        with open(f) as fh:
            return json.load(fh)
    return {"last_ts": 0, "last_evolve_ts": 0, "generations": 0, "start_ts": None,
            "agents": [], "consensus": None, "events": [], "evolutions": [], "next_id": 1}


def save_state(p, state, G, sig):
    state["events"] = state["events"][-300:]
    tmp = os.path.join(p["state"], "swarm.json.tmp")
    with open(tmp, "w") as fh:
        json.dump(state, fh, separators=(",", ":"))
    os.replace(tmp, os.path.join(p["state"], "swarm.json"))
    if G is not None:
        np.savez_compressed(os.path.join(p["state"], "population.npz"), G=G, sig=sig)


def load_pop(p):
    f = os.path.join(p["state"], "population.npz")
    if os.path.exists(f):
        z = np.load(f)
        return z["G"], z["sig"]
    return None, None


def windows(T, cfg):
    ev = cfg["evolution"]
    v = ev["validation_days"] * 24
    tr = ev["train_days"] * 24
    end = T - 1                      # last bar has no next return yet
    v0 = end - v
    t0 = max(features.WARMUP, v0 - tr)
    return slice(t0, v0), slice(v0, end)


def evolve_and_deploy(state, cfg, ts, X, R, rng):
    ev, gate = cfg["evolution"], cfg["deploy_gate"]
    G, sig = state.pop("_G", None), state.pop("_sig", None)
    gens = ev["daily_generations"] if G is not None else ev["bootstrap_generations"]
    tr, va = windows(len(ts), cfg)
    log(f"evolving {gens} generations on {tr.stop - tr.start} train bars, {va.stop - va.start} validation bars")
    t0 = time.time()
    G, sig, fit, hist = evolve.run(G, sig, X[tr], R[tr], cfg, gens, rng, log)
    state["generations"] += gens
    top = np.argsort(-fit)[:10]
    vs, vd, vt = evolve.validate(G, top, X[va], R[va], cfg)
    cand = []
    for k, i in enumerate(top):
        ok = fit[i] > 0 and vs[k] >= gate["min_val_sharpe"] and vd[k] <= gate["max_val_drawdown"]
        cand.append(dict(i=int(i), fit=float(fit[i]), vs=float(vs[k]), vd=float(vd[k]), vt=float(vt[k]), ok=bool(ok)))
    passed = sorted([c for c in cand if c["ok"]], key=lambda c: -c["vs"])
    rec = {"ts": int(ts[-1]), "gens": state["generations"], "best_fit": float(fit.max()),
           "median_fit": float(np.median(fit)), "top_val_sharpe": float(vs.max()),
           "passed_gate": len(passed), "min_val_dd": float(vd.min()), "secs": round(time.time() - t0, 1), "deployed": None}
    now = int(ts[-1])
    alive = [a for a in state["agents"] if a["status"] == "live"]
    if passed:
        if len(alive) >= gate["max_live_agents"]:
            old = [a for a in alive if now - a["born_ts"] >= gate["min_age_days_before_retire"] * 86400]
            if old:
                worst = min(old, key=lambda a: report.agent_stats(a)["sharpe"])
                worst["status"] = "retired"
                worst["died_ts"] = now
                worst["reason"] = "weakest live Sharpe, replaced by a new champion"
                state["events"].append([now, f"{worst['id']} retired (weakest live Sharpe)"])
                alive.remove(worst)
        if len(alive) < gate["max_live_agents"]:
            c = passed[0]
            aid = f"A{state['next_id']:03d}"
            state["next_id"] += 1
            val = {k: round(c[k], 3) for k in ("fit", "vs", "vd", "vt")}
            val["gen"] = state["generations"]
            state["agents"].append(live.new_agent(aid, G[c["i"]], now, X[-1], cfg, val))
            rec["deployed"] = aid
            state["events"].append([now, f"{aid} deployed (val Sharpe {c['vs']:.2f}, val DD {c['vd']:.1%})"])
            if state["start_ts"] is None:
                state["start_ts"] = now
            eq0 = cfg["limits"]["starting_equity"]
            if state["consensus"] is None:
                state["consensus"] = {"id": "SWARM", "status": "live", "eq": eq0, "peak": eq0,
                                      "pos": [0.0] * X.shape[1], "target": [0.0] * X.shape[1],
                                      "hist": [[now, eq0]]}
            tg = np.array([a["target"] for a in state["agents"] if a["status"] == "live"])
            state["consensus"]["target"] = tg.mean(0).round(6).tolist()
    else:
        state["events"].append([now, "no genome passed the deploy gate today"])
    state["evolutions"].append(rec)
    state["last_evolve_ts"] = now
    log("evolution:", rec)
    return G, sig


def cmd_step(synthetic=False, upto=None):
    cfg = load_cfg()
    p = paths(synthetic)
    ts, close, X, R = market(cfg, p, synthetic, upto)
    state = load_state(p)
    G, sig = load_pop(p)
    halted = os.path.exists(p["kill"])  # the file is the single source of truth
    if not halted and state.get("auto_kill"):
        # a person deleted KILL_SWITCH after an automatic trip: resume with fresh peaks
        state["auto_kill"] = False
        if state["consensus"]:
            state["consensus"]["peak"] = state["consensus"]["eq"]
        for a in state["agents"]:
            a["peak"] = a["eq"]
        state["events"].append([int(ts[-1]), "kill switch removed, trading resumed"])
    rng = np.random.default_rng(int(ts[-1]) % (2 ** 32))
    if state["consensus"] is not None:
        n = live.step(state, cfg, ts, X, R, halted, log)
        log(f"stepped {n} bars")
        if state.get("auto_kill") and not os.path.exists(p["kill"]):
            with open(p["kill"], "w") as f:
                f.write("tripped automatically by swarm drawdown limit\n")
            halted = True
    else:
        state["last_ts"] = int(ts[-1])
    if not halted and ts[-1] - state["last_evolve_ts"] >= cfg["evolution"]["evolve_every_hours"] * 3600:
        state["_G"], state["_sig"] = G, sig
        G, sig = evolve_and_deploy(state, cfg, ts, X, R, rng)
    save_state(p, state, G, sig)
    report.write(p, state, cfg, ts, close, halted)


def cmd_backtest(synthetic=False):
    """Evolve on old data, pick champions on a validation window, then score them on a
    final 60-day window nobody touched. Honest preview, not a promise."""
    cfg = load_cfg()
    p = paths(synthetic)
    ts, close, X, R = market(cfg, p, synthetic)
    test = 60 * 24
    T = len(ts) - test
    tr, va = windows(T, cfg)
    rng = np.random.default_rng(7)
    G, sig, fit, _ = evolve.run(None, None, X[tr], R[tr], cfg, int(os.environ.get("BT_GENS", cfg["evolution"]["bootstrap_generations"])), rng, log)
    top = np.argsort(-fit)[:10]
    vs, vd, _ = evolve.validate(G, top, X[va], R[va], cfg)
    order = top[np.argsort(-vs)]
    champ, five = order[:1], order[:5]
    te = slice(T - 1, len(ts) - 1)
    from swarm.brain import decode, simulate, metrics, Book, decide, apply
    lim = cfg["limits"]
    args = (cfg["cost_per_side"], cfg["financing_per_hour"], lim["max_gross_leverage"], lim["agent_max_drawdown"])
    H = cfg["evolution"]["hidden"]
    rc = simulate(G[champ], H, X[te], R[te], *args)[:, 0]
    r5 = simulate(G[five], H, X[te], R[te], *args)
    # consensus of five: average target each bar
    net = decode(G[five], H)
    A = R.shape[1]
    b, cb = Book(5, A), Book(1, A)
    rs = []
    for t in range(te.start, te.stop):
        tgt = decide(net, X[t], b.pos, lim["max_gross_leverage"])
        apply(b, tgt, R[t], *args[:2], lim["agent_max_drawdown"])
        tg = tgt[b.alive].mean(0, keepdims=True) if b.alive.any() else np.zeros((1, A))
        r, _ = apply(cb, tg, R[t], *args[:2], 1.01)
        rs.append(r[0])
    rs = np.array(rs)
    bh = R[te].mean(1)
    btc = R[te][:, 0]
    rows = [("Swarm consensus (top 5)", rs), ("Champion genome", rc), ("Buy & hold, equal weight", bh), ("Buy & hold, BTC", btc)]
    rows += [(f"  agent {k+1} of 5", r5[:, k]) for k in range(5)]
    lines = ["# Backtest honesty check", "",
             f"Evolved on {tr.stop - tr.start} hourly bars, chose champions on the next {va.stop - va.start}, "
             f"then scored on the final {test} bars (60 days) that evolution and selection never saw. "
             "Costs: 0.2% per side plus financing on leverage and shorts.", "",
             "| Strategy | Return | Sharpe | Max drawdown |", "|---|---:|---:|---:|"]
    for name, r in rows:
        s, d, tot = metrics(r)
        lines.append(f"| {name} | {tot:+.1%} | {s:.2f} | {d:.1%} |")
    lines += ["", f"Test window: {time.strftime('%Y-%m-%d', time.gmtime(ts[T]))} to "
              f"{time.strftime('%Y-%m-%d', time.gmtime(ts[-1]))} UTC.",
              "One window is one sample: treat this as a smoke test, the live month is the real score."]
    with open(os.path.join(p["docs"], "backtest.md"), "w") as f:
        f.write("\n".join(lines) + "\n")
    log("\n".join(lines))


if __name__ == "__main__":
    args = sys.argv[1:]
    syn = "--synthetic" in args
    if args and args[0] == "backtest":
        cmd_backtest(syn)
    else:
        upto = None
        for a in args:
            if a.startswith("--upto="):
                upto = int(a.split("=")[1])
        cmd_step(syn, upto)
