"""Fixed before looking (31 Dec 2026). Four-rule team unchanged; only the trading rule differs: leave a position alone while it is
within a band of its target, else trade to the band's near edge. Band = b x that day's average absolute target. b = 0.25, 0.5, 1.0,
the result is the plain average of the three books. Bar on 2020-23: net daily difference t >= 2 and both halves positive.
Only then one look at 2024-26."""
import sys,numpy as np;sys.path.insert(0,'/home/user/neuro-swarm-paper');from swarm import allcoins as A
z=np.load('/home/user/hunt/sealed/perp.npz');f=np.load('/home/user/hunt/sealed/fund.npz');k=[i for i,q in enumerate(z['syms']) if q not in A.SKIP];s=z['syms'][k];Q=z['A'][:,k].astype(float);d=np.arange(len(Q))+int(z['day0']);F=np.zeros(Q.shape[:2])
fi={q:i for i,q in enumerate(f['syms'])};fa=f['A'].reshape(len(f['A']),len(f['syms']),-1)[:,:,0]
for j,q in enumerate(s):
    if q in fi:F[:min(len(fa),len(F)),j]=np.nan_to_num(fa[:len(F),fi[q]])
C,V=Q[:,:,0],Q[:,:,3]
cut=lambda x:int(np.datetime64(x,'D').astype(int)-d[0])
end=cut('2024-01-01') if 'exam' not in sys.argv else len(d)
C,V,F,d=C[:end],V[:end],F[:end],d[:end]
W,r,_=A.targets(C,V,F);on=C>0
def book(b,cost=A.COST):
    h=np.zeros(W.shape[1]);out=[];fee=[]
    for t in range(1,len(W)):                       # held over day t, chosen from the target of t-2
        w=W[t-2]*on[t-1] if t>1 else 0*h
        a=np.abs(w);B=b*(a[a>1e-6].mean() if (a>1e-6).any() else 0)
        n=np.clip(h,w-B,w+B);n[(a<=1e-6)&(np.abs(h)<=B)]=0;n=n*on[t-1]
        q=np.abs(n-h).sum()*cost;g=(n*(r[t]-F[t])).sum()-q
        out.append(g);fee.append(q);h=n*(1+r[t])/(1+g)*on[t]
    return np.r_[0,out],np.r_[0,fee]
sh=lambda x:x.mean()/x.std()*365**.5;tt=lambda x:x.mean()/x.std()*len(x)**.5
R={b:book(b) for b in (0,.25,.5,1.)};x=R[0][0];y=np.mean([R[b][0] for b in (.25,.5,1.)],0)
def show(a,b):
    i,j=cut(a),min(cut(b),len(x));u,v=x[i:j],y[i:j]
    print(a,b,'team Sharpe %.2f new %.2f | gain %.2f%%/yr t %.2f'%(sh(u),sh(v),365*100*(v-u).mean(),tt(v-u)),'| fees %/yr',[round(36500*R[q][1][i:j].mean(),2) for q in R],'| Sharpe by b',[round(sh(R[q][0][i:j]),2) for q in R])
for p in ([('2020-07-01','2024-01-01'),('2020-07-01','2022-04-01'),('2022-04-01','2024-01-01')] if 'exam' not in sys.argv else [('2024-01-01','2026-12-01'),('2024-01-01','2025-06-15'),('2025-06-15','2026-12-01')]):show(*p)
