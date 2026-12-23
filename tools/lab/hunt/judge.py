"""usage: HUNT=judge [HUNT_END=date] python3 judge.py ideas/x.py save OUT.npz   |  HUNT=judge python3 judge.py ideas/x.py LOOKS
Pass mark, fixed 23 Dec 2026 before any team started. All on the average of ALL settings:
 a) whole period (tune + exam) t >= z(1 - 0.10/LOOKS), LOOKS = 39 earlier ideas + every scoring call in the hunt
 b) 2024-26 alone: t >= 1.65, and Sharpe > 0.3 a day late with double fees
 c) 2024-26: at least 2 of the 3 years positive
 d) whole period t >= 2 after removing what the six running rules explain
 e) no weight changes when the future is cut off; then the breaker's tests"""
import importlib.util, sys, h, numpy as np, json
sp = importlib.util.spec_from_file_location("idea", sys.argv[1]); m = importlib.util.module_from_spec(sp); sp.loader.exec_module(m)
W = m.settings(); G = np.mean([np.nan_to_num(w) * h.on for w in W.values()], 0)
if sys.argv[2] == "save": np.savez_compressed(sys.argv[3], S=h.S, d0=h.d0, G=G.astype(np.float32)); sys.exit()
K = int(sys.argv[2]); z = h.NormalDist().inv_cdf(1 - .10 / K); x, late = h.pnl(G), h.pnl(G, .002, 1)
act = np.where(np.abs(G).sum(1) > 0)[0]; a = max(h.A0, int(act[0])); A1, A2 = h.A1, h.A2; e = slice(A1, A2)
yr = h.years(x, A1, A2); c = (G * h.fwd - G * h.ff)[e].sum(0); w = G.copy(); w[:, np.argsort(-c)[:10]] = 0
_, k = h.known(); o = dict(name=m.NAME, looks=K, mark=round(z, 2), t_all=round(h.tt(x[a:A2]), 2), sharpe_tune=round(h.sh(x[a:A1]), 2), sharpe_exam=round(h.sh(x[e]), 2), t_exam=round(h.tt(x[e]), 2),
  exam_late_double=round(h.sh(late[e]), 2), exam_years=yr, leftover_t_all=round(h.tt(h.leftover(x, a, A2)), 2), leftover_t_exam=round(h.tt(h.leftover(x, A1, A2)), 2), exam_drop=round(100 * h.dd(x[e]), 1),
  exam_yearly=round(100 * (np.prod(1 + x[e]) ** (365 / (A2 - A1)) - 1), 1), without_best10_exam=round(h.sh(h.pnl(w)[e]), 2), corr={n: round(float(np.corrcoef(k[e][:, i], x[e])[0, 1]), 2) for i, n in enumerate(h.known()[0])},
  each={q: [round(h.sh(p[a:A1]), 2), round(h.sh(p[e]), 2)] for q, p in ((q, h.pnl(w_)) for q, w_ in W.items())})
o["pass"] = dict(a=o["t_all"] >= z, b=o["t_exam"] >= 1.65 and o["exam_late_double"] > .3, c=sum(v > 0 for v in yr.values()) >= 2, d=o["leftover_t_all"] >= 2)
print(json.dumps(o, indent=1, default=str))
