"""Research only: long free daily history of stock, bond, commodity, currency and volatility markets.
out/yahoo.npz   (days, symbols, 6): open, high, low, close, adjusted close, volume
out/fred.json   {series: [[day, value], ...]}     out/cot.json.gz  weekly futures positions (CFTC)     out/vx.json  VIX futures (Cboe)
out/bis.json    central-bank policy rates by country, used where FRED does not answer. Each source runs on its own, so a slow one cannot hold up the rest."""
import csv
import gzip
import io
import json
import os
import threading
import time

import numpy as np
import requests

S = requests.Session()
S.headers["User-Agent"] = "Mozilla/5.0"
FUNDS = """SPY QQQ DIA IWM MDY IJR RSP VTV VUG IWD IWF IWN IWO USMV SPLV MTUM QUAL VLUE SPHB SPHQ SCHD VIG DVY SDY PFF
XLK XLF XLE XLV XLI XLP XLY XLU XLB XLRE XLC SMH SOXX IBB XBI KRE KBE XHB ITB XRT XME XOP OIH GDX GDXJ ITA IYT IYR VNQ IGV HACK TAN URA LIT ICLN MOO JETS KIE IHI
EFA EEM VWO IEMG EWJ EWG EWU EWC EWA EWH EWT EWY EWZ EWW EWS EWP EWI EWQ EWL EWD EWN EWK EWO EZA TUR ECH EPU EIDO THD EWM INDA PIN EPI FXI MCHI ASHR RSX ARGT GREK EPOL EIS EPHE VNM QAT UAE KSA NORW EDEN EFNL ENZL EIRL FM
SHY IEI IEF TLH TLT EDV ZROZ GOVT AGG BND LQD VCIT VCSH HYG JNK SJNK EMB PCY EMLC BWX IGOV TIP STIP VTIP MUB HYD MBB BKLN FLOT BIL SHV CWB
GLD IAU SLV PPLT PALL DBC GSG PDBC USCI DBA DBB DBE DBO DBP DBS USO USL BNO UNG UNL UGA CPER CORN WEAT SOYB CANE NIB JO COW
UUP UDN FXE FXY FXB FXA FXC FXF FXS CEW CYB DBV BZF
VIXY VXX VIXM VXZ SVXY UVXY SH PSQ TBT TBF
BTAL DBMF KMLM CTA WTMF MNA HDGE""".split()
INDEX = """^GSPC ^NDX ^RUT ^VIX ^VIX3M ^VIX9D ^VIX6M ^VVIX ^SKEW ^MOVE ^OVX ^GVZ ^IRX ^FVX ^TNX ^TYX DX-Y.NYB
EURUSD=X GBPUSD=X AUDUSD=X NZDUSD=X JPY=X CHF=X CAD=X NOK=X SEK=X MXN=X ZAR=X BRL=X INR=X KRW=X SGD=X PLN=X HUF=X CZK=X TRY=X ILS=X THB=X IDR=X PHP=X TWD=X CNY=X CLP=X COP=X
ES=F NQ=F YM=F RTY=F ZB=F ZN=F ZF=F ZT=F CL=F BZ=F NG=F RB=F HO=F GC=F SI=F HG=F PL=F PA=F ZC=F ZW=F KE=F ZS=F ZM=F ZL=F KC=F SB=F CC=F CT=F OJ=F LE=F HE=F GF=F""".split()
FRED = """DFF DGS3MO DGS1 DGS2 DGS5 DGS10 DGS30 DFII10 T10YIE T10Y2Y BAA10Y AAA10Y NFCI ANFCI STLFSI4 ICSA WALCL RRPONTSYD WTREGEN M2SL CPIAUCSL UNRATE UMCSENT
IR3TIB01USM156N IR3TIB01EZM156N IR3TIB01JPM156N IR3TIB01GBM156N IR3TIB01AUM156N IR3TIB01NZM156N IR3TIB01CAM156N IR3TIB01CHM156N IR3TIB01NOM156N IR3TIB01SEM156N IR3TIB01MXM156N IR3TIB01ZAM156N IR3TIB01KRM156N IR3TIB01PLM156N IR3TIB01HUM156N IR3TIB01CZM156N IR3TIB01ILM156N
IRLTLT01DEM156N IRLTLT01JPM156N IRLTLT01GBM156N IRLTLT01AUM156N IRLTLT01CAM156N IRLTLT01CHM156N""".split()


def get(u, n=4, timeout=60, **k):
    q = None
    for i in range(n):
        try:
            q = S.get(u, timeout=timeout, **k)
            if q.status_code == 200:
                return q
            if q.status_code == 404:
                return None
        except requests.RequestException:
            pass
        time.sleep(3 * (i + 1))
    print("gave up on", u, q is not None and q.status_code, flush=True)
    return None


def dn(s):
    return int((np.datetime64(s[:10]) - np.datetime64("1970-01-01")).astype(int))


