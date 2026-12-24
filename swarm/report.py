"""Dashboard: README.md + docs/equity.svg, regenerated every run."""
import json
import os
import time

import numpy as np
from swarm import clock

C_SWARM, C_BH, C_BTC, C_AGENT = "#257de0", "#f47230", "#00a888", "#b8b8b8"


def _sharpe_dd(eq):
    eq = np.asarray(eq, float)
    if len(eq) < 3:
        return 0.0, 0.0, 0.0
    r = eq[1:] / eq[:-1] - 1
    sd = r.std()
    s = float(r.mean() / sd * np.sqrt(clock.BPY)) if sd > 1e-12 else 0.0
    dd = float((1 - eq / np.maximum.accumulate(eq)).max())
    return s, dd, float(eq[-1] / eq[0] - 1)


def agent_stats(a):
    s, d, t = _sharpe_dd([h[1] for h in a["hist"]])
    return {"sharpe": s, "dd": d, "ret": t, "days": (a["hist"][-1][0] - a["hist"][0][0]) / 86400}


def _d(ts):
    return time.strftime("%b %d %H:%M", time.gmtime(ts))


def benchmarks(ts, close, start_ts, eq0):
    i0 = int(np.searchsorted(ts, start_ts))
    rel = close[i0:] / close[i0]
    return ts[i0:], eq0 * rel.mean(1), eq0 * rel[:, 0]


