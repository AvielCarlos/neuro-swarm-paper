# All settings fixed before any score call. 28 Dec 2026.
import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
np.seterr(all='ignore')
def el(k,a): return h.on&(h.rank<k)&(h.age>=a)
P=np.where(h.on,h.C,np.nan)
def fmax(x,n):
    from numpy.lib.stride_tricks import sliding_window_view as sw
    o=np.full(x.shape,np.nan); y=np.where(np.isfinite(x),x,-np.inf); o[n-1:]=sw(y,n,axis=0).max(-1); return o
def nearhigh():
    """long coins trading close to their highest close of the past half year or year, short those far below it (holders sell too early near an old high)"""
    o={}
    for n in (180,365):
        s=P/fmax(P,n)
        for k in (50,100):
            for q in (7,14): o[f"{n}d high, top{k}, hold {q}"]=h.every(h.xs(s,el(k,n+1)),q)
    return o
def surge():
    """long coins whose trading volume of the week is unusually high for them, beyond what their own return explains, short unusually quiet ones (attention brings in new owners)"""
    lv=np.log(np.where(h.on&(h.V>0),h.V,np.nan)); lv=lv-np.nanmedian(np.where(h.rank<100,lv,np.nan),1)[:,None]; o={}
    for a,b in ((3,60),(7,90)):
        m=np.vstack([np.full((a,h.N),np.nan),h.nroll(lv,b)[:-a]]); m2=np.vstack([np.full((a,h.N),np.nan),h.nroll(lv*lv,b)[:-a]])
        z=(h.nroll(lv,a,a)-m)/np.sqrt(np.maximum(m2-m*m,.01)); R=np.abs(h.roll(h.l,a)*a)/(h._vv*a**.5); r=h.roll(h.l,a)*a/(h._vv*a**.5)
        for k in (50,100):
            e=el(k,b+a+1); g=e&np.isfinite(z)&np.isfinite(r); s=np.full(z.shape,np.nan)
            for t in np.where(g.sum(1)>=15)[0]:
                i=np.where(g[t])[0]; X=np.c_[np.ones(len(i)),r[t,i],R[t,i]]; c,*_=np.linalg.lstsq(X,z[t,i],rcond=None); s[t,i]=z[t,i]-X@c
            for q in (7,14): o[f"{a}d against {b}d, top{k}, hold {q}"]=h.every(h.xs(s,e),q)
    return o
