import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
nan=np.nan
def med(x,n,least):
    """trailing median"""
    o=np.full(x.shape,nan)
    for t in range(n-1,len(x)):
        w=x[t-n+1:t+1]; g=np.isfinite(w).sum(0)>=least
        if g.any(): o[t,g]=np.nanmedian(w[:,g],0)
    return o
def back(x,n): return np.vstack([np.full((n,x.shape[1]),nan),x[:-n]])
def clean(k,floor):
    """k: column of fund. zero = no reading; spike capped at 5x trailing 30d median; blank for `bad` days after a >5x step between two weeks (new version / new adapter)"""
    x=h.extra('fund')[:,:,k]; x=np.where(x>0,x,nan)
    m=med(x,30,10); x=np.where(np.isfinite(m),np.minimum(x,5*m),x)
    m7=med(x,7,4); j=np.abs(np.log(m7/back(m7,7)))>np.log(5)
    return x,np.nan_to_num(m)>floor,j
def nojump(j,n):
    c=np.vstack([np.zeros((1,h.N)),np.cumsum(j,0)]); i=np.arange(len(j)); return c[i+1]-c[np.maximum(0,i+1-n)]==0
P=np.where(h.on,h.C,nan)
def lm(x,n): return np.log(h.nroll(x,n,n*2//3))
def resid(y,X,el):
    """cross-section each day: ranks of y with ranks of X taken out"""
    g=el&np.isfinite(y)
    for x in X: g&=np.isfinite(x)
    o=np.full(y.shape,nan)
    rk=lambda v:(np.argsort(np.argsort(v))+.5)/len(v)-.5
    for t in np.where(g.sum(1)>=15)[0]:
        i=np.where(g[t])[0]; A=np.c_[np.ones(len(i)),*[rk(x[t,i]) for x in X]]; q=rk(y[t,i])
        b,*_=np.linalg.lstsq(A,q,rcond=None); o[t,i]=q-A@b
    return o
# ticker back after >20 missing days may be another coin (LUNA): stay out for a year, so no old project data is in any window. Past-only.
last=np.full(h.N,-1); rel=np.full(h.N,-9999); U=np.zeros(h.C.shape,bool)
for t in range(h.T):
    rel=np.where(h.on[t]&(last>=0)&(t-last>20),t,rel); U[t]=t-rel>=400; last=np.where(h.on[t],t,last)
U&=(h.rank<200)&(h.age>=60)
Q=.33
fees,fok,fj=clean(0,1000)
tvl,tok,tj=clean(4,1e7)
ret30=lm(P,7)-back(lm(P,7),30)
def growth(x,ok,j,n):
    f=lm(x,30); p=lm(P,30); return resid(f-back(f,n),[p-back(p,n)],U&ok&nojump(j,n+30))
def fee_growth(): return {f'{n}d growth, hold {k}':h.every(h.xs(growth(fees,fok,fj,n),U,Q),k) for n in(30,60,90) for k in(7,28)}
def tvl_growth(): return {f'{n}d growth, hold {k}':h.every(h.xs(growth(tvl,tok,tj,n),U,Q),k) for n in(30,60,90) for k in(7,28)}
def cheap(L):
    a=np.log(h.nroll(fees,30,20)/h.nroll(P,30,20)); return resid(a-h.nroll(a,L,L//3),[ret30],U&fok&nojump(fj,60))
def cheap_own(): return {f'past {L}d, hold {k}':h.every(h.xs(cheap(L),U,Q),k) for L in(180,365) for k in(7,28)}
VV=np.where(h.on&(h.V>0),h.V,nan)
def use(n): return resid(lm(fees,n)-lm(VV,n),[ret30],U&fok)
def use_vs_spec(): return {f'{n}d average, hold {k}':h.every(h.xs(use(n),U,Q),k) for n in(30,90) for k in(7,28)}
def tm(n):
    f=lm(fees,30); p=lm(P,30); a,b=f-back(f,n),p-back(p,n); g=U&fok&nojump(fj,n+30)&np.isfinite(a)&np.isfinite(b)
    c=g.sum(1); y=np.where(c>=8,np.where(g,a,0).sum(1)/np.maximum(c,1),nan); x=np.where(c>=8,np.where(g,b,0).sum(1)/np.maximum(c,1),nan)
    R=lambda v:h.nroll(v[:,None],365,120)[:,0]
    mx,my=R(x),R(y); B=(R(x*y)-mx*my)/(R(x*x)-mx**2); e=y-my-B*(x-mx); s=np.sqrt(R(y*y)-my**2-B*B*(R(x*x)-mx**2)); return np.clip(e/s,-1,1)
def fee_timer(): return {f'{n}d growth, hold {k}':h.every(h.timer(tm(n)),k) for n in(30,60,90) for k in(7,28)}
IDEAS=dict(fee_growth=fee_growth,cheap_own=cheap_own,use_vs_spec=use_vs_spec,tvl_growth=tvl_growth,fee_timer=fee_timer)