def svg(series, w=900, h=360):
    """series: list of (label, color, width, [(ts, eq)...]). Static line chart."""
    pts = [p for _, _, _, s in series for p in s]
    if len(pts) < 2:
        return f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="80"><text x="10" y="40" font-family="sans-serif" font-size="14" fill="#666">Waiting for the first live hours of paper trading…</text></svg>'
    x0, x1 = min(p[0] for p in pts), max(p[0] for p in pts)
    y0, y1 = min(p[1] for p in pts), max(p[1] for p in pts)
    pad = (y1 - y0) * 0.08 or 50
    y0, y1 = y0 - pad, y1 + pad
    L, R, T, B = 64, 150, 16, 34
    X = lambda t: L + (t - x0) / max(x1 - x0, 1) * (w - L - R)
    Y = lambda v: T + (1 - (v - y0) / (y1 - y0)) * (h - T - B)
    out = [f'<svg xmlns="http://www.w3.org/2000/svg" width="{w}" height="{h}" viewBox="0 0 {w} {h}" font-family="-apple-system,Segoe UI,sans-serif" font-size="12">',
           f'<rect width="{w}" height="{h}" fill="#ffffff"/>']
    for k in range(5):
        v = y0 + (y1 - y0) * k / 4
        out.append(f'<line x1="{L}" x2="{w-R}" y1="{Y(v):.1f}" y2="{Y(v):.1f}" stroke="#ececec"/>')
        out.append(f'<text x="{L-8}" y="{Y(v)+4:.1f}" text-anchor="end" fill="#666">${v:,.0f}</text>')
    for k in range(4):
        t = x0 + (x1 - x0) * k / 3
        out.append(f'<text x="{X(t):.1f}" y="{h-10}" text-anchor="middle" fill="#666">{time.strftime("%b %d", time.gmtime(t))}</text>')
    eq0 = series[0][3][0][1] if series[0][3] else 10000
    out.append(f'<line x1="{L}" x2="{w-R}" y1="{Y(eq0):.1f}" y2="{Y(eq0):.1f}" stroke="#999" stroke-dasharray="3 3"/>')
    labels = []
    for label, color, width, s in series:
        if len(s) < 2:
            continue
        d = " ".join(f"{X(t):.1f},{Y(v):.1f}" for t, v in s[:: max(1, len(s) // 600)] + [s[-1]])
        out.append(f'<polyline fill="none" stroke="{color}" stroke-width="{width}" stroke-linejoin="round" points="{d}"/>')
        if label:
            labels.append([Y(s[-1][1]), label, color, s[-1][1]])
    labels.sort()
    last = -99
    for y, label, color, v in labels:  # nudge end labels apart
        y = max(y, last + 15)
        last = y
        out.append(f'<circle cx="{w-R+8}" cy="{y-4:.1f}" r="4" fill="{color}"/>')
        out.append(f'<text x="{w-R+16}" y="{y:.1f}" fill="#191919">{label} ${v:,.0f}</text>')
    out.append("</svg>")
    return "\n".join(out)


def write(p, state, cfg, ts, close, halted):
    eq0 = cfg["limits"]["starting_equity"]
    now = time.strftime("%Y-%m-%d %H:%M UTC", time.gmtime())
    md = ["# Neuro-swarm paper trader", "",
          f"**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent "
          f"on free Coinbase public hourly candles ({', '.join(x.split('-')[0] for x in cfg['products'])}), with 0.2% cost per trade side and "
          "financing on leverage and shorts.", "",
          f"Updated {now}. " + ("**KILL SWITCH ON: all positions flat.**" if halted else "Kill switch off."), ""]
    cons = state.get("consensus")
    if cons and state.get("start_ts"):
        bts, bh, btc = benchmarks(ts, close, state["start_ts"], eq0)
        series = []
        for a in state["agents"]:
            series.append(("", C_AGENT, 1, a["hist"]))
        series = [("Swarm", C_SWARM, 2.5, cons["hist"])] + series
        series.append(("Buy & hold", C_BH, 2, list(zip(bts.tolist(), bh.tolist()))))
        series.append(("BTC only", C_BTC, 2, list(zip(bts.tolist(), btc.tolist()))))
        chart = svg(series)
        days = (cons["hist"][-1][0] - state["start_ts"]) / 86400
        md += [f"## Live paper results ({days:.1f} days since first deploy, {_d(state['start_ts'])} UTC)", "",
               "![equity](docs/equity.svg)", "",
               "Blue = swarm consensus (average of live agents), grey = individual agents.", "",
               "| Strategy | Equity | Return | Sharpe (ann.) | Max drawdown |", "|---|---:|---:|---:|---:|"]
        rows = [("**Swarm consensus**", [h[1] for h in cons["hist"]]),
                (f"Buy & hold, all {close.shape[1]} coins", bh.tolist()), ("Buy & hold BTC", btc.tolist())]
        for name, e in rows:
            s, d, r = _sharpe_dd(e)
            md.append(f"| {name} | ${e[-1]:,.0f} | {r:+.1%} | {s:.2f} | {d:.1%} |")
        from . import forward
        lr = forward.summary(forward.load(p)).get("learner")
        if lr:
            sh = ", ".join(f"{k} {v:.0%}" for k, v in lr["species_share"].items())
            md += ["", f"**Learner** (trades every bench candidate, weighted only by live results; {lr['status']}): "
                   f"{lr['ret']:+.1%} vs market {lr['market']:+.1%} over {lr['days']:.1f} days. Current weight: {sh}."]
        fp = os.path.join(p["state"], "allcoins.json")
        if os.path.exists(fp):
            ac = json.load(open(fp))
            n = len([h for h in ac["hist"] if ac["start_day"] is not None and h[0] >= ac["start_day"]])
            md += ["", f"**All-coins team** (4 fixed rules, every Binance coin; {ac['status']}): {ac['eq'] / 10000 - 1:+.1%} "
                   f"after {n} live days. [Details](docs/allcoins.md), [everything tried so far](docs/experiments.md)."]
        md += ["", "Sharpe on under ~2 weeks of hourly data is mostly noise; read it at the 30-day mark.", "",
               "## Agents", "", "| Agent | Status | Born (UTC) | Equity | Return | Sharpe | Max DD | Val Sharpe at deploy |",
               "|---|---|---|---:|---:|---:|---:|---:|"]
        for a in sorted(state["agents"], key=lambda a: a["id"]):
            st = agent_stats(a)
            status = a["status"] + (f" ({a.get('reason')})" if a["status"] != "live" else "")
            md.append(f"| {a['id']} | {status} | {_d(a['born_ts'])} | ${a['eq']:,.0f} | {st['ret']:+.1%} | "
                      f"{st['sharpe']:.2f} | {st['dd']:.1%} | {a['val']['vs']:.2f} |")
    else:
        chart = svg([("", C_SWARM, 2, [])])
        md += ["## Live paper results", "", "No agent has passed the deploy gate yet."]
    with open(os.path.join(p["docs"], "equity.svg"), "w") as f:
        f.write(chart)
    ev = state.get("evolutions", [])
    md += ["", "## Evolution", "",
           f"{state.get('generations', 0)} generations so far, population {cfg['evolution']['population']}. "
           "Fitness = Sharpe minus a drawdown penalty, blended across 30-day folds with the worst fold "
           "weighted half, so a genome has to work in every regime.", "",
           "| Run (UTC) | Generations | Best fitness | Median | Best val Sharpe | Passed gate | Deployed |",
           "|---|---:|---:|---:|---:|---:|---|"]
    for e in ev[-10:][::-1]:
        md.append(f"| {_d(e['ts'])} | {e['gens']} | {e['best_fit']:.2f} | {e['median_fit']:.2f} | "
                  f"{e['top_val_sharpe']:.2f} | {e['passed_gate']} | {e['deployed'] or '-'} |")
    lim, gate = cfg["limits"], cfg["deploy_gate"]
    md += ["", "## Hard limits", "",
           f"- Gross leverage capped at {lim['max_gross_leverage']}x (simulated).",
           f"- Any agent that falls {lim['agent_max_drawdown']:.0%} from its peak is flattened and frozen for good.",
           f"- If the swarm consensus falls {lim['swarm_max_drawdown']:.0%} from its peak, the kill switch trips and everything goes flat.",
           "- Manual kill switch: add a file named `KILL_SWITCH` to the repo root (see KILL_SWITCH.md).",
           f"- Deploy gate: validation Sharpe at least {gate['min_val_sharpe']} and validation drawdown at most "
           f"{gate['max_val_drawdown']:.0%} on {cfg['evolution']['validation_days']} days evolution never trained on; "
           f"at most {gate['max_live_agents']} live agents.", "",
           "## Recent events", ""]
    for t, msg in state.get("events", [])[-12:][::-1]:
        md.append(f"- {_d(t)} UTC: {msg}")
    if os.path.exists(os.path.join(p["docs"], "replay.md")):
        md += ["", "Past-year walk-forward replay (12 months, no look-ahead): [docs/replay.md](docs/replay.md)",
               "", "![replay](docs/replay.svg)"]
    if os.path.exists(os.path.join(p["docs"], "leaderboard.md")):
        md += ["", "Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)"]
    if os.path.exists(os.path.join(os.path.dirname(p["docs"]), "hf", "docs", "leaderboard.md")):
        md += ["", "High-frequency lab (5 and 15-minute bars, backtest only): [hf/docs/leaderboard.md](hf/docs/leaderboard.md)"]
    base = os.path.dirname(p["docs"])
    with open(os.path.join(base, "README.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    summary = {"updated": now, "halted": halted, "generations": state.get("generations", 0),
               "consensus_eq": cons["eq"] if cons else None,
               "live_agents": sum(a["status"] == "live" for a in state["agents"])}
    with open(os.path.join(p["docs"], "summary.json"), "w") as f:
        json.dump(summary, f)
    hud(p, state, cfg, ts, close, halted)


def hud(p, state, cfg, ts, close, halted):
    """docs/hud.json: one small file with everything the live HUD page draws."""
    eq0 = cfg["limits"]["starting_equity"]
    r2 = lambda x: round(float(x), 2)
    th = lambda h: [[int(t), r2(e)] for t, e in _thin(h, 300)]
    cons = state.get("consensus")
    live = None
    if cons and state.get("start_ts"):
        bts, bh, btc = benchmarks(ts, close, state["start_ts"], eq0)
        live = {"start": int(state["start_ts"]), "swarm": th(cons["hist"]),
                "bh": th(list(zip(bts.tolist(), bh.tolist()))), "btc": th(list(zip(bts.tolist(), btc.tolist()))),
                "agents": [{"id": a["id"], "status": a["status"], "reason": a.get("reason"), "eq": r2(a["eq"]),
                            "val": r2(a["val"].get("vs", 0)), "hist": th(a["hist"])} for a in state["agents"]]}
    out = {"updated": int(time.time()), "halted": halted, "generations": state.get("generations", 0),
           "products": [x.split("-")[0] for x in cfg["products"]], "limits": cfg["limits"],
           "live": live, "events": state.get("events", [])[-14:],
           "evolutions": state.get("evolutions", [])[-12:]}
    for name in ("research_feed", "batches"):
        fp = os.path.join(p["docs"], name + ".json")
        if os.path.exists(fp):
            with open(fp) as f:
                out[name] = json.load(f)
    # live book for the system visualizer: consensus and each agent's position per coin
    from .live import species_of
    ens = state.get("ensemble") or {}
    out["book"] = {"regime": ens.get("regime"), "cons_pos": [round(float(x), 3) for x in (cons or {}).get("pos", [])],
                   "agents": [{"id": a["id"], "species": species_of(a["genome"]), "w": ens.get("weights", {}).get(a["id"]),
                               "pos": [round(float(x), 3) for x in a.get("pos", [])]}
                              for a in state["agents"] if a["status"] == "live"]}
    # learning events from the hourly research and the high-frequency lab, newest last
    items = []
    for d in (p["docs"], os.path.join(os.path.dirname(p["docs"]), "hf", "docs")):
        fp = os.path.join(d, "learnings.json")
        if os.path.exists(fp):
            items += json.load(open(fp))["items"]
    out["learnings"] = sorted(items, key=lambda x: x["t"])[-30:]
    from . import forward
    out["forward"] = {}
    for name, sd in (("hourly", p["state"]), ("5min", os.path.join(os.path.dirname(p["docs"]), "hf", "state"))):
        fp = os.path.join(sd, "forward.json")
        if os.path.exists(fp):
            out["forward"][name] = forward.summary(json.load(open(fp)))
    hp = os.path.join(os.path.dirname(p["docs"]), "hf", "docs", "research_feed.json")
    if os.path.exists(hp):
        h = json.load(open(hp))
        out["hf"] = {"updated": h["updated"], "swarm_test": h["swarm_test"], "bench_test": h["bench_test"],
                     "species_test": h.get("species_test"), "test_window": h["test_window"]}
    sys_ = {"signals": len(__import__("swarm.features", fromlist=["NAMES"]).NAMES)}
    sd = os.path.join(os.path.dirname(p["docs"]), "data")
    src = {"Prices": "BTC-USD.csv", "Funding": "ext/funding_BTC.csv", "Headlines": "alt/headlines.tsv",
           "Implied vol": "alt/dvol_btc.tsv", "Macro": "ext"}
    sys_["sources"] = {k: os.path.exists(os.path.join(sd, v)) for k, v in src.items()}
    out["system"] = sys_
    fp = os.path.join(p["state"], "allcoins.json")       # the all-coins team and the idea log
    if os.path.exists(fp):
        ac = json.load(open(fp))
        tg = ac["targets"][max(ac["targets"], key=int)]
        out["team"] = {k: ac.get(k) for k in ("status", "eq", "peak", "start_day", "last_day", "hist", "rules", "late")}
        out["team"].update(saved=tg["saved"], held=len(ac["pos"]) > 0,
                           pos=sorted(([s[:-4], w] for s, w in (ac["pos"] or tg["w"]).items()), key=lambda x: -abs(x[1])))
        k = sorted(ac["targets"], key=int)[-2:]          # what the newest plan changes
        if len(k) == 2:
            o, n = (ac["targets"][x]["w"] for x in k)
            ch = sorted(((n.get(c, 0) - o.get(c, 0), c) for c in set(o) | set(n)), key=lambda x: -abs(x[0]))[:6]
            out["team"]["changes"] = [[c[:-4], round(o.get(c, 0), 5), round(n.get(c, 0), 5)] for _, c in ch]
    fp = os.path.join(p["state"], "trials.json")
    if os.path.exists(fp):
        tr = json.load(open(fp))
        out["trials"] = {k: {q: v[q] for q in ("status", "eq", "peak", "start_day", "last_day", "hist")} for k, v in tr.items() if k != "info"}
        out["trials_info"] = tr.get("info")
        fp = os.path.join(p["state"], "votes.json")            # the voting idea: not proven, its own book
        if os.path.exists(fp):
            v = json.load(open(fp))
            out["trials"]["votes"] = {q: v[q] for q in ("status", "eq", "peak", "start_day", "last_day", "hist")}
    out["learner"] = forward.summary(forward.load(p)).get("learner")
    fp = os.path.join(p["docs"], "ideas.json")
    if os.path.exists(fp):
        out["lab"] = json.load(open(fp))
    with open(os.path.join(p["docs"], "hud.json"), "w") as f:
        json.dump(out, f, separators=(",", ":"), default=float)


def leaderboard(p, res, cfg):
    """docs/leaderboard.md: the overnight research results, honest test-window scores."""
    from .brain import metrics
    tr, va, te = res["windows"]
    ts = res["ts"]
    day = lambda i: time.strftime("%Y-%m-%d", time.gmtime(int(ts[min(i, len(ts) - 1)])))
    nb = lambda b: len(b)
    hf = clock.BAR < 3600
    md = ["# High-frequency lab leaderboard (5-minute bars, backtest only)" if hf else "# Overnight research leaderboard", "",
          f"History {day(tr[0][0])} to {day(te.start)} cut into {cfg['evolution']['fold_days']}-day blocks: every 3rd block is validation "
          f"({nb(va)} blocks spread across bull, bear and sideways markets), the other {nb(tr)} are training. "
          f"**Test {day(te.start)} to {day(te.stop)}** ({(te.stop - te.start) // clock.BPD} days) was never seen by any island. "
          f"{len(cfg['products'])} markets: {', '.join(x.split('-')[0] for x in cfg['products'])}. "
          f"Costs {cfg['cost_per_side'] * 100:.2g}% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. "
          f"Buy-and-hold over the validation blocks: Sharpe {res['val_bench'][0]:.2f}.", "",
          "## Test window: swarm vs buy-and-hold", "",
          "| Strategy | Return | Sharpe | Max drawdown |", "|---|---:|---:|---:|"]
    rows = [("**Swarm consensus (top 5 by validation)**", res["cons"])] + list(res["bench"].items())
    for name, r in rows:
        s, d, t = metrics(r)
        md.append(f"| {name} | {t:+.1%} | {s:.2f} | {d:.1%} |")
    md += ["", "## Top genomes, all species (ranked by validation, then scored on test)", "",
           "Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). "
           "Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).", "",
           "| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |",
           "|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|"]
    for k, m in enumerate(res.get("everyone", res["by_val"])[:15]):
        isl = "past best" if m['island'] < 0 else f"{m.get('swarm', '')} {m['island']} ({m.get('kind', 'all')})"
        md.append(f"| {k+1} | {isl} | {m.get('species', 'neural')} | {m['val_sharpe']:.2f} | {m.get('val_up_side', 0):.2f} | {m.get('val_down_side', 0):.2f} | "
                  f"{m.get('dsr', 0):.2f} | {m['val_dd']:.1%} | {m['test_ret']:+.1%} | {m['test_sharpe']:.2f} | {m['test_dd']:.1%} | "
                  f"{m.get('val_frac_pos', 0):.0%} | {m.get('beta', 0):.2f} | {m.get('expo', 0):.0%} |")
    ts_ = np.array([m["test_sharpe"] for m in res["meta"]])
    md += ["", f"Across all {len(res['meta'])} hall-of-fame genomes: median test Sharpe {np.median(ts_):.2f}, "
           f"{(ts_ > 0).mean():.0%} positive. Correlation between validation score and test Sharpe: "
           f"{np.corrcoef([m['val_score'] for m in res['meta']], ts_)[0, 1]:.2f} "
           "(near zero means validation skill did not carry forward).", "",
           "## Signals the top genomes listen to most", "",
           "Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.", "",
           "| Signal | Attention |", "|---|---:|"]
    for name, g in res["sig_rank"][:15]:
        md.append(f"| {name} | {g:.2f} |")
    if "f_by_val" in res:
        fb = res["f_by_val"]
        s_, d_, t_ = metrics(res["f_cons"])
        md += ["", "## Formula species (readable rule genomes)", "",
               f"Top-5 formula team on the test window: {t_:+.1%} return, Sharpe {s_:.2f}, max drawdown {d_:.1%}.", "",
               "| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |",
               "|---:|---|---:|---:|---:|---:|"]
        for k, m in enumerate(fb[:10]):
            md.append(f"| {k+1} | {m['rule']} | {m['val_sharpe']:.2f} | {m['val_frac_pos']:.0%} | "
                      f"{m['test_ret']:+.1%} | {m['test_sharpe']:.2f} |")
    if "s_by_val" in res:
        sb = res["s_by_val"]
        s_, d_, t_ = metrics(res["s_cons"])
        md += ["", "## Bot styles (classic strategies mixed and tuned by evolution)", "",
               f"Top-5 style team on the test window: {t_:+.1%} return, Sharpe {s_:.2f}, max drawdown {d_:.1%}.", "",
               "| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |",
               "|---:|---|---|---:|---:|---:|---:|"]
        for k, m in enumerate(sb[:10]):
            md.append(f"| {k+1} | {m['rule']} | {m.get('swarm', '')} | {m['val_sharpe']:.2f} | {m['val_frac_pos']:.0%} | "
                      f"{m['test_ret']:+.1%} | {m['test_sharpe']:.2f} |")
    cr = res.get("cross")
    if cr and cr["rows"]:
        md += ["", "## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)", "",
               "| Swarm (trained on) | " + " | ".join(cr["cols"]) + " |", "|---|" + "---:|" * len(cr["cols"])]
        for r in cr["rows"]:
            md.append(f"| {r['swarm']} ({r['native']}) | " + " | ".join(f"{v:+.1%}" for v in r["vals"]) + " |")
    if res.get("species_cons"):
        md += ["", "Species teams on the test window: " + "; ".join(
            f"{sp} {metrics(r)[2]:+.1%}" for sp, r in res["species_cons"].items()) + "."]
    ni = res.get("news_impact") or []
    if ni:
        md += ["", "## What news and alt-data actually did to prices (event study, history before the test window)", "",
               "Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).", "",
               "| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |", "|---|---|---:|---:|---:|"]
        for r in ni[:15]:
            md.append(f"| {r['signal']} | {r['side']} | {r['episodes']} | {r['fwd_ret']:+.2%} | {r['move_vs_normal']:.2f}x |")
    luck = res.get("luck")
    if luck:
        nl = res.get("null") or {}
        md += ["", "## Luck filter (every check a genome must pass before it can go live)", "",
               f"{res.get('n_scored', 0)} genomes scored this batch. {len(res.get('passed', []))} passed every check.", "",
               "| Check | What it guards against | Genomes failing |", "|---|---|---:|"]
        why = {"val Sharpe": "weak practice score", "val drawdown": "big losses in practice", "exposure": "barely trading",
               "reads the market": "earning the same with scrambled signals (always long, lucky risk settings)",
               "months won": "one lucky month carrying the rest", "up and down markets": "only winning in one market direction",
               "deflated Sharpe": "best-of-many-tries luck", "enough trades": "too few bets to judge",
               "t-stat": "returns not clearly above zero", "both coin groups": "edge on only a few coins",
               "early and late": "edge in only one stretch of time", "reality check": "luck from trying thousands of genomes (White's reality check)",
               "beats null": "scores luck alone reaches on scrambled history"}
        for k, n in luck.items():
            md.append(f"| {k} | {why.get(k, '')} | {n} |")
        if nl.get("runs"):
            md += ["", "Null islands (evolved on history scrambled in time, so there is nothing real to learn): "
                   + "; ".join(f"{r['swarm']} reached val score {r['best']:.2f} (Sharpe {r['sharpe']:.2f})" for r in nl["runs"])
                   + f". **The bar for real genomes: val score above {nl['bar']:.2f}.**"]
    rt = res.get("router")
    if rt:
        md += ["", "## Regime router (validation Sharpe of each species' team by market regime)", "",
               "| Species | Bull | Bear | Sideways |", "|---|---:|---:|---:|"]
        for sp, v in rt.items():
            md.append(f"| {sp} | " + " | ".join(f"{v[r]:.2f}" if r in v else "-" for r in ("bull", "bear", "chop")) + " |")
    led = res.get("ledger")
    if led and led.get("pairs"):
        pr = sorted(led["pairs"].items(), key=lambda x: -x[1])
        md += ["", f"## What works with what (ledger after {led['runs']} batch(es), older votes fade)", "",
               "Worked best together: " + "; ".join(f"{k} ({v:+.2f})" for k, v in pr[:6]) + ".", "",
               "Did not work: " + "; ".join(f"{k} ({v:+.2f})" for k, v in pr[-6:][::-1] if v < 0) + "."]
    names = [n for n, _ in res["sig_rank"]]
    moon = [(names.index(n) + 1, g) for n, g in res["sig_rank"] if "placebo" in n]
    if moon:
        md += ["", f"**Placebo check:** moon-phase inputs rank {moon[0][0]} and {moon[1][0]} of {len(names)} "
               f"(attention {moon[0][1]:.2f} / {moon[1][1]:.2f}). A high rank would mean genomes are fitting noise."]
    md += ["", "Least used: " + ", ".join(n for n, _ in res["sig_rank"][-6:]) + ".", "",
           "## Islands", "", "| Island | Generations | Final best train fitness | Best val score seen |", "|---:|---:|---:|---:|"]
    for k, c in sorted(res["curves"].items()):
        if c:
            md.append(f"| {k} | {c[-1][0]} | {c[-1][1]:.2f} | {max(x[3] for x in c):.2f} |")
    sc = res.get("screen")
    if sc:
        md += ["", "## Signal screen (before evolution)", "",
               f"Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: "
               f"the buy/sell direction is set on half of them and must hold on the other half (t-stat >= {sc['min_t']}) "
               f"and beat the moon-phase placebo (t {sc['placebo_t']}). **{sc['n_passed']} of {sc['n_tests'] // 2} signals passed** clearly; "
               f"{sc.get('n_consistent', 0)} were at least profitable after costs on both halves. "
               + ("Islands evolve on the clear passes only" if sc.get("tier", "strict") == "strict" else
                  "Too few clear passes, so islands evolve on the consistent ones")
               + " (plus a few context signals); one wildcard island keeps every signal.", "",
               "| Signal | Rule | t (half A) | t (half B) | Yearly return on B |", "|---|---|---:|---:|---:|"]
        for r in [r for r in sc["rows"] if r["passed"] or r.get("consistent")][:20]:
            rule = ("buy high, sell low" if r["sign"] > 0 else "sell high, buy low") + (" vs other coins" if r["variant"] == "cross" else "")
            md.append(f"| {r['signal']} | {rule} | {r['t_a']:.1f} | {r['t_b']:.1f} | {r['ann_b']:+.0%} |")
    ab = res.get("flow_ab") or {}
    if len(ab) == 2:
        md += ["", "**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): " + "; ".join(
            f"{k}: {v['n']} genomes, {v['mean_failed']} luck checks failed on average, {v['beats_null']} beat the null, "
            f"{v['passed']} passed all, their 40 best by practice score made a median {v['test_ret']:+.1%} on the test ({v['test_pos']:.0%} positive), best val score {v['best_val']}" for k, v in ab.items()) + "."]
        path = os.path.join(p["state"], "flow_ab.json")     # the fair comparison pools two swapped batches
        past = json.load(open(path)) if os.path.exists(path) else []
        past = (past + [ab])[-20:]
        with open(path, "w") as f:
            json.dump(past, f)
        if len(past) > 1:
            m = {k: [sum(b[k][q] for b in past[-2:]) / 2 for q in ("test_ret", "beats_null")] for k in ("with", "without")}
            md += ["", "**Fair order-flow comparison (last two swapped batches averaged):** " + "; ".join(
                f"{k} the data {v[0]:+.1%} median on the test, {v[1]:.0f} beat the null" for k, v in m.items()) + "."]
    with open(os.path.join(p["docs"], "leaderboard.md"), "w") as f:
        f.write("\n".join(md) + "\n")
    js = {"by_val": res["by_val"][:30], "sig_rank": res["sig_rank"],
          "cons": metrics(res["cons"]), "bench": {k: metrics(v) for k, v in res["bench"].items()}}
    with open(os.path.join(p["docs"], "leaderboard.json"), "w") as f:
        json.dump(js, f, default=float)
    _research_feed(p, res, ts_, names, moon, day, te)


def _thin(c, n=40):
    step = max(1, len(c) // n)
    out = c[::step]
    return out if not c or out[-1] is c[-1] else out + [c[-1]]


def _research_feed(p, res, ts_, names, moon, day, te):
    """docs/research_feed.json + docs/batches.json: what the live HUD shows about the last batch."""
    from .brain import metrics
    r3 = lambda x: round(float(x), 3)
    kinds = res.get("kinds", {})
    led = res.get("ledger") or {}
    pr = sorted(led.get("pairs", {}).items(), key=lambda x: -x[1])
    fe = sorted(led.get("features", {}).items(), key=lambda x: -x[1])
    cons, fc = metrics(res["cons"]), (metrics(res["f_cons"]) if "f_cons" in res else None)
    feed = {
        "updated": int(time.time()),
        "test_window": [day(te.start), day(te.stop)],
        "islands": [{"id": k, "kind": kinds.get(k, "?"), "swarm": res.get("swarms", {}).get(k),
                     "curve": [[int(g), r3(b), r3(m), r3(v)] for g, b, m, v in _thin(c)]}
                    for k, c in sorted(res["curves"].items()) if c],
        "top": [{k: (r3(v) if isinstance(v, float) else v) for k, v in m.items()
                 if k in ("island", "kind", "swarm", "species", "gen", "val_sharpe", "val_dd", "test_ret", "test_sharpe", "test_dd",
                          "val_frac_pos", "beta", "expo", "dsr", "val_up_side", "val_down_side", "val_trades", "val_tstat",
                          "rc_p", "failed", "val_score")} for m in res.get("everyone", res["by_val"])[:10]],
        "styles": [{"rule": m["rule"], "swarm": m.get("swarm"), "val_sharpe": r3(m["val_sharpe"]),
                    "test_ret": r3(m["test_ret"]), "test_sharpe": r3(m["test_sharpe"])}
                   for m in res.get("s_by_val", [])[:8]],
        "cross": {"cols": res["cross"]["cols"], "rows": [dict(r, vals=[r3(v) for v in r["vals"]], best_val=r3(r["best_val"]))
                                                          for r in res["cross"]["rows"]]} if res.get("cross") else None,
        "species_test": {sp: r3(metrics(r)[2]) for sp, r in res.get("species_cons", {}).items()},
        "news_impact": [dict(r, fwd_ret=r3(r["fwd_ret"]), move_vs_normal=r3(r["move_vs_normal"])) for r in (res.get("news_impact") or [])[:12]],
        "router": {sp: {k: r3(v) for k, v in t.items()} for sp, t in (res.get("router") or {}).items()},
        "luck": res.get("luck"), "n_scored": res.get("n_scored"), "n_passed": len(res.get("passed", [])),
        "null": {"bar": None if (res.get("null") or {}).get("bar") is None else r3(res["null"]["bar"]),
                 "runs": [dict(r, best=r3(r["best"]), sharpe=r3(r["sharpe"])) for r in (res.get("null") or {}).get("runs", [])]},
        "formulas": [{"rule": m["rule"], "val_sharpe": r3(m["val_sharpe"]), "val_frac_pos": r3(m["val_frac_pos"]),
                      "test_ret": r3(m["test_ret"]), "test_sharpe": r3(m["test_sharpe"])}
                     for m in res.get("f_by_val", [])[:8]],
        "signals": [[n, r3(g)] for n, g in res["sig_rank"][:14]],
        "n_signals": len(names),
        "placebo": [[n, names.index(n) + 1, r3(g)] for n, g in res["sig_rank"] if "placebo" in n],
        "ledger": {"runs": led.get("runs", 0), "best_pairs": [[k, r3(v)] for k, v in pr[:6]],
                   "worst_pairs": [[k, r3(v)] for k, v in pr[-6:][::-1] if v < 0],
                   "best_signals": [[k, r3(v)] for k, v in fe[:6]],
                   "worst_signals": [[k, r3(v)] for k, v in fe[-6:][::-1] if v < 0]},
        "swarm_test": [r3(x) for x in cons], "formula_test": [r3(x) for x in fc] if fc else None,
        "bench_test": {k: [r3(x) for x in metrics(v)] for k, v in res["bench"].items()},
        "hall": len(res["meta"]), "pct_positive": r3((ts_ > 0).mean()),
        "val_test_corr": r3(np.nan_to_num(np.corrcoef([m["val_score"] for m in res["meta"]], ts_)[0, 1])),
    }
    with open(os.path.join(p["docs"], "research_feed.json"), "w") as f:
        json.dump(feed, f, separators=(",", ":"))
    bp = os.path.join(p["docs"], "batches.json")
    hist = json.load(open(bp)) if os.path.exists(bp) else []
    bh = list(feed["bench_test"].values())[0]
    hist.append({"t": feed["updated"], "islands": len(feed["islands"]), "swarm_ret": feed["swarm_test"][2],
                 "swarm_sharpe": feed["swarm_test"][0], "bh_ret": bh[2],
                 "best_val": max((c["curve"][-1][3] for c in feed["islands"]), default=0),
                 "pct_positive": feed["pct_positive"]})
    with open(bp, "w") as f:
        json.dump(hist[-200:], f, separators=(",", ":"))
    _learnings(p, feed)


SP_NAME = {"neural": "Neural nets", "formula": "Formula rules", "style": "Bot styles"}
REG_NAME = {"bull": "rising", "bear": "falling", "chop": "sideways"}


def _learnings(p, feed):
    """docs/learnings.json: major things the system has learned, in plain words. A new entry is
    logged only when a conclusion changes (a new winning species, a new best rule, a new regime
    leader...), not every time a number moves, so the HUD feed shows real learning events."""
    pre = "5-minute lab: " if clock.BAR < 3600 else ""
    pct = lambda x: f"{x * 100:+.0f}%"
    cand = []        # (key, identity of the conclusion, text)
    bh = list(feed["bench_test"].values())[0][2]
    st = feed.get("species_test") or {}
    if st:
        sp, r = max(st.items(), key=lambda kv: kv[1])
        cand.append(("species", sp, f"{SP_NAME.get(sp, sp)} are its best kind of trader on months it never saw "
                                    f"({pct(r)} while the market did {pct(bh)})."))
    sw = feed["swarm_test"][2]
    cand.append(("edge", "beats" if sw > bh else "trails",
                 f"On months it never saw, the swarm {'beat' if sw > bh else 'lost to'} simply buying and holding: {pct(sw)} vs {pct(bh)}."))
    if feed.get("formulas"):
        f0 = feed["formulas"][0]
        cand.append(("rule", f0["rule"], f"New best rule it wrote for itself: {f0['rule']}"))
    if feed.get("styles"):
        s0 = feed["styles"][0]
        cand.append(("style", s0["rule"].split("·")[1].split(" ")[0] if "·" in s0["rule"] else s0["rule"],
                     f"Best mix of classic trading-bot styles right now: {s0['rule']}"))
    for reg in ("bull", "bear", "chop"):
        rows = [(sp, t.get(reg)) for sp, t in (feed.get("router") or {}).items() if t.get(reg) is not None]
        if rows:
            sp, v = max(rows, key=lambda x: x[1])
            cand.append(("router_" + reg, sp, f"In {REG_NAME[reg]} markets it now leans most on its {SP_NAME.get(sp, sp).lower()}."))
    ni = [r for r in feed.get("news_impact") or [] if r.get("signal", "").startswith("News")]
    if ni:
        r = max(ni, key=lambda r: abs(r.get("fwd_ret", 0)))
        cand.append(("news", r["signal"] + r.get("side", ""),
                     f"The kind of news that moved prices most so far: {r['signal'].replace('News: ', '')} "
                     f"({'a burst' if r.get('side') == 'high' else 'a lull'} of it was followed by {pct(r['fwd_ret'])} the next day)."))
    led = feed.get("ledger") or {}
    if led.get("best_pairs"):
        k = led["best_pairs"][0][0]
        cand.append(("pair", k, f"Clues that work best together: {k.replace('|', ' + ')}."))
    if led.get("worst_signals"):
        k = led["worst_signals"][0][0]
        cand.append(("worst", k, f"Clue it has learned not to trust: {k}."))
    pl = feed.get("placebo") or []
    if pl:
        top = min(r[1] for r in pl) <= 10
        cand.append(("placebo", str(top), "Warning: a fake test clue (the moon's phase) still ranks near the top, so some of what it learned is noise."
                                          if top else "The fake test clue (the moon's phase) has dropped down the list: less noise."))
    c = feed.get("val_test_corr", 0)
    cand.append(("carry", "yes" if c > 0.2 else "no",
                 "Doing well in practice now predicts doing well on new data." if c > 0.2
                 else "Doing well in practice doesn't yet mean doing well on new data, so it stays cautious."))
    nl = feed.get("null") or {}
    if nl.get("bar") is not None:
        top = (feed.get("top") or [{}])[0]
        beat = top.get("val_score", -9) > nl["bar"]
        cand.append(("null", "beat" if beat else "lost",
                     f"Its best idea {'beats' if beat else 'does not beat'} traders bred on scrambled, meaningless prices."))
    if feed.get("luck"):
        k, n = max(feed["luck"].items(), key=lambda kv: kv[1])
        cand.append(("luckgate", str(feed.get("n_passed", 0) > 0),
                     f"{feed.get('n_passed', 0)} of {feed.get('n_scored', 0)} ideas proved they are more than luck."))
    lp = os.path.join(p["docs"], "learnings.json")
    L = json.load(open(lp)) if os.path.exists(lp) else {"last": {}, "items": []}
    for key, ident, text in cand:
        if L["last"].get(key) != ident:
            L["last"][key] = ident
            L["items"].append({"t": feed["updated"], "key": key, "text": pre + text})
    L["items"] = L["items"][-80:]
    with open(lp, "w") as f:
        json.dump(L, f, separators=(",", ":"))
