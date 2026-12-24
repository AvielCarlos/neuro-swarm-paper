# All settings fixed before any score call.
import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np
G10='EUR GBP AUD NZD JPY CHF CAD NOK SEK'.split(); ALL=G10+'MXN ZAR KRW PLN HUF CZK ILS'.split()
R=h.table('rates',True); rc=h.columns('rates'); USD=R[:,rc.index('USD')]
D=np.full((h.T,h.N),np.nan)
for k in ALL: D[:,h.IX['FX_'+k]]=R[:,rc.index(k)]-USD
def el(u):
    m=np.zeros(h.N,bool); m[[h.IX['FX_'+k] for k in u]]=True; return m[None]&(h.age>252)
U={'9 rich':G10,'all 16':ALL}
def rank(s,e):
    g=e&np.isfinite(s); n=g.sum(1,keepdims=True); p=np.argsort(np.argsort(np.where(g,s,np.inf),1,kind='stable'),1); return np.where(g,(p+.5)/np.maximum(n,1)-.5,np.nan)
def calm():
    """crash guard: 0 when average 20-day currency volatility is above the 90th percentile of its own past (at least a year), else 1"""
    v=np.sqrt(h.roll(h.l**2,20)); v=np.nanmean(np.where(el(ALL),v,np.nan),1); o=np.ones(h.T)
    for t in range(h.T):
        p=v[:t]; p=p[np.isfinite(p)]
        if len(p)>=252 and v[t]>np.quantile(p,.9): o[t]=0
    return o[:,None]
def book(s,u): return h.scale(h.xs(s,el(u),.3))
def carry():
    c=calm(); return {f'{n}, {g}':h.hold(book(D,u)*(c if g=='guard' else 1),21) for n,u in U.items() for g in ('no guard','guard')}
def dollar():
    a=np.nanmean(np.where(el(G10),D,np.nan),1); o={}
    for n,u in U.items():
        e=el(u)&np.isfinite(h.VOLA); w=np.where(e,1/np.nan_to_num(h.VOLA,nan=1.),0); w/=np.maximum(w.sum(1,keepdims=True),1e-12)
        for m,s in (('all or none',np.sign(a)),('sized by gap',np.clip(a,-1,1))): o[f'{n}, {m}']=h.hold(h.scale(w)*np.abs(np.nan_to_num(s))[:,None]*np.sign(np.nan_to_num(s))[:,None],21)
    return o
def change(): return {f'{n}, {k} days':h.hold(book(h.lagd(D,k),u),21) for n,u in U.items() for k in (63,126,252)}
def carryvalue():
    o={}; x=np.where(h.age>1,np.log1p(np.clip(h.x,-.95,None)),0)
    for n,u in U.items():
        for y in (3,5):
            v=np.where(h.age>y*252,-h.roll(x,y*252),np.nan); e=el(u); o[f'{n}, {y}y value']=h.hold(book(rank(D,e)+rank(v,e),u),21)
    return o
