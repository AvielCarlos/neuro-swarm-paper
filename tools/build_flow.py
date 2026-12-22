"""One-off: build data/flow history. build_flow.py coins SHARD SHARDS | build_flow.py margin"""
import datetime as dt
import json
import os
import sys
import time
from concurrent.futures import ProcessPoolExecutor

ROOT = os.path.dirname(os.path.dirname(os.path.abspath(__file__)))
sys.path.insert(0, ROOT)
from swarm import flow  # noqa: E402

D = os.path.join(ROOT, "data", "flow")
START = 2019


def one(c):
    t = dt.date.today()
    months = [f"{y}-{m:02d}" for y in range(START, t.year + 1) for m in range(1, 13) if (y, m) < (t.year, t.month)]
    try:
        return c, flow.build_history(c, months, D)
    except Exception as ex:
        return c, f"FAILED {type(ex).__name__} {ex}"


if __name__ == "__main__":
    if sys.argv[1] == "margin":
        start = int(dt.datetime(2019, 11, 1, tzinfo=dt.timezone.utc).timestamp())
        print("margin hours:", flow.update_margin(D, int(time.time()) // 3600 * 3600, start=start, pause=4.5))
    else:
        k, n = int(sys.argv[2]), int(sys.argv[3])
        cfg = json.load(open(os.path.join(ROOT, "config.json")))
        coins = [p.split("-")[0] for p in cfg["research_products"]][k::n]
        with ProcessPoolExecutor(4) as ex:
            for c, r in ex.map(one, coins):
                print(c, r, flush=True)
