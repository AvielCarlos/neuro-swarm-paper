from big import *
m=(l*u100).sum(1)/np.maximum(u100.sum(1),1);mm=m[:,None]
be=(roll(l*mm,60)-roll(l,60)*roll(mm,60))/np.maximum(roll(mm*mm,60)-roll(mm,60)**2,1e-9);B=np.clip(.6*be+.4,.3,3)
def bab(k,n=5):
    W=np.zeros((T,N))
    for t in range(T):
        i=np.where((rank[t]<k)&(age[t]>=60)&np.isfinite(B[t]))[0]
        if len(i)<15: continue
        o=i[np.argsort(B[t][i])];q=len(i)//n;W[t,o[:q]]=.5/q/B[t][o[:q]].mean();W[t,o[-q:]]=-.5/q/B[t][o[-q:]].mean()
    return W
def tr(sp,k):
    s=np.clip(np.mean([np.sign(np.nan_to_num(roll(l,n))) for n in sp],0),0,1);e=(rank<k)&(age>=max(sp));W=np.nan_to_num(s/vol())*e*.8/365**.5/np.maximum(e.sum(1,keepdims=True),1);g=np.abs(W).sum(1,keepdims=True);return every(W/np.maximum(g/1.5,1),5)
av=lambda L:np.mean(L,0)
K={'momentum':av([every(xs(roll(l,n),(rank<k)&(age>=n+2)),7) for n in(14,30,60) for k in(50,150)]),
 'low beta':av([every(bab(k),h) for k in(50,100,200) for h in(7,21)]),
 'trend long/cash':av([tr(s,k) for s in((10,20,40),(20,40,80),(30,60,120)) for k in(20,50,150)]),
 'funding rank':av([every(xs(-roll(F,n),(rank<k)&(age>=n+2)),7) for n in(3,7,30) for k in(50,150)])}
R={k:pnl(w) for k,w in K.items()}
for k in K: print(k,'\n tune',stat(R[k],A0,A1),'\n EXAM',stat(R[k],A1,A2))
print(np.corrcoef([R[k][A0:A2] for k in R]).round(2))
def port(names,tv=.15,**kw):   # inverse-vol weights from past 90 days, book scaled to target vol, all known the day before; costs on the NET book
    V={k:np.sqrt(np.nan_to_num(roll(np.r_[0,R[k][:-1]]**2,90),nan=1)+1e-8) for k in names};W=sum(K[k]/V[k][:,None] for k in names)/len(names)*.01
    x=pnl(W);pv=np.sqrt(np.nan_to_num(roll(np.r_[0,x[:-1]]**2,90),nan=1)+1e-8);s=np.clip(tv/365**.5/pv,0,20);W=W*s[:,None];g=np.abs(W).sum(1,keepdims=True);W=W/np.maximum(g/2,1);return W,pnl(W,**kw)
for nm,n in(('ALL FOUR (chosen on 2020-23 only)',list(K)),('three without funding rank (hindsight)',['momentum','low beta','trend long/cash']),('momentum+low beta',['momentum','low beta'])):
    W,x=port(n);print(nm,'gross',round(np.abs(W[A1:A2]).sum(1).mean(),2),'\n tune',stat(x,A0,A1),'\n EXAM',stat(x,A1,A2),'\n EXAM lag+2x fees',stat(pnl(W,.002,1),A1,A2))
