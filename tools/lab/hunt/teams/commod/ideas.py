from lib import *
Q=positions(); ALL=list(MAP)
def z(a,n): return (a-h.nroll(a,n,n*.7))/sd(a,n)
def crowd():
    s=lastk(Q[:,:,2]); v=sd(s,252)
    return {'level vs 1 year':book(-z(s,252),ALL,20),'level vs 3 years':book(-z(s,756),ALL,20),'1-month change':book(-h.lagd(s,21)/v,ALL,20),'3-month change':book(-h.lagd(s,63)/v,ALL,20)}
def hedgers():
    c=-lastk(Q[:,:,1])
    return {f'{n} {k}w':book(h.nroll(c,k*5,k*3.5),l,20) for n,l in (('all',ALL),('commodities+fx',HARD)) for k in (13,26,52)}
def rush():
    s=lastk(Q[:,:,0]); v=sd(s,252)
    return {f'{k}d change, hold {q}d':book(-h.lagd(s,k)/v,ALL,q) for k,q in ((5,5),(5,10),(10,10),(20,20))}
def roll():
    """long the fund that spreads or optimises its roll, short the front-month fund, beta-matched on the past year"""
    def pairs(l,cond=0):
        W=np.zeros((h.T,h.N))
        for a,b in l:
            A,B=h.IX[a],h.IX[b]; ok=(h.age[:,A]>120)&(h.age[:,B]>120); x,y=h.l[:,A],h.l[:,B]; n=120
            be=(h.roll(x*y,n)-h.roll(x,n)*h.roll(y,n))/np.maximum(h.roll(y*y,n)-h.roll(y,n)**2,1e-9); be=np.clip(be,.3,1.5)
            e=x-np.r_[np.full(1,np.nan),be[:-1]]*y; sp=np.sqrt(h.nroll(e*e,60)); g=ok&np.isfinite(sp)
            if cond: g&=np.nan_to_num(h.nroll(e,cond))>0
            m=np.where(g,1/np.maximum(np.nan_to_num(sp,nan=1.),.001),0); W[:,A]+=m; W[:,B]-=m*np.nan_to_num(be)
        return h.scale(h.hold(W/np.maximum(np.abs(W).sum(1,keepdims=True),1e-9)*(np.abs(W).sum(1,keepdims=True)>0),20))
    one=[('USL','USO'),('DBO','USO'),('UNL','UNG')]; five=one+[('DBC','GSG'),('USCI','GSG')]
    return {'oil and gas pairs, always':pairs(one),'with baskets, always':pairs(five),'oil and gas, only after 3 months of roll loss':pairs(one,63),'with baskets, only after 3 months of roll loss':pairs(five,63)}
if __name__=='__main__':
    for n,f in (("Bet against small futures traders across stocks, bonds, currencies and commodities",crowd),("Get paid for insuring hedgers (hedging pressure across futures)",hedgers),("Fade last weeks' speculator rush in futures",rush),("Spread-roll commodity funds against front-month funds",roll)):
        W=f(); G=np.mean(list(W.values()),0); print(n,'names used',[s for i,s in enumerate(h.S) if np.abs(G[:,i]).max()>0]); h.score(n,W,'commod')
