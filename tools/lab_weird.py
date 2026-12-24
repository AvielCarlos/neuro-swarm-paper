"""Research only: free public daily series that look unrelated to markets, for the "weird data" tests.
out/weird.json.gz   {name: [[days since 1970, value], ...]}. Each source runs on its own, so a slow one cannot hold up the rest."""
import csv
import datetime
import gzip
import io
import json
import os
import threading
import time

import requests

UA = {"User-Agent": "research-script/1.0"}
E0 = datetime.date(1970, 1, 1)
OUT = {}


def get(u, n=3, timeout=60):
    q = None
    for i in range(n):
        try:
            q = requests.get(u, headers=UA, timeout=timeout)
            if q.status_code == 200:
                return q
        except requests.RequestException as e:
            q = e
        time.sleep(3 * (i + 1))
    raise RuntimeError(f"{u[:90]}: {q}")


def dn(y, m, d):
    return (datetime.date(int(y), int(m), int(d)) - E0).days


def sun():
    ap, sn, fl = [], [], []
    for l in get("https://kp.gfz.de/app/files/Kp_ap_Ap_SN_F107_since_1932.txt").text.splitlines():
        p = l.split()
        if l.startswith("#") or len(p) < 27 or int(p[0]) < 1990:
            continue
        d = dn(*p[:3])
        for o, v in ((ap, p[23]), (sn, p[24]), (fl, p[25])):
            if float(v) >= 0:
                o.append([d, float(v)])
    OUT.update(magnetic_storms=ap, sunspots=sn, solar_radio=fl)


def quakes():
    n = {}
    for y in range(1995, datetime.date.today().year + 1):
        t = get(f"https://earthquake.usgs.gov/fdsnws/event/1/query?format=csv&starttime={y}-01-01&endtime={y + 1}-01-01&minmagnitude=5").text
        for r in csv.DictReader(io.StringIO(t)):
            d = dn(*r["time"][:10].split("-"))
            n[d] = n.get(d, 0) + 10 ** (float(r["mag"]) - 5)
    OUT["earthquakes"] = [[d, round(n.get(d, 0), 3)] for d in range(min(n), max(n) + 1)]


def air():
    for k, f in (("ao", "ao.cdas.z1000.19500101_current.csv"), ("nao", "nao.cdas.z500.19500101_current.csv"),
                 ("pna", "pna.cdas.z500.19500101_current.csv"), ("aao", "aao.cdas.z700.19790101_current.csv")):
        try:
            t = get(f"https://ftp.cpc.ncep.noaa.gov/cwlinks/norm.daily.{f}").text
            OUT["air_" + k] = [[dn(*r[:3]), float(r[3])] for r in csv.reader(io.StringIO(t))
                               if len(r) > 3 and r[0].isdigit() and int(r[0]) >= 1990 and r[3].strip()]
        except (RuntimeError, ValueError) as e:
            print("air", k, e, flush=True)


def spin():
    o = []
    for l in get("https://hpiers.obspm.fr/iers/eop/eopc04/eopc04.1962-now").text.splitlines():
        p = l.split()
        if len(p) > 12 and p[0].isdigit() and int(p[0]) >= 1990:
            o.append([dn(*p[:3]), float(p[12])])  # LOD column of the C04 (20) layout
    OUT["length_of_day"] = o


def co2():
    t = get("https://gml.noaa.gov/webdata/ccgg/trends/co2/co2_daily_mlo.csv").text
    OUT["co2"] = [[dn(*r[:3]), float(r[4])] for r in csv.reader(l for l in t.splitlines() if l and l[0] != "#")
                  if r[0].strip().isdigit() and int(r[0]) >= 1990]


def rivers():
    for k, s in (("delaware", "01463500"), ("mississippi", "07010000"), ("potomac", "01646500"), ("colorado", "09380000")):
        try:
            j = get(f"https://waterservices.usgs.gov/nwis/dv/?format=json&sites={s}&parameterCd=00060&statCd=00003"
                    f"&startDT=1995-01-01&endDT={datetime.date.today()}", timeout=120).json()
            v = j["value"]["timeSeries"][0]["values"][0]["value"]
            OUT["river_" + k] = [[dn(*q["dateTime"][:10].split("-")), float(q["value"])] for q in v if float(q["value"]) >= 0]
        except (RuntimeError, ValueError, LookupError) as e:
            print("river", k, e, flush=True)


WIKI = """Moon Astrology Pizza Cat Dream Chess Yoga Volcano Shark Coffee Tornado Poker Insomnia Unidentified_flying_object
Full_moon Ghost Headache Divorce Lottery Buddhism""".split()


def wiki():
    end = datetime.date.today().strftime("%Y%m%d")
    for a in WIKI:
        try:
            j = get("https://wikimedia.org/api/rest_v1/metrics/pageviews/per-article/en.wikipedia/all-access/user/"
                    f"{a}/daily/20150701/{end}").json()
            OUT["wiki_" + a.lower()] = [[dn(q["timestamp"][:4], q["timestamp"][4:6], q["timestamp"][6:8]), q["views"]] for q in j["items"]]
        except (RuntimeError, ValueError, LookupError) as e:
            print("wiki", a, e, flush=True)
        time.sleep(.5)


def run(f):
    try:
        f()
    except Exception as e:  # one broken source must not stop the others
        print("FAILED", f.__name__, repr(e)[:200], flush=True)


if __name__ == "__main__":
    os.makedirs("out", exist_ok=True)
    ts = [threading.Thread(target=run, args=(f,), daemon=True) for f in (sun, quakes, air, spin, co2, rivers, wiki)]
    for t in ts:
        t.start()
    stop = time.time() + 720
    for t in ts:
        t.join(max(1, stop - time.time()))
    got = {k: v for k, v in dict(OUT).items() if v}
    with gzip.open("out/weird.json.gz", "wt") as f:
        json.dump(got, f)
    for k, v in sorted(got.items()):
        print(k, len(v), E0 + datetime.timedelta(v[0][0]), E0 + datetime.timedelta(v[-1][0]), "last", v[-1][1], flush=True)
    os._exit(0)
