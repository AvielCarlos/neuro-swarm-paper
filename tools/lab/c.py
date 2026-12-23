from base import *
import itertools
px=np.stack([cL[d] for d in D]);mk=(r1*ok).sum(1)/np.maximum(ok.sum(1),1)
def pairs(form,trade,top,ent):
    W=np.zeros((T,N));K=form;iu=np.triu_indices(N,1)
    for s in range(form+5,T-1,trade):
        e=ok[s-form:s+1].all(0);x=px[s-form:s+1]-px[s-form];i,j=iu;g=e[i]&e[j];i,j=i[g],j[g]
        if len(i)<20: continue
        d=x[:,i]-x[:,j];sd=d.std(0);mu=d.mean(0);cross=(np.diff(np.sign(d-mu),axis=0)!=0).sum(0)
        o=np.argsort(sd/np.sqrt(cross+1))[:top];i,j,sd,mu=i[o],j[o],sd[o],mu[o];pos=np.zeros(top)
        for t in range(s,min(s+trade,T)):
            z=((px[t]-px[s-form])[i]-(px[t]-px[s-form])[j]-mu)/sd
            pos=np.where(np.abs(z)>4,0,np.where((pos==0)&(np.abs(z)>ent),-np.sign(z),np.where(pos*z>=0,0,pos)))
            np.add.at(W[t],i,pos/(2*top)*2);np.add.at(W[t],j,-pos/(2*top)*2)
    g=np.abs(W).sum(1,keepdims=True);return W/np.maximum(g,1)
family('Pairs that snap back',{f'form{f} trade{q} top{n} z{e}':pnl(pairs(f,q,n,e)) for f in(60,120) for q in(30,) for n in(10,30) for e in(1.5,2.5)})
# PCA residual reversal
def pca(n,k,rev,h):
    S=np.full((T,N),np.nan)
    for t in range(n,T):
        i=np.where(ok[t-n+1:t+1].all(0))[0]
        if len(i)<10: continue
        x=r1[t-n+1:t+1,i];x=x-x.mean(0);sd=x.std(0)+1e-9;u,s,v=np.linalg.svd(x/sd,full_matrices=False);res=x/sd-(u[:,:k]*s[:k])@v[:k]
        c=res[-rev:].sum(0);S[t,i]=-c
    return every(xs(S,elig(60)),h)
family('Factor-model leftovers snap back',{f'n{n} k{k} rev{r} h{h}':pnl(pca(n,k,r,h)) for n in(60,) for k in(1,3) for r in(2,5,10) for h in(2,5)})
