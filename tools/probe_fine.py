"""How far back does free fine-grained price history go? Run from a GitHub runner. No keys, read-only."""
import datetime as dt
import json
import time
import urllib.request

UA = {"User-Agent": "paper-swarm-research/1.0"}


def req(url, method="GET"):
    r = urllib.request.urlopen(urllib.request.Request(url, headers=UA, method=method), timeout=30)
    return r, (r.read() if method == "GET" else b"")


for p in ("BTC-USD", "ETH-USD", "SOL-USD", "XRP-USD", "DOGE-USD", "LINK-USD"):
    for g in (60, 300):
        row = []
        for y in ("2018-06-05", "2020-06-05", "2021-06-05", "2021-12-20", "2022-06-05", "2023-06-05", "2024-06-05", "2025-06-05", "2026-06-05"):
            s = dt.datetime.fromisoformat(y + "T12:00:00")
            e = s + dt.timedelta(seconds=g * 299)
            try:
                _, b = req(f"https://api.exchange.coinbase.com/products/{p}/candles?granularity={g}&start={s.isoformat()}Z&end={e.isoformat()}Z")
                row.append(f"{y[:7]}:{len(json.loads(b))}")
            except Exception as ex:
                row.append(f"{y[:7]}:{type(ex).__name__}{getattr(ex, 'code', '')}")
            time.sleep(0.15)
        print("coinbase", p, f"{g}s candles of 300:", " ".join(row), flush=True)
t = time.time()
for i in range(20):
    s = dt.datetime(2024, 3, 1) + dt.timedelta(minutes=300 * i)
    req(f"https://api.exchange.coinbase.com/products/BTC-USD/candles?granularity=60&start={s.isoformat()}Z&end={(s + dt.timedelta(minutes=299)).isoformat()}Z")
print("20 sequential 1m pages:", round(time.time() - t, 1), "s", flush=True)
for name, u in {
    "coinbase trades (latest page)": "https://api.exchange.coinbase.com/products/BTC-USD/trades?limit=1",
    "coinbase trades (old page)": "https://api.exchange.coinbase.com/products/BTC-USD/trades?limit=3&after=300000000",
    "kraken trades 2022": "https://api.kraken.com/0/public/Trades?pair=XBTUSD&since=1654430400",
}.items():
    try:
        print(name, req(u)[1][:300], flush=True)
    except Exception as ex:
        print(name, "FAIL", ex, flush=True)
for name, u in {
    "binance bulk 1m": "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1m/BTCUSDT-1m-2022-06.zip",
    "binance bulk 1s": "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1s/BTCUSDT-1s-2022-06.zip",
    "binance bulk trades": "https://data.binance.vision/data/spot/monthly/aggTrades/BTCUSDT/BTCUSDT-aggTrades-2022-06.zip",
    "binance bulk 1m 2018": "https://data.binance.vision/data/spot/monthly/klines/BTCUSDT/1m/BTCUSDT-1m-2018-06.zip",
}.items():
    try:
        r, _ = req(u, "HEAD")
        print(name, r.status, round(int(r.headers["Content-Length"]) / 1e6, 1), "MB", flush=True)
    except Exception as ex:
        print(name, "FAIL", ex, flush=True)
