import sys; sys.path.insert(0,'/home/user/hunt'); sys.path.insert(0,'/home/user/hunt/teams/calendar'); import h, numpy as np
from fomc import FOMC
wd=(h.day+3)%7; we=(wd>=5)          # Monday=0; Saturday and Sunday UTC
top=lambda n,a:(h.rank<n)&(h.age>=a)&h.on
u=h.l-np.where(h._u,h.l,0).sum(1,keepdims=True)/np.maximum(h._u.sum(1,keepdims=True),1)
def weekend_gains():
    o={}
    for n in (28,56,84):
        s=h.roll(u*~we[:,None],n)*n/(n*5/7)**.5-h.roll(u*we[:,None],n)*n/(n*2/7)**.5
        for k in (50,100): o[f"{n}d top{k}"]=h.every(h.xs(s,top(k,n+1)),7)
    return o
def amateur_hours():
    X=h.extra("sessions"); v=np.nan_to_num(X[:,:,4:]); tot=v.sum(2); o={}
    for n in (28,84):
        a=h.roll(h.V*we[:,None],n)/np.maximum(h.roll(h.V*~we[:,None],n),1); b=h.roll(v[:,:,0],n)/np.maximum(h.roll(tot,n),1); b=np.where(h.roll(tot,n)>0,b,np.nan)
        for k in (50,100): o[f"weekend share {n}d top{k}"]=h.every(h.xs(-a,top(k,n+1)),14); o[f"Asia share {n}d top{k}"]=h.every(h.xs(-b,top(k,n+1)),14)
    return o
def tug():
    X=h.extra("sessions")[:,:,:4]; uu=np.where(h._u[:,:,None]&np.isfinite(X),X,np.nan); m=np.nan_to_num(np.nanmean(uu,1)) if 0 else np.nansum(uu,1)/np.maximum(np.isfinite(uu).sum(1),1)
    Y=X-m[:,None,:]; f=np.where(np.isfinite(Y[:,:,0]),(Y[:,:,0]>0)&(Y[:,:,2]<0),np.nan).astype(float); o={}
    for n in (30,60):
        s=h.nroll(f,n)-h.nroll(f,180,150)
        for k in (50,100): o[f"{n}d top{k}"]=h.every(h.xs(s,top(k,181)),14)
    return o
def dates():
    nxt=h.date+1; dom=(nxt-nxt.astype("datetime64[M]").astype("datetime64[D]")).astype(int)+1; last=(nxt+1).astype("datetime64[M]")!=nxt.astype("datetime64[M]")
    tom=(last|(dom<=3))-4*12/365.25; F=np.array(FOMC,"datetime64[D]"); fed=(np.isin(nxt,F)|np.isin(nxt,F-1))-16/365.25
    B=np.zeros((h.T,h.N)); B[:,h.btc]=1
    return {"month turn, 20 biggest":h.timer(tom),"month turn, Bitcoin":B*tom[:,None],"Fed, 20 biggest":h.timer(fed),"Fed, Bitcoin":B*fed[:,None]}
