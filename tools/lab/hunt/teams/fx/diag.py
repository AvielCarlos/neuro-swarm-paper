from lib import *
for f in (carry,dollar,change,carryvalue):
    W=f(); i=h.A0;j=h.A1
    if f is carry:
        for k,w in W.items(): a=h.pnl(w); y=h.years(a,i,j); print(k,'2008',y[2008],'2015',y[2015],'drop',round(100*h.dd(a[i:j]),1))
        c=calm()[:,0]; print('guard off-days 2007,2008,2009',[int((c[h.ti(f'{y}-01-01'):h.ti(f'{y+1}-01-01')]==0).sum()) for y in (2007,2008,2009)], 'share',(c[i:j]==0).mean())
    G=np.mean(list(W.values()),0); a0=h.pnl(G,0.)+np.where(np.vstack([G[:1]*0,G[:-1]])<0,-np.vstack([G[:1]*0,G[:-1]]),0).sum(1)*h.BORROW; i0=max(i,int(np.where(np.abs(G).sum(1)>0)[0][0])); print(f.__name__,'before all costs: sharpe',round(h.sh(a0[i0:j]),2),'yearly',round(a0[i0:j].mean()*25200,2),'t',round(h.tt(a0[i0:j]),2))
