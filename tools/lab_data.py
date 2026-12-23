"""Research only: daily history of non-crypto markets (Yahoo) and Deribit implied volatility, for the idea lab."""
import csv, json, os, time, urllib.request
ETF = "SPY QQQ IWM EFA EEM EWJ TLT IEF SHY LQD HYG TIP GLD SLV DBC USO UNG CPER DBA UUP FXE FXY VNQ BIL".split()
os.makedirs("data/lab", exist_ok=True)


def get(url, body=None):
    for i in range(4):
        try:
            return json.loads(urllib.request.urlopen(urllib.request.Request(url, body, {"User-Agent": "Mozilla/5.0"}), timeout=30).read())
        except Exception as ex:
            err = ex
            time.sleep(3 * (i + 1))
    print("failed", url, err)


rows = []
for s in ETF:
    j = get(f"https://query1.finance.yahoo.com/v8/finance/chart/{s}?period1=1104537600&period2={int(time.time())}&interval=1d")
    if j:
        r = j["chart"]["result"][0]
        adj = r["indicators"]["adjclose"][0]["adjclose"]
        rows += [(s, t // 86400, round(a, 5)) for t, a in zip(r["timestamp"], adj) if a]
    time.sleep(1)
for c in ("BTC", "ETH"):
    end = int(time.time() * 1000)
    while end:
        j = get(f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency={c}&start_timestamp=1616000000000&end_timestamp={end}&resolution=1D")
        d = (j or {}).get("result", {})
        rows += [("DVOL_" + c, k[0] // 86400000, k[4]) for k in d.get("data", [])]
        end = d.get("continuation")
rows = sorted(set(rows))
csv.writer(open("data/lab/markets.csv", "w")).writerows([("symbol", "day", "close"), *rows])
print(len(rows), "rows", len({r[0] for r in rows}), "series")
