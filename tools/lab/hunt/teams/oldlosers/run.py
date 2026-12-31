import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
np.seterr(all="ignore")
# Fixed before scoring, 31 Dec 2026. Old losers rebound: rank coins by their return from n days ago to skip days ago (recent move left out, so not momentum);
# buy the lowest fifth, sell the highest. Why: holders give up on last year's losers and over-pay for last year's winners (De Bondt-Thaler).
o={}
L=np.cumsum(np.nan_to_num(h.l),0)
def past(n,skip):
    x=np.full(L.shape,np.nan); x[n:]=L[n-skip:len(L)-skip]-L[:len(L)-n]; return x
for n,s in ((240,60),(360,90)):
    for k in (50,100):
        sig=np.where(h.age>=n+2,-past(n,s),np.nan)
        W=h.xs(sig,h.on&(h.rank<k)&np.isfinite(sig))
        for q in (14,28): o[f"{n}d less last {s}d, top{k}, hold {q}"]=h.every(W,q)
print(h.score("Old losers rebound (last two or three months left out)",o,"oldlosers"))
