from base import *
btc=P.index('BTC-USD');mk=np.nan_to_num((r1*ok).sum(1)/np.maximum(ok.sum(1),1))
def beta(n): 
    m=mk[:,None];return (roll(r1*m,n)-roll(r1,n)*roll(m,n))/np.maximum(roll(m*m,n)-roll(m,n)**2,1e-9)
def go(name,sigs,holds=(3,7,21),qs=(.2,)):
    family(name,{f'{k} hold{h}':pnl(every(xs(s,elig(100),q),h)) for k,s in sigs.items() for h in holds for q in qs})
go('Low volatility beats high',{f'{n}d':-vol(n) for n in(20,60,90)})
def bab(n):   # beta neutral: long low beta levered, short high beta
    b=np.clip(beta(n)*.6+.4,.3,3);W=np.zeros((T,N));e=elig(100)
    for t in range(T):
        i=np.where(e[t]&np.isfinite(b[t]))[0]
        if len(i)<10: continue
        o=i[np.argsort(b[t][i])];k=max(2,len(i)//4);lo,hi=o[:k],o[-k:]
        W[t,lo]=.5/k/b[t][lo].mean();W[t,hi]=-.5/k/b[t][hi].mean()
    return W
family('Betting against beta',{f'{n}d hold{h}':pnl(every(bab(n),h)) for n in(30,60,90) for h in(7,21)})
mx=lambda n:np.stack([np.sort(r1[max(0,t-n+1):t+1],0)[-3:].mean(0) if t>=n else np.full(N,np.nan) for t in range(T)])
go('Lottery coins lose (MAX)',{f'{n}d':-mx(n) for n in(14,30,60)})
def skew(n): m=roll(r1,n);return (roll(r1**3,n)-3*m*roll(r1**2,n)+2*m**3)/np.maximum(roll(r1**2,n)-m**2,1e-9)**1.5
go('Skewness',{f'{n}d':-skew(n) for n in(14,30,60)})
ill=lambda n:np.log(roll(np.abs(r1)/np.maximum(dv,1e3),n)+1e-15)
go('Illiquidity premium',{f'{n}d':ill(n) for n in(14,30,60)})
go('Small coins (dollar volume)',{f'{n}d':-np.log(roll(dv,n)+1) for n in(30,90)})
go('Volume growth',{'7v60':np.log((roll(dv,7)+1)/(roll(dv,60)+1)),'14v90':np.log((roll(dv,14)+1)/(roll(dv,90)+1)),'30v180':np.log((roll(dv,30)+1)/(roll(dv,180)+1))})
def resmom(n,skip,bn=60):
    b=np.nan_to_num(beta(bn));e=r1-b*mk[:,None];s=roll(e,n)/np.sqrt(np.maximum(roll(e*e,n),1e-9));return np.vstack([np.full((skip,N),np.nan),s[:-skip]]) if skip else s
go('Residual momentum (market removed)',{f'{n}d skip{s}':resmom(n,s) for n in(14,30,60) for s in(0,3)})
def fip(n): m=roll(r1,n)*n;return np.where(np.isfinite(m),m*(np.abs(roll(np.sign(r1),n))),np.nan)
go('Smooth climbers (frog in pan)',{f'{n}d':fip(n) for n in(14,30,60)})
hi=lambda n:np.stack([cL[D[t]]-cL[D[t]-24*n:D[t]+1:24].max(0) if t>n else np.full(N,np.nan) for t in range(T)])
go('Near its high',{f'{n}d':hi(n) for n in(30,90)})
us=rh[:,13:21].sum(1);asia=rh[:,0:8].sum(1)
go('Session tug of war',{f'US-Asia {n}d':roll(us-asia,n) for n in(14,30,60)})
