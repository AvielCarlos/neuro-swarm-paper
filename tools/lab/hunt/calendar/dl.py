"""hourly USDT-perp klines, every coin ever listed (dead ones too) -> raw/SYM.npz, uint per day: ret(24) , qv(24), taker buy qv(24). resumable"""
import urllib.request, urllib.parse, re, io, zipfile, os, sys, time, numpy as np
from concurrent.futures import ThreadPoolExecutor
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"; O="/home/user/hunt/teams/calendar/raw/"
import threading,requests
_L=threading.local()
def get(u):
    if not hasattr(_L,'s'): _L.s=requests.Session()
    for i in range(6):
        try: q=_L.s.get(u,timeout=60); q.raise_for_status(); return q.content
        except Exception as e: time.sleep(1+i*2); er=e
    raise er
def ls(p,tag):
    o=[];m=""
    while 1:
        x=get(B+"?prefix="+urllib.parse.quote(p)+"&delimiter=/&marker="+urllib.parse.quote(m)).decode()
        k=re.findall(r"<Prefix>([^<]+)</Prefix>",x)[1:] if tag=="d" else re.findall(r"<Key>([^<]+\.zip)</Key>",x); o+=k
        if "<IsTruncated>true" not in x: return o
        m=re.findall(r"<NextMarker>([^<]+)<",x)[0]
def rows(key):
    z=zipfile.ZipFile(io.BytesIO(get(B+"/"+urllib.parse.quote(key))));t=z.read(z.namelist()[0]).decode().split("\n")
    return [[float(q) for q in (a[0],a[1],a[4],a[7],a[10])] for a in (l.split(",") for l in t) if len(a)>10 and a[0][:1].isdigit()]
def one(s):
    f=O+s+".npz"
    if os.path.exists(f): return
    try:
        mk=ls(f"data/futures/um/monthly/klines/{s}/1h/","f")
        last=mk[-1][-11:-4] if mk else "0000-00"
        dk=[k for k in ls(f"data/futures/um/daily/klines/{s}/1h/","f") if k[-14:-7]>last]
        R=[]
        for k in mk+dk: R+=rows(k)
        if not R: return
        A=np.array(R); A[:,0]=np.where(A[:,0]>1e14,A[:,0]/1e3,A[:,0]); A=A[np.argsort(A[:,0],kind="stable")]
        h=(A[:,0]/3.6e6).round().astype(int); d0=h[0]//24; n=h[-1]//24-d0+1; X=np.full((n*24,4),np.nan,np.float32); X[h-d0*24]=A[:,1:]
        np.savez_compressed(f+".tmp.npz",day0=d0,X=X.reshape(n,24,4)); os.replace(f+".tmp.npz",f)
    except Exception as e: print("ERR",s,repr(e)[:150],flush=True)
S=[p.split("/")[-2] for p in ls("data/futures/um/monthly/klines/","d")]; S=[s for s in S if s.endswith("USDT") and s.isascii()]
print(len(S),flush=True)
with ThreadPoolExecutor(24) as ex: list(ex.map(one,S))
print("done",len(os.listdir(O)))
