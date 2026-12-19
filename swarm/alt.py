"""News, attention, on-chain, liquidity and derivatives signals: free public sources with timestamps.

News (headline archive): Google News RSS search, one query per day back two years (each headline
carries its publish time), plus the live crypto RSS feeds of CoinDesk, Cointelegraph, Decrypt and
The Block going forward. Headlines are scored with a small finance/crypto word list (no paid model)
for tone and sorted into kinds of news: regulation, hacks, ETF/institutional, Fed/macro,
adoption/partnerships, lawsuits/fraud. Evolution decides which kinds matter; the research report
also measures how much each kind actually moved prices afterwards (event study).
Attention: Hacker News crypto stories per day (Algolia), Wikipedia page views per coin.
On-chain / liquidity: Bitcoin transactions and hash rate (blockchain.info), stablecoin supply and
DeFi TVL (DefiLlama). Derivatives: Deribit BTC implied volatility (DVOL, hourly), OKX open interest
and long/short account ratio (daily), US spot bitcoin ETF net flows (Farside), Deribit 25-delta
skew snapshots (collected going forward only).

No look-ahead: a headline counts from its publish time + 1 hour; daily series from the end of their
day + a publication lag; everything is forward-filled from the last value known at that bar.
"""
import calendar
import email.utils
import html
import json
import os
import re
import time
import urllib.parse
import urllib.request

import numpy as np
from swarm import clock

UA = {"User-Agent": "Mozilla/5.0 (paper-swarm-research; educational paper-trading project)"}
KINDS = {
    "Regulation": r"\b(sec|regulat\w*|cftc|ban|bans|banned|license|compliance|legislat\w*|congress|senate|bill|mica|treasury|sanction\w*)\b",
    "Hacks & exploits": r"\b(hack\w*|exploit\w*|breach\w*|stolen|theft|drain\w*|attack\w*|vulnerab\w*|scam\w*|rug)\b",
    "ETF & institutional": r"\b(etf\w*|blackrock|fidelity|grayscale|institution\w*|treasury compan\w*|microstrategy|strategy inc|inflow\w*|outflow\w*|custod\w*)\b",
    "Fed & macro": r"\b(fed|fomc|powell|rate cut\w*|rate hike\w*|interest rate\w*|inflation|cpi|jobs report|recession|tariff\w*|yield\w*|dollar)\b",
    "Adoption & partnerships": r"\b(adopt\w*|partner\w*|launch\w*|integrat\w*|payment\w*|accept\w*|upgrade\w*|mainnet|listing|lists|approv\w*)\b",
    "Lawsuits & fraud": r"\b(lawsuit\w*|sue\w*|sued|charg\w*|fraud\w*|indict\w*|arrest\w*|probe\w*|investigat\w*|settle\w*|bankrupt\w*|guilty)\b",
}
POS = set("""surge surges surged soar soars soared rally rallies rallied jump jumps jumped gain gains gained rise rises rose
record high highs bullish boost boosts boosted approve approves approved approval adopt adopts adoption inflow inflows
climb climbs climbed rebound rebounds rebounded recover recovers recovered breakout milestone partnership launch launches
upgrade win wins won optimism optimistic strong strength buy buys buying accumulate accumulates accumulation support""".split())
NEG = set("""plunge plunges plunged crash crashes crashed drop drops dropped fall falls fell slump slumps slumped tumble tumbles
tumbled sink sinks sank bearish fear fears hack hacked exploit exploited ban banned lawsuit sued fraud scam outflow outflows
liquidation liquidations liquidated selloff sell-off dump dumps dumped collapse collapses collapsed bankrupt bankruptcy
warning warns warn risk risks loss losses lose losing weak weakness probe charged charges arrest arrested delist delisted
panic decline declines declined low lows""".split())
COIN_WORDS = {"BTC": r"bitcoin|\bbtc\b", "ETH": r"ethereum|\beth\b|ether\b", "SOL": r"solana|\bsol\b", "XRP": r"\bxrp\b|ripple",
              "DOGE": r"dogecoin|\bdoge\b", "ADA": r"cardano|\bada\b", "AVAX": r"avalanche|\bavax\b", "LINK": r"chainlink|\blink\b",
              "LTC": r"litecoin|\bltc\b", "DOT": r"polkadot|\bdot\b", "BCH": r"bitcoin cash|\bbch\b", "XLM": r"stellar|\bxlm\b",
              "ATOM": r"cosmos|\batom\b", "UNI": r"uniswap|\buni\b", "AAVE": r"\baave\b", "NEAR": r"near protocol|\bnear\b",
              "FIL": r"filecoin|\bfil\b", "ETC": r"ethereum classic|\betc\b", "HBAR": r"hedera|\bhbar\b", "ICP": r"internet computer|\bicp\b"}
