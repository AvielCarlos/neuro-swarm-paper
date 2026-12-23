"""Forward-test bench: PAPER trading of candidate genomes on live prices, before any is trusted.

Backtests can be fooled; prices that arrive after a genome was chosen cannot. Every research batch
sends its best candidates here (up to BENCH of them, all species). Each one paper-trades every new
bar exactly like a live agent (same costs, limits and timing), but has no say in the swarm's book.
A candidate is promoted to the live swarm only when its FORWARD record passes the luck filter:
  - at least MIN_DAYS of live prices,
  - daily t-stat >= MIN_T (returns clearly above zero),
  - White's reality check across the whole bench (p <= MAX_P), so the best of 40 isn't just lucky,
  - better than buy-and-hold over the same days, drawdown under the deploy limit,
  - and it must still have passed the backtest checks for up AND down markets and beating the
    scrambled-history null.
LEARNER: one paper book that trades the whole bench at once and learns from live prices only. No
backtest score or luck check has a vote: every candidate starts equal (per species) and gains or
loses weight purely on its own live record, trusted more as days accumulate. Candidates with the
best live record also seed the next research islands (winners()). The checks above only decide the
"proven" label and promotion into the original swarm.
The hourly bench runs in the live step; the 5-minute bench runs every 10 minutes (heartbeat).
"""
import json
import os

import numpy as np

from swarm import clock

from . import formula, live
from .brain import migrate
from .features import N_FEATURES
from .research import reality_check

BENCH = 120 if clock.BAR >= 3600 else 40      # split evenly over the three species
SPECIES = ("neural", "formula", "style")
TRUST_DAYS = 14               # live days until a candidate's own record counts half
MIN_DAYS = 14
MIN_T = 2.0
MAX_P = 0.10
HOURLY_DAYS = 8               # hourly equity points kept this long, then one point per day
HIST_DAYS = 120


def path(p):
    return os.path.join(p["state"], "forward.json")


def load(p, hidden=16):
    f = path(p)
    if os.path.exists(f):
        with open(f) as fh:
            fwd = json.load(fh)
        old_F, fwd["n_features"] = fwd.get("n_features", 93), N_FEATURES
        for a in fwd["agents"]:      # signals or genes were added: carry genomes over unchanged
            if len(a["genome"]) == formula.LEN and old_F != N_FEATURES:
                a["genome"] = formula.rewire(a["genome"], old_F)
                a["key"] = _key(a["genome"])
                continue
            g = migrate(np.array([a["genome"]]), hidden)
            if g is not None and g.shape[1] != len(a["genome"]):
                a["genome"] = [round(float(x), 5) for x in g[0]]
                a["key"] = _key(a["genome"])
        return fwd
    return {"last_ts": 0, "next_id": 1, "agents": [], "promoted": [], "retired": 0, "n_features": N_FEATURES}


def save(p, fwd):
    tmp = path(p) + ".tmp"
    with open(tmp, "w") as fh:
        json.dump(fwd, fh, separators=(",", ":"))
    os.replace(tmp, path(p))


def _key(g):
    return round(float(np.sum(np.asarray(g) * np.arange(1, len(g) + 1))), 4)


