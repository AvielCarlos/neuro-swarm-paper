"""Breed formulas over slow signals on the whole market. usage: evo.py YEAR real|scram  -> trains on data before YEAR, saves its returns in YEAR."""
import sys,time;t00=time.time()
from big import *
Y=int(sys.argv[1]);mode=sys.argv[2];rng=np.random.default_rng(Y*7+(mode!='real'));LIM=float(sys.argv[3])
E=ti(f'{Y}-01-01');Z=min(ti(f'{Y+1}-01-01'),A2);S0=A0
el=(rank<120)&(age>=62)
use=np.where(el[S0-30:Z].any(0))[0]     # only coins that were ever tradable here
def zr(x):     # daily rank in the universe, -1..1
    o=np.zeros((T,N))
    for t in range(S0-30,Z):
        i=np.where(el[t]&np.isfinite(x[t]))[0]
        if len(i)>14:o[t,i]=2*np.argsort(np.argsort(x[t,i]))/(len(i)-1)-1
    return o
v=vol();lv=np.log(v30+1);hi=lambda n:np.log(np.maximum(C,1e-12))-np.log(np.maximum(np.stack([C[max(0,t-n+1):t+1].max(0) for t in range(T)]),1e-12))
m=(l*u100).sum(1)/np.maximum(u100.sum(1),1);mm=m[:,None];be=(roll(l*mm,60)-roll(l,60)*roll(mm,60))/np.maximum(roll(mm*mm,60)-roll(mm,60)**2,1e-9)
rg=np.log(np.maximum(px[:,:,1],1e-12)/np.maximum(px[:,:,2],1e-12))*on
raw=dict(r3=roll(l,3),r7=roll(l,7),r14=roll(l,14),r30=roll(l,30),r60=roll(l,60),f1=F,f7=roll(F,7),f30=roll(F,30),fch=roll(F,3)-roll(F,30),vol30=vol(30),vol7=vol(7),volch=vol(7)/vol(30),beta=be,size=lv,volu=np.log(V+1)-lv,vtr=np.log(roll(V,7)+1)-lv,hi30=hi(30),hi60=hi(60),age=np.minimum(age,1500).astype(float),rng=roll(rg,14)/v,maxd=np.stack([l[max(0,t-20):t+1].max(0) for t in range(T)]),skew=roll(l**3,30)/v**3,down=roll(np.minimum(l,0)**2,30)/v**2)
B=np.stack([zr(x) for x in raw.values()]);nm=list(raw);K=len(nm)
if mode!='real':   # whole signal history slid in time: same signals, wrong dates (stays inside the past)
    sh=int(rng.integers(150,350));B=np.stack([zr(np.vstack([np.full((sh,N),np.nan),x[:-sh]])) for x in raw.values()])
reg=np.stack([np.ones(T),np.sign(np.nan_to_num(roll(m,30))),np.sign(np.nan_to_num(roll(m,90))),np.sign(np.nan_to_num(roll(mm**2,14)-roll(mm**2,90)))[:,0]])
sl=slice(S0,Z);Bs=B[:,sl][:,:,use].astype(np.float32);es=el[sl][:,use];iv=np.where(es,1/np.nan_to_num(np.maximum(v[sl][:,use],.02),nan=1),0).astype(np.float32);fw=(fwd[sl]-ff[sl])[:,use].astype(np.float32);rs=reg[:,sl].astype(np.float32);N0=N;N=len(use);n=es.sum(1);nz=n>14;tr=E-S0-1
# genome: up to 4 terms (weight, signal a, signal b or -1 = a alone, regime gate 0..3 with side), hold days
def new():
    k=rng.integers(1,4);return [[(rng.normal(),int(rng.integers(K)),int(rng.integers(K)) if rng.random()<.35 else -1,int(rng.integers(4)) if rng.random()<.3 else 0) for _ in range(k)],int(rng.choice([3,7,14,28]))]
