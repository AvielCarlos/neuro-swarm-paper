import io,contextlib
with contextlib.redirect_stdout(io.StringIO()): from combo import *
for tv in(.06,.08,.1,.15): W,x=port(list(K),tv);print(tv,stat(pnl(W,lag=1),A0,A2))
W,x=port(list(K),.1);sh=lambda x,a,b:x[a:b].mean()/x[a:b].std()*365**.5;rng=np.random.default_rng(5);el=(rank<200)&(age>=60);q=[]
# fair twin: each coin's held weight goes to one fixed partner coin (weights keep their own turnover); no fees on either side
for i in range(40):
    p=rng.permutation(N);w=W[:,p]*el;q.append((sh(pnl(w,cost=0,lag=1),A0,A2),sh(pnl(w,cost=0,lag=1),A1,A2)))
q=np.array(q);r_=pnl(W,cost=0,lag=1);print('no-fee fixed-partner twins',q.mean(0).round(2),q.std(0).round(2),q.max(0).round(2),'real',round(sh(r_,A0,A2),2),round(sh(r_,A1,A2),2))
