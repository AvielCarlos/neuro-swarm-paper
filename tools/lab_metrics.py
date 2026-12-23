"""Research only: end-of-day open interest and long/short ratios for every Binance perpetual (public archive).
usage: lab_metrics.py SHARD SHARDS -> out/metrics_SHARD.npz     |  lab_metrics.py join"""
import glob, io, os, re, sys, threading, time, zipfile
from concurrent.futures import ThreadPoolExecutor
import numpy as np, requests
B = "https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
loc, lost = threading.local(), []
os.makedirs("out", exist_ok=True)
if sys.argv[1] == "join":
    zs = [np.load(f) for f in sorted(glob.glob("out/**/metrics_*.npz", recursive=True))]
    os.makedirs("data/lab", exist_ok=True)
    np.savez_compressed("data/lab/metrics.npz", syms=np.concatenate([z["syms"] for z in zs]), day0=zs[0]["day0"],
                        A=np.concatenate([z["A"] for z in zs], 1))
    print(sum(int(z["lost"]) for z in zs), "files lost")
    sys.exit()


def get(u):
    for i in range(8):
        try:
            if not hasattr(loc, "s"):
                loc.s = requests.Session()
            q = loc.s.get(u, timeout=20)
            if q.status_code == 404:
                return b""
            if q.status_code == 200:
                return q.content
        except requests.RequestException:
            loc.s = requests.Session()
        time.sleep(.5 + i)
    lost.append(u)
    return b""


def ls(prefix, tag):
    out, m = [], ""
    while True:
        s = get(f"{B}?delimiter=/&prefix={prefix}&marker={m}").decode()
        g = re.findall(tag, s)
        out += g
        if "<IsTruncated>true" not in s or not g:
            return out
        n = re.findall("<NextMarker>([^<]*)", s)
        m = n[0] if n else g[-1]


k, n = int(sys.argv[1]), int(sys.argv[2])
P = "data/futures/um/daily/metrics/"
syms = sorted(p.split("/")[-2] for p in ls(P, "<Prefix>([^<]*/)</Prefix>") if p.endswith("USDT/"))[k::n]
D0 = 18262                                     # 1 Jan 2020
A = np.zeros((int(time.time() // 86400) - D0, len(syms), 5), np.float32)


def one(q):
    j, key = q
    b = get(f"{B}/{key}")
    if not b:
        return
    z = zipfile.ZipFile(io.BytesIO(b))
    c = z.read(z.namelist()[0]).decode().strip().split("\n")[-1].split(",")
    d = int((np.datetime64(key[-14:-4]) - np.datetime64("1970-01-01")).astype(int)) - D0
    if 0 <= d < len(A) and len(c) >= 7:
        A[d, j] = [float(x.strip('"') or 0) for x in (c[2], c[3], c[4], c[5], c[6])]


with ThreadPoolExecutor(40) as ex:
    keys = [(j, x) for j, g in enumerate(ex.map(lambda s: ls(f"{P}{s}/", "<Key>([^<]*-20\\d\\d-\\d\\d-\\d\\d\\.zip)</Key>"), syms)) for x in g]
    print(len(syms), "symbols", len(keys), "files", flush=True)
    list(ex.map(one, keys))
np.savez_compressed(f"out/metrics_{k}.npz", syms=syms, day0=D0, A=A, lost=len(lost))
print("lost", len(lost))