WIKI_COIN = {"BTC": "Bitcoin", "ETH": "Ethereum", "SOL": "Solana_(blockchain_platform)", "XRP": "XRP_Ledger", "DOGE": "Dogecoin",
             "ADA": "Cardano_(blockchain_platform)", "AVAX": "Avalanche_(blockchain_platform)", "LINK": "Chainlink_(blockchain)",
             "LTC": "Litecoin", "DOT": "Polkadot_(blockchain_platform)", "BCH": "Bitcoin_Cash", "XLM": "Stellar_(payment_network)",
             "ATOM": "Cosmos_(blockchain)", "UNI": "Uniswap", "AAVE": "Aave", "NEAR": "Near_Protocol", "FIL": "Filecoin",
             "ETC": "Ethereum_Classic", "HBAR": "Hedera_(distributed_ledger)", "ICP": "Internet_Computer"}
RSS = ["https://www.coindesk.com/arc/outboundfeeds/rss/", "https://cointelegraph.com/rss", "https://decrypt.co/feed",
       "https://www.theblock.co/rss.xml"]
GNEWS_Q = "bitcoin OR crypto OR cryptocurrency OR ethereum"

MARKET_NAMES = ["News tone 24h", "News tone shift (24h vs 7d)", "Headline volume 24h"] + \
               [f"News: {k}" for k in KINDS] + \
               ["Hacker News crypto attention", "BTC on-chain transactions 7d change", "BTC hash rate 14d change",
                "Stablecoin supply 7d change", "DeFi TVL 7d change", "BTC implied vol (DVOL)", "Implied minus realised vol",
                "Open interest 1d change", "Long/short account ratio", "Spot ETF net flows 5d", "Options skew 25d"]
ASSET_NAMES = ["Coin news mentions 7d", "Coin news tone 7d", "Coin Wikipedia attention"]
NAMES = MARKET_NAMES + ASSET_NAMES
DIRECTIONAL = {"News tone 24h", "News tone shift (24h vs 7d)", "BTC on-chain transactions 7d change", "Stablecoin supply 7d change",
               "DeFi TVL 7d change", "Open interest 1d change", "Long/short account ratio", "Spot ETF net flows 5d",
               "Options skew 25d", "Coin news tone 7d"}


def _get(url, timeout=30, data=None):
    req = urllib.request.Request(url, headers=UA, data=data)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode("utf-8", "replace")


def _append(fp, header, rows):
    new = not os.path.exists(fp)
    with open(fp, "a", encoding="utf-8") as f:
        if new:
            f.write(header + "\n")
        f.writelines(rows)


def _read_csv(fp, n):
    out = []
    if os.path.exists(fp):
        with open(fp, encoding="utf-8") as f:
            next(f, None)
            for line in f:
                p = line.rstrip("\n").split("\t")
                if len(p) >= n:
                    out.append(p)
    return out


# ------------------------------------------------------------------ headlines

def _parse_rss(xml):
    items = []
    for it in re.findall(r"<item>(.*?)</item>", xml, re.S):
        t = re.search(r"<title>(.*?)</title>", it, re.S)
        d = re.search(r"<pubDate>(.*?)</pubDate>", it, re.S)
        if not (t and d):
            continue
        title = html.unescape(re.sub(r"<!\[CDATA\[|\]\]>", "", t.group(1))).strip()
        try:
            ts = int(email.utils.parsedate_to_datetime(d.group(1).strip()).timestamp())
        except Exception:
            continue
        items.append((ts, re.sub(r"\s+", " ", title).replace("\t", " ")))
    return items


