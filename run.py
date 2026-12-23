"""Entry point.  PAPER TRADING ONLY: there is no broker, key or order code in this repo.

  python run.py step              fetch new data, step live agents, evolve daily, redraw dashboard
  python run.py prep              fetch candles + context data only
  python run.py island K MINUTES  overnight research: evolve island K for MINUTES (writes out/island_K.npz)
  python run.py finalize          score all islands on the untouched test window, seed the live swarm
  python run.py step --synthetic  offline test on made-up data (writes to ./_synthetic)
  python run.py --hf prep|islands|finalize   high-frequency lab (5-minute bars, majors, backtest only;
                                  config_hf.json overrides config.json; files under ./hf)
"""
import json
import os
import shutil
import sys
import time

import numpy as np

HF = "--hf" in sys.argv          # high-frequency lab: 5-minute bars, backtest only, never live
if HF:
    os.environ["SWARM_BAR"] = "300"
    sys.argv = [a for a in sys.argv if a != "--hf"]

from swarm import data, evolve, ext, features, forward, ledger, live, replay, report, research

ROOT = os.path.dirname(os.path.abspath(__file__))


def log(*a):
    print(*a, flush=True)


def load_cfg(research=False):
    """research=True swaps in the wider research coin list (trimmed to tradable coins in market());
    the live book, forward bench and HF lab keep their own lists."""
    with open(os.path.join(ROOT, "config.json")) as f:
        cfg = json.load(f)
    if research and not HF and cfg.get("research_products"):
        cfg["products"], cfg["_research"] = cfg["research_products"], True
        extra = cfg.get("research_days", cfg["backfill_days"]) - cfg["backfill_days"]   # older market cycles
        cfg["backfill_days"] += extra
        cfg["evolution"]["train_days"] += extra
    if HF:
        with open(os.path.join(ROOT, "config_hf.json")) as f:
            over = json.load(f)
        for k, v in over.items():
            cfg[k] = dict(cfg[k], **v) if isinstance(v, dict) and isinstance(cfg.get(k), dict) else v
    return cfg


def paths(synthetic):
    base = os.path.join(ROOT, "_synthetic") if synthetic else os.path.join(ROOT, "hf") if HF else ROOT
    p = {k: os.path.join(base, v) for k, v in
         dict(data="data", state="state", docs="docs", kill="KILL_SWITCH").items()}
    # HF candles live in hf/data; news, funding, macro and derivatives come from the hourly
    # swarm's committed data folder (they are timestamped, so any bar size can use them)
    p["context"] = os.path.join(ROOT, "data") if HF and not synthetic else p["data"]
    for k in ("data", "state", "docs"):
        os.makedirs(p[k], exist_ok=True)
    return p


def market(cfg, p, synthetic, upto=None, fetch=True):
    """ts, close, X, R.  With SWARM_MARKET_CACHE set (island runners), the first call builds the
    market and saves it there and later calls memory-map it, so parallel islands share one copy
    instead of each rebuilding (building 50 coins x 5 years peaks near 8 GB per process)."""
    cache = os.environ.get("SWARM_MARKET_CACHE")
    if cache and not fetch and not synthetic and upto is None:
        meta = os.path.join(cache, "meta.json")
        key = {"asked": cfg["products"], "hf": HF}
        if os.path.exists(meta):
            with open(meta) as fh:
                m = json.load(fh)
            if m["key"] == key:
                cfg["products"] = m["products"]
                ld = {n: np.load(os.path.join(cache, f"{n}.npy"), mmap_mode="c") for n in ("ts", "close", "X", "R", "Xm", "Rm")}
                research.MIRROR = (ld["Xm"], ld["Rm"])
                return ld["ts"], ld["close"], ld["X"], ld["R"]
        out = _market(cfg, p, synthetic, upto, fetch)
        os.makedirs(cache, exist_ok=True)
        for n, a in zip(("ts", "close", "X", "R"), out):
            np.save(os.path.join(cache, f"{n}.npy"), a)
        del out                                   # free the in-memory copy before the mirror build
        import gc
        gc.collect()
        ts, close, X = (np.load(os.path.join(cache, f"{n}.npy"), mmap_mode="r") for n in ("ts", "close", "X"))
        vol = data.aligned(p["data"], cfg["products"], bar=data.clock.BAR, max_days=cfg["backfill_days"])[2]
        Xm, Rm = features.mirror(np.asarray(ts), np.asarray(close), vol, X)
        np.save(os.path.join(cache, "Xm.npy"), Xm)
        np.save(os.path.join(cache, "Rm.npy"), Rm)
        del Xm, Rm
        with open(meta, "w") as fh:
            json.dump({"key": key, "products": cfg["products"]}, fh)
        cfg["products"] = key["asked"]
        return market(cfg, p, synthetic, upto, fetch)        # reload memory-mapped, mirror included
    return _market(cfg, p, synthetic, upto, fetch)