def daily_returns(hist):
    """Equity history [[ts, eq], ...] -> daily returns (by UTC day, last equity of each day)."""
    if len(hist) < 2:
        return np.zeros(0)
    days = {}
    for t, e in hist:
        days[int(t) // 86400] = e
    eq = np.array([hist[0][1]] + [days[d] for d in sorted(days)])
    return eq[1:] / eq[:-1] - 1


def _thin(h):
    """Hourly points for the last HOURLY_DAYS days, end-of-day points before that."""
    if not h:
        return h
    now = h[-1][0]
    return h[:1] + [x for x in h[1:-1] if x[0] % 3600 == 0 and
                    (now - x[0] <= HOURLY_DAYS * 86400 or
                     (x[0] % 86400 == 82800 and now - x[0] <= HIST_DAYS * 86400))] + (h[-1:] if len(h) > 1 else [])


def live_evidence(a):
    """Shrunk t-statistic of a candidate's live daily returns (0 = no evidence either way)."""
    d = daily_returns(a["hist"])
    n = len(d)
    if n < 3:
        return 0.0
    sd = max(float(d.std(ddof=1)), 0.002)         # floor: a few near-identical days aren't proof
    return float(np.clip(d.mean() / sd * np.sqrt(n), -4, 4) * n / (n + TRUST_DAYS))


def learn_weights(agents, router, R, t):
    """Learner votes: equal per species to start, then exp(live evidence). Nothing else counts."""
    sp = [a.get("species") for a in agents]
    return np.array([np.exp(live_evidence(a)) / sp.count(a.get("species")) for a in agents])


def winners(p, species, k=8, min_days=5):
    """Genomes of the bench candidates with the best (positive) live record, to seed evolution."""
    c = [(live_evidence(a), a) for a in load(p)["agents"]
         if a.get("species") == species and a["status"] in ("live", "promoted")
         and len(daily_returns(a["hist"])) >= min_days]
    c = sorted([x for x in c if x[0] > 0], key=lambda x: -x[0])[:k]
    return np.array([a["genome"] for _, a in c]) if c else None


def refresh(p, fwd, res, X_now, ts_now, cfg, log=print, R=None):
    """After a research batch: add each species' best not-yet-benched candidates (no luck filter:
    live prices decide); retire its weakest members (7+ days in, worst live record) to make room."""
    have = {a["key"] for a in fwd["agents"]}
    quota, batch = BENCH // len(SPECIES), max(BENCH // 6, 1)
    chosen = []
    for sp in SPECIES:
        cands = [m for m in res["everyone"] if m["species"] == sp
                 and _key(res["Gs"][sp][m["idx"]]) not in have][:batch]
        active = [a for a in fwd["agents"] if a["status"] == "live" and a.get("species") == sp]
        room = quota - len(active)
        if room < len(cands):
            old = sorted([a for a in active if ts_now - a["born_ts"] >= 7 * 86400], key=live_evidence)
            for a in old[:len(cands) - room]:
                a["status"] = "retired"
                fwd["retired"] += 1
                room += 1
        chosen += cands[:max(room, 0)]
    for m in chosen:
        g = res["Gs"][m["species"]][m["idx"]]
        a = live.new_agent(f"F{fwd['next_id']:03d}", g, ts_now, X_now, cfg,
                           {k: m.get(k) for k in ("species", "swarm", "kind", "val_sharpe", "val_score", "test_ret",
                                                  "dsr", "rc_p", "failed")}, R=R)
        a["key"] = _key(g)
        a["species"] = m["species"]
        fwd["agents"].append(a)
        fwd["next_id"] += 1
    fwd["agents"] = [a for a in fwd["agents"] if a["status"] == "live"] + \
                    [a for a in fwd["agents"] if a["status"] != "live"][-40:]
    log(f"forward bench: {len([a for a in fwd['agents'] if a['status'] == 'live'])} candidates paper-trading live prices")


def step(fwd, cfg, ts, X, R, log=print, halted=False):
    """Advance every bench candidate through the new bars (same engine as the live swarm)."""
    bench = [a for a in fwd["agents"] if a["status"] == "live"]
    if not bench:
        fwd["last_ts"] = int(ts[-1])
        return 0
    A = R.shape[1]
    last = fwd["last_ts"] or int(ts[-2])
    if "learner" not in fwd:
        eq0 = cfg["limits"]["starting_equity"]
        fwd["learner"] = {"id": "LEARNER", "status": "live", "eq": eq0, "peak": eq0, "pos": [0.0] * A,
                          "target": [0.0] * A, "hist": [[int(last), eq0]], "born_ts": int(last)}
    learner = fwd["learner"]
    on = learner["status"] == "live"
    tmp = {"agents": bench, "last_ts": last, "events": [], "router": None, "weigher": learn_weights,
           "consensus": learner if on else
           {"id": "SWARM", "status": "live", "eq": 1.0, "peak": 1.0, "pos": [0.0] * A, "target": [0.0] * A, "hist": []}}
    n = live.step(tmp, cfg, ts, X, R, halted, log)
    fwd["last_ts"] = tmp["last_ts"]
    if on and tmp.get("auto_kill"):       # learner hit the swarm drawdown limit: it stops for good
        learner.update(status="killed", pos=[0.0] * A, target=[0.0] * A)
    learner["hist"] = _thin(learner["hist"])
    if tmp.get("ensemble"):
        fwd["weights"] = tmp["ensemble"]["weights"]
    t0 = int(np.searchsorted(ts, learner["born_ts"]))
    if on and t0 < len(R):
        learner["market"] = round(float(np.prod(1 + R[t0:].mean(1)) - 1), 4)
    for a in bench:
        if a["status"] == "killed":
            a["status"] = "dropped"
        a["hist"] = _thin(a["hist"])
    return n


def judge(fwd, ts, R, cfg, log=print):
    """Score the bench on forward data; return candidates that pass the forward luck filter."""
    bench = [a for a in fwd["agents"] if a["status"] == "live"]
    lim = cfg["deploy_gate"]
    rows = []
    for a in bench:
        d = daily_returns(a["hist"])
        days = (a["hist"][-1][0] - a["born_ts"]) / 86400 if a["hist"] else 0
        eq = np.array([h[1] for h in a["hist"]]) if a["hist"] else np.ones(1)
        dd = float((1 - eq / np.maximum.accumulate(eq)).max())
        t0 = int(np.searchsorted(ts, a["born_ts"]))
        mkt = float(np.prod(1 + R[t0:].mean(1)) - 1) if t0 < len(R) else 0.0
        ret = float(eq[-1] / eq[0] - 1)
        tst = float(d.mean() / (d.std() + 1e-12) * np.sqrt(len(d))) if len(d) > 2 else 0.0
        a["forward"] = dict(days=round(days, 1), ret=round(ret, 4), market=round(mkt, 4), dd=round(dd, 4),
                            tstat=round(tst, 2))
        rows.append((a, d))
    ok = [(a, d) for a, d in rows if a["forward"]["days"] >= MIN_DAYS]
    passed = []
    if ok:
        n = min(len(d) for _, d in ok)
        D = np.stack([d[-n:] for _, d in ok], 1)
        p = reality_check(D) if n >= 10 else np.ones(len(ok))
        for (a, _), pv in zip(ok, p):
            f = a["forward"]
            f["rc_p"] = round(float(pv), 3)
            back = set(a["val"].get("failed") or [])
            f["failed"] = [k for k, bad in (("days", False), ("t-stat", f["tstat"] < MIN_T), ("reality check", pv > MAX_P),
                                            ("beats market", f["ret"] <= f["market"]),
                                            ("drawdown", f["dd"] > lim["max_val_drawdown"]),
                                            ("up and down markets (backtest)", "up and down markets" in back),
                                            ("beats null (backtest)", "beats null" in back)) if bad]
            if not f["failed"]:
                passed.append(a)
    return passed


def promote(state, fwd, passed, ts_now, X_now, cfg, log=print, R=None):
    """Move forward-proven candidates into the live swarm (respecting the live-agent cap)."""
    lim = cfg["deploy_gate"]
    alive = [a for a in state["agents"] if a["status"] == "live"]
    free = max(0, lim["max_live_agents"] - len(alive))
    for a in sorted(passed, key=lambda a: -a["forward"]["tstat"])[:free]:
        aid = f"A{state['next_id']:03d}"
        state["next_id"] += 1
        val = dict(a["val"], forward=a["forward"], from_bench=a["id"])
        state["agents"].append(live.new_agent(aid, a["genome"], ts_now, X_now, cfg, val, R=R))
        a["status"] = "promoted"
        fwd["promoted"].append([int(ts_now), a["id"], aid])
        msg = (f"{aid} promoted from the forward-test bench ({a['id']}): {a['forward']['days']:.0f} days on live prices, "
               f"{a['forward']['ret']:+.1%} vs market {a['forward']['market']:+.1%}, t-stat {a['forward']['tstat']:.1f}, "
               f"reality-check p {a['forward']['rc_p']:.2f}")
        state["events"].append([int(ts_now), msg])
        log(msg)


def summary(fwd):
    bench = [a for a in fwd["agents"] if a["status"] == "live"]
    rows = sorted([dict(id=a["id"], species=a.get("species"), **a.get("forward", {})) for a in bench],
                  key=lambda r: -r.get("tstat", 0))
    return {"bench": len(bench), "promoted": len(fwd["promoted"]), "retired": fwd.get("retired", 0),
            "dropped": sum(a["status"] == "dropped" for a in fwd["agents"]), "top": rows[:12],
            "bar": clock.BAR, "min_days": MIN_DAYS, "learner": _learner_summary(fwd)}


def _learner_summary(fwd):
    b = fwd.get("learner")
    if not b:
        return None
    w = fwd.get("weights") or {}
    sp = {a["id"]: a.get("species") for a in fwd["agents"]}
    share = {s: round(sum(v for k, v in w.items() if sp.get(k) == s), 3) for s in SPECIES}
    return {"status": b["status"], "days": round((b["hist"][-1][0] - b["born_ts"]) / 86400, 1),
            "ret": round(b["eq"] / b["hist"][0][1] - 1, 4), "market": b.get("market", 0.0),
            "species_share": share, "top": sorted(w.items(), key=lambda x: -x[1])[:5]}
