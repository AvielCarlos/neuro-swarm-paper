import glob, os, re, sys, numpy as np
sys.path.insert(0,'/home/user/hunt'); import h
RAW='raw'
def load(kind,mk):
    o={}
    for f in glob.glob(f"{RAW}/{kind}_{mk}_*.npz"):
        z=np.load(f)
        if len(z["day"]): o[os.path.basename(f)[len(kind)+len(mk)+2:-4]]=(z["day"],z["A"])
    return o
def table(D,names,K):
    a=min(d[0] for d,_ in D.values()); b=max(d[-1] for d,_ in D.values()); X=np.full((b-a+1,len(names),K),np.nan)
    for j,n in enumerate(names):
        d,A=D[n]; X[d-a,j]=A[:,:K]
    return a,X
P=load("prem","um"); s=sorted(k for k in P if '_' not in k)
a,X=table(P,s,7); X[X[:,:,6]<20]=np.nan           # incomplete day = no reading
h.save_extra("prem",s,a,X[:,:,:6])                 # mean, min, max, last hour, std, mean of last 8h
Q=load("prem","cm"); c={k[:-len("USD_PERP")]+"USDT":v for k,v in Q.items() if k.endswith("USD_PERP")}; s=sorted(c)
a,X=table(c,s,7); X[X[:,:,6]<20]=np.nan; h.save_extra("premcm",s,a,X[:,:,:6])
# dated coin-margined futures: yearly basis against the coin-margined perpetual, per coin; day-close to day-close
K=load("kl","cm"); per={k[:-len("USD_PERP")]:v for k,v in K.items() if k.endswith("USD_PERP")}
L={}
for k,v in K.items():
    m=re.match(r"(.+)USD_(\d{6})$",k)
    if m: y=m[2]; L.setdefault(m[1],[]).append((int(np.datetime64(f"20{y[:2]}-{y[2:4]}-{y[4:]}").astype(int)),v))
nm=sorted(b for b in L if b in per); lo=min(v[0][0] for b in nm for _,v in L[b]); hi=max(v[0][-1] for b in nm for _,v in L[b])
O=np.full((hi-lo+1,len(nm),4),np.nan)              # near basis/yr, far basis/yr, near days left, far days left (perp close as base)
for j,b in enumerate(nm):
    pc=np.full(hi-lo+1,np.nan); d,A=per[b]; g=(d>=lo)&(d<=hi); pc[d[g]-lo]=A[g,3]
    for e,(d,A) in sorted(L[b],key=lambda q:q[0]):
        n=e-d; ok=(n>=14)&(A[:,4]>0)&np.isfinite(pc[d-lo]); i=d[ok]-lo; x=np.log(A[ok,3]/pc[i])*365/n[ok]
        for t,v,q in zip(i,x,n[ok]):
            z=0 if np.isnan(O[t,j,0]) else 1
            if z==0 or np.isnan(O[t,j,1]): O[t,j,z]=v; O[t,j,2+z]=q
h.save_extra("dated",[b+"USDT" for b in nm],lo,O)
