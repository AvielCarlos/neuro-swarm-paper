import sys,numpy as np;sys.path.insert(0,'/home/user/neuro-swarm-paper');from swarm import allcoins as A
z=np.load('d.npz');s=[str(x) for x in z['s']];d,C,V,F=(z[k] for k in 'dCVF');T,N=C.shape;on=C>0
nc=set(open('notcoins.txt').read().split());B=np.array([x[:-4] in nc for x in s]);wd=(d+3)%7
# check labels: weekend volume against weekday, last 90 days
v=V[-90:];w=wd[-90:]>=5;ok=on[-90:].sum(0)>=30
q=np.array([np.median(v[w][on[-90:][w][:,j],j])/max(np.median(v[~w][on[-90:][~w][:,j],j]),1) if ok[j] else np.nan for j in range(N)])
print('ratio coins',np.nanpercentile(q[~B],[5,50,95]).round(2),'not coins',np.nanpercentile(q[B],[5,50,95]).round(2))
print('labelled coin, quiet weekends:',[s[j][:-4] for j in np.where(~B&(q<.4))[0]]);print('labelled not coin, busy weekends:',[s[j][:-4] for j in np.where(B&(q>.6))[0]])
print('new since Dec 1',[s[j] for j in np.where(on.any(0)&(on.argmax(0)>=T-28))[0]])
W,r,P=A.targets(C,V,F)
C2,V2,F2=C[:,~B],V[:,~B],F[:,~B];Wc,rc,Pc=A.targets(C2,V2,F2)
def run(W,r,on,F,lag=1,cost=A.COST):
    W=np.vstack([np.zeros((lag,W.shape[1])),W[:-lag]])*on; f=np.vstack([r[1:],0*r[:1]]);g=np.vstack([F[1:],0*F[:1]]);pr=np.vstack([0*W[:1],(W*(1+f))[:-1]])
    return W*(f-g)-cost*np.abs(W-pr)
X=run(W,r,on,F);Y=run(Wc,rc,on[:,~B],F2)
sh=lambda x:round(x.mean()/x.std()*365**.5,2);tot=lambda x:round(100*(np.prod(1+x)-1),2)
ms=lambda a:int(np.datetime64(a,'D').astype(int)-d[0]); G=np.abs(W);print('share not coins by month',{str(np.datetime64(int(d[i]),'D'))[:7]:round(float(G[i][B].sum()/G[i].sum()),2) for i in range(ms('2026-02-28'),T,30)})
for nm,a in (('Feb 2026 on','2026-02-01'),('May on','2026-05-01'),('Aug on','2026-08-01')):
    i=ms(a)-1;x=X[i:-1];y=Y[i:-1];print(nm,'team',tot(x.sum(1)),sh(x.sum(1)),'| its coins',tot(x[:,~B].sum(1)),sh(x[:,~B].sum(1)),'| its other',tot(x[:,B].sum(1)),sh(x[:,B].sum(1)),'| rebuilt coins only',tot(y.sum(1)),sh(y.sum(1)),'corr',round(np.corrcoef(x.sum(1),y.sum(1))[0,1],2))
m=lambda k:np.where((on&k).sum(1)>0,(r*(on&k)).sum(1)/np.maximum((on&k).sum(1),1),0)
print('avg by day, all / coins only / other, BTC');[print(str(np.datetime64(int(d[i]),'D')),*(round(100*float(m(k)[i]),2) for k in (on.any(0),~B,B)),round(100*r[i,s.index('BTCUSDT')],2),'team coins/other',round(100*X[i-1][~B].sum(),3),round(100*X[i-1][B].sum(),3)) for i in range(T-10,T)]
i=T-1;print('counts trading now',on[i][~B].sum(),on[i][B].sum())
np.savez('q.npz',q=q,B=B)
