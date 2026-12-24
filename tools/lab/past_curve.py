"""Research only: the four frozen rules on past prices against holding the market, month by month, for the HUD.
usage: HUNT=judge python3 tools/lab/past_curve.py OUT.json   (needs the hunt bench h.py and its price tables)"""
import json
import os
import sys

import numpy as np

sys.path[:0] = ["/home/user/hunt", os.path.join(os.path.dirname(os.path.abspath(__file__)), "..", "..")]
import h
from swarm import allcoins as A

W, r, _ = A.targets(h.C, h.V, h.F)
team = h.pnl(W)
a, b = h.A0, min(h.ti("2026-12-01"), h.A2)
S = {"team": team[a:b], "btc": h.fwd[a:b, h.btc], "coins": h.mkt[a:b]}
d = h.date[a:b] + 1                                        # row t earns the return of day t+1
m = d.astype("datetime64[M]")
ends = [i for i in range(len(m)) if i == len(m) - 1 or m[i + 1] != m[i]]
out = {"from": str(d[0]), "to": str(d[-1])}
for k, x in S.items():
    q = np.cumprod(1 + x)
    y = d.astype("datetime64[Y]").astype(int) + 1970
    out[k] = {"curve": [round(float(q[i]), 4) for i in ends], "worst": round(h.dd(np.r_[0, x]), 3), "total": round(float(q[-1] - 1), 3),
              "years": [[int(v), round(100 * float(np.prod(1 + x[y == v]) - 1), 1)] for v in np.unique(y)],
              "sharpe": round(h.sh(x), 2)}
out["months"] = [str(m[i]) for i in ends]
json.dump(out, open(sys.argv[1], "w"))
print({k: {q: v for q, v in x.items() if q != "curve"} for k, x in out.items() if isinstance(x, dict)}, out["from"], out["to"])
