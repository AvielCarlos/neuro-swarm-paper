"""Every Binance USDT perpetual ever listed, delisted ones included: daily perp + spot candles, funding. Official public archive."""
import sys,re,io,zipfile,urllib.request as u,numpy as np,time
from concurrent.futures import ThreadPoolExecutor as TP
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision";kind=sys.argv[1]
import requests,threading
loc=threading.local();lost=[]
def get(x):
    for i in range(8):
        try:
            if not hasattr(loc,'s'): loc.s=requests.Session()
            q=loc.s.get(x,timeout=20)
            if q.status_code==404: return b''
            if q.status_code==200: return q.content
        except Exception: loc.s=requests.Session()
        time.sleep(.5+i)
    lost.append(x);return b''
def ls(prefix,tag):
    out=[];m=''
    while 1:
        s=get(f'{B}?delimiter=/&prefix={prefix}&marker={m}').decode();g=re.findall(tag,s);out+=g
        if '<IsTruncated>true' not in s or not g: return out
        m=re.findall('<NextMarker>([^<]*)',s);m=m[0] if m else g[-1]
perp=[p.split('/')[-2] for p in ls('data/futures/um/monthly/klines/','<Prefix>([^<]*/)</Prefix>') if p.count('/')==6]
perp=[s for s in perp if s.endswith('USDT')]
pre={'perp':'data/futures/um/monthly/klines/{}/1d/','spot':'data/spot/monthly/klines/{}/1d/','fund':'data/futures/um/monthly/fundingRate/{}/'}[kind]
with TP(24) as ex:
    keys=[k for g in ex.map(lambda s:ls(pre.format(s),'<Key>([^<]*\\.zip)</Key>'),perp) for k in g];print(kind,len(perp),'symbols',len(keys),'files',flush=True)
    def one(k):
        b=get(f'{B}/{k}')
        if not b: return []
        z=zipfile.ZipFile(io.BytesIO(b));s=z.read(z.namelist()[0]).decode().split('\n');sym=k.split('/')[-2 if kind=='fund' else -3];o=[]
        for l in s:
            c=l.split(',')
            if len(c)<3 or not c[0].isdigit(): continue
            t=int(c[0]);t=t//1000 if t>1e14 else t
            o.append((sym,t//1000,float(c[2])) if kind=='fund' else (sym,t//1000,float(c[4]),float(c[2]),float(c[3]),float(c[7])))
        return o
    rows=[];t0=time.time()
    for n_,g in enumerate(ex.map(one,keys)):
        rows+=g
        if n_%2000==0: print(n_,round(time.time()-t0),'s lost',len(lost),flush=True)
S=sorted({r[0] for r in rows});ix={s:i for i,s in enumerate(S)};d=np.array([r[1]//86400 for r in rows]);d0=d.min();n=d.max()-d0+1
i=np.array([ix[r[0]] for r in rows]);A=np.zeros((n,len(S),1 if kind=='fund' else 4))
if kind=='fund': np.add.at(A[:,:,0],(d-d0,i),[r[2] for r in rows])   # sum of the day's payments (stamped at payment time)
else: A[d-d0,i]=[r[2:] for r in rows]
np.savez_compressed(f'/tmp/bn/{kind}.npz',syms=S,day0=d0,A=A);print(kind,A.shape,'done, lost',len(lost))
