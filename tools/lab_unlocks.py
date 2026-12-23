"""Research only: published token vesting schedules (DefiLlama's free dataset files)."""
import json, os, time, urllib.request
from concurrent.futures import ThreadPoolExecutor
os.makedirs("data/lab", exist_ok=True)


def get(u):
    for i in range(3):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "Mozilla/5.0"}), timeout=40).read())
        except Exception as ex:
            err = f"{type(ex).__name__} {ex}"
            time.sleep(1 + i)
    return err


base = "https://defillama-datasets.llama.fi/emissions"
names = None
for u in (base + "ProtocolsList", "https://api.llama.fi/emissionsProtocolsList", "https://api.llama.fi/emissionsList", base + "Index", base + "/index", "https://api.llama.fi/emissions"):
    r = get(u)
    print(u, type(r).__name__, len(r), str(r)[:300], flush=True)
    if names is None and not isinstance(r, str):
        names = r if isinstance(r, list) else r.get("protocols") or list(r)
names = [n if isinstance(n, str) else n.get("name") or n.get("protocol") for n in names or []]
print(len(names), names[:10])
out = {}


def one(n):
    j = get(f"{base}/{n}")
    if not isinstance(j, dict):
        return n, j[:100] if isinstance(j, str) else None
    dd = j.get("documentedData") or j
    ser = dd.get("data") or []
    keep = [dict(label=s.get("label"), d=[[p["timestamp"], round(p.get("unlocked") or 0)] for p in s.get("data", [])]) for s in ser]
    return n, dict(name=j.get("name"), id=j.get("gecko_id") or (j.get("metadata") or {}).get("token"), meta={k: v for k, v in (j.get("metadata") or {}).items() if k in ("token", "events", "total", "incompleteSections")}, series=keep, cats=dd.get("tokenAllocation") or j.get("categories"))


with ThreadPoolExecutor(8) as ex:
    for n, j in ex.map(one, names):
        out[n] = j
good = {k: v for k, v in out.items() if isinstance(v, dict)}
print("good", len(good), "bad", [(k, v) for k, v in out.items() if not isinstance(v, dict)][:5])
# only steps matter: keep days where the total unlocked changes
import gzip
gzip.open("data/lab/unlocks.json.gz", "wt").write(json.dumps(good, separators=(",", ":")))
print(os.path.getsize("data/lab/unlocks.json.gz"))
