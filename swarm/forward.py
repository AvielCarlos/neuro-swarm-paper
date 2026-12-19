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
The hourly bench runs in the live step; the 5-minute bench runs every 10 minutes (heartbeat).
"""
import json
import os

import numpy as np

from swarm import clock

from . import live
from .research import reality_check

BENCH = 40
MIN_DAYS = 14
MIN_T = 2.0
MAX_P = 0.10
HIST_KEEP = 24 * 90           # hourly equity points kept per candidate (90 days)


def path(p):
    return os.path.join(p["state"], "forward.json")


def load(p):
    f = path(p)
    if os.path.exists(f):
        with open(f) as fh:
            return json.load(fh)
    return {"last_ts": 0, "next_id": 1, "agents": [], "promoted": [], "retired": 0}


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


def refresh(p, fwd, res, X_now, ts_now, cfg, log=print):
    """After a research batch: add its best not-yet-benched candidates; retire the weakest
    bench members (at least 7 days in, worst forward Sharpe) to make room."""
    have = {a["key"] for a in fwd["agents"]}
    cands = [m for m in res["everyone"] if _key(res["Gs"][m["species"]][m["idx"]]) not in have][:20]
    active = [a for a in fwd["agents"] if a["status"] == "live"]
    room = BENCH - len(active)
    if room < len(cands):
        def fsharpe(a):
            d = daily_returns(a["hist"])
            return d.mean() / (d.std() + 1e-12) if len(d) else 0.0
        old = sorted([a for a in active if ts_now - a["born_ts"] >= 7 * 86400], key=fsharpe)
        for a in old[:len(cands) - room]:
            a["status"] = "retired"
            fwd["retired"] += 1
        room = BENCH - len([a for a in fwd["agents"] if a["status"] == "live"])
    for m in cands[:max(room, 0)]:
        g = res["Gs"][m["species"]][m["idx"]]
        a = live.new_agent(f"F{fwd['next_id']:03d}", g, ts_now, X_now, cfg,
                           {k: m.get(k) for k in ("species", "swarm", "kind", "val_sharpe", "val_score", "test_ret",
                                                  "dsr", "rc_p", "failed")})
        a["key"] = _key(g)
        a["species"] = m["species"]
        fwd["agents"].append(a)
        fwd["next_id"] += 1
    fwd["agents"] = [a for a in fwd["agents"] if a["status"] == "live"] + \
                    [a for a in fwd["agents"] if a["status"] != "live"][-40:]
    log(f"forward bench: {len([a for a in fwd['agents'] if a['status'] == 'live'])} candidates paper-trading live prices")


def step(fwd, cfg, ts, X, R, log=print):
    """Advance every bench candidate through the new bars (same engine as the live swarm)."""
    bench = [a for a in fwd["agents"] if a["status"] == "live"]
    if not bench:
        fwd["last_ts"] = int(ts[-1])
        return 0
    A = R.shape[1]
    tmp = {"agents": bench, "last_ts": fwd["last_ts"] or int(ts[-2]), "events": [], "router": None,
           "consensus": {"id": "SWARM", "status": "live", "eq": 1.0, "peak": 1.0, "pos": [0.0] * A,
                         "target": [0.0] * A, "hist": []}}
    n = live.step(tmp, cfg, ts, X, R, False, log)
    fwd["last_ts"] = tmp["last_ts"]
    for a in bench:
        if a["status"] == "killed":
            a["status"] = "dropped"
        h = a["hist"]                     # keep one point per hour (5-minute bench) plus the latest
        h = [x for x in h[:-1] if x[0] % 3600 == 0] + h[-1:]
        a["hist"] = h[-HIST_KEEP:]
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


def promote(state, fwd, passed, ts_now, X_now, cfg, log=print):
    """Move forward-proven candidates into the live swarm (respecting the live-agent cap)."""
    lim = cfg["deploy_gate"]
    alive = [a for a in state["agents"] if a["status"] == "live"]
    free = max(0, lim["max_live_agents"] - len(alive))
    for a in sorted(passed, key=lambda a: -a["forward"]["tstat"])[:free]:
        aid = f"A{state['next_id']:03d}"
        state["next_id"] += 1
        val = dict(a["val"], forward=a["forward"], from_bench=a["id"])
        state["agents"].append(live.new_agent(aid, a["genome"], ts_now, X_now, cfg, val))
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
            "bar": clock.BAR, "min_days": MIN_DAYS}
