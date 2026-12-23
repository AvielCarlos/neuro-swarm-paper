"""Fair shuffle: each coin gets the whole signal history of another random coin; where that donor has no data yet, the next donor in its own random list."""
import sys;W_,seed,n=sys.argv[1],int(sys.argv[2]),int(sys.argv[3]);sys.argv=['more.py','none'];from more import *
from numpy.random import default_rng
def donate(sigs,have,rng):
    # sigs share the same availability mask
    out=[np.full((T,N),np.nan) for _ in sigs];cov=np.where(have.any(0))[0]
    for j in cov:
        need=have[:,j].copy()
        for d in rng.permutation(cov)[:60]:
            m=need&have[:,d]
            if m.any():
                for o,s in zip(out,sigs): o[m,j]=s[m,d]
                need&=~m
            if not need.any(): break
    return out
a0=ti('2022-01-01')
if W_=='crowd':
    z=np.load('/tmp/bn/metrics.npz');X=np.full((T,N),np.nan);sy={s_:i for i,s_ in enumerate(z['syms'])};off=d0-int(z['day0'])
    for j,s_ in enumerate(S):
        if s_ in sy: x=z['A'][off:off+T,sy[s_],4];X[:len(x),j]=np.where(x>0,x,np.nan)
    lg=np.log(X);ch=lg-np.vstack([np.full((30,N),np.nan),lg[:-30]]);sig=[-lg,-ch];q=[(rank<k)&(age>=62) for k in(50,150)]
else:
    src=open('unlocks.py').read();src=src[src.index('import gzip'):src.index('print(')];exec(src)
    now=cum[:T];q=[(rank<300)&(age>=62)&np.isfinite(now)];sig=[-np.where(now>0,np.log(cum[n_:n_+T]/now),np.nan) for n_ in(7,30,60)]
have=[np.isfinite(s) for s in sig]
f=lambda G:pnl(np.mean([every(xs(s,o),7) for s in G for o in q],0),0)
out=lambda x:(round(sh(x,a0,A1),2),round(sh(x,A1,A2),2))
if seed==0: print('real',out(f(sig)))
rng=default_rng(seed)
for _ in range(n): print(out(f([donate([s],h,rng)[0] for s,h in zip(sig,have)])),flush=True)
