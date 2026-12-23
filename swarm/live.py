"""Live PAPER trading: steps every deployed agent through new hourly bars.

Timing: a decision made at the close of bar t is held over bar t -> t+1, so no
agent ever sees the price it is trading into. Costs: fee+slippage per side and a
financing charge on borrowed or short notional.
"""
import numpy as np
from swarm import clock

from .brain import Book, apply, decide, decode, risk_inputs


def _book_from(states, A):
    b = Book(len(states), A)
    for i, s in enumerate(states):
        b.pos[i] = s["pos"]
        b.eq[i] = s["eq"]
        b.peak[i] = s["peak"]
        b.alive[i] = s["status"] == "live"
        if "mem" in s:
            b.mem[i] = np.array(s["mem"]).reshape(b.mem[i].shape)
    return b


def _write_back(states, b, ts, record):
    for i, s in enumerate(states):
        s["pos"] = b.pos[i].round(6).tolist()
        s["eq"] = float(b.eq[i])
        s["peak"] = float(b.peak[i])
        if s.get("id") != "SWARM":
            s["mem"] = b.mem[i].round(5).ravel().tolist()
        if record:
            s["hist"].append([int(ts), round(float(b.eq[i]), 2)])


def step(state, cfg, ts, X, R, halted, log):
    """Process every bar with ts > state['last_ts']. Mutates state."""
    lim = cfg["limits"]
    H = cfg["evolution"]["hidden"]
    agents = state["agents"]
    live = [a for a in agents if a["status"] == "live"]
    cons = state["consensus"]
    A = R.shape[1]
    new_idx = np.where(ts > state["last_ts"])[0]
    if not live or len(new_idx) == 0:
        if len(new_idx):
            state["last_ts"] = int(ts[-1])
        return 0
    groups = {}                               # species have different genome lengths: decide per species
    for i, a in enumerate(live):
        groups.setdefault(len(a["genome"]), []).append(i)
    nets = {L: (np.array(ix), decode(np.array([live[i]["genome"] for i in ix]), H)) for L, ix in groups.items()}
    book = _book_from(live, A)
    cbook = _book_from([cons], A)
    pend = np.array([a["target"] for a in live])
    cpend = np.array([cons["target"]])
    for t in new_idx:
        if t == 0:
            continue
        # 1) hold the positions decided at t-1 over bar t-1 -> t
        _, breach = apply(book, pend, R[t - 1], cfg["cost_per_side"], cfg["financing_per_hour"],
                          lim["agent_max_drawdown"], halted)
        for i in np.where(breach)[0]:
            live[i]["status"] = "killed"
            live[i]["died_ts"] = int(ts[t])
            live[i]["reason"] = f"hit {lim['agent_max_drawdown']:.0%} drawdown limit"
            state["events"].append([int(ts[t]), f"{live[i]['id']} killed by drawdown limit"])
            log(f"KILL {live[i]['id']}")
        apply(cbook, cpend, R[t - 1], cfg["cost_per_side"], cfg["financing_per_hour"],
              1.01, halted)  # consensus has its own swarm-level limit below
        _write_back(live, book, ts[t], True)
        _write_back([cons], cbook, ts[t], True)
        # 2) swarm-level breaker
        cdd = 1 - cbook.eq[0] / cbook.peak[0]
        if not halted and cdd >= lim["swarm_max_drawdown"]:
            halted = True
            state["auto_kill"] = True
            state["events"].append([int(ts[t]), f"SWARM KILL SWITCH: consensus drawdown {cdd:.1%}"])
            log("SWARM KILL SWITCH TRIPPED")
        # 3) decide for the next bar
        if halted:
            pend = np.zeros_like(pend)
            cpend = np.zeros_like(cpend)
        else:
            sig, r24 = risk_inputs(R, t)
            pend = np.zeros_like(book.pos)
            for ix, net in nets.values():
                mem = book.mem[ix]
                pend[ix] = decide(net, X[t], book.pos[ix], lim["max_gross_leverage"], mem,
                                  (1 - book.eq[ix] / book.peak[ix], sig, r24),
                                  age=np.array([(int(ts[t]) - live[i]["born_ts"]) // clock.BAR for i in ix]))
                book.mem[ix] = mem
            pend[~book.alive] = 0
            weigh = state.get("weigher") or ensemble_weights     # the learner book brings its own
            w = weigh(live, state.get("router"), R, t) * book.alive
            cpend = (w[:, None] * pend).sum(0, keepdims=True) / w.sum() if w.sum() > 0 else np.zeros((1, A))
            if w.sum() > 0:                              # shown on the HUD: who steers the consensus now
                from .research import market_regime
                state["ensemble"] = {"t": int(ts[t]), "regime": market_regime(R, t),
                                     "weights": {a["id"]: round(float(x / w.sum()), 4) for a, x in zip(live, w)}}
    for i, a in enumerate(live):
        a["target"] = pend[i].round(6).tolist()
        a["mem"] = book.mem[i].round(5).ravel().tolist()
    cons["target"] = cpend[0].round(6).tolist()
    state["last_ts"] = int(ts[-1])
    return len(new_idx)


def species_of(genome):
    from . import formula, styles
    L = len(genome)
    return "formula" if L == formula.LEN else "style" if L == styles.LEN else "neural"


def ensemble_weights(agents, router, R, t):
    """Meta-ensemble for the swarm consensus. Each live agent's vote =
    (regime router: its species' validation Sharpe in the current market regime, floored at 0.1)
    x (recent live paper form: exp of its Sharpe over the last 7 days, once it has 2 days of history).
    Agents that do well out of sample, in the regime we're in, steer the consensus."""
    from .research import market_regime
    reg = market_regime(R, t)
    w = np.ones(len(agents))
    for i, a in enumerate(agents):
        if router:
            v = router.get(species_of(a["genome"]), {}).get(reg)
            if v is not None:
                w[i] *= max(v, 0.1)
        h = [e for _, e in a.get("hist", [])[-169:]]
        if len(h) >= 49:
            r = np.diff(h) / np.array(h[:-1])
            sr = r.mean() / (r.std() + 1e-12) * np.sqrt(clock.BPY)
            w[i] *= np.exp(0.5 * np.clip(sr, -3, 3))
    return w


def new_agent(aid, genome, ts_now, X_now, cfg, val, R=None, t=None):
    """R, t: returns and current bar, so the first position already obeys the agent's own risk genes."""
    H = cfg["evolution"]["hidden"]
    eq0 = cfg["limits"]["starting_equity"]
    G = np.array([genome])
    from .brain import MEM
    mem = np.zeros((1, X_now.shape[0], MEM))
    tgt = decide(decode(G, H), X_now, np.zeros((1, X_now.shape[0])), cfg["limits"]["max_gross_leverage"], mem,
                 None if R is None else (np.zeros(1), *risk_inputs(R, len(R) - 1 if t is None else t)))[0]
    return {
        "id": aid, "genome": [round(float(x), 5) for x in genome], "born_ts": int(ts_now),
        "status": "live", "eq": eq0, "peak": eq0, "pos": [0.0] * X_now.shape[0],
        "target": tgt.round(6).tolist(), "mem": mem[0].round(5).ravel().tolist(), "val": val,
        "hist": [[int(ts_now), eq0]],
    }
