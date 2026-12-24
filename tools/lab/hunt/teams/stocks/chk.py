from lib import *
import time
i=[h.IX[s] for s in SEC+CTY+STY]
print("odd one-day moves",[(h.S[a],str(h.date[t]),round(h.r[t,a],2)) for t,a in zip(*np.where(np.abs(h.r)>.25)) if a in i][:20])
q=adj[1:]/adj[:-1]-1; print("adj jumps >10%",[(h.S[a],str(h.date[t+1]),round(q[t,a],2)) for t,a in zip(*np.where(np.abs(q)>.1)) if a in i][:20])
bad=(h.CL>h.HI*1.001)|(h.CL<h.LO*.999); print("close outside range",bad[:,i].sum(), "zero vol days",(h.on&(h.VOL==0))[h.A0:,i].sum())
for d in () if h.END else ("2005-06-01","2010-06-01","2016-06-01"): print(d,[int(el(g)[h.ti(d)].sum()) for g in (SEC,CTY,STY)])
for f in (levels,volprice,residmom,longrev,lowbeta):
    t=time.time(); W=f(); G=np.mean(list(W.values()),0); a=np.abs(G).sum(1); print(f.__name__,len(W),round(time.time()-t),"s start",h.date[np.argmax(a>0)],"gross",a[h.A0:].mean().round(2),"net",G[h.A0:].sum(1).mean().round(2),"turn",np.abs(np.diff(G[h.A0:],axis=0)).sum(1).mean().round(3),np.isfinite(G).all())
    np.save(f"/home/user/hunt/teams/stocks/{f.__name__}{h.END or ''}.npy",G)
