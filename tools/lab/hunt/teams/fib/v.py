"""Fixed before looking (2 Jan 2027). Fibonacci ladder, Fibonacci day counts, both together; against the plain twin and random copies.
Random ladders: 4 steps from 10-72%, stop above the last step up to 95%, exits at 1.0 and two between 1.05 and 2, sizes 1-5 at random. Swing lengths as Fibonacci.
Random day counts: every number of the four rules multiplied by a random 0.7-1.4. 2020-07 to 2023-12 only."""
import sys,numpy as np;sys.path[:0]=['/home/user/neuro-swarm-paper','/home/user/hunt'];import h
from swarm import allcoins as A,fib as X
from swarm.trials import scaled
from multiprocessing import Pool
C,V,F,r=h.C,h.V,h.F,h.r;a,b=h.A0,h.A1;m=(a+b)//2
def st(W):
    x=h.pnl(W)[a:b];return dict(sharpe=round(h.sh(x),2),t=round(h.tt(x),2),halves=[round(h.sh(x[:m-a]),2),round(h.sh(x[m-a:]),2)],drop=round(100*h.dd(x),1),late_double_fees=round(h.sh(h.pnl(W,.002,1)[a:b]),2),left=round(h.tt(h.leftover(h.pnl(W),a,b)),2)),x
cache={}
on=C>0;P=np.where(on,np.log(np.where(on,C,1)),np.nan)
for n in X.FIB['swings']:cache[n]=X.swing(P,n)
def rl(s):
    g=np.random.default_rng(s);e=np.sort(g.uniform(.1,.72,4));k=dict(X.FIB,steps=tuple(e),stop=g.uniform(e[-1]+.02,.95),exits=(1.,*np.sort(g.uniform(1.05,2,2))),sizes=tuple(g.integers(1,6,4)))
    return h.sh(h.pnl(scaled(X.ladders(C,V,k,cache),C,F,r))[a:b])
def rn(s):
    g=np.random.default_rng(1000+s);j=lambda v:tuple(j(q) for q in v) if isinstance(v,tuple) else max(2,int(round(v*g.uniform(.7,1.4))))
    return h.sh(h.pnl(A.targets(C,V,F,{k:j(v) for k,v in A.NUMBERS.items()})[0])[a:b])
if __name__=='__main__':
    B={}
    for n,k in (('fib',X.FIB),('plain',X.PLAIN)):
        w,p,q=X.book(C,V,F,r,k,True)
        for nm,z in (('ladder',q),('rules',p),('both',w)):o,B[n,nm]=st(z);print(n,nm,o,flush=True)
    for nm in ('ladder','rules','both'):d=B['fib',nm]-B['plain',nm];print('fib minus plain',nm,'t',round(h.tt(d),2),'%/yr',round(36500*d.mean(),2))
    c=400;cw=X.book(C[:-c],V[:-c],F[:-c],r[:-c],X.FIB);print('look-ahead',np.abs(cw[-1]-X.book(C,V,F,r,X.FIB)[len(C)-c-1]).max())
    with Pool(4) as p:L=np.array(p.map(rl,range(200)));N=np.array(p.map(rn,range(40)))
    for nm,z in (('ladder',L),('rules',N)):f=h.sh(B['fib',nm]);print('random',nm,len(z),'mean',round(z.mean(),2),'5-95%',np.round(np.percentile(z,[5,95]),2),'fib beats',round(100*(z<f).mean()),'%')