def update_headlines(data_dir, start_ts, budget_days=150, log=print):
    """Backfill the Google News archive a slice at a time (budget_days per run, newest gaps first),
    and add today's items from Google News and the crypto RSS feeds."""
    d = os.path.join(data_dir, "alt")
    os.makedirs(d, exist_ok=True)
    fp = os.path.join(d, "headlines.tsv")
    donef = os.path.join(d, "headline_days.json")
    done = set(json.load(open(donef))) if os.path.exists(donef) else set()
    seen = {(int(r[0]), r[2]) for r in _read_csv(fp, 3)}
    rows, n_days = [], 0
    today = int(time.time()) // 86400
    days = [k for k in range(today - 1, start_ts // 86400 - 1, -1) if k not in done]
    for day in days[:budget_days]:
        a = time.strftime("%Y-%m-%d", time.gmtime(day * 86400))
        b = time.strftime("%Y-%m-%d", time.gmtime((day + 1) * 86400))
        url = ("https://news.google.com/rss/search?q=" + urllib.parse.quote(f"{GNEWS_Q} after:{a} before:{b}")
               + "&hl=en-US&gl=US&ceid=US:en")
        try:
            items = _parse_rss(_get(url))
        except Exception as ex:
            log("google news stopped:", type(ex).__name__)
            break
        for ts, title in items:
            if (ts, title) not in seen:
                seen.add((ts, title))
                rows.append(f"{ts}\tgnews\t{title}\n")
        done.add(day)
        n_days += 1
        time.sleep(0.4)
    live = 0
    for url in RSS + ["https://news.google.com/rss/search?q=" + urllib.parse.quote(GNEWS_Q + " when:1d") + "&hl=en-US&gl=US&ceid=US:en"]:
        try:
            for ts, title in _parse_rss(_get(url)):
                if (ts, title) not in seen:
                    seen.add((ts, title))
                    src = "gnews" if "google" in url else "rss"
                    rows.append(f"{ts}\t{src}\t{title}\n")
                    live += 1
        except Exception:
            pass
    rows.sort()
    _append(fp, "ts\tsource\ttitle", rows)
    with open(donef, "w") as f:
        json.dump(sorted(done), f)
    return {"archive_days_added": n_days, "archive_days_total": len(done), "new_headlines": len(rows), "live_feed_items": live}


def score_titles(titles):
    """-> tone (n,), kinds (n, K) 0/1, coins (n, 20) 0/1"""
    tone, kinds, coins = [], [], []
    kre = [re.compile(p, re.I) for p in KINDS.values()]
    cre = [re.compile(p, re.I) for p in COIN_WORDS.values()]
    for t in titles:
        w = re.findall(r"[a-z\-]+", t.lower())
        p, n = sum(x in POS for x in w), sum(x in NEG for x in w)
        tone.append((p - n) / max(p + n, 1))
        kinds.append([1.0 if r.search(t) else 0.0 for r in kre])
        coins.append([1.0 if r.search(t) else 0.0 for r in cre])
    return np.array(tone), np.array(kinds).reshape(-1, len(KINDS)), np.array(coins).reshape(-1, len(COIN_WORDS))


# ------------------------------------------------------------------ daily series

def _daily_json(fp, url, parse, log):
    try:
        rows = parse(json.loads(_get(url, timeout=60)))
        if rows:
            with open(fp, "w") as f:
                json.dump(rows, f)
        return len(rows)
    except Exception as ex:
        log(os.path.basename(fp), "kept cache:", type(ex).__name__)
        return "cached"


def update_daily(data_dir, products, start_ts, log=print):
    d = os.path.join(data_dir, "alt")
    os.makedirs(d, exist_ok=True)
    st = {}
    day = lambda t: int(t) // 86400
    st["hashrate"] = _daily_json(os.path.join(d, "btc_hashrate.json"),
                                 "https://api.blockchain.info/charts/hash-rate?timespan=3years&format=json&sampled=false",
                                 lambda j: {day(v["x"]): v["y"] for v in j["values"]}, log)
    st["tx"] = _daily_json(os.path.join(d, "btc_tx.json"),
                           "https://api.blockchain.info/charts/n-transactions?timespan=3years&format=json&sampled=false",
                           lambda j: {day(v["x"]): v["y"] for v in j["values"]}, log)
    st["stables"] = _daily_json(os.path.join(d, "stablecoins.json"), "https://stablecoins.llama.fi/stablecoincharts/all",
                                lambda j: {day(v["date"]): v["totalCirculatingUSD"].get("peggedUSD", 0) for v in j}, log)
    st["tvl"] = _daily_json(os.path.join(d, "defi_tvl.json"), "https://api.llama.fi/v2/historicalChainTvl",
                            lambda j: {day(v["date"]): v["tvl"] for v in j}, log)
    # OKX: open interest (USD) and long/short account ratio, BTC, daily (history as far as the API keeps)
    st["okx_oi"] = _merge_daily(os.path.join(d, "okx_oi.json"),
                                "https://www.okx.com/api/v5/rubik/stat/contracts/open-interest-volume?ccy=BTC&period=1D",
                                lambda j: {int(r[0]) // 86400000: float(r[1]) for r in j["data"]}, log)
    st["okx_ls"] = _merge_daily(os.path.join(d, "okx_ls.json"),
                                "https://www.okx.com/api/v5/rubik/stat/contracts/long-short-account-ratio?ccy=BTC&period=1D",
                                lambda j: {int(r[0]) // 86400000: float(r[1]) for r in j["data"]}, log)
    st["etf"] = _etf(os.path.join(d, "btc_etf_flows.json"), log)
    # Hacker News crypto stories per day (incremental, oldest gaps filled a slice per run)
    hp = os.path.join(d, "hn_daily.json")
    hn = {int(k): v for k, v in json.load(open(hp)).items()} if os.path.exists(hp) else {}
    today = int(time.time()) // 86400
    todo = [k for k in range(today - 1, start_ts // 86400 - 1, -1) if k not in hn or k >= today - 2][:400]
    for k in todo:
        q = urllib.parse.quote(f"created_at_i>={k * 86400},created_at_i<{(k + 1) * 86400}")
        try:
            j = json.loads(_get("https://hn.algolia.com/api/v1/search_by_date?query=bitcoin%20crypto&optionalWords=bitcoin%20crypto"
                                f"&tags=story&hitsPerPage=0&numericFilters={q}"))
            hn[k] = j.get("nbHits", 0)
        except Exception:
            break
        time.sleep(0.05)
    json.dump(hn, open(hp, "w"))
    st["hn_days"] = len(hn)
    # Wikipedia per coin
    wp = os.path.join(d, "wiki_coins.json")
    wk = json.load(open(wp)) if os.path.exists(wp) else {}
    a = time.strftime("%Y%m%d", time.gmtime(start_ts))
    b = time.strftime("%Y%m%d", time.gmtime(time.time()))
    for p in products:
        c = p.split("-")[0]
        art = WIKI_COIN.get(c)
        if not art:
            continue
        try:
            j = json.loads(_get("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/"
                                f"{urllib.parse.quote(art)}/daily/{a}/{b}"))
            wk[c] = {str(calendar.timegm(time.strptime(i["timestamp"][:8], "%Y%m%d")) // 86400): i["views"]
                     for i in j["items"]}
        except Exception:
            pass
        time.sleep(0.1)
    json.dump(wk, open(wp, "w"))
    st["wiki_coins"] = len(wk)
    return st


def _merge_daily(fp, url, parse, log):
    old = {int(k): v for k, v in json.load(open(fp)).items()} if os.path.exists(fp) else {}
    try:
        old.update(parse(json.loads(_get(url))))
    except Exception as ex:
        log(os.path.basename(fp), "kept cache:", type(ex).__name__)
    json.dump(old, open(fp, "w"))
    return len(old)


def _etf(fp, log):
    """Farside daily US spot bitcoin ETF net flows table (US$m), rows 'DD Mon YYYY ... Total'."""
    old = {int(k): v for k, v in json.load(open(fp)).items()} if os.path.exists(fp) else {}
    try:
        page = _get("https://farside.co.uk/btc/", timeout=60)
        for row in re.findall(r"<tr[^>]*>(.*?)</tr>", page, re.S):
            cells = [re.sub(r"<[^>]+>", "", c).strip() for c in re.findall(r"<t[dh][^>]*>(.*?)</t[dh]>", row, re.S)]
            if len(cells) < 3:
                continue
            try:
                k = calendar.timegm(time.strptime(cells[0], "%d %b %Y")) // 86400
            except ValueError:
                continue
            v = cells[-1].replace(",", "")
            neg = v.startswith("(")
            v = v.strip("()")
            try:
                old[k] = -float(v) if neg else float(v)
            except ValueError:
                pass
    except Exception as ex:
        log("etf flows kept cache:", type(ex).__name__)
    json.dump(old, open(fp, "w"))
    return len(old)


def update_hourly(data_dir, start_ts, log=print):
    """Deribit DVOL (hourly, incremental) and one 25-delta skew snapshot per run."""
    d = os.path.join(data_dir, "alt")
    os.makedirs(d, exist_ok=True)
    fp = os.path.join(d, "dvol_btc.tsv")
    rows = _read_csv(fp, 2)
    t0 = int(rows[-1][0]) + 3600 if rows else int(start_ts)
    new = []
    now = int(time.time())
    try:
        while t0 < now - 3600 and len(new) < 30000:
            t1 = min(t0 + 900 * 3600, now)
            j = json.loads(_get("https://www.deribit.com/api/v2/public/get_volatility_index_data?currency=BTC"
                                f"&start_timestamp={t0 * 1000}&end_timestamp={t1 * 1000}&resolution=3600"))
            data = j["result"]["data"]
            new += [f"{int(r[0]) // 1000}\t{r[4]}\n" for r in data if int(r[0]) // 1000 >= t0]
            t0 = t1 + 1
            time.sleep(0.1)
    except Exception as ex:
        log("dvol stopped:", type(ex).__name__)
    new = sorted(set(new), key=lambda r: int(r.split("\t")[0]))
    _append(fp, "ts\tdvol", new)
    sk = "n/a"
    try:
        j = json.loads(_get("https://www.deribit.com/api/v2/public/get_book_summary_by_currency?currency=BTC&kind=option"))
        sk = _skew(j["result"])
        if sk is not None:
            _append(os.path.join(d, "skew_btc.tsv"), "ts\tskew", [f"{now}\t{sk:.4f}\n"])
    except Exception as ex:
        log("skew snapshot failed:", type(ex).__name__)
    return {"dvol_new": len(new), "skew": sk}


def _skew(books):
    """Rough 25-delta-style skew: (avg mark IV of ~10% OTM puts - ~10% OTM calls), 20-40 days out."""
    now = time.time()
    put, call = [], []
    for b in books:
        name = b.get("instrument_name", "")
        p = name.split("-")
        if len(p) != 4 or b.get("mark_iv") is None or not b.get("underlying_price"):
            continue
        try:
            exp = calendar.timegm(time.strptime(p[1], "%d%b%y")) + 8 * 3600
        except ValueError:
            continue
        days = (exp - now) / 86400
        if not 20 <= days <= 40:
            continue
        m = float(p[2]) / b["underlying_price"]
        if p[3] == "P" and 0.85 <= m <= 0.93:
            put.append(b["mark_iv"])
        if p[3] == "C" and 1.07 <= m <= 1.15:
            call.append(b["mark_iv"])
    if put and call:
        return float(np.mean(put) - np.mean(call))
    return None


# ------------------------------------------------------------------ features

def _daily_series(data_dir, name):
    fp = os.path.join(data_dir, "alt", name)
    if not os.path.exists(fp):
        return {}
    return {int(k): v for k, v in json.load(open(fp)).items()}


def _daily_to_hourly(ts, series, lag_days=1, transform=None):
    """series {day: value} -> (T,) value known at each bar (day D usable from D+1+lag days)."""
    out = np.full(len(ts), np.nan)
    if not series:
        return out
    days = np.array(sorted(series))
    vals = np.array([series[k] for k in days], float)
    if transform is not None:
        vals = transform(days, vals)
    avail = (days + 1 + lag_days) * 86400
    i = np.searchsorted(avail, ts, side="right") - 1
    ok = i >= 0
    out[ok] = vals[i[ok]]
    return out


def _pct_change_days(k):
    def f(days, v):
        out = np.full(len(v), np.nan)
        idx = {d: j for j, d in enumerate(days)}
        for j, d in enumerate(days):
            p = idx.get(d - k)
            if p is not None and v[p]:
                out[j] = v[j] / v[p] - 1
        return out
    return f


def _z(x, w):
    """rolling z-score over the previous w bars (causal), NaN-safe."""
    x = np.where(np.isfinite(x), x, np.nan)
    out = np.full(len(x), np.nan)
    c = np.nancumsum(np.nan_to_num(x))
    c2 = np.nancumsum(np.nan_to_num(x) ** 2)
    n = np.cumsum(np.isfinite(x))
    for t in range(w, len(x)):
        k = n[t] - n[t - w]
        if k > w // 4 and np.isfinite(x[t]):
            m = (c[t] - c[t - w]) / k
            v = (c2[t] - c2[t - w]) / k - m * m
            out[t] = (x[t] - m) / np.sqrt(max(v, 1e-12))
    return out


def _window_hourly(ts, ev_ts, vals, hours):
    """sum of vals for events in (t - hours, t] at each bar ts (events sorted)."""
    c = np.concatenate([np.zeros((1,) + vals.shape[1:]), np.cumsum(vals, 0)])
    hi = np.searchsorted(ev_ts, ts, side="right")
    lo = np.searchsorted(ev_ts, ts - hours * 3600, side="right")
    return c[hi] - c[lo]


def build(ts, data_dir, products, r1=None, v24=None):
    """Returns X (T, A, len(NAMES))."""
    T, A = len(ts), len(products)
    M = np.zeros((T, len(MARKET_NAMES)))
    P = np.zeros((T, A, len(ASSET_NAMES)))
    if data_dir is None:
        return np.concatenate([np.repeat(M[:, None, :], A, 1), P], -1)
    d = os.path.join(data_dir, "alt")
    rows = _read_csv(os.path.join(d, "headlines.tsv"), 3)
    col = {n: i for i, n in enumerate(MARKET_NAMES)}
    if rows:
        ev = np.array([int(r[0]) + clock.NEWS_LAG for r in rows])  # usable after a lag (1h hourly, 10 min HF)
        order = np.argsort(ev)
        ev = ev[order]
        titles = [rows[i][2] for i in order]
        tone, kinds, coins = score_titles(titles)
        one = np.ones((len(ev), 1))
        n24 = _window_hourly(ts, ev, one, 24)[:, 0]
        n7d = _window_hourly(ts, ev, one, 168)[:, 0]
        t24 = _window_hourly(ts, ev, tone[:, None], 24)[:, 0] / np.maximum(n24, 1)
        t7d = _window_hourly(ts, ev, tone[:, None], 168)[:, 0] / np.maximum(n7d, 1)
        has = n24 >= 3
        M[:, col["News tone 24h"]] = np.where(has, t24 * 4, 0)
        M[:, col["News tone shift (24h vs 7d)"]] = np.where(has, (t24 - t7d) * 6, 0)
        M[:, col["Headline volume 24h"]] = np.nan_to_num(_z(np.where(n7d > 0, n24, np.nan), 720))
        k24 = _window_hourly(ts, ev, kinds, 24) / np.maximum(n24, 1)[:, None]
        for j, k in enumerate(KINDS):
            M[:, col[f"News: {k}"]] = np.nan_to_num(_z(np.where(has, k24[:, j], np.nan), 720))
        syms = [p.split("-")[0] for p in products]
        cw = list(COIN_WORDS)
        c7 = _window_hourly(ts, ev, coins, 168)
        ct7 = _window_hourly(ts, ev, coins * tone[:, None], 168)
        for a, s in enumerate(syms):
            if s in cw:
                j = cw.index(s)
                share = c7[:, j] / np.maximum(n7d, 1)
                P[:, a, 0] = np.nan_to_num(_z(np.where(n7d > 20, share, np.nan), 720))
                P[:, a, 1] = np.where(c7[:, j] >= 3, ct7[:, j] / np.maximum(c7[:, j], 1) * 4, 0)
    hn = _daily_series(data_dir, "hn_daily.json")
    M[:, col["Hacker News crypto attention"]] = np.nan_to_num(_z(_daily_to_hourly(ts, hn, 1, lambda d, v: np.log1p(v)), 24 * 60))
    M[:, col["BTC on-chain transactions 7d change"]] = np.nan_to_num(
        _daily_to_hourly(ts, _daily_series(data_dir, "btc_tx.json"), 1, _pct_change_days(7)) * 5)
    M[:, col["BTC hash rate 14d change"]] = np.nan_to_num(
        _daily_to_hourly(ts, _daily_series(data_dir, "btc_hashrate.json"), 1, _pct_change_days(14)) * 5)
    M[:, col["Stablecoin supply 7d change"]] = np.nan_to_num(
        _daily_to_hourly(ts, _daily_series(data_dir, "stablecoins.json"), 1, _pct_change_days(7)) * 50)
    M[:, col["DeFi TVL 7d change"]] = np.nan_to_num(
        _daily_to_hourly(ts, _daily_series(data_dir, "defi_tvl.json"), 1, _pct_change_days(7)) * 8)
    dv = _read_csv(os.path.join(d, "dvol_btc.tsv"), 2)
    if dv:
        dts = np.array([int(r[0]) + 3600 for r in dv])          # hourly candle known after it closes
        dval = np.array([float(r[1]) for r in dv])
        i = np.searchsorted(dts, ts, side="right") - 1
        ok = (i >= 0) & (ts - dts[np.maximum(i, 0)] < 6 * 3600)
        dvol = np.where(ok, dval[np.maximum(i, 0)], np.nan)
        M[:, col["BTC implied vol (DVOL)"]] = np.nan_to_num(_z(dvol, 24 * 90))
        if r1 is not None and v24 is not None:
            rv = v24[:, 0] * np.sqrt(clock.BPY) * 100
            M[:, col["Implied minus realised vol"]] = np.nan_to_num(np.where(np.isfinite(dvol), (dvol - rv) / 20, 0))
    M[:, col["Open interest 1d change"]] = np.nan_to_num(
        _daily_to_hourly(ts, _daily_series(data_dir, "okx_oi.json"), 0, _pct_change_days(1)) * 10)
    ls = _daily_to_hourly(ts, _daily_series(data_dir, "okx_ls.json"), 0)
    M[:, col["Long/short account ratio"]] = np.nan_to_num(_z(ls, 24 * 60))
    etf = _daily_series(data_dir, "btc_etf_flows.json")
    if etf:
        e5 = {k: sum(etf.get(k - j, 0) for j in range(5)) for k in etf}
        M[:, col["Spot ETF net flows 5d"]] = np.nan_to_num(_daily_to_hourly(ts, e5, 1) / 1000)
    sk = _read_csv(os.path.join(d, "skew_btc.tsv"), 2)
    if sk:
        sts = np.array([int(r[0]) for r in sk])
        sv = np.array([float(r[1]) for r in sk])
        i = np.searchsorted(sts, ts, side="right") - 1
        ok = (i >= 0) & (ts - sts[np.maximum(i, 0)] < 12 * 3600)
        M[:, col["Options skew 25d"]] = np.where(ok, sv[np.maximum(i, 0)] / 5, 0)
    wk = json.load(open(os.path.join(d, "wiki_coins.json"))) if os.path.exists(os.path.join(d, "wiki_coins.json")) else {}
    for a, p in enumerate(products):
        s = wk.get(p.split("-")[0])
        if s:
            P[:, a, 2] = np.nan_to_num(_z(_daily_to_hourly(ts, {int(k): v for k, v in s.items()}, 2, lambda d, v: np.log1p(v)), 24 * 60))
    X = np.concatenate([np.repeat(M[:, None, :], A, 1), P], -1)
    return np.clip(np.nan_to_num(X), -4, 4)


def event_study(ts, R, X_alt, horizon=24):
    """For each news kind / alt signal: average next-24h market return and absolute move when the
    signal is unusually high (> 2) vs all hours. Uses only the test-free history passed in."""
    mk = R.mean(1)
    c = np.concatenate([[0], np.cumsum(np.log1p(mk))])
    T = len(mk)
    fwd = np.full(T, np.nan)
    fwd[:T - horizon] = np.expm1(c[horizon:T] - c[:T - horizon])
    ok = np.isfinite(fwd)
    base_abs = np.nanmean(np.abs(fwd))
    out = []
    for j, name in enumerate(MARKET_NAMES):
        x = X_alt[:, 0, j]
        for sign, lab in ((1, "high"), (-1, "low")):
            m = ok & (sign * x > 2)
            # count distinct episodes (signal crossing into the extreme), not hours
            ep = int(((m[1:]) & (~m[:-1])).sum())
            if ep >= 5:
                out.append(dict(signal=name, side=lab, episodes=ep, fwd_ret=float(np.nanmean(fwd[m])),
                                move_vs_normal=float(np.nanmean(np.abs(fwd[m])) / max(base_abs, 1e-9))))
    return sorted(out, key=lambda r: -abs(r["fwd_ret"]))
