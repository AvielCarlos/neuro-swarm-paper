import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
P=h.extra("prem"); p=P[:,:,0]
def rk(x,g):
    """rank inside eligible coins, -0.5..0.5"""
    g=g&np.isfinite(x); q=np.argsort(np.argsort(np.where(g,x,np.inf),1,kind="stable"),1); n=np.maximum(g.sum(1,keepdims=True)-1,1)
    return np.where(g,q/n-.5,np.nan)
def zs(x,n,least=90):
    m=h.nroll(x,n,least); s=np.sqrt(np.maximum(h.nroll(x*x,n,least)-m*m,1e-18)); return (x-m)/s
def el(k): return h.on&(h.rank<k)&(h.age>=30)
def hidden():
    hid=p-h.F/3; o={}
    for n in (7,14,30):
        for k in (100,200):
            e=el(k); a=h.nroll(hid,n); f=h.nroll(h.F,n); e2=e&np.isfinite(a)&np.isfinite(f); a=rk(a,e2); f=rk(f,e2)
            b=np.nansum(a*f,1)/np.maximum(np.nansum(f*f,1),1e-9); o[f"{n}d top{k}"]=h.every(h.xs(-(a-b[:,None]*f),e2),7)
    return o
def wick():
    w=P[:,:,1]+P[:,:,2]-2*p; rg=h.nroll(P[:,:,2]-P[:,:,1],30); o={}
    for n in (3,7):
        for k in (100,200): o[f"{n}d top{k}"]=h.every(h.xs(-h.nroll(w,n)/np.maximum(rg,1e-5),el(k)),7)
    return o
def altbtc():
    g=h.on&(h.rank<50)&(h.age>=30)&np.isfinite(p); g[:,h.btc]=False
    x=np.where(g,p,np.nan); x[g.sum(1)<10]=np.nan
    with np.errstate(all="ignore"): gap=np.nanmedian(x,1)-p[:,h.btc]
    A=np.where((h.rank<20)&(h.age>=60),1.,0); A[:,h.btc]=0; A/=np.maximum(A.sum(1,keepdims=True),1); A[:,h.btc]=-1.*(A.sum(1)>0); o={}
    for n in (7,14):
        for z in (90,180,365): o[f"{n}d z{z}"]=h.every(.5*A*np.nan_to_num(-np.clip(zs(h.nroll(gap,n),z,60)/2,-1,1))[:,None],7)
    return o
def curve():
    D=h.extra("dated"); two=[h.btc,h.IX["ETHUSDT"]]
    cu=np.nanmean(np.where(np.isfinite(D[:,two,:2]),D[:,two,:2],np.nan).reshape(h.T,-1),1); fa=h.F[:,two].mean(1)*365; o={}
    for n in (7,14):
        s=h.nroll(cu,n)-h.nroll(fa,n)
        for z in (90,180,365): o[f"{n}d z{z}"]=h.every(h.timer(np.clip(zs(s,z,60)/2,-1,1)),7)
    return o
def vrp():
    z=np.load(f"{h.DIR}/x_markets_raw.npz"); sy=list(z["syms"]); A=z["A"][:,[sy.index("DVOL_BTC"),sy.index("DVOL_ETH")]]; a=int(z["day0"])-h.d0
    iv=np.full((h.T,2),np.nan); lo,hi=max(0,a),min(h.T,a+len(A)); iv[lo:hi]=A[lo-a:hi-a]; iv[iv<=0]=np.nan; iv=np.vstack([iv[:1]*np.nan,iv[:-1]])
    two=[h.btc,h.IX["ETHUSDT"]]; o={}
    for n in (14,30):
        rv=np.sqrt(h.roll(h.l[:,two]**2,n)*365)*100; s=np.log(iv/rv).mean(1)
        for w in (90,180): o[f"rv{n} z{w}"]=h.every(h.timer(np.clip(zs(h.nroll(s,5,3),w,60)/2,-1,1)),7)
    return o
def cmgap():
    q=h.extra("premcm")[:,:,0]-p; o={}
    for n in (7,14,30):
        for k in (7,14): o[f"{n}d hold{k}"]=h.every(h.xs(-h.nroll(q,n),el(200)&(h.V>0)&np.isfinite(q)),k)
    return o
NAMES=dict(hidden="Hidden premium: leverage demand that capped funding does not show",wick="Buy forced-selling wicks, short squeeze wicks (premium extremes)",altbtc="Altcoins against bitcoin when alt traders pay unusually little for leverage",
 curve="Patient money against fast money: dated futures basis minus funding as timer",vrp="Implied against realised volatility as market timer",cmgap="Coin-margined against dollar-margined premium")
if __name__=="__main__":
    for k in NAMES:
        s=globals()[k](); G=np.mean(list(s.values()),0); g=np.abs(G).sum(1); i=np.where(g>0)[0]
        print(k,len(s),"from",h.date[i[0]],"gross",g[i[0]:].mean().round(2),"net",G[i[0]:].sum(1).mean().round(2),"turn",np.abs(np.diff(G[i[0]:],axis=0)).sum(1).mean().round(3),"days off",(g[i[0]:]==0).mean().round(3),"nan",int(np.isnan(G).sum()))
