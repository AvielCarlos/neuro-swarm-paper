"""'Semantic' and macro context: free public daily series, aligned without look-ahead.

- Crypto Fear & Greed index (alternative.me): crowd sentiment composite.
- Wikipedia daily pageviews for Bitcoin / Cryptocurrency / Ethereum: public attention.
- FRED (St. Louis Fed): VIX, S&P 500, Nasdaq, broad dollar index, 10-year Treasury yield.

A daily value dated D is only used from D+2 00:00 UTC (publication lag margin), so
backtests never see a number before it could have been downloaded.
"""
import csv
import io
import json
import os
import time
import urllib.request
from datetime import datetime, timezone

import numpy as np

UA = {"User-Agent": "paper-swarm-research/1.0 (educational paper-trading project)"}
FRED = ["VIXCLS", "SP500", "NASDAQCOM", "DTWEXBGS", "DGS10"]
WIKI = ["Bitcoin", "Cryptocurrency", "Ethereum"]
NAMES = ["Fear & Greed level", "Fear & Greed 7d change", "Wikipedia crypto attention",
         "Wikipedia attention 7d change", "VIX level", "VIX 5d change", "S&P 500 5d return",
         "S&P 500 20d return", "Nasdaq 5d return", "US dollar 5d change", "10y yield 5d change"]
LAG_DAYS = 2


YAHOO = {"VIXCLS": "%5EVIX", "SP500": "%5EGSPC", "NASDAQCOM": "%5EIXIC", "DTWEXBGS": "DX-Y.NYB", "DGS10": "%5ETNX"}
YAHOO_SCALE = {}


def _get(url, timeout=40):
    req = urllib.request.Request(url, headers=UA)
    with urllib.request.urlopen(req, timeout=timeout) as r:
        return r.read().decode()


def _save(d, name, rows):
    with open(os.path.join(d, name + ".json"), "w") as f:
        json.dump(rows, f)


def _load(d, name):
    p = os.path.join(d, name + ".json")
    if os.path.exists(p):
        with open(p) as f:
            return {int(k): v for k, v in json.load(f).items()}
    return {}


def _day(s):
    return int(datetime.strptime(s, "%Y-%m-%d").replace(tzinfo=timezone.utc).timestamp()) // 86400


def update(data_dir, start_day):
    """Refresh every series; on failure keep the cached copy. Returns status dict."""
    d = os.path.join(data_dir, "ext")
    os.makedirs(d, exist_ok=True)
    status = {}
    try:
        j = json.loads(_get("https://api.alternative.me/fng/?limit=0&format=json"))
        rows = {int(x["timestamp"]) // 86400: float(x["value"]) for x in j["data"]}
        _save(d, "fng", rows)
        status["fng"] = len(rows)
    except Exception as ex:
        status["fng"] = f"failed: {ex}"
    s = datetime.fromtimestamp(start_day * 86400, tz=timezone.utc).strftime("%Y%m%d")
    e = datetime.now(timezone.utc).strftime("%Y%m%d")
    for art in WIKI:
        try:
            j = json.loads(_get("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/"
                                f"en.wikipedia/all-access/user/{art}/daily/{s}/{e}"))
            rows = {_day(x["timestamp"][:4] + "-" + x["timestamp"][4:6] + "-" + x["timestamp"][6:8]): float(x["views"])
                    for x in j["items"]}
            _save(d, "wiki_" + art, rows)
            status["wiki_" + art] = len(rows)
        except Exception as ex:
            status["wiki_" + art] = f"failed: {ex}"
        time.sleep(0.5)
    for sid in FRED:
        try:   # primary: FRED; fallback: Yahoo Finance daily chart (same series, public)
            try:
                txt = _get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={sid}", timeout=20)
                rows = {}
                for r in list(csv.reader(io.StringIO(txt)))[1:]:
                    if len(r) == 2 and r[1] not in (".", ""):
                        rows[_day(r[0])] = float(r[1])
                src = "fred"
            except Exception:
                j = json.loads(_get("https://query1.finance.yahoo.com/v8/finance/chart/"
                                    f"{YAHOO[sid]}?range=5y&interval=1d", timeout=30))["chart"]["result"][0]
                rows = {}
                for t, v in zip(j["timestamp"], j["indicators"]["quote"][0]["close"]):
                    if v is not None:
                        rows[int(t) // 86400] = float(v) * (YAHOO_SCALE.get(sid, 1.0))
                src = "yahoo"
            _save(d, sid, rows)
            status[sid] = f"{len(rows)} ({src})"
        except Exception as ex:
            status[sid] = f"failed: {ex}"
        time.sleep(0.5)
    return status


def _daily(series, days):
    """Forward-filled daily array over `days` (value known at end of that day)."""
    out = np.full(len(days), np.nan)
    last = np.nan
    keys = sorted(series)
    i = 0
    for k, dd in enumerate(days):
        while i < len(keys) and keys[i] <= dd:
            last = series[keys[i]]
            i += 1
        out[k] = last
    return out


def build(data_dir, ts):
    """Returns (T, len(NAMES)) market-wide context features for hourly bars ts."""
    d = os.path.join(data_dir, "ext")
    hour_day = ts // 86400
    days = np.arange(hour_day[0] - 60, hour_day[-1] + 1)
    idx = hour_day - LAG_DAYS - days[0]           # the newest day usable at each hour
    S = {}
    for name in ["fng"] + ["wiki_" + a for a in WIKI] + FRED:
        S[name] = _daily(_load(d, name), days)

    def lagged(x, k):
        y = np.full_like(x, np.nan)
        y[k:] = x[k:] - x[:-k]
        return y

    def z(x, w=30):
        out = np.full_like(x, np.nan)
        for k in range(w, len(x)):
            seg = x[k - w:k]
            sd = np.nanstd(seg)
            out[k] = (x[k] - np.nanmean(seg)) / sd if sd > 0 else 0
        return out

    fng = S["fng"]
    wiki = np.log(np.nansum([S["wiki_" + a] for a in WIKI], 0) + 1)
    wiki[np.all([np.isnan(S["wiki_" + a]) for a in WIKI], 0)] = np.nan
    vix = np.log(S["VIXCLS"])
    lsp, lnq = np.log(S["SP500"]), np.log(S["NASDAQCOM"])
    feats = [
        (fng - 50) / 25, lagged(fng, 7) / 25,
        z(wiki) / 2, lagged(wiki, 7) / 0.3,
        (vix - np.log(18)) / 0.35, lagged(vix, 5) / 0.2,
        lagged(lsp, 5) / 0.03, lagged(lsp, 20) / 0.06, lagged(lnq, 5) / 0.04,
        lagged(np.log(S["DTWEXBGS"]), 5) / 0.01, lagged(S["DGS10"], 5) / 0.15,
    ]
    D = np.stack(feats, 1)
    D = np.nan_to_num(np.clip(D, -4, 4))
    idx = np.clip(idx, 0, len(days) - 1)
    return D[idx]
