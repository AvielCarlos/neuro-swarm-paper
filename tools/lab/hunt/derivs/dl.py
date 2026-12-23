# hourly premium index (um, cm perps) and daily klines (cm perps + dated, um dated) -> per-symbol daily table; resumable
import sys, os, io, re, zipfile, urllib.request, urllib.parse, time, numpy as np
from concurrent.futures import ThreadPoolExecutor
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"; RAW="/home/user/hunt/teams/derivs/raw"
def get(u):
    for k in range(5):
        try: return urllib.request.urlopen(u,timeout=60).read()
        except Exception as e:
            err=e; time.sleep(1+2*k)
    raise err
def ls(p,tag,delim=True):
    out=[];m=""
    while 1:
        x=get(f"{B}/?prefix={urllib.parse.quote(p)}"+("&delimiter=/" if delim else "")+(f"&marker={urllib.parse.quote(m)}" if m else "")).decode()
        g=[q for q in re.findall(f"<{tag}>([^<]*)</{tag}>",x) if q!=p]; out+=g
        if "<IsTruncated>true" not in x: return out
        nm=re.findall("<NextMarker>([^<]*)",x); m=nm[0] if nm else re.findall("<Key>([^<]*)",x)[-1]
def rows(k):
    z=zipfile.ZipFile(io.BytesIO(get(f"{B}/{urllib.parse.quote(k)}"))); t=z.read(z.namelist()[0]).decode()
    a=[q.split(",") for q in t.split("\n") if q and q[0].isdigit()]
    return np.array([[float(v) for v in q[:11]] for q in a]) if a else np.zeros((0,11))
def one(j):
    kind,mk,s=j; f=f"{RAW}/{kind}_{mk}_{s}.npz"
    if os.path.exists(f): return 0
    iv="1h" if kind=="prem" else "1d"; d="premiumIndexKlines" if kind=="prem" else "klines"
    ks=[k for k in ls(f"data/futures/{mk}/monthly/{d}/{s}/{iv}/","Key") if k.endswith(".zip")]
    R=[rows(k) for k in ks]; R=[x for x in R if len(x)]
    if not R: np.savez(f,day=np.zeros(0,int),A=np.zeros((0,7))); return 0
    x=np.vstack(R); x=x[np.unique(x[:,0],return_index=True)[1]]
    ms=np.where(x[:,0]>1e14,x[:,0]/1000,x[:,0]); dd=(ms//86400000).astype(int)
    if kind=="kl": np.savez(f,day=dd,A=x[:,[1,2,3,4,5,7,8]]); return len(ks)
    u,st=np.unique(dd,return_index=True); st=list(st)+[len(dd)]; o=[]
    for i in range(len(u)):
        q=x[st[i]:st[i+1]]; o.append([q[:,4].mean(),q[:,3].min(),q[:,2].max(),q[-1,4],q[:,4].std(),q[-8:,4].mean(),len(q)])
    np.savez(f,day=u,A=np.array(o)); return len(ks)
if __name__=="__main__":
    J=[]
    L=lambda mk,d:[p.split("/")[-2] for p in ls(f"data/futures/{mk}/monthly/{d}/","Prefix")]
    J+=[("kl","cm",s) for s in L("cm","klines")]+[("kl","um",s) for s in L("um","klines") if re.search(r"_\d{6}$",s)]
    J+=[("prem","cm",s) for s in L("cm","premiumIndexKlines")]
    J+=[("prem","um",s) for s in L("um","premiumIndexKlines")]
    print(len(J),flush=True); n=[0,0]
    def w(j):
        try: one(j)
        except Exception as e: n[1]+=1; print("fail",j,repr(e)[:100],flush=True)
        n[0]+=1
        if n[0]%50==0: print(n,int(time.time()),flush=True)
    with ThreadPoolExecutor(24) as p: list(p.map(w,J))
    print("done",n)
