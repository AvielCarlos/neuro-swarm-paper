"""Checks on the learned mix, 2020-23, not used to change anything."""
import h,sig,lib,numpy as np
x=sig.paper(); a,b=h.A0,h.A1; S=lambda G,c=.001,lag=0:round(h.sh(h.pnl(G,c,lag)[a:b]),2)
WW=[sig.weights(p,f,x) for p in(365,1095) for f in(0,365)]
def G(WW,Z=sig.Z): return np.mean([sig.book(sig.combine(w,Z),k) for w in WW for k in(14,28)],0)
B=G(WW); print('real',S(B),'before fees',S(B,0),'late double',S(B,.002,1))
w=np.mean(WW,0)
for y in ('2020-07-01','2021-01-01','2022-01-01','2023-01-01','2023-12-31'):
    t=h.ti(y); q=w[t]/w[t].sum(); o=np.argsort(-q); print(y,'zero-weight in all-past 1y prior',int((WW[0][t]==0).sum()),[(str(sig.K[i][1]),round(float(q[i]),3)) for i in o[:8]])
one=[np.mean(WW,0)]; g1=lambda w,Z=sig.Z:sig.book(sig.combine(w,Z),14)
base=g1(w); print('one-book version (mean weights, hold 14)',S(base),'before fees',S(base,0))
rng=np.random.default_rng(1); r=[]
for i in range(30): r.append(S(g1(w[:,rng.permutation(sig.n)]),0))
print('weights given to wrong ideas, before fees: mean',np.mean(r).round(2),'best',max(r),'beaten by',sum(v>=S(base,0) for v in r),'of 30')
r=[]
el=sig.lib.EL
for i in range(20):
    p=rng.permutation(sig.N); s=sig.combine(w); s=np.where(np.isfinite(s),s,np.nan); s2=np.full(s.shape,np.nan)
    for t in range(sig.T):
        j=np.where(np.isfinite(s[t]))[0]; s2[t,j[np.argsort(p[j])]]=s[t,j]
    r.append(S(sig.book(s2,14),0))
print('signals given to wrong coins, before fees: mean',np.mean(r).round(2),'best',max(r))
r=[]
sc=sig.combine(w)
for i in range(20):
    m=rng.random(sig.N)<.5; r.append(S(sig.book(np.where(m,sc,np.nan),14)))
print('random half of coins, after fees: positive',sum(v>0 for v in r),'of 20, mean',np.mean(r).round(2))
for f in sig.FM: q=w*(sig.fam!=f); print('without family',f,S(g1(q)))
nm,Kn=h.known(); y=h.pnl(B)[a:b]; print('correlation with running rules',dict(zip(nm,[round(float(np.corrcoef(y,Kn[a:b,i])[0,1]),2) for i in range(len(nm))])),'market',round(float(np.corrcoef(y,h.mkt[a:b])[0,1]),2))
