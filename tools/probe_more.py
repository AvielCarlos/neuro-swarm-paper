"""More free fine-grained sources: which answer from a GitHub runner, with history? Read-only, no keys."""
import concurrent.futures as cf
import time
import urllib.request

T22, NOW = 1654430400, int(time.time())
B = "https://data.binance.vision/data"
U = {
    "binance mirror 1h klines 2022 (taker buy volume)": f"https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1h&startTime={T22}000&limit=3",
    "binance mirror 1h klines now": "https://data-api.binance.vision/api/v3/klines?symbol=BTCUSDT&interval=1h&limit=2",
    "binance mirror 1m klines now": "https://data-api.binance.vision/api/v3/klines?symbol=SOLUSDT&interval=1m&limit=2",
    "binance mirror order book now": "https://data-api.binance.vision/api/v3/depth?symbol=BTCUSDT&limit=5",
    "bulk futures 1m": f"{B}/futures/um/monthly/klines/BTCUSDT/1m/BTCUSDT-1m-2022-06.zip",
    "bulk futures metrics (5m open interest, long/short)": f"{B}/futures/um/daily/metrics/BTCUSDT/BTCUSDT-metrics-2022-06-05.zip",
    "bulk futures bookDepth": f"{B}/futures/um/daily/bookDepth/BTCUSDT/BTCUSDT-bookDepth-2024-06-05.zip",
    "bulk premium index 1h": f"{B}/futures/um/monthly/premiumIndexKlines/BTCUSDT/1h/BTCUSDT-1h-2022-06.zip",
    "bulk funding": f"{B}/futures/um/monthly/fundingRate/BTCUSDT/BTCUSDT-fundingRate-2022-06.zip",
    "bybit bulk trades": "https://public.bybit.com/trading/BTCUSDT/BTCUSDT2022-06-05.csv.gz",
    "okx 1m history 2022": f"https://www.okx.com/api/v5/market/history-candles?instId=BTC-USDT&bar=1m&after={T22}000&limit=2",
    "okx taker volume": "https://www.okx.com/api/v5/rubik/stat/taker-volume?ccy=BTC&instType=CONTRACTS&period=1H",
    "bitfinex margin longs 2022": f"https://api-pub.bitfinex.com/v2/stats1/pos.size:1m:tBTCUSD:long/hist?end={T22}000&limit=3",
    "bitfinex margin shorts now": "https://api-pub.bitfinex.com/v2/stats1/pos.size:1m:tBTCUSD:short/hist?limit=2",
    "bitfinex 1m candles 2018": "https://api-pub.bitfinex.com/v2/candles/trade:1m:tBTCUSD/hist?end=1528200000000&limit=2",
    "bitfinex 1h candles 2018": "https://api-pub.bitfinex.com/v2/candles/trade:1h:tBTCUSD/hist?end=1528200000000&limit=2",
    "bitmex 1h buckets 2018": "https://www.bitmex.com/api/v1/trade/bucketed?binSize=1h&symbol=XBTUSD&count=1&startTime=2018-06-05",
    "bitstamp 1m 2018": "https://www.bitstamp.net/api/v2/ohlc/btcusd/?step=60&limit=2&start=1528200000",
    "kraken futures analytics": f"https://futures.kraken.com/api/charts/v1/trade/PF_XBTUSD/1h?from={T22}&to={T22 + 7200}",
    "deribit 1m 2022": f"https://www.deribit.com/api/v2/public/get_tradingview_chart_data?instrument_name=BTC-PERPETUAL&start_timestamp={T22}000&end_timestamp={T22 + 120}000&resolution=1",
    "hyperliquid 1h candles": "https://api.hyperliquid.xyz/info",
}


def one(kv):
    k, u = kv
    try:
        r = urllib.request.urlopen(urllib.request.Request(u, headers={"User-Agent": "paper-swarm-research/1.0"}), timeout=25)
        n = r.headers.get("Content-Length")
        return f"SRC OK   {k}: {n} bytes | " + ("" if u.endswith(("zip", "gz")) else r.read(260).decode("utf-8", "replace").replace("\n", " "))
    except Exception as ex:
        return f"SRC FAIL {k}: {ex}"


with cf.ThreadPoolExecutor(6) as ex:
    for line in ex.map(one, U.items()):
        print(line, flush=True)
