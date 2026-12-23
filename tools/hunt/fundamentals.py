"""Research only: daily fees, revenue, trading volume and value locked from DefiLlama's free keyless API.
Writes out/fund_<kind>.json.gz: {slug: {name, gecko_id, symbol, parent, kind, series: [[day, usd], ...]}}"""
import gzip
import json
import time
from concurrent.futures import ThreadPoolExecutor
from urllib.parse import quote

import requests

B, HEAD = "https://api.llama.fi", {"User-Agent": "research-script"}


def get(u):
    for i in range(5):
        try:
            q = requests.get(u, headers=HEAD, timeout=60)
            if q.status_code == 200:
                return q.json()
            if q.status_code in (400, 404):
                return None
        except (requests.RequestException, ValueError):
            pass
        time.sleep(2 + 4 * i)
    print("gave up on", u, flush=True)
    return None


def day(rows):
    return [[int(t) // 86400, round(float(v), 2)] for t, v in rows if v is not None]


def save(kind, rows):
    rows = {k: v for k, v in rows if v and v["series"]}
    with gzip.open(f"out/fund_{kind}.json.gz", "wt") as f:
        f.write(json.dumps(rows, separators=(",", ":")))
    print(kind, len(rows), "series", flush=True)


keep = ("slug", "name", "symbol", "gecko_id", "parentProtocol", "category", "listedAt")
prot = [{k: p.get(k) for k in keep} for p in get(B + "/protocols") or []]
chains = [{k: c.get(k) for k in ("name", "tokenSymbol", "gecko_id")} for c in get(B + "/v2/chains") or []]
json.dump(dict(protocols=prot, chains=chains), open("out/names.json", "w"), separators=(",", ":"))
print(len(prot), "protocols,", len(chains), "chains", flush=True)

for kind, path, typ in (("fees", "fees", "dailyFees"), ("revenue", "fees", "dailyRevenue"),
                        ("holders", "fees", "dailyHoldersRevenue"), ("dexvolume", "dexs", "dailyVolume")):
    o = get(f"{B}/overview/{path}?excludeTotalDataChart=true&excludeTotalDataChartBreakdown=true&dataType={typ}") or {}
    slugs = [p["slug"] for p in sorted(o.get("protocols", []), key=lambda p: -(p.get("totalAllTime") or 0))][:500]

    def one(s):
        j = get(f"{B}/summary/{path}/{quote(s)}?dataType={typ}")
        return s, j and dict(name=j.get("name"), gecko_id=j.get("gecko_id"), symbol=j.get("symbol"), parent=j.get("parentProtocol"),
                             kind=j.get("category"), series=day(j.get("totalDataChart") or []))
    with ThreadPoolExecutor(4) as ex:
        save(kind, list(ex.map(one, slugs)))


def chain(c):
    j = get(f"{B}/v2/historicalChainTvl/{quote(c['name'])}") or []
    return c["name"], dict(name=c["name"], gecko_id=c["gecko_id"], symbol=c["tokenSymbol"], series=day([(q["date"], q["tvl"]) for q in j]))


with ThreadPoolExecutor(4) as ex:
    save("chaintvl", list(ex.map(chain, [c for c in chains if c["tokenSymbol"]][:250])))
