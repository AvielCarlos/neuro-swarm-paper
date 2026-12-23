import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
X=h.extra("sessions"); on=h.on; r=X[:,:,:4].sum(2); v=X[:,:,4:].sum(2); g=np.isfinite(r)
y=h.date.astype("datetime64[Y]").astype(int)+1970
for k in np.unique(y):
    m=(y==k)[:,None]&on; print(k,"coverage",round(g[m].mean(),4),"top100",round(g[m&(h.rank<100)].mean(),4))
m=g&on&(h.age>1); d=r-h.l; print("ret err median/99%",np.nanpercentile(np.abs(d[m]),[50,99])); q=m&(h.V>0); print("vol ratio",np.percentile(v[q]/h.V[q],[1,50,99]))
z=np.load("/home/user/hunt/data/x_sessions.npz"); print("coins in bench missing",[s for s in h.S if s not in set(z["syms"])][:20], h.N)
m=on&g&(h.rank<100); sh=np.where(m[:,:,None],X[:,:,4:]/np.maximum(v,1)[:,:,None],np.nan); print("volume shares",np.nanmean(sh,(0,1)))
# FOMC dates check by volatility at statement hour, 2020-23 only
import datetime as dt
from fomc import FOMC
z=np.load("raw/BTCUSDT.npz"); a=int(z["day0"]); cut=19723-a; P=z["X"][:cut].astype(float); R=np.abs(np.log(P[:,:,1]/P[:,:,0]))
from zoneinfo import ZoneInfo
out=[]
for s in FOMC:
    i=int((np.datetime64(s)-np.datetime64("1970-01-01")).astype(int))-a
    if not 0<=i<cut: continue
    hr=14-int(dt.datetime.fromisoformat(s+"T15:00+00:00").astimezone(ZoneInfo("America/New_York")).utcoffset().total_seconds()/3600)
    b=np.r_[max(0,i-22):i-1,i+2:min(cut,i+22)]; w=lambda q:np.nansum(P[q,hr,2])
    out.append((s,round(w(i)/np.nanmedian(P[b,hr,2]),1),round(R[i,hr]/np.nanmedian(R[b,hr]),1)))
print("volume multiple, move multiple in the statement hour"); print(out)
