import sys; sys.path.insert(0,'/home/user/hunt/teams/earnings'); from sig import *
print('fee jumps'); 
for nm,j,ok in(('fee',fj,fok),('tvl',tj,tok)):
    for i in np.where((j&U&ok).any(0))[0]: d=np.where(j[:,i]&U[:,i]&ok[:,i])[0]; print(nm,h.S[i],h.date[d[0]],h.date[d[-1]],len(d))
for i in range(h.N):
    d=np.where(h.on[:,i])[0]
    if len(d) and np.diff(d).max(initial=0)>5: print('listing gap',h.S[i],np.diff(d).max(),h.date[d[np.diff(d).argmax()]])
R=h.extra('released')
D=['2020-10-01','2021-01-01','2021-04-01','2021-07-01','2022-01-01','2022-07-01','2023-01-01','2023-07-01','2023-12-30']
print(D)
for nm,s in dict(fg30=growth(fees,fok,fj,30),fg90=growth(fees,fok,fj,90),c180=cheap(180),c365=cheap(365),use30=use(30),use90=use(90),t30=growth(tvl,tok,tj,30),t90=growth(tvl,tok,tj,90),mcap=np.where((R>0)&U&fok,1.,nan)).items(): 
    n=(np.isfinite(s)&U).sum(1); print(nm,[int(n[h.ti(d)]) for d in D],'first>=15',h.date[np.argmax(n>=15)],'days since >=15: share ok',round((n[np.argmax(n>=15):]>=15).mean(),2))
for n in(30,60,90): x=tm(n); print('timer',n,h.date[np.isfinite(x).argmax()],np.nanmean(x),np.nanstd(x))
# how much is this just price? rank corr of signals with 90d past return (no future returns looked at)
