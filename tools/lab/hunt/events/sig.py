import sys;sys.path.insert(0,'/home/user/hunt')
import h,re,numpy as np
DBG=0
Q=[str(q) for q in np.load('quotes.npy')]
A=h.extra('ev_quotevol',0.); act=A>0; tot=A.sum(2)
EM=['TRY','BRL','BIDR','IDRT','RUB','UAH','NGN','ZAR','ARS','MXN']
def heat():
    o={}
    for nm,qs in (('TRY',['TRY']),('all weak currencies',EM)):
        v=A[:,:,[Q.index(q) for q in qs]].sum(2)
        old=h.roll((v>0)*1.,60)>.9
        s=lambda n:h.roll(v,n)/np.where(h.roll(tot,n)>0,h.roll(tot,n),np.nan)
        el=old&h.on&(h.rank<150)&(h.age>=60)
        for sn,x in (('level',s(30)),('rise',s(7)/np.where(s(60)>0,s(60),np.nan))):
            for k in (7,14): o[f'{nm} {sn} hold{k}']=h.every(h.xs(-x,el),k)
    return o
def events(kind):
    """unexpected pair ends / starts: waves in which over a fifth of a currency's pairs move within a week are ignored"""
    z=np.zeros((1,)+act.shape[1:],bool)
    p=lambda x,n:np.concatenate([np.repeat(z,n,0),x[:-n]])
    if kind=='end': e=p(act,2)&~p(act,1)&~act
    else:
        seen=np.cumsum(act,0); e=act&(seen==1); e[:30]=False
    n=act.sum(1).astype(float)                         # pairs per currency and day
    base=np.maximum(np.vstack([np.zeros((9,n.shape[1])),n[:-9]]),1)
    wk=h.roll(e.sum(1)*1.,7)*7
    mass=(np.nan_to_num(wk)/base>.2)&(np.nan_to_num(wk)>=5)
    if kind=='end':                                    # a currency being wound down (its pair count fell over 15% in 60 days, at least 5 pairs) says nothing about the coin
        old=np.vstack([np.zeros((60,n.shape[1])),n[:-60]]); mass|=(old-n>=5)&(n<.85*old)
    e&=~mass[:,None,:]
    if DBG: print({q:int(e[1095:1461,:,i].sum()) for i,q in enumerate(Q) if e[1095:1461,:,i].any()})
    alive=act.any(2); sa=np.cumsum(alive,0)
    e=e.any(2)&h.on&(sa>=90)
    if kind=='end': e&=(act.any(2))                     # coin still trades elsewhere on spot
    return e
def short_events(e,Ls,us,k=7):
    o={}
    for L in Ls:
        hit=np.nan_to_num(h.roll(e*1.,L))>0
        for u in us:
            el=h.on&(h.rank<u)&(h.age>=60); a=el&hit; b=el&~hit; g=np.minimum(a.sum(1)/3,1)[:,None]*(b.sum(1)[:,None]>=10)
            f=lambda m:(m/h._vv)/np.maximum((m/h._vv).sum(1,keepdims=True),1e-12)
            o[f'{L}d top{u}']=h.every(.5*g*(f(b)-f(a)),k)
    return o
def unit():
    m=np.array([float({'1M':'1e6'}.get(x,x)) if (x:=(re.match(r'^(1000000|10000|1000|1M)(?=[A-Z])',s) or [''])[0]) else 1. for s in h.S])
    p=np.log(np.where(h.C>0,h.C,np.nan)/m)
    p=h.nroll(p,7)
    return {f'top{u} hold{k}':h.every(h.xs(p,h.on&(h.rank<u)&(h.age>=30)),k) for u in (50,100,150) for k in (14,30)}
