"""Whole Binance perp market incl. dead coins. Universe each day = top n by trailing 30-day volume (known then). Real funding both ways."""
import numpy as np,sys
import os
zp,zf=[np.load(f'/tmp/bn/{k}.npz') for k in('perp','fund')];zs=np.load('/tmp/bn/spot.npz') if os.path.exists('/tmp/bn/spot.npz') else None
bad={'USDCUSDT','BUSDUSDT','FDUSDUSDT','TUSDUSDT','BTCDOMUSDT','DEFIUSDT','FOOTBALLUSDT','BLUEBIRDUSDT','USD1USDT','USDEUSDT'}
S=[s for s in zp['syms'] if s not in bad];d0=int(zp['day0']);px=zp['A'][:,[list(zp['syms']).index(s) for s in S]];T,N=px.shape[:2]
def al(z):
    o=np.zeros((T,N)+z['A'].shape[2:]);sy={s:i for i,s in enumerate(z['syms'])};a=int(z['day0'])-d0;n=len(z['A'])
    for j,s in enumerate(S):
        if s in sy:
            lo=max(0,a);hi=min(T,a+n);o[lo:hi,j]=z['A'][lo-a:hi-a,sy[s]]
    return o
F=al(zf)[:,:,0];sp=al(zs) if zs is not None else None;C=px[:,:,0];V=px[:,:,3]
on=C>0;day=np.arange(T)+d0;date=day.astype('datetime64[D]')
r=np.zeros((T,N));b=on[1:]&on[:-1];r[1:][b]=(C[1:][b]/C[:-1][b]-1);r=np.where((r>9)|(r<-.9999),0,r)  # redenominations
fwd=np.vstack([r[1:],np.zeros((1,N))]);ff=np.vstack([F[1:],np.zeros((1,N))])   # next day's return and funding
age=np.cumsum(on,0);l=np.log1p(np.clip(r,-.95,None));btc=S.index('BTCUSDT')
def roll(x,n):
    c=np.concatenate([np.zeros((1,)+x.shape[1:]),np.cumsum(x,0)]);o=np.full(x.shape,np.nan);o[n-1:]=(c[n:]-c[:-n])/n;return o
v30=roll(V,30);v30[:30]=roll(V,7)[:30];rank=np.full((T,N),9999)
for t in range(T):
    i=np.where(on[t]&(V[t]>0))[0];o=i[np.argsort(-np.nan_to_num(v30[t,i]))];rank[t,o]=np.arange(len(o))
ti=lambda s:int((np.datetime64(s)-date[0]).astype(int))
A0,A1,A2=ti('2020-07-01'),ti('2024-01-01'),T-1
def vol(n=30): return np.maximum(np.sqrt(roll(l*l,n)),.005)
def pnl(W,cost=.001,lag=0,parts=False):
    W=np.nan_to_num(W)*on
    if lag: W=np.vstack([np.zeros((lag,N)),W[:-lag]])*on
    prev=np.vstack([np.zeros((1,N)),(W*(1+fwd))[:-1]]);p=(W*fwd).sum(1);f=-(W*ff).sum(1);c=-cost*np.abs(W-prev).sum(1)
    return (p,f,c) if parts else p+f+c
u100=(rank<100)&(age>=30);mkt=np.where(u100.sum(1)>0,(fwd*u100).sum(1)/np.maximum(u100.sum(1),1),0)
def every(W,k): return np.stack([W[max(0,t-k+1):t+1].mean(0) for t in range(T)]) if k>1 else W
def xs(sig,el,q=.2):
    W=np.zeros((T,N));v=vol();v=np.where(np.isfinite(v),v,.08)
    for t in range(T):
        i=np.where(el[t]&np.isfinite(sig[t]))[0]
        if len(i)<15: continue
        k=max(3,int(len(i)*q));o=i[np.argsort(sig[t][i],kind='stable')]
        for s,g in((-1,o[:k]),(1,o[-k:])): w=1/v[t][g];W[t,g]=s*.5*w/w.sum()
    return W
def stat(x,a,b):
    x=x[a:b];m=mkt[a:b];sd=x.std()+1e-12;be=np.cov(x,m)[0,1]/m.var();e=x-be*m;q=np.cumprod(1+x);y=date[a:b].astype('datetime64[Y]').astype(int)+1970
    return f"{100*(q[-1]**(365/len(x))-1):+6.1f}%/yr sharpe {x.mean()/sd*365**.5:5.2f} t {x.mean()/sd*len(x)**.5:5.2f} alpha-t {e.mean()/e.std()*len(x)**.5:5.2f} beta {be:5.2f} dd {100*(1-(q/np.maximum.accumulate(q)).min()):3.0f}% "+' '.join(f"{k%100}:{100*(np.prod(1+x[y==k])-1):+.0f}" for k in np.unique(y))
def family(name,W,**k):
    c={a:pnl(w,**k) for a,w in W.items()};sh=lambda x,a,b:x[a:b].mean()/(x[a:b].std()+1e-12)*365**.5
    b=max(c,key=lambda a:sh(c[a],A0,A1));print(f"\n## {name}: {len(c)} settings, mean sharpe tune {np.mean([sh(x,A0,A1) for x in c.values()]):.2f} exam {np.mean([sh(x,A1,A2) for x in c.values()]):.2f}; positive in exam {sum(sh(x,A1,A2)>0 for x in c.values())}\n pick {b}\n tune {stat(c[b],A0,A1)}\n EXAM {stat(c[b],A1,A2)}\n EXAM lag 1 day   {stat(pnl(W[b],lag=1,**k),A1,A2)}\n EXAM double fees {stat(pnl(W[b],cost=.002),A1,A2)}",flush=True)
    np.save('/tmp/bn/r_'+name.replace(' ','_')+'.npy',c[b]);return b
