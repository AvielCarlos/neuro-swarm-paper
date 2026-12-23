import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
np.seterr(all='ignore')
p=h.extra('flow_perp');s=h.extra('flow_spot');x=h.extra('flow_shape')
def xr(a,g):
    """cross-sectional rank -1..1 among g"""
    g=g&np.isfinite(a);n=g.sum(1,keepdims=True);q=np.argsort(np.argsort(np.where(g,a,np.inf),1,kind='stable'),1);return np.where(g,2*(q+.5)/np.maximum(n,1)-1,np.nan)
def less(a,b,g):
    """rank of a with rank of b regressed out, day by day"""
    g=g&np.isfinite(a)&np.isfinite(b);A,B=np.nan_to_num(xr(a,g)),np.nan_to_num(xr(b,g));k=(A*B).sum(1,keepdims=True)/np.maximum((B*B).sum(1,keepdims=True),1e-9);return np.where(g,A-k*B,np.nan)
def el(u): return (h.rank<u)&(h.age>=100)
def imb(t,n): return h.nroll(2*t[...,2]-t[...,0],n)/h.nroll(t[...,0],n)
def own(a,n=90): return a-h.nroll(a,n)
def ret(n): return h.roll(h.l,n)*n
def A():
    o={}
    for n in(14,30):
        i=imb(p,n)
        for u in(50,100):
            for nm,z in(('level',i),('change',own(i))): o[f'{n}d top{u} {nm}']=-less(z,ret(n),el(u))
    return o
def B():
    o={}
    sp=np.where((s[...,0]>0)[...,None],s,np.nan)
    for n in(14,30):
        i=imb(sp,n)-imb(p,n)
        for u in(50,100):
            for nm,z in(('level',i),('change',own(i))): o[f'{n}d top{u} {nm}']=np.where(el(u),z,np.nan)
    return o
def C():
    o={};ex=(h.l-np.log1p(h.MK)[:,None])/h._vv
    for nm,t in(('perp',p),('spot',s)):
        L=np.where((t[...,1]>0)&(t[...,0]>0),np.log(t[...,0]/t[...,1]),np.nan);Q=np.where(np.isfinite(L),np.log(t[...,0]),np.nan);Lo,Qo=own(L,60),own(Q,60)
        b=h.nroll(Lo*Qo,60)/h.nroll(Qo*Qo,60);e=Lo-b*Qo;z=np.clip(e/np.sqrt(h.nroll(e*e,60)),-2.5,2.5)
        for n in(20,40):
            for u in(50,100): o[f'{nm} {n}d top{u}']=np.where(el(u),h.nroll(ex*z,n),np.nan)
    return o
def D():
    o={};rv,neg=x[...,0],x[...,3];j=np.where(rv>0,1-2*neg/rv,np.nan)
    for n in(7,14):
        a=h.nroll(j,n)
        for u in(50,100):
            o[f'{n}d top{u} plain']=np.where(el(u),-a,np.nan);o[f'{n}d top{u} return out']=-less(a,ret(n),el(u))
    return o