def weights(g):
    s=0
    for w,a,b,c in g[0]:
        x=Bs[a] if b<0 else Bs[a]*Bs[b];s=s+w*(x if c==0 else x*rs[c][:,None])
    s=s*es;s=s-(s.sum(1)/np.maximum(n,1))[:,None]*es;w=s*iv;w=w-(w.sum(1)/np.maximum(iv.sum(1),1e-9))[:,None]*iv*1.0
    w=w/np.maximum(np.abs(w).sum(1,keepdims=True),1e-9);h=g[1];c=np.concatenate([np.zeros((1,N)),np.cumsum(w,0)]);i=np.arange(len(w))+1;return (c[i]-c[np.maximum(i-h,0)])/h
def ret(g):
    w=weights(g);W=np.vstack([np.zeros((1,N)),w[:-1]])      # traded one day late, as live
    return (W*fw).sum(1)-.001*np.abs(np.diff(W,axis=0,prepend=0)).sum(1)
def fit(x):    # weakest-half-aware: average t over 4 equal slices of the past minus its spread
    q=[a.mean()/(a.std()+1e-9)*365**.5 for a in np.array_split(x[:tr],4)];return np.mean(q)-.5*np.std(q)
def child(a,b):
    t=[x for x in a[0]+b[0] if rng.random()<.55][:4] or [a[0][0]]
    t=[(w+rng.normal()*.4 if rng.random()<.5 else w,int(rng.integers(K)) if rng.random()<.12 else i,(int(rng.integers(K)) if rng.random()<.3 else -1) if rng.random()<.12 else j,(int(rng.integers(4)) if rng.random()<.5 else 0) if rng.random()<.1 else c) for w,i,j,c in t]
    return [t,a[1] if rng.random()<.8 else int(rng.choice([3,7,14,28]))]
t1=time.time();print('setup',round(t1-t00),'coins',N,flush=True);t0=t1;P=[new() for _ in range(60)];R=[ret(g) for g in P];f=np.array([fit(x) for x in R]);ne=60
while time.time()-t0<LIM:
    i=[max(rng.integers(len(P),size=3),key=lambda q:f[q]) for _ in range(2)];g=child(P[i[0]],P[i[1]]) if rng.random()<.9 else new();x=ret(g);y=fit(x);ne+=1
    c=np.array([np.corrcoef(x[:tr],q[:tr])[0,1] for q in R]);j=int(np.argmax(c)) if c.max()>.8 else int(np.argmin(f))   # replace its near-copy, else the worst
    if y>f[j]:P[j],R[j],f[j]=g,x,y
o=np.argsort(-f);pick=[]
for j in o:
    if all(np.corrcoef(R[j][:tr],R[k][:tr])[0,1]<.6 for k in pick):pick.append(j)
    if len(pick)==8:break
sd=[R[j][:tr].std() for j in pick];team=np.mean([R[j]/s*.005 for j,s in zip(pick,sd)],0);te=np.arange(E-S0,Z-S0)
np.savez(f'/tmp/bn/evo_{Y}_{mode}.npz',x=team[te],t=np.arange(E,Z),all=np.array([x[te] for x in R]),f=f)
sr=lambda x:x.mean()/(x.std()+1e-12)*365**.5
print(Y,mode,'tried',ne,'| past sharpe of team %.2f'%sr(team[:tr]),'| UNSEEN YEAR sharpe %.2f'%sr(team[te]),'| corr(practice, unseen) %.2f'%np.corrcoef(f,[sr(x[te]) for x in R])[0,1],'| population avg unseen %.2f'%np.mean([sr(x[te]) for x in R]))
if mode=='real':
    for j in pick[:2]:print('   ',' '.join(f"{w:+.1f}*{nm[a]}{'' if b<0 else '*'+nm[b]}{'' if c==0 else '|'+['','up30','up90','calm'][c]}" for w,a,b,c in P[j][0]),'hold',P[j][1],round(sr(R[j][te]),2),flush=True)
