"""Probe free data sources from a GitHub runner: prints status, size and a sample. No keys, read-only."""
import json, time, urllib.request, urllib.parse
UA = {"User-Agent": "paper-swarm-research/1.0 (educational paper-trading project)"}
now = int(time.time())
def get(url, body=None, timeout=30):
    req = urllib.request.Request(url, data=json.dumps(body).encode() if body else None,
                                 headers=dict(UA, **({"Content-Type": "application/json"} if body else {})))
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.status, r.read()
P = {
 "hn_algolia_day": "https://hn.algolia.com/api/v1/search_by_date?query=bitcoin&tags=story&hitsPerPage=50&numericFilters=" + urllib.parse.quote(f"created_at_i>{now-400*86400},created_at_i<{now-399*86400}"),
 "gnews_rss_hist": "https://news.google.com/rss/search?q=" + urllib.parse.quote("bitcoin after:2025-03-01 before:2025-03-02") + "&hl=en-US&gl=US&ceid=US:en",
 "gnews_rss_now": "https://news.google.com/rss/search?q=crypto+when:1d&hl=en-US&gl=US&ceid=US:en",
 "wiki_solana": "https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/Solana_(blockchain_platform)/daily/20250101/20250110",
 "blockchain_tx": "https://api.blockchain.info/charts/n-transactions?timespan=1year&format=json&sampled=true",
 "llama_stables": "https://stablecoins.llama.fi/stablecoincharts/all",
 "llama_tvl": "https://api.llama.fi/v2/historicalChainTvl",
 "gdelt_vol": "https://api.gdeltproject.org/api/v2/doc/doc?query=" + urllib.parse.quote("(bitcoin OR cryptocurrency)") + "&mode=timelinevolraw&format=json&timespan=3months",
 "gdelt_old": "https://api.gdeltproject.org/api/v2/doc/doc?query=bitcoin&mode=timelinetone&format=json&startdatetime=20250101000000&enddatetime=20250201000000",
 "coindesk_rss": "https://www.coindesk.com/arc/outboundfeeds/rss/",
 "cointelegraph_rss": "https://cointelegraph.com/rss",
 "decrypt_rss": "https://decrypt.co/feed",
 "theblock_rss": "https://www.theblock.co/rss.xml",
 "reddit_new": "https://www.reddit.com/r/CryptoCurrency/new.json?limit=5",
 "cryptocompare_news": "https://min-api.cryptocompare.com/data/v2/news/?lang=EN&lTs=" + str(now - 400 * 86400),
 "deribit_dvol": f"https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC&start_timestamp={(now-700*86400)*1000}&end_timestamp={(now-690*86400)*1000}&resolution=3600",
 "deribit_bookcalls": "https://www.deribit.com/api/v2/public/get_book_summary_by_currency?currency=BTC&kind=option",
 "okx_oi_hist": "https://www.okx.com/api/v5/rubik/stat/contracts/open-interest-volume?ccy=BTC&period=1D",
 "okx_ls": "https://www.okx.com/api/v5/rubik/stat/contracts/long-short-account-ratio?ccy=BTC&period=1D",
 "bybit_oi": "https://api.bybit.com/v5/market/open-interest?category=linear&symbol=BTCUSDT&intervalTime=1h&limit=5",
 "binance_oi": "https://fapi.binance.com/futures/data/openInterestHist?symbol=BTCUSDT&period=1h&limit=5",
 "farside_etf": "https://farside.co.uk/btc/",
 "hl_ctx": ("https://api.hyperliquid.xyz/info", {"type": "metaAndAssetCtxs"}),
}
for k, u in P.items():
    try:
        st, b = get(*u) if isinstance(u, tuple) else get(u)
        t = b[:300].decode("utf-8", "replace").replace("\n", " ")
        print(f"OK   {k}: {st} {len(b)} bytes | {t}")
    except Exception as e:
        print(f"FAIL {k}: {type(e).__name__} {str(e)[:150]}")