def yahoo():
    rows, D0 = {}, 8035                                   # 1 Jan 1992
    T = int(time.time() // 86400) - D0
    for s in FUNDS + INDEX:                                # full days only: today's unfinished bar is dropped
        q = get(f"https://query1.finance.yahoo.com/v8/finance/chart/{requests.utils.quote(s)}?period1=694224000&period2={int(time.time())}&interval=1d&events=div%2Csplit")
        time.sleep(.4)
        try:
            r = q.json()["chart"]["result"][0]
            b, off = r["indicators"]["quote"][0], r["meta"].get("gmtoffset") or 0
            a = np.full((T, 6), np.nan, np.float32)
            adj = (r["indicators"].get("adjclose") or [{}])[0].get("adjclose") or b["close"]
            for i, t in enumerate(r["timestamp"]):
                d = (t + off) // 86400 - D0
                if 0 <= d < T and b["close"][i] is not None:
                    a[d] = [np.nan if x is None else x for x in (b["open"][i], b["high"][i], b["low"][i], b["close"][i], adj[i], b["volume"][i])]
            rows[s] = a
        except Exception as ex:
            print("no data", s, type(ex).__name__, flush=True)
    np.savez_compressed("out/yahoo.npz", syms=np.array(list(rows)), day0=D0, A=np.stack(list(rows.values()), 1))
    print("yahoo", len(rows), "of", len(FUNDS + INDEX), flush=True)


def fred():
    fred = {}
    miss = 0
    for s in FRED:
        if miss > 2 and not fred:
            break
        q = get(f"https://fred.stlouisfed.org/graph/fredgraph.csv?id={s}", 1, 15, headers={"User-Agent": "paper-swarm-research/1.0"})
        miss += q is None
        if q and "," in q.text[:200]:
            fred[s] = [[dn(a), float(b)] for a, b in (r[:2] for r in list(csv.reader(io.StringIO(q.text)))[1:] if len(r) > 1) if b not in ("", ".")]
        time.sleep(.5)
    json.dump(fred, open("out/fred.json", "w"), separators=(",", ":"))
    print("fred", len(fred), "of", len(FRED), flush=True)


def bis():
    areas = "US XM GB AU NZ JP CH CA NO SE MX ZA KR PL HU CZ IL".split()
    out = {}
    for a in areas:
        q = get(f"https://stats.bis.org/api/v1/data/WS_CBPOL/D.{a}/all?format=csv&startPeriod=1992-01-01", 2, 40)
        if q:
            r = list(csv.DictReader(io.StringIO(q.text)))
            out[a] = [[dn(x["TIME_PERIOD"]), float(x["OBS_VALUE"])] for x in r if x.get("OBS_VALUE") not in (None, "", "NaN")]
    json.dump(out, open("out/bis.json", "w"), separators=(",", ":"))
    print("bis", {k: len(v) for k, v in out.items()}, flush=True)


def cot():
    cols = "report_date_as_yyyy_mm_dd,market_and_exchange_names,cftc_contract_market_code,open_interest_all,noncomm_positions_long_all,noncomm_positions_short_all,comm_positions_long_all,comm_positions_short_all,nonrept_positions_long_all,nonrept_positions_short_all"
    rows, k = [], 0
    while True:
        q = get("https://publicreporting.cftc.gov/resource/6dca-aqww.json", params={
            "$select": cols, "$where": "open_interest_all > 20000 AND report_date_as_yyyy_mm_dd > '1998-01-01'", "$order": ":id", "$limit": 50000, "$offset": k})
        j = q.json() if q else []
        rows += [[dn(x["report_date_as_yyyy_mm_dd"]), x.get("cftc_contract_market_code"), x.get("market_and_exchange_names")] + [int(float(x.get(c, 0) or 0)) for c in cols.split(",")[3:]] for x in j]
        k += 50000
        if len(j) < 50000:
            break
    with gzip.open("out/cot.json.gz", "wt") as f:
        f.write(json.dumps(rows, separators=(",", ":")))
    print("cot rows", len(rows), flush=True)


def vix():
    vx = {}
    for y in range(2013, 2028):                            # monthly VIX futures expire 30 days before the next month's third Friday
        for m in range(1, 13):
            n = np.datetime64(f"{y + (m == 12)}-{m % 12 + 1:02d}-01")
            fri = n + (4 - (int(n.astype(int)) + 3) % 7) % 7 + 14
            for e in (fri - 30, fri - 31):
                q = get(f"https://cdn.cboe.com/data/us/futures/market_statistics/historical_data/VX/VX_{e}.csv", 1)
                if q:
                    vx[str(e)] = [[dn(r[0]) if "-" in r[0] else dn(f"{r[0][6:]}-{r[0][:2]}-{r[0][3:5]}"), float(r[5]), float(r[6])]
                                  for r in csv.reader(io.StringIO(q.text)) if len(r) > 6 and r[0][:1].isdigit()]
                    break
    json.dump(vx, open("out/vx.json", "w"), separators=(",", ":"))
    print("vix futures", len(vx), flush=True)


jobs = [threading.Thread(target=f, daemon=True) for f in (yahoo, fred, bis, cot, vix)]
for j in jobs:
    j.start()
end = time.time() + 25 * 60
for j in jobs:
    j.join(max(1, end - time.time()))
print("not finished:", [n for n, j in zip("yahoo fred bis cot vix".split(), jobs) if j.is_alive()], flush=True)
os._exit(0)
