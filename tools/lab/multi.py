import csv,numpy as np
from collections import defaultdict
D=defaultdict(dict)
for s,d,c in list(csv.reader(open('/home/user/neuro-swarm-paper/data/lab/markets.csv')))[1:]: D[s][int(d)]=float(c)
z=np.load('/tmp/labcache.npz')
import sys;sys.argv=['x'];from base import P,cL,D as DD,day as cday
for c in('BTC','ETH'):
    j=P.index(c+'-USD');q=cL[DD][:,j]
    for d,v in zip(cday,q): D[c][int(d)]=float(np.exp(v))
days=np.array(sorted(D['SPY']));E=[s for s in D if not s.startswith('DVOL') and s!='BIL']
def ser(s):
    o=np.full(len(days),np.nan);k=np.array(sorted(D[s]));v=np.array([D[s][x] for x in k]);i=np.searchsorted(k,days,'right')-1;g=i>=0;o[g]=v[i[g]]
    o[days>k[-1]+5]=np.nan;return o
PX=np.stack([ser(s) for s in E],1);bil=np.nan_to_num(np.r_[0,np.diff(np.log(ser('BIL')))])
r=np.zeros(PX.shape);r[1:]=np.nan_to_num(PX[1:]/PX[:-1]-1);ok=np.isfinite(PX);T,N=PX.shape;date=days.astype('datetime64[D]')
ann=252;fwd=np.vstack([r[1:],np.zeros((1,N))]);cf=np.r_[bil[1:],0]
cost=np.array([.002 if e in('BTC','ETH') else .0005 for e in E])
def roll(x,n): c=np.concatenate([np.zeros((1,)+x.shape[1:]),np.cumsum(x,0)]);o=np.full(x.shape,np.nan);o[n-1:]=(c[n:]-c[:-n])/n;return o
lx=np.log1p(r);v=np.maximum(np.sqrt(roll(lx**2,60)),.0005);seen=np.cumsum(ok,0)>270
def book(look,short,assets,tv=.10,capg=2.,trend=True):
    m=np.isin(E,assets);s=np.mean([np.sign(np.nan_to_num(roll(lx,n)*n-roll(bil,n)[:,None]*n)) for n in look],0) if trend else np.ones((T,N))
    s=np.where(s<0,s*short,s);w=s/v*seen*m;w=np.nan_to_num(w)/np.maximum((seen&m).sum(1,keepdims=True),1)
    raw=(w*fwd).sum(1);pv=np.sqrt(np.maximum(roll(np.r_[0,0,raw[:-2]]**2,120),1e-12))   # known only
    k=np.nan_to_num(tv/np.sqrt(ann)/pv);w=w*k[:,None];g=np.abs(w).sum(1,keepdims=True);w=w/np.maximum(g/capg,1)
    f=np.zeros((T,N));     # weekly: 5 staggered books
    for i in range(5): f+=np.vstack([np.zeros((i,N)),w[:T-i]])/5
    return f
def pnl(w,lag=1,cm=1):
    if lag:w=np.vstack([np.zeros((lag,N)),w[:-lag]])
    prev=np.vstack([np.zeros((1,N)),(w*(1+fwd))[:-1]]);return (w*(fwd-cf[:,None])).sum(1)-cm*(cost*np.abs(w-prev)).sum(1)   # excess over cash
spy=fwd[:,E.index('SPY')]-cf
def stat(x,a,b,bench=spy):
    a,b=[int(np.searchsorted(date,np.datetime64(q))) for q in(a,b)];x=x[a:b];m=bench[a:b];sd=x.std();be=np.cov(x,m)[0,1]/m.var();e=x-be*m;q=np.cumprod(1+x);y=date[a:b].astype('datetime64[Y]').astype(int)+1970
    return f"{100*(q[-1]**(ann/len(x))-1):+5.1f}%/yr sharpe {x.mean()/sd*ann**.5:5.2f} t {x.mean()/sd*len(x)**.5:5.2f} alpha-t {e.mean()/e.std()*len(x)**.5:5.2f} dd {100*(1-(q/np.maximum.accumulate(q)).min()):3.0f}% "+' '.join(f"{k%100}:{100*(np.prod(1+x[y==k])-1):+.0f}" for k in np.unique(y))
if __name__=='__main__':
    trad=[e for e in E if e not in('BTC','ETH')]
    print('days',T,date[0],date[-1],E);print('SPY excess  tune',stat(spy,'2006-06-01','2016-01-01'),'\n           exam',stat(spy,'2016-01-01','2027-01-01'))
    for nm,look in(('fast',(20,60,120)),('slow',(60,120,250)),('12m',(250,))):
        for sh in(0,1):
            for un,u in(('markets',trad),('markets+BTC+ETH',E),):
                x=pnl(book(look,sh,u));print(f'{nm:5} {"long/short" if sh else "long/cash "} {un:16} tune {stat(x,"2006-06-01","2016-01-01").split(" dd")[0]}\n    EXAM {stat(x,"2016-01-01","2027-01-01")}')
    for un,u in(('markets',trad),('markets+BTC+ETH',E)): x=pnl(book((1,),0,u,trend=False));print('no trend, risk balanced hold',un,'tune',stat(x,"2006-06-01","2016-01-01").split(" dd")[0],'\n    EXAM',stat(x,"2016-01-01","2027-01-01"))
    x=pnl(book((60,120,250),0,['BTC','ETH']));print('BTC+ETH only slow long/cash since 2021',stat(x,'2021-01-01','2027-01-01'))
    x=pnl(book((60,120,250),0,E));print('all slow long/cash since 2021',stat(x,'2021-01-01','2027-01-01'))
