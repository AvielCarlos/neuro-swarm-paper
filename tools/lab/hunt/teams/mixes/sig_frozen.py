"""Frozen before any score call. Every setting averages votes neutralised to momentum, beta, funding, crowd and supply (lib.neutral)."""
import lib,h,numpy as np
K,Z,raw=lib.get(); n,T,N=Z.shape; fam=np.array([k[0] for k in K]); FM=sorted(set(fam)); X=lib.controls(lib.imp('attention').beta_on(np.ones(T,bool),60)); import os; os.chdir('/home/user/hunt/teams/mixes')
alive=raw>=10
UN=dict(fam=np.array([1/(fam==f).sum() for f in fam]),mem=np.ones(n))
def combine(w,Z=Z):
    """w (T,n) or (n,): weighted mean of votes, then the running rules' traits taken out once more"""
    w=np.broadcast_to(w,(T,n)); s=np.einsum('itn,ti->tn',Z,np.where(alive.T,w,0)); el=lib.EL&((Z!=0).sum(0)>=8); s=np.where(el,s,np.nan); return np.where(el,lib.neutral(s[None],X)[0],np.nan)
def book(s,k): return h.every(h.xs(s,np.isfinite(s)),k)
def famw():
    """each family living that day gets one vote, split among its living members"""
    w=np.zeros((T,n))
    for f in FM:
        i=np.where(fam==f)[0]; w[:,i]=alive[i].T/np.maximum(alive[i].sum(0),1)[:,None]
    return w
def vote(): return {f'{a}, hold {k}':book(combine(w),k) for a,w in (('one vote per family',famw()),('one vote per idea',UN['mem'])) for k in (7,14,28)}
def paper():
    """each idea's own fee-free paper return, scaled to its own past risk; row t = return KNOWN by the close of day t"""
    o=np.zeros((T,n))
    for i in range(n):
        z=np.where((Z[i]!=0)&h.on,Z[i],np.nan); w=z/h._vv; w=np.nan_to_num(w-np.nanmean(w,1,keepdims=True)); w/=np.maximum(np.abs(w).sum(1,keepdims=True),1e-9); W=h.every(w,14)*h.on
        x=(W*h.fwd-W*h.ff).sum(1); x=np.r_[0,x[:-1]]; sd=np.sqrt(np.maximum(h.nroll(x[:,None]**2,60,30)[:,0],1e-9)); sd=np.r_[np.nan,sd[:-1]]; o[:,i]=np.where(np.isfinite(sd)&(np.abs(W).sum(1)>0),np.clip(x/sd,-4,4),0)
    return o
def weights(prior_days,half,x):
    """belief about each idea's daily Sharpe: starts at 0.5 a year for all, worth `prior_days` of evidence; old returns fade with half-life `half`; never below 0, never flips"""
    m0=.5/365**.5; d=.5**(1/half) if half else 1.; s=np.zeros(n); c=np.zeros(n); W=np.zeros((T,n))
    for t in range(T): s=s*d+x[t]; c=c*d+(x[t]!=0); W[t]=np.maximum(0,(prior_days*m0+s)/(prior_days+c))
    return W
def learned():
    x=paper(); o={}
    for p in (365,1095):
        for half in (0,365):
            for k in (14,28): o[f'prior {p}d, {"fade 1y" if half else "all past"}, hold {k}']=book(combine(weights(p,half,x)),k)
    return o
def agree():
    """only coins on which at least `m` more families say buy than sell (or the reverse); fewer agreements = smaller bet"""
    F=np.stack([lib.neutral(np.where(lib.EL&(np.abs(Z[fam==f]).sum(0)>0),Z[fam==f].sum(0),np.nan)[None],X)[0] for f in FM]); net=(F>.3).sum(0)*1.-(F<-.3).sum(0); o={}
    for m in (2,3):
        for k in (7,14,28):
            L,S_=[(q&lib.EL)*1./h._vv for q in (net>=m,net<=-m)]; nl,ns=(net>=m).sum(1),(net<=-m).sum(1); g=np.minimum(np.minimum(nl,ns)/8,1)[:,None]
            o[f'net {m} families, hold {k}']=h.every(.5*g*(L/np.maximum(L.sum(1,keepdims=True),1e-9)-S_/np.maximum(S_.sum(1,keepdims=True),1e-9)),k)
    return o
if __name__=='__main__':
    for nm in ('vote','learned','agree'):
        s=globals()[nm](); G=np.mean(list(s.values()),0); a=slice(h.A0,h.A1); print(nm,len(s),'gross',np.abs(G[a]).sum(1).mean().round(2),'net',np.abs(G[a].sum(1)).max().round(3),'turn',np.abs(np.diff(G[a],axis=0)).sum(1).mean().round(3),'coins',(np.abs(G[a])>1e-6).sum(1).mean().round(0))
        np.save('G_'+nm,G)
