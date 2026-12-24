from lib import *
# calendar vs real rows (only up to 2016)
m=(h.date>=D("1998-01-01")); a=set(h.date[m]); b=np.arange(D("1998-01-01"),h.date[-1]+1); b=set(b[np.is_busday(b,holidays=HOL)])
print("rows not in calendar",sorted(map(str,a-b)),"calendar not in rows",sorted(map(str,b-a)))
F=FED[FED<=h.date[-1]]; print("fed days not trading",[str(f) for f in F if f not in a], "weekday counts",np.bincount((FED.astype(int)+3)%7), "gaps",np.diff(FED).astype(int).min(),np.diff(FED).astype(int).max())
for n,f in (("dates",dates),("rebal",rebal),("vrp",vrp),("same",same)):
    for k,w in f().items():
        g=np.abs(w).sum(1); i=max(h.A0,int(np.argmax(g>0))); print(n,k,h.date[int(np.argmax(g>0))],"gross %.2f turn %.3f days %.2f"%(g[i:].mean(),np.abs(np.diff(w[i:],axis=0)).sum(1).mean(),(g[i:]>0).mean()),np.isfinite(w).all())
