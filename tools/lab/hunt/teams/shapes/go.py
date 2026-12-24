from ideas4 import *
nm=dict(low_risk="Lowest-risk basket from co-movement, market exposure hedged out",fragile="Short wild coins against bitcoin only when coins move together more than usual",calm_size="Hold more market when calm, less when wild, minus holding at the same average size",factor_drift="Drift of statistical factors (first factor, the market, left out)")
import contextlib,io
eq=h.pnl(h.EQ); B=np.zeros((h.T,h.N)); B[:,h.btc]=1; bt=h.pnl(B)
for f in ALL:
    W=ALL[f](); o=h.score(nm[f],W,"shapes")
    G=np.mean([np.nan_to_num(w)*h.on for w in W.values()],0); x=h.pnl(G); a=max(h.A0,int(np.where(np.abs(G).sum(1)>0)[0][0])); s=slice(a,h.A1)
    _,K=h.known(); print('corr known',dict(zip(h.known()[0],[round(float(np.corrcoef(K[s][:,i],x[s])[0,1]),2) if K[s][:,i].std()>0 else 0 for i in range(K.shape[1])])))
    H=np.c_[np.ones(h.A1-a),eq[s],bt[s]]; b=np.linalg.lstsq(H,x[s],rcond=None)[0]; z=x[s]-H[:,1:]@b[1:]; print('exposure to 20 biggest, BTC',b[1:].round(3),'t after holding removed',round(h.tt(z),2))
    # simply holding the same coins at each coin's own average size over the period
    Hm=np.where(h.on,np.cumsum(G,0)*0+G[s].mean(0),0); yh=h.pnl(Hm); print('hold same coins, same avg size: sharpe',round(h.sh(yh[s]),2),'yearly mean %',round(36500*yh[s].mean(),1),'| idea yearly mean %',round(36500*x[s].mean(),1),'| idea minus hold t',round(h.tt(x[s]-yh[s]),2))
    if f=='fragile':
        A=np.mean(list(fragile(True).values()),0); q=np.abs(G[s]).sum()/np.abs(A[s]).sum(); y=h.pnl(A*q); print('same trade always on, same avg size: sharpe',round(h.sh(y[s]),2),'t',round(h.tt(y[s]),2),'on minus always t',round(h.tt(x[s]-y[s]),2),h.years(y,a,h.A1))
        m=np.sort(eq[s]); c=eq[s]<=m[int(.05*len(m))]; print('worst 5% market days: idea avg %',round(100*x[s][c].mean(),2),'always on',round(100*y[s][c].mean(),2),'other days',round(100*x[s][~c].mean(),3))
