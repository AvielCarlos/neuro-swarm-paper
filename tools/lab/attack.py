import sys,io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from combo import *
sh=lambda x,a,b:x[a:b].mean()/x[a:b].std()*365**.5
W,x=port(list(K));L=pnl(W,lag=1)
print('team, one day late (how it will really run)\n ALL ',stat(L,A0,A2),'\n EXAM',stat(L,A1,A2))
rng=np.random.default_rng(int(sys.argv[1]));con=((W*fwd-W*ff)[A1:A2]).sum(0);o=np.argsort(-con)
for n in(5,10): w=W.copy();w[:,o[:n]]=0;print(f'without {n} best coins (exam)',stat(pnl(w,lag=1),A1,A2))
y=L[A1:A2].copy();y[np.argsort(-y)[:10]]=0;print('without 10 best days exam sharpe',round(sh(y,0,len(y)),2));y=L[A1:A2].copy();y[np.argsort(y)[:10]]=0;print('without 10 worst days',round(sh(y,0,len(y)),2))
# random halves of the coins
q=[]
for i in range(20): m=rng.random(N)<.5;q.append(sh(pnl(W*m,lag=1),A1,A2))
print('random half of the coins, exam sharpe: min %.2f median %.2f, positive %d/20'%(min(q),np.median(q),sum(v>0 for v in q)))
# scrambled twin: same books, positions handed to other coins in the universe that day (consistent mapping by volume rank block)
q=[]
el=(rank<200)&(age>=60)
for i in range(60):
    pm=rng.permutation(N);w=np.zeros((T,N));sg=rng.random(N)
    # permute held weights among eligible coins, keeping mapping steady through time
    for t in range(A0-200,T):
        e=np.where(el[t])[0]
        if len(e)<15: continue
        src=e[np.argsort(pm[e])];w[t,e]=W[t,src]
    q.append((sh(pnl(w,lag=1),A0,A2),sh(pnl(w,lag=1),A1,A2)))
q=np.array(q);print('scrambled twins sharpe all/exam mean',q.mean(0).round(2),'sd',q.std(0).round(2),'max',q.max(0).round(2),'| real',round(sh(L,A0,A2),2),round(sh(L,A1,A2),2),'| beaten by',(q>=[sh(L,A0,A2),sh(L,A1,A2)]).sum(0),'of',len(q))
w=el.sum(1);print('largest single coin weight avg',np.abs(W[A1:A2]).max(1).mean().round(3),'turnover/day',np.abs(np.diff(W[A1:A2],axis=0)).sum(1).mean().round(3))
# bootstrap by month
mth=(date[A0:A2].astype('datetime64[M]')).astype(int);u=np.unique(mth);g=[L[A0:A2][mth==k] for k in u];bs=[np.concatenate([g[k] for k in rng.integers(0,len(g),len(g))]).mean() for _ in range(4000)];print('chance the 2020-26 average is really zero or less (month bootstrap): %.4f'%np.mean(np.array(bs)<=0),'months positive',sum(k.sum()>0 for k in g),'of',len(g))
