"""Binance hourly perp klines + daily spot klines -> daily who-trades-and-how features per coin. Resumable. Prints coverage only."""
import sys; sys.path.insert(0,'/home/user/hunt')
import io,os,re,zipfile,time,urllib.request,urllib.parse,numpy as np
from concurrent.futures import ThreadPoolExecutor
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/"
S=[str(s) for s in np.load('/home/user/hunt/data/perp.npz')['syms']]
def get(u):
    for k in range(7):
        try: return urllib.request.urlopen(B+u,timeout=40).read()
        except Exception as e:
            if getattr(e,'code',0)==404: return b''
            time.sleep(1.5**k)
    raise RuntimeError(u)
def ls(p):
    o=[];m=''
    while 1:
        x=get('?prefix='+urllib.parse.quote(p)+'&marker='+urllib.parse.quote(m)).decode()
        k=re.findall(r'<Key>(.*?)</Key>',x);o+=[q for q in k if q.endswith('.zip')]
        if '<IsTruncated>true' not in x or not k:return o
        m=k[-1]
def rows(k):
    b=get(urllib.parse.quote(k))
    if not b:return []
    z=zipfile.ZipFile(io.BytesIO(b));t=z.read(z.namelist()[0]).decode().split('\n')
    return [[float(v) for v in l.split(',')[:11]] for l in t if l and l[0].isdigit()]
def table(kind,s,iv):
    a=ls(f'data/{kind}/monthly/klines/{s}/{iv}/')
    if not a:return np.zeros((0,11)),0
    last=re.search(r'(\d{4}-\d\d)\.zip',a[-1]).group(1)
    if last>='2026-10': a+=[k for k in ls(f'data/{kind}/daily/klines/{s}/{iv}/{s}-{iv}-2026') if re.search(r'(\d{4}-\d\d)-\d\d\.zip',k).group(1)>last]
    R=[]
    for k in a:R+=rows(k)
    R=np.array(R)
    R[:,0]=np.where(R[:,0]>1e14,R[:,0]/1000,R[:,0])
    _,i=np.unique(R[:,0],return_index=True);return R[i],len(a)
K=['qv','n','tb','hours','rv','bv','r3','neg','imb_r','imb2','absr','rmaxabs','vup','vdn','rhiv','rlov','last6','vtop','lasthvwap']
def one(s):
    f=f'part/{s}.npz'
    if os.path.exists(f):return 0
    R,nf=table('futures/um',s,'1h')
    base=re.sub(r'^(1000000|10000|1000|1M)(?=[A-Z])','',s)
    P,ns=table('spot',base,'1d')
    d0=18262;d=((R[:,0]//86400000)-d0).astype(int) if len(R) else np.zeros(0,int)
    T=int(max(d.max() if len(d) else 0,(P[-1,0]//86400000-d0) if len(P) else 0))+1
    A=np.full((T,len(K)+3),np.nan)
    if len(R):
        O,Cc,q,n,tq=R[:,1],R[:,4],R[:,7],R[:,8],R[:,10]
        pc=np.r_[O[0],Cc[:-1]];pc=np.where(np.r_[True,np.diff(R[:,0])!=3600000],O,pc)
        x=np.log(np.maximum(Cc,1e-30)/np.maximum(pc,1e-30));im=2*tq-q
        for a,b in zip(*[np.r_[0,np.where(np.diff(d))[0]+1],np.r_[np.where(np.diff(d))[0]+1,len(d)]]):
            if d[a]<0:continue
            y=x[a:b];v=q[a:b];m=im[a:b];med=np.median(v);w=np.abs(y)
            vw=(R[a:b,7].sum()/max(R[a:b,5].sum(),1e-30))
            A[d[a],:len(K)]=[v.sum(),n[a:b].sum(),tq[a:b].sum(),b-a,(y*y).sum(),np.pi/2*(w[1:]*w[:-1]).sum(),(y**3).sum(),(y*y*(y<0)).sum(),
              (m*y).sum(),(m*m).sum(),w.sum(),y[w.argmax()],v[y>0].sum(),v[y<0].sum(),y[v>med].sum(),y[v<=med].sum(),y[-6:].sum(),v.max(),np.log(max(Cc[b-1],1e-30)/max(vw,1e-30))]
    if len(P):
        i=(P[:,0]//86400000-d0).astype(int);g=i>=0;A[i[g],len(K):]=P[g][:,[7,8,10]]
    np.savez_compressed(f[:-4]+'.tmp.npz',A=A.astype(np.float64),nf=nf,ns=ns);os.replace(f[:-4]+'.tmp.npz',f);return 1
if __name__=='__main__':
    t=time.time();D=0
    def g(s):
        try:one(s);return ''
        except Exception as e:return f'{s} {e!r}'
    with ThreadPoolExecutor(24) as ex:
        for i,e in enumerate(ex.map(g,S)):
            if e:print('ERR',e,flush=True)
            if i%50==0:print(i,len(S),int(time.time()-t),flush=True)
    print('DONE',int(time.time()-t))
