import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np
SEC="XLK XLF XLE XLV XLI XLP XLY XLU XLB SMH IBB XBI KRE KBE XHB ITB XRT XME XOP OIH GDX ITA IYT IYR IGV TAN URA LIT ICLN MOO JETS KIE IHI HACK".split()
CTY="EWJ EWG EWU EWC EWA EWH EWT EWY EWZ EWW EWS EWP EWI EWQ EWL EWD EWN EWK EWO EZA TUR ECH EPU EIDO THD EWM EPI FXI ARGT GREK EPOL EIS EPHE VNM QAT UAE KSA NORW EDEN EFNL ENZL EIRL".split()
STY="IWD IWF IWN IWO MDY DVY SDY VIG SPHQ USMV SPLV MTUM QUAL VLUE SPHB SCHD".split()
def mask(g): m=np.zeros(h.N,bool); m[[h.IX[s] for s in g if s in h.IX]]=True; return m
F=h.ffill(h.P); adj=h.ffill(h.P/h.CL); DV=np.nan_to_num(h.CL*h.VOL)
liq=(h.nroll(np.where(h.on,DV,np.nan),120)>1e6)&(np.nan_to_num(h.roll((h.l!=0)*1.,120))>.9)&h.on   # trades over $1m a day, price not stale
def el(g,least=260): return mask(g)&liq&(h.age>least)
def ref(e):                                                   # plain average return of the group that was eligible the day before
    e1=np.vstack([e[:1]*False,e[:-1]]); return (np.where(e1,h.l,0).sum(1)/np.maximum(e1.sum(1),1))
def beta(e,n):
    m=ref(e)[:,None]; mm=h.roll(m*m,n)-h.roll(m,n)**2; return (h.roll(h.l*m,n)-h.roll(h.l,n)*h.roll(m,n))/np.maximum(mm,1e-12),m

def levels():
    "bounce at the low, fail at the high, of an earlier stretch; hedged with the group"
    H,L=h.HI*adj,h.LO*adj; H=np.where(np.isfinite(H),H,-np.inf); L=np.where(np.isfinite(L),L,np.inf); o={}
    from numpy.lib.stride_tricks import sliding_window_view as sw
    for n in (60,120,250):
        top=np.full(h.P.shape,np.nan); bot=top.copy(); k=n-10       # days t-n+1 .. t-10
        top[n-1:]=sw(H,k,0).max(-1)[:h.T-n+1]; bot[n-1:]=sw(L,k,0).min(-1)[:h.T-n+1]
        b=h.VOLA*5**.5; up=np.log(top/F)/b; dn=np.log(F/bot)/b
        s=((dn>=0)&(dn<1))*1.-((up>=0)&(up<1))*1.; w=np.zeros(h.P.shape)
        for g in (SEC,CTY,STY):
            e=el(g); q=np.where(e,s/h.VOLA,0); q=np.nan_to_num(q); iv=np.nan_to_num(np.where(e,1/h.VOLA,0)); q-=iv*(q.sum(1)/np.maximum(iv.sum(1),1e-9))[:,None]
            w+=q*(e.sum(1)>=6)[:,None]
        for k in (5,20): o[f"earlier {n} days, hold {k}"]=h.scale(h.hold(w/1e3,k))
    return o
def volprice():
    "dollars traded just below today's price (support) less dollars traded just above it (resistance)"
    H,L,D=h.HI*adj,h.LO*adj,DV; o={}; mv=h.VOLA*21**.5
    lh,ll=np.log(H),np.log(L); lp=np.log(F)
    for n in (60,120,250):
        A={k:np.zeros(h.P.shape) for k in (1,2)}; tot=np.zeros(h.P.shape)
        for j in range(1,n):
            a,b,d=ll[:-j],lh[:-j],D[:-j]; p=lp[j:]; v=np.maximum(b-a,1e-4); g=np.isfinite(a)&np.isfinite(b); tot[j:]+=np.where(g,d,0)
            cdf=lambda z: np.clip((z-a)/v,0,1)
            c0=cdf(p)
            for k in A:
                x=k*mv[j:]; A[k][j:]+=np.where(g&np.isfinite(x),d*(2*c0-cdf(p-x)-cdf(p+x)),0)
        for k in A:
            s=A[k]/np.maximum(tot,1); o[f"{n} days, band {k} months of moves"]=h.scale(h.hold(sum(h.xs(s,el(g))for g in (SEC,CTY,STY)),10))
    return o
def residmom():
    o={}
    for nm,g in (("sectors",SEC),("countries",CTY)):
        e=el(g,300); b,m=beta(e,252); 
        for n in (126,252):
            k=n-21; f=lambda a:np.vstack([np.full((21,a.shape[1]),np.nan),h.roll(a,k)[:-21]])
            s=f(h.l)-b*f(m); sd=np.sqrt(np.maximum(f(h.l**2)-2*b*f(h.l*m)+b*b*f(m*m)-s*s,1e-12)); o[f"{nm} {n}"]=h.scale(h.hold(h.xs(s/sd,e),21))
    return o
def longrev():
    o={}
    for y in (3,4,5):
        a=np.full(h.P.shape,np.nan); a[252*y:]=-np.log(F[252*y-252:-252]/F[:-252*y])
        for q in (.2,.33): o[f"{y} years, tails {q}"]=h.scale(h.hold(h.xs(a,el(CTY,252*y+5),q),63))
    return o
def lowbeta():
    o={}
    for nm,g in (("sectors",SEC),("countries",CTY)):
        for n in (252,504):
            e=el(g,n+5); b,_=beta(e,n); b=.6*b+.4; e=e&np.isfinite(b); c=e.sum(1,keepdims=True)
            z=np.argsort(np.argsort(np.where(e,b,np.inf),1,kind="stable"),1)-(c-1)/2; z=np.where(e&(c>=6),z,0); w=np.zeros(z.shape)
            for t in (-1,1):
                p=np.where(z*t>0,np.abs(z),0); p=p/np.maximum(p.sum(1,keepdims=True),1e-9); w-=t*p/np.maximum((p*np.nan_to_num(b)).sum(1,keepdims=True),.2)
            o[f"{nm} {n}"]=h.scale(h.hold(w,21))
    return o
