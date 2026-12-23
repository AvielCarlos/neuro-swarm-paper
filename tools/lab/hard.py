from big import *
import sys
raw=np.zeros((T,N));raw[1:][b]=C[1:][b]/C[:-1][b]-1
print('dropped jumps',[(S[j],str(date[t]),round(raw[t,j],3)) for t,j in zip(*np.where((raw>9)|(raw<-.99)))][:12])
G=lambda X:X/ (np.nanstd(X[A0:A1])+1e-12)*.01
sh=lambda x,a,b:round(x[a:b].mean()/x[a:b].std()*365**.5,2)
mom=lambda n,k,h,el=True:every(xs(roll(l,n),(rank<k)&(age>=n+2)&el),h)
M={(n,k,h):mom(n,k,h) for n in(14,30,60) for k in(50,150) for h in(7,)}
allm=np.mean(list(M.values()),0);np.save('/tmp/bn/W_mom.npy',allm)
print('MOMENTUM average of settings (no picking)\n tune',stat(pnl(allm),A0,A1),'\n EXAM',stat(pnl(allm),A1,A2),'\n ALL ',stat(pnl(allm),A0,A2),'\n EXAM lag1+double fees',stat(pnl(allm,.002,1),A1,A2))
p,f,c=pnl(allm,parts=True);yrs=(A2-A0)/365;print('per year: price',round(100*p[A0:A2].sum()/yrs,1),'funding',round(100*f[A0:A2].sum()/yrs,1),'fees',round(100*c[A0:A2].sum()/yrs,1))
for nm,s in(('long leg',1),('short leg',-1)):
    W=np.where(allm*s>0,allm,0);h=W.copy();h[:,btc]-=h.sum(1);print(nm,'hedged with BTC',stat(pnl(h),A1,A2))
contrib=(allm*fwd-allm*ff)[A1:A2].sum(0);o=np.argsort(contrib);print('exam best',[(S[j],round(100*contrib[j],1)) for j in o[::-1][:8]],'worst',[(S[j],round(100*contrib[j],1)) for j in o[:5]])
W=allm.copy();W[:,o[::-1][:5]]=0;print('without its 5 best coins',stat(pnl(W),A1,A2))
x=pnl(allm);y=x[A1:A2].copy();y[np.argsort(-y)[:10]]=0;print('without its 10 best days sharpe',sh(y,0,len(y)))
# only coins that also trade on spot-style crypto: drop stock/commodity perps = listed as perp but quote names absent before 2025-06 & never in funding archive? use list
tr=set('SOXL XAU XAG SNDK NVDA SKHYNIX SOXS SPCX MU KORU CL QQQ BZ SKHY SNXX INTC GOOGL MSTR TQQQ AMD SPY NBIS EWY TSLA AAPL AMZN META MSFT COIN HOOD CRCL PLTR PAXG COPPER XPT XPD NATGAS'.split())
el=np.array([s[:-4] not in tr for s in S]);print('no stock/metal perps',stat(pnl(np.mean([mom(n,k,7,el) for n in(14,30,60) for k in(50,150)],0)),A1,A2))
# scrambled control: same books, coin labels shuffled within day-universe by a fixed permutation of volume ranks
rng=np.random.default_rng(int(sys.argv[1]) if len(sys.argv)>1 else 0);q=[]
sig=roll(l,30)
for i in range(24):
    k=int(rng.integers(200,T-200));s2=np.roll(sig,k,0);s2=np.where(np.isfinite(s2)&(np.abs(s2)>0),s2,rng.normal(0,.01,s2.shape));W=every(xs(s2,(rank<100)&(age>=32)),7);z=pnl(W);q.append((sh(z,A0,A2),sh(z,A1,A2)))
q=np.array(q);r0=pnl(every(xs(sig,(rank<100)&(age>=32)),7));print('scrambled 30d top100: mean',q.mean(0).round(2),'sd',q.std(0).round(2),'max',q.max(0),' real',sh(r0,A0,A2),sh(r0,A1,A2))
