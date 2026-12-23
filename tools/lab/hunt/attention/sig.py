import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
np.seterr(all='ignore')
T,N=h.T,h.N
def el(top,a): return (h.rank<top)&(h.age>=a)
def R(x,n): return np.nan_to_num(h.roll(x,n))
# A attention not explained by prices
def attention(a,b):
    v=[]
    for k in ('wiki_bitcoin','wiki_crypto','wiki_ethereum'):
        x=np.log(np.maximum(h.extra(k),1)); x[~np.isfinite(x)]=np.nan
        m=h.nroll(x,a); base=np.r_[np.full(a,np.nan),h.nroll(x,b)[:-a]]; v.append(m-base)
    y=np.mean(v,0); lm=np.log1p(h.MK); m=h.roll(lm,a)*a; big=h.roll(np.abs(lm),a)*a-np.r_[np.full(a,np.nan),h.roll(np.abs(lm),b)[:-a]]*a
    base=np.r_[np.full(a,np.nan),h.roll(lm,b)[:-a]]*a
    X=np.c_[np.ones(T),m,np.abs(m),big,base]; g=np.isfinite(y)&np.isfinite(X).all(1); o=np.full(T,np.nan)
    G=np.where(g[:,None],X,0); Y=np.where(g,y,0)
    XX=np.cumsum(G[:,:,None]*G[:,None,:],0); XY=np.cumsum(G*Y[:,None],0); YY=np.cumsum(Y*Y); n=np.cumsum(g)
    for t in range(T):
        if g[t] and n[t]>=100:
            B=np.linalg.lstsq(XX[t],XY[t],rcond=None)[0]; s=np.sqrt(max((YY[t]-B@XY[t])/n[t],1e-9)); o[t]=np.clip((y[t]-X[t]@B)/s,-1.5,1.5)/1.5
    return o,y
# B co-crash
def beta_on(mask,n):
    w=(mask[:,None]&h.on)*1.; m=h.MK[:,None]; k=R(w,n); mx=R(w*m,n)/k; my=R(w*h.r,n)/k
    return (R(w*m*h.r,n)/k-mx*my)/(R(w*m*m,n)/k-mx*mx)
def updown(n):
    mu=np.nan_to_num(h.roll(h.MK,n)); return beta_on(h.MK<mu,n)-beta_on(h.MK>=mu,n)
def tail(n):
    q=np.full(T,-9.)
    for t in range(n,T): q[t]=0
    b=beta_on(np.ones(T,bool),n); o=np.full((T,N),np.nan)
    al=np.nan_to_num(h.roll(h.r,n))-b*np.nan_to_num(h.roll(h.MK,n))[:,None]
    for t in range(n-1,T):
        m=h.MK[t-n+1:t+1]; i=np.argsort(m)[:n//10]; o[t]=-(h.r[t-n+1:t+1][i].mean(0)-al[t]-b[t]*m[i].mean())
    return o/h._vv   # extra loss on the market's worst tenth of days, in units of the coin's own daily swing
# C liquidity shock
def liq(a,b):
    x=np.where(h.on&(h.V>0),np.abs(h.r)/np.maximum(h.V,1),np.nan)
    A=h.nroll(x,a); L=np.log(np.maximum(A,1e-16)); base=np.vstack([np.full((a,N),np.nan),h.nroll(L,b)[:-a]]); return -(L-base)
def spyret():
    z=np.load(h.DIR+'/x_markets_raw.npz'); j=list(z['syms']).index('SPY'); p=z['A'][:,j].astype(float); r=np.zeros(len(p)); g=np.where(np.isfinite(p)&(p>0))[0]; r[g[1:]]=p[g[1:]]/p[g[:-1]]-1
    o=np.zeros(T); a=h.d0-int(z['day0']); k=min(T,len(r)-a); o[:k]=r[a:a+k]; tr=np.zeros(len(p),bool); tr[g]=1; q=np.zeros(T,bool); q[:k]=tr[a:a+k]; return o,q
def stockbeta(n):
    s,q=spyret(); w=(q[:,None]&h.on)*1.; m=h.MK[:,None]; x=s[:,None]; k=R(w,n)
    E=lambda a:R(w*a,n)/k
    ms,mm,mr=E(x*np.ones((1,N))),E(m*np.ones((1,N))),E(h.r)
    c=lambda a,b,ma,mb:E(a*b)-ma*mb
    ss,MM,sm,sr,mr_=c(x,x,ms,ms),c(m,m,mm,mm),c(x,m,ms,mm),c(x,h.r,ms,mr),c(m,h.r,mm,mr)
    return (sr*MM-mr_*sm)/(ss*MM-sm*sm)
# D newly wild coins: own (non-market) swings now against the coin's normal
def newly_wild(a,b):
    beta=beta_on(np.ones(T,bool),60); beta=np.where(np.isfinite(beta),np.clip(beta,-1,4),1.)
    e=np.where(h.on,(h.r-np.vstack([np.ones((1,N)),beta[:-1]])*h.MK[:,None]),np.nan); e=np.clip(e,-.5,.5); s=h.nroll(e*e,a); base=np.vstack([np.full((a,N),np.nan),h.nroll(e*e,b)[:-a]])
    return .5*np.log(np.maximum(s,1e-9)/np.maximum(base,1e-9))
# E easy money: dollar, inflation-linked bonds, credit
def easy(sym,sg,n):
    z=np.load(h.DIR+'/x_markets_raw.npz'); j=list(z['syms']).index(sym); p=z['A'][:,j].astype(float); g=np.where(np.isfinite(p)&(p>0))[0]
    x=np.diff(np.log(p[g])); m=h.roll(x[:,None],n)[:,0]; mu=h.roll(x[:,None],750)[:,0]; sd=np.sqrt(h.roll((x*x)[:,None],250)[:,0]); s=np.clip((m-mu)*n**.5/sd,-1.5,1.5)/1.5*sg
    f=np.full(len(p)+T,np.nan); f[g[1:]]=s
    for i in range(1,len(f)):
        if not np.isfinite(f[i]): f[i]=f[i-1]
    a=h.d0-int(z['day0'])-1; return f[a:a+T]      # one extra day of delay
def ranks(x,e):
    g=e&np.isfinite(x); n=np.maximum(g.sum(1,keepdims=True),2); p=np.argsort(np.argsort(np.where(g,x,np.inf),1,kind='stable'),1)/(n-1)-.5; return np.where(g,p,np.nan)
def without(s,m,e):
    """rank of s with the part the rank of m explains taken out, day by day"""
    e=e&np.isfinite(s)&np.isfinite(m); a,b=ranks(s,e),ranks(m,e); k=np.nansum(a*b,1)/np.maximum(np.nansum(b*b,1),1e-9); return a-k[:,None]*b
def calm_settings():
    m=h.roll(h.l,30); o={}
    for a in (14,30):
        for b in (90,180):
            s=newly_wild(a,b)
            for top in (100,150): e=el(top,a+b); o[f'{a}d vs {b}d, top {top}']=h.every(h.xs(-without(s,m,e),e),14)
    return o
def att_settings(): return {f'{a}d vs {b}d, hold {k}':h.every(h.timer(attention(a,b)[0]),k) for a,b in((7,28),(14,56)) for k in (7,14)}
def easy_settings():
    o={}
    for n in (20,60,120):
        u,t,y=easy('UUP',-1,n),easy('TIP',1,n),easy('HYG',1,n)
        o[f'dollar {n}d']=h.every(h.timer(u),7); o[f'dollar, real rates, credit {n}d']=h.every(h.timer((u+t+y)/3),7)
    return o