def _market(cfg, p, synthetic, upto=None, fetch=True):
    if synthetic:
        ts, close, vol = data.synthetic(seed=1, n_assets=len(cfg["products"]))
        if upto is not None:
            k = np.searchsorted(ts, upto, side="right")
            ts, close, vol = ts[:k], close[:k], vol[:k]
        ddir = None
    elif HF:
        if fetch:
            log("new 5-minute candles:", data.update(p["data"], cfg["products"], cfg["backfill_days"], bar=data.clock.BAR))
        ts, close, vol = data.aligned(p["data"], cfg["products"], bar=data.clock.BAR, max_days=cfg["backfill_days"])
        ddir = p["context"]
    else:
        if fetch:
            log("new candles:", data.update(p["data"], cfg["products"], cfg["backfill_days"]))
            log("context data:", ext.update(p["data"], int(time.time()) // 86400 - cfg.get("context_days", cfg["backfill_days"]) - 70))
            from swarm import edges
            log("funding data:", edges.update_funding(p["data"], cfg["products"],
                                                      int(time.time()) - (cfg["backfill_days"] + 10) * 86400))
            from swarm import flow
            log("order flow:", flow.update(p["data"], cfg["products"]))
            from swarm import alt
            t0 = int(time.time()) - (cfg.get("context_days", cfg["backfill_days"]) + 10) * 86400
            for name, fn in (("headlines", lambda: alt.update_headlines(p["data"], t0, log=log)),
                             ("daily alt data", lambda: alt.update_daily(p["data"], cfg["products"], t0, log=log)),
                             ("derivatives", lambda: alt.update_hourly(p["data"], t0, log=log))):
                try:
                    log(name + ":", fn())
                except Exception as ex:        # alt data must never stop trading
                    log(name, "failed:", type(ex).__name__, ex)
        if cfg.get("_research"):           # drop unknown, delisted or too-new coins (deterministic per data folder)
            keep = data.tradable(p["data"], cfg["products"])[:cfg.get("research_max", 50)]
            if keep != cfg["products"]:
                log(f"research coins: {len(keep)} of {len(cfg['products'])} tradable"
                    + (f" (left out: {', '.join(x.split('-')[0] for x in cfg['products'] if x not in keep)})" if fetch else ""))
            cfg["products"] = keep
        ts, close, vol, avail = data.aligned(p["data"], cfg["products"], bar=data.clock.BAR, with_avail=True, max_days=cfg["backfill_days"])
        ddir = p["data"]
    if synthetic or HF:
        avail = None
    X = features.build(ts, close, vol, ddir, cfg["products"], avail=avail)
    R = features.next_returns(close, avail)
    return ts, close, X, R


def signature(cfg):
    from swarm.brain import genome_len
    return {"products": cfg["products"], "features": features.N_FEATURES, "hidden": cfg["evolution"]["hidden"],
            "genome": genome_len(cfg["evolution"]["hidden"])}


def load_state(p):
    f = os.path.join(p["state"], "swarm.json")
    if os.path.exists(f):
        with open(f) as fh:
            st = json.load(fh)
        cfg = load_cfg()
        if st.get("signature") == signature(cfg):
            return st
        old = st.get("signature") or {}
        if old.get("products") == cfg["products"] and old.get("hidden") == cfg["evolution"]["hidden"]:
            from swarm import formula
            from swarm.brain import migrate
            ok = True
            for a in st["agents"]:
                g = migrate(np.array([a["genome"]]), cfg["evolution"]["hidden"])
                if g is None:
                    ok = False
                    break
                a["genome"] = [round(float(x), 5) for x in g[0]]
                if len(a["genome"]) == formula.LEN and old.get("features", 93) != features.N_FEATURES:
                    a["genome"] = formula.rewire(a["genome"], old.get("features", 93))
            if ok:
                st["signature"] = signature(cfg)
                st["generations"] = 0           # live population is re-seeded from the migrated hall
                st.setdefault("events", []).append([st.get("last_ts", 0), "Genome layout upgraded (new signals and risk genes); live agents carried over unchanged"])
                log("state migrated to the new genome layout")
                return st
        log("state was built for a different market/feature set: starting fresh")
    return {"signature": signature(load_cfg()), "last_ts": 0, "last_evolve_ts": 0, "generations": 0, "start_ts": None,
            "agents": [], "consensus": None, "events": [], "evolutions": [], "next_id": 1}


def save_state(p, state, G, sig):
    state["events"] = state["events"][-300:]
    tmp = os.path.join(p["state"], "swarm.json.tmp")
    with open(tmp, "w") as fh:
        json.dump(state, fh, separators=(",", ":"))
    os.replace(tmp, os.path.join(p["state"], "swarm.json"))
    if G is not None:
        np.savez_compressed(os.path.join(p["state"], "population.npz"), G=G, sig=sig)


def load_pop(p, state):
    f = os.path.join(p["state"], "population.npz")
    if state.get("generations", 0) > 0 and os.path.exists(f):
        z = np.load(f)
        return z["G"], z["sig"]
    return None, None


def evolve_and_deploy(state, cfg, ts, X, R, rng, close=None):
    ev, gate = cfg["evolution"], cfg["deploy_gate"]
    G, sig = state.pop("_G", None), state.pop("_sig", None)
    # daily live evolution = one short island on ALL data up to now (no held-out test: the live
    # market is the test), seeded with the current population, mini-batch regime sampling
    t0 = time.time()
    vol = state.pop("_vol", None)
    c2 = dict(cfg)
    c2["test_days"] = 0
    Xl, Rl = np.concatenate([X, X[-1:]]), np.concatenate([R, np.zeros((1, R.shape[1]))])
    import tempfile
    tmp = os.path.join(tempfile.mkdtemp(), "live_island.npz")
    research.island(int(ts[-1]) % 1000, ev.get("daily_minutes", 15), Xl, Rl, c2, tmp, log,
                    ts=np.concatenate([ts, ts[-1:] + 3600]), close=None if close is None else np.concatenate([close, close[-1:]]),
                    vol=None if vol is None else np.concatenate([vol, vol[-1:]]), hall=G, force_seed=G is not None)
    z = np.load(tmp)
    G, sig = z["pop"], z["sig"]
    hallG = z["G"]
    gens_done = json.loads(str(z["curve"]))[-1][0] if len(json.loads(str(z["curve"]))) else 0
    state["generations"] += gens_done
    _, va, _ = research.split(len(Xl), c2)
    Xv, Rv, vb = research.compact(Xl, Rl, va)
    vs, vd, vt, expo = research.score_val(hallG, ev["hidden"], Xv, Rv, vb, cfg)
    frac, worst = research.score_val.last["frac_pos"], research.score_val.last["worst"]
    cand = []
    for i in range(len(hallG)):
        ok = (vs[i] >= gate["min_val_sharpe"] and vd[i] <= gate["max_val_drawdown"]
              and expo[i] >= evolve.MIN_EXPOSURE and frac[i] >= 0.6)
        cand.append(dict(i=i, fit=float(research.consistent_score(vs[i], vd[i], worst[i])), vs=float(vs[i]),
                         vd=float(vd[i]), vt=float(vt[i]), ok=bool(ok)))
    passed = sorted([c for c in cand if c["ok"]], key=lambda c: -c["fit"])
    G_deploy = hallG
    rec = {"ts": int(ts[-1]), "gens": state["generations"], "best_fit": float(max([c["fit"] for c in cand] or [0])),
           "median_fit": float(np.median([c["fit"] for c in cand] or [0])), "top_val_sharpe": float(vs.max() if len(vs) else 0),
           "passed_gate": len(passed), "min_val_dd": float(vd.min() if len(vd) else 0), "secs": round(time.time() - t0, 1), "deployed": None}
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
            state["agents"].append(live.new_agent(aid, G_deploy[c["i"]], now, X[-1], cfg, val, R=R))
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
    if HF:
        sys.exit("the high-frequency lab is backtest-only; no live step")
    cfg = load_cfg()
    p = paths(synthetic)
    ts, close, X, R = market(cfg, p, synthetic, upto)
    state = load_state(p)
    G, sig = load_pop(p, state)
    if G is None and not synthetic:
        seed = os.path.join(p["state"], "seed.npz")
        if os.path.exists(seed) and state.get("seeded"):
            z = np.load(seed)
            from swarm.brain import migrate
            g = migrate(z["G"], cfg["evolution"]["hidden"])
            if g is not None and g.shape[1] == signature(cfg)["genome"]:
                G, sig = g, z["sig"]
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
    if not synthetic:
        # forward-test bench: candidates paper-trade every new bar; the ones that pass the luck
        # filter on live prices are promoted into the live swarm
        fwd = forward.load(p)
        log(f"forward bench stepped {forward.step(fwd, cfg, ts, X, R, log, halted)} bars")
        passed = forward.judge(fwd, ts, R, cfg, log)
        if passed and not halted and state["consensus"] is not None:
            forward.promote(state, fwd, passed, int(ts[-1]), X[-1], cfg, log, R=R)
        forward.save(p, fwd)
    if state["consensus"] is not None:
        if state.get("auto_kill") and not os.path.exists(p["kill"]):
            with open(p["kill"], "w") as f:
                f.write("tripped automatically by swarm drawdown limit\n")
            halted = True
    else:
        state["last_ts"] = int(ts[-1])
    waiting = G is None and not synthetic
    if waiting:
        log("waiting for the overnight research run to seed the population")
    if not halted and not waiting and ts[-1] - state["last_evolve_ts"] >= cfg["evolution"]["evolve_every_hours"] * 3600:
        state["_G"], state["_sig"] = G, sig
        if not synthetic:
            state["_vol"] = data.aligned(p["data"], cfg["products"], bar=data.clock.BAR, max_days=cfg["backfill_days"])[2]
        G, sig = evolve_and_deploy(state, cfg, ts, X, R, rng, close)
    save_state(p, state, G, sig)
    report.write(p, state, cfg, ts, close, halted)


def cmd_forward():
    """5-minute forward bench (heartbeat, every 10 minutes): fetch the newest 5-minute candles and
    paper-trade every HF candidate through them. Paper only; HF genomes never join the hourly book."""
    cfg = load_cfg()
    cfg["backfill_days"] = min(cfg["backfill_days"], 120)      # the bench only needs recent bars
    p = paths(False)
    ts, close, X, R = market(cfg, p, False)
    fwd = forward.load(p)
    if not fwd["agents"]:
        log("forward bench empty: waiting for the first HF batch")
        return
    log(f"5-minute bench stepped {forward.step(fwd, cfg, ts, X, R, log, os.path.exists(os.path.join(ROOT, 'KILL_SWITCH')))} bars")
    for a in forward.judge(fwd, ts, R, cfg, log):
        if not a.get("flagged"):
            a["flagged"] = int(ts[-1])
            fwd.setdefault("events", []).append([int(ts[-1]), f"{a['id']} passed the luck filter on live 5-minute prices"])
    forward.save(p, fwd)


def cmd_prep():
    cfg = load_cfg(research=True)
    p = paths(False)
    ts, close, X, R = market(cfg, p, False)
    if not HF:     # signal screen on training months only (validation + test stay untouched)
        from swarm import screen
        tr, va, te = research.split(len(X), cfg)
        res = screen.run(X, R, tr, features.NAMES)
        screen.save(res, os.path.join(p["data"], "screen.json"))
        log(f"signal screen: {res['n_passed']} of {len(features.NAMES)} signals passed (placebo t {res['placebo_t']}):",
            ", ".join(res["keep_names"]))


# Dec 21 A/B (batch 04:52Z): islands on all signals failed 3.7 luck checks on average vs 8.2 when
# restricted to the screen, and 378 vs 33 beat the null. Restricting hurts, so the screen now only
# reports (leaderboard + docs/screen.json); set True to restrict even-numbered swarms again.
SCREEN_ISLANDS = False


def without_flow(seed, swarm):
    """A/B on the order-flow data: half the islands evolve blind to it (their other settings are
    balanced against this split). The halves swap every batch, so a gain can't come from which
    islands happened to get the data. Returns the signals those islands may use, or None = all."""
    j = seed - swarm * 5
    swap = (int(os.environ.get("GITHUB_RUN_NUMBER", "0")) + 0) % 2
    if HF or j > 3 or (j // 2 + swarm + swap) % 2:
        return None
    from swarm import flow
    return [i for i, n in enumerate(features.NAMES) if n not in flow.NAMES]


def screen_for(p, kind, lens):
    """(keep, seeds) for an island: screened signals, or None for the wildcard island."""
    from swarm import screen
    res = screen.load(os.path.join(p["data"], "screen.json"))
    if res is None or HF or (lens.get("wildcard") and lens["wildcard"] == kind):
        return None, None
    if not SCREEN_ISLANDS:
        return None, None
    if research.SWARMS.index(lens) % 2:   # A/B: odd swarms see every signal
        return None, None
    return res["keep"], screen.seed_formulas(res, 24, np.random.default_rng())


def load_formulas(p):
    from swarm.brain import migrate
    from swarm import formula
    f = os.path.join(p["state"], "formulas.npz")
    if not os.path.exists(f):
        return None
    G = migrate(np.load(f)["G"], load_cfg()["evolution"]["hidden"])
    return G if G is not None and len(G) and G.shape[1] == formula.LEN else None


def load_styles(p):
    from swarm.brain import migrate
    from swarm import styles
    f = os.path.join(p["state"], "styles.npz")
    if not os.path.exists(f):
        return None
    G = migrate(np.load(f)["G"], load_cfg()["evolution"]["hidden"])
    return G if G is not None and len(G) and G.shape[1] == styles.LEN else None


def load_hall(p, cfg):
    from swarm.brain import migrate
    f = os.path.join(p["state"], "hall.npz")
    if os.path.exists(f):
        G = migrate(np.load(f)["G"], cfg["evolution"]["hidden"])
        if G is not None and len(G) and G.shape[1] == signature(cfg)["genome"]:
            return G
    return None


def cmd_replay_fold(m, minutes):
    cfg = load_cfg(research=True)
    p = paths(False)
    ts, close, X, R = market(cfg, p, False, fetch=False)
    _, _, vol = data.aligned(p["data"], cfg["products"], bar=data.clock.BAR, max_days=cfg["backfill_days"])
    replay.run_fold(m, minutes, X, R, ts, close, vol, cfg, os.path.join(ROOT, "out"), log)


def cmd_replay_stitch():
    cfg = load_cfg(research=True)
    p = paths(False)
    ts, close, X, R = market(cfg, p, False, fetch=False)
    replay.stitch(os.path.join(ROOT, "out"), X, R, ts, cfg, p["docs"], log)


def cmd_timemachine(m, minutes):
    """One fold of the 5-year time machine (swarm/timemachine.py): evolve before a past date, trade after it."""
    from swarm import timemachine
    cfg = load_cfg(research=True)
    p = paths(False)
    os.environ["SWARM_MARKET_CACHE"] = os.path.join(ROOT, "out", "_market")   # memory-mapped, shared by the islands
    shutil.rmtree(os.environ["SWARM_MARKET_CACHE"], ignore_errors=True)
    ts, close, X, R = market(cfg, p, False, fetch=False)
    vol = data.aligned(p["data"], cfg["products"], bar=data.clock.BAR, max_days=cfg["backfill_days"])[2]
    timemachine.run_fold(m, minutes, X, R, ts, close, vol, cfg, os.path.join(ROOT, "out"), log)


def cmd_islands(k, minutes, procs):
    """One runner = one swarm (research.SWARMS[k]): its own view of the data (coin universe,
    timeframe, history length) and mix of species. Four islands run in parallel, then a
    crossbreeding island seeded from their neural halls plus the all-time hall, which holds
    survivors from every swarm of earlier batches, so swarms cross-pollinate."""
    import subprocess
    cfg = load_cfg(research=True)
    p = paths(False)
    sw = research.SWARMS[k % len(research.SWARMS)]
    spec_min = minutes * 0.75
    os.environ["SWARM_MARKET_CACHE"] = os.path.join(ROOT, "out", "_market")   # build once, islands share it
    shutil.rmtree(os.environ["SWARM_MARKET_CACHE"], ignore_errors=True)
    market(dict(cfg), p, False, fetch=False)
    import gc
    gc.collect()
    ids = [k * (procs + 1) + j for j in range(procs)]
    kids = [subprocess.Popen([sys.executable, os.path.abspath(__file__), "island", str(i), str(spec_min),
                              sw["islands"][j % len(sw["islands"])], str(k)] + (["--hf"] if HF else []))
            for j, i in enumerate(ids)]
    codes = [c.wait() for c in kids]
    log(f"swarm {sw['name']}: islands done:", codes)
    halls = []
    for i in ids:
        f = os.path.join(ROOT, "out", f"island_{i}.npz")
        if os.path.exists(f):
            if "null_shift" in np.load(f).files:      # control islands never breed into real ones
                continue
            g = np.load(f)["G"]
            if g.ndim == 2 and len(g) and g.shape[1] == signature(cfg)["genome"]:
                halls.append(g[:16])
    past = load_hall(p, cfg)
    if past is not None:
        halls.append(past[:16])
    if not halls:
        sys.exit(0)
    ts, close, X, R = market(cfg, p, False, fetch=False)
    _, _, vol = data.aligned(p["data"], cfg["products"], bar=data.clock.BAR, max_days=cfg["backfill_days"])
    i = k * (procs + 1) + procs
    research.island(i, minutes - spec_min, X, R, cfg, os.path.join(ROOT, "out", f"island_{i}.npz"), log,
                    ts=ts, close=close, vol=vol, hall=np.vstack(halls), force_seed=True, lens=sw)


def cmd_island(k, minutes, kind="all", swarm=0):
    cfg = load_cfg(research=True)
    p = paths(False)
    ts, close, X, R = market(cfg, p, False, fetch=False)
    os.makedirs(os.path.join(ROOT, "out"), exist_ok=True)
    _, _, vol = data.aligned(p["data"], cfg["products"], bar=data.clock.BAR, max_days=cfg["backfill_days"])
    hall = load_formulas(p) if kind == "formula" else load_styles(p) if kind == "style" else load_hall(p, cfg)
    won = forward.winners(p, kind if kind in ("formula", "style") else "neural")   # what works on live prices breeds first
    if won is not None and kind != "null":
        from swarm.brain import migrate
        won = migrate(won, cfg["evolution"]["hidden"])
        if won is not None and (hall is None or won.shape[1] == hall.shape[1]):
            hall = won if hall is None else np.vstack([won, hall])
            log(f"seeding with {len(won)} live-price winners")
    research.island(k, minutes, X, R, cfg, os.path.join(ROOT, "out", f"island_{k}.npz"), log,
                    ts=ts, close=close, vol=vol, hall=hall,
                    regime_only=None if kind in ("all", "formula", "style") else kind,
                    species=kind if kind in ("formula", "style") else "neural",
                    ledger=ledger.vector(ledger.load(os.path.join(p["state"], "ledger.json")), features.NAMES),
                    lens=research.SWARMS[int(swarm) % len(research.SWARMS)],
                    keep=without_flow(k, int(swarm)))


def cmd_finalize():
    import glob
    cfg = load_cfg(research=True)
    p = paths(False)
    ts, close, X, R = market(cfg, p, False, fetch=False)
    files = sorted(glob.glob(os.path.join(ROOT, "out", "**", "island_*.npz"), recursive=True))
    log("islands:", files)
    res = research.finalize(files, X, R, ts, cfg, cfg["products"], prior_hall=load_hall(p, cfg),
                            prior_formulas=load_formulas(p), prior_styles=load_styles(p),
                            close=close, vol=data.aligned(p["data"], cfg["products"], bar=data.clock.BAR, max_days=cfg["backfill_days"])[2])
    if not HF:
        _attach_screen(p, res)
    lpath = os.path.join(p["state"], "ledger.json")
    from swarm import formula
    from swarm.brain import decode
    led = ledger.update(ledger.load(lpath), res, features.NAMES, cfg["evolution"]["hidden"], decode, formula.pairs)
    ledger.save(led, lpath)
    res["ledger"] = led
    if "GF" in res:
        np.savez_compressed(os.path.join(p["state"], "formulas.npz"),
                            G=res["GF"][[m["idx"] for m in res["f_by_val"][:40]]])
    if "GS" in res:
        np.savez_compressed(os.path.join(p["state"], "styles.npz"),
                            G=res["GS"][[m["idx"] for m in res["s_by_val"][:40]]])
    report.leaderboard(p, res, cfg)
    # persistent all-time hall of fame (re-scored every run on the current validation blocks)
    hall = res["G"][[m["idx"] for m in res["by_val"][:60]]]
    np.savez_compressed(os.path.join(p["state"], "hall.npz"), G=hall)
    if cfg.get("_research"):     # research ran on the wider list; the bench and live book trade the live list
        cfg = load_cfg()
        ts, close, X, R = market(cfg, p, False, fetch=False)
    fwd = forward.load(p)                        # best candidates go to the live-price bench
    if not fwd["last_ts"]:
        fwd["last_ts"] = int(ts[-1])
    forward.refresh(p, fwd, res, X[-1], int(ts[-1]), cfg, log, R=R)
    forward.save(p, fwd)
    if HF:                       # the HF lab is backtest-only: nothing joins the live book
        log("HF lab: leaderboard written, no live deploy")
        return
    # seed the live population with a mix of every island's final population
    pops = [q for q in res["pops"] if q is not None and len(q)]
    P = cfg["evolution"]["population"]
    per = max(1, P // len(pops))
    G = np.vstack([q[:per] for q in pops])[:P]
    np.savez_compressed(os.path.join(p["state"], "seed.npz"), G=G, sig=np.full(len(G), 0.15))
    # keep the live book running; add up to 2 new agents per research run if slots are free
    state = load_state(p)
    state["seeded"] = True
    state["router"] = res.get("router")
    if state["last_ts"] and state["last_ts"] in set(ts.tolist()):
        bi = int(np.searchsorted(ts, state["last_ts"]))   # join the live book at its current bar
    else:
        bi = len(ts) - 1
        state["last_ts"] = int(ts[bi])
    now = int(ts[bi])
    # fresh research genomes also flow into the live evolving population (replace its weakest quarter)
    popf = os.path.join(p["state"], "population.npz")
    if state.get("generations", 0) > 0 and os.path.exists(popf):
        z = np.load(popf)
        LG, Lsig = z["G"].copy(), z["sig"].copy()
        k = len(LG) // 4
        LG[-k:], Lsig[-k:] = G[:k], 0.15
        np.savez_compressed(popf, G=LG, sig=Lsig)
    state["last_evolve_ts"] = max(state.get("last_evolve_ts", 0), now)
    lim = cfg["deploy_gate"]
    alive = [a for a in state["agents"] if a["status"] == "live"]
    free = max(0, min(2, lim["max_live_agents"] - len(alive)))
    picks = [m for m in res["passed"] if m["test_sharpe"] > 0 and m["test_dd"] <= lim["max_val_drawdown"]][:free]
    eq0 = cfg["limits"]["starting_equity"]
    for m in picks:
        aid = f"A{state['next_id']:03d}"
        state["next_id"] += 1
        val = {"fit": round(m["train_fit"], 3), "vs": round(m["val_sharpe"], 3), "vd": round(m["val_dd"], 3),
               "vt": round(m["val_ret"], 3), "test_sharpe": round(m["test_sharpe"], 3), "island": m["island"],
               "species": m["species"], "swarm": m.get("swarm"), "kind": m.get("kind")}
        state["agents"].append(live.new_agent(aid, res["Gs"][m["species"]][m["idx"]], now, X[bi], cfg, val, R=R, t=bi))
        state["events"].append([now, f"{aid} deployed: {m['species']} genome from swarm {m.get('swarm', '?')}, island {m['island']} "
                                     f"(val Sharpe {m['val_sharpe']:.2f}, test Sharpe {m['test_sharpe']:.2f})"])
    if picks and state["consensus"] is None:
        state["start_ts"] = now
        state["consensus"] = {"id": "SWARM", "status": "live", "eq": eq0, "peak": eq0,
                              "pos": [0.0] * X.shape[1], "target": [0.0] * X.shape[1], "hist": [[now, eq0]]}
    if picks:
        tg = np.array([a["target"] for a in state["agents"] if a["status"] == "live"])
        state["consensus"]["target"] = tg.mean(0).round(6).tolist()
    else:
        state["events"].append([now, "research run finished: no new genome passed validation + test"])
    save_state(p, state, None, None)
    report.write(p, state, cfg, ts, close, os.path.exists(p["kill"]))
    log(f"deployed {len(picks)} agents")


def _attach_screen(p, res):
    from swarm import screen
    sc = screen.load(os.path.join(p["data"], "screen.json"))
    if sc:
        res["screen"] = sc
        screen.save(sc, os.path.join(p["docs"], "screen.json"))


if __name__ == "__main__":
    args = sys.argv[1:]
    syn = "--synthetic" in args
    if args and args[0] == "prep":
        cmd_prep()
    elif args and args[0] == "replay_fold":
        cmd_replay_fold(int(args[1]), float(args[2]))
    elif args and args[0] == "replay_stitch":
        cmd_replay_stitch()
    elif args and args[0] == "timemachine":
        cmd_timemachine(int(args[1]), float(args[2]))
    elif args and args[0] == "timemachine_stitch":
        from swarm import timemachine
        timemachine.stitch(os.path.join(ROOT, "out"), paths(False)["docs"], log)
    elif args and args[0] == "islands":
        cmd_islands(int(args[1]), float(args[2]), int(args[3]))
    elif args and args[0] == "island":
        cmd_island(int(args[1]), float(args[2]), args[3] if len(args) > 3 else "all", args[4] if len(args) > 4 else 0)
    elif args and args[0] == "finalize":
        cmd_finalize()
    elif args and args[0] == "forward":
        cmd_forward()
    else:
        upto = None
        for a in args:
            if a.startswith("--upto="):
                upto = int(a.split("=")[1])
        cmd_step(syn, upto)
