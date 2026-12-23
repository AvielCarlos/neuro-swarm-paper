"""Idea lab: daily, 50 coins, trades one hour after the signal, 0.2%/side, shorts earn/pay real funding when known.
DISC = idea may be tuned here. EXAM = opened once per family with the one setting chosen on DISC."""
import sys,json,csv;sys.path.insert(0,'/home/user/neuro-swarm-paper')
import numpy as np,os
from swarm import edges
cfg=json.load(open('/tmp/cfg.json'));P=cfg['products'];root='/home/user/neuro-swarm-paper/data'
C='/tmp/labcache.npz'
if not os.path.exists(C):
    ts=np.load('/tmp/ts.npy');R=np.nan_to_num(np.load('/tmp/R.npy').astype(float));X=np.load('/tmp/X.npy',mmap_mode='r')
    live=np.zeros(R.shape,bool)
    for a in range(0,len(X),4000): live[a:a+4000]=np.abs(X[a:a+4000]).sum(2)>0
    F=edges.funding(root,ts,P); V=np.zeros(R.shape);ix={t:i for i,t in enumerate(ts)}
    for j,p in enumerate(P):
        for r in csv.reader(open(f'{root}/{p}.csv')):
            if r[0]!='ts' and int(r[0]) in ix: V[ix[int(r[0])],j]=float(r[4])*float(r[5])
    np.savez(C,ts=ts,R=R,live=live,F=F,V=V)
z=np.load(C);ts,Rh,liveh,Fh,Vh=[z[k] for k in('ts','R','live','F','V')]
# decision bars: hour whose bar starts 23:00 UTC (closes 00:00). R[t] = close t -> t+1. execute at t+1.
D=np.where((ts//3600)%24==23)[0];D=D[(D>24*2)&(D<len(ts)-26)]
L=np.log1p(np.clip(Rh,-.95,None));cL=np.vstack([np.zeros((1,Rh.shape[1])),np.cumsum(L,0)])
def lr(a,b): return cL[b]-cL[a]            # log return of bars a..b-1
r1=np.stack([lr(d-24,d) for d in D])       # known at decision d
fwd=np.expm1(np.stack([lr(d+1,d+25) for d in D]))  # earned
fund=np.stack([Fh[d+1:d+25].sum(0) for d in D]);fpast=np.stack([Fh[d-23:d+1].sum(0) for d in D])
ok=np.stack([liveh[d-23:d+1].all(0) for d in D]);dv=np.stack([Vh[d-23:d+1].sum(0) for d in D])
rh=np.stack([L[d-24:d] for d in D])        # days,24,coins
day=ts[D]//86400;T,N=r1.shape
age=np.cumsum(ok,0)
yr=lambda y:int(np.searchsorted(day,(np.datetime64(f'{y}-01-01')-np.datetime64('1970-01-01')).astype(int)))
START,SPLIT=yr(2020)+210,yr(2024)
def roll(x,n,f='mean'):
    c=np.concatenate([np.zeros((1,)+x.shape[1:]),np.cumsum(x,0)]);o=np.full(x.shape,np.nan);o[n-1:]=c[n:]-c[:-n];return o/n if f=='mean' else o
def vol(n=30): return np.sqrt(np.maximum(roll(r1**2,n),1e-8))
def elig(n=90): return ok&(age>=n)
def xs(sig,el,q=.2,volw=True):
    """long top q, short bottom q, dollar neutral, gross 1"""
    W=np.zeros((T,N));v=vol()
    for t in range(T):
        i=np.where(el[t]&np.isfinite(sig[t]))[0]
        if len(i)<10: continue
        k=max(2,int(round(len(i)*q)));o=i[np.argsort(sig[t][i],kind='stable')]
        for s,g in((-1,o[:k]),(1,o[-k:])):
            w=1/v[t][g] if volw else np.ones(k);W[t,g]=s*.5*w/w.sum()
    return W
def every(W,k):
    """k staggered books, each rebalanced every k days (no lucky start day)"""
    return W if k==1 else np.stack([W[max(0,t-k+1):t+1].mean(0) for t in range(T)])
def pnl(W,cost=.002,perpshort=True):
    W=np.nan_to_num(W)*ok;g=(W*fwd).sum(1)+(np.where(W<0,-W,0)*fund).sum(1)
    drift=W*(1+fwd);prev=np.vstack([np.zeros((1,N)),drift[:-1]]);return g-cost*np.abs(W-prev).sum(1)
mkt=np.where(ok.sum(1)>0,(fwd*ok).sum(1)/np.maximum(ok.sum(1),1),0)
def stat(r,a,b):
    r=r[a:b];s=r.std()+1e-12;m=mkt[a:b];be=np.cov(r,m)[0,1]/m.var();e=r-be*m
    al=e.mean()/(e.std()/np.sqrt(len(e))+1e-15)
    eq=np.cumprod(1+r);dd=1-(eq/np.maximum.accumulate(eq)).min()
    ys=[round(100*(np.prod(1+x)-1)) for x in np.array_split(r,max(1,round(len(r)/365)))]
    return dict(ann=round(float(100*(eq[-1]**(365/len(r))-1)),1),sh=round(float(r.mean()/s*365**.5),2),t=round(float(r.mean()/s*len(r)**.5),2),ta=round(float(al),2),beta=round(float(be),2),dd=int(100*dd),yrs=[int(y) for y in ys])
def family(name,cfgs):
    """cfgs: {label: returns}. Prints the whole grid on DISC, then the exam for the single pick."""
    d={k:stat(v,START,SPLIT) for k,v in cfgs.items()};b=max(d,key=lambda k:d[k]['t'] if not name.startswith('*') else d[k]['ta'])
    g=np.mean([x['sh'] for x in d.values()]);e=stat(cfgs[b],SPLIT,T);ge=np.mean([stat(v,SPLIT,T)['sh'] for v in cfgs.values()])
    print(f"\n## {name}  settings {len(d)}  grid mean Sharpe: tune {g:.2f} exam {ge:.2f}\n pick {b}\n tune {d[b]}\n EXAM {e}",flush=True)
    os.makedirs('/tmp/lab',exist_ok=True);np.save('/tmp/lab/'+name.strip('* ').replace(' ','_').replace('/','_')+'.npy',cfgs[b])
