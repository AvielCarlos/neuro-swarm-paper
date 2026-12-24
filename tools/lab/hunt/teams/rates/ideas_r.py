# All settings fixed here before any score. Order of scoring: curve, auction, late, credit, slope.
import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np
IX,T,N=h.IX,h.T,h.N
def cov(a,b,n): return h.nroll(a*b,n,n*.8)-h.nroll(a,n,n*.8)*h.nroll(b,n,n*.8)
def own(s):   # daily log return, nan before the fund exists
    return np.where(h.age[:,IX[s]]>1,h.l[:,IX[s]],np.nan)
def every(W,k): return h.hold(W,k)
def curve():
    """long the short-maturity fund, short the long one, hedged by a 250-day beta (3-day returns): betting against beta on the curve"""
    o={}
    for a,b in (("SHY","IEF"),("SHY","TLT"),("IEI","TLT"),("IEF","TLT")):
        A,B=[h.nroll(own(s),3,3)*3 for s in (a,b)]; be=cov(A,B,250)/cov(B,B,250)
        W=np.zeros((T,N)); ok=np.isfinite(be); W[ok,IX[a]]=1; W[ok,IX[b]]=-be[ok]
        o[f"{a} against {b}"]=h.hold(h.scale(W),21)
    return o
def auction():
    """mid-month 10y/30y sales end about the 12th (settle on the 15th): short bonds the k trading days before, long the k days after"""
    d=h.date; M=d.astype('datetime64[M]'); o={}
    # number of weekdays from each row's trade-effective start to the auction end date of this/next month
    def end(m): return np.busday_offset(m.astype('datetime64[D]')+11,0,roll='backward')
    for k in (5,8):
        for s in ("IEF","TLT"):
            W=np.zeros((T,N))
            c=np.stack([np.busday_count(end(M+q),d) for q in (-1,0,1)],1)   # weekdays since the auction end
            # row t is traded at close t+1, earns from t+2: want returns of days -k+1..0 short, 1..k long
            e=c+2; w=(((e>=1)&(e<=k)).any(1)*1.-((e<=0)&(e>-k)).any(1)*1.)
            v=h.VOLA[:,IX[s]]; W[:,IX[s]]=np.nan_to_num(w*np.minimum(.08/(v*252**.5),3))
            o[f"{s} {k} days"]=W
    return o
def hedged(s):
    """credit fund with its stock and Treasury exposure (last 120 days, 3-day returns) taken out"""
    c,e,g=[h.nroll(own(q),3,3)*3 for q in (s,"SPY","IEF")]; n=120
    a,b,d=cov(e,e,n),cov(e,g,n),cov(g,g,n); p,q=cov(c,e,n),cov(c,g,n); D=a*d-b*b
    be,bg=(p*d-q*b)/D,(q*a-p*b)/D; W=np.zeros((T,N)); ok=np.isfinite(be)&np.isfinite(bg)
    W[ok,IX[s]]=1; W[ok,IX["SPY"]]=-be[ok]; W[ok,IX["IEF"]]=-bg[ok]; return W/np.nan_to_num(h.VOLA[:,[IX[s]]],nan=1.)*.0001
GROUPS={"junk":("HYG","JNK"),"all credit":("HYG","JNK","LQD","EMB")}
def late():
    """past stock return points the way for credit net of its stock and Treasury exposure"""
    o={}; e=own("SPY")
    for g,L in GROUPS.items():
        B=sum(hedged(s) for s in L)
        for n in (10,21,63):
            z=np.clip(h.nroll(e,n,n)*n**.5/h.VOLA[:,IX["SPY"]],-2,2)/2
            o[f"{g}, {n} days"]=h.hold(h.scale(B)*np.nan_to_num(z)[:,None],10)
    return o
def credit():
    """long stocks after credit spreads narrowed, short after they widened"""
    m=h.table("macro",True); y=m[:,h.columns("macro").index("BAA10Y")]; o={}
    for n in (21,63,126):
        ch=h.lagd(y,n); sd=np.sqrt(h.nroll(ch*ch,750,500)); z=np.nan_to_num(np.clip(-ch/sd,-1,1))
        for s in ("SPY","IWM"):
            W=np.zeros((T,N)); W[:,IX[s]]=np.nan_to_num(z*np.minimum(.08/(h.VOLA[:,IX[s]]*252**.5),2)); o[f"{s}, {n} days"]=h.hold(W,10)
    return o
def slope():
    """long Treasuries when the curve is steeper than its own past, short when flatter"""
    m=h.table("macro",True); c=h.columns("macro"); f=lambda k:m[:,c.index(k)]; o={}
    for nm,y in (("10y-3m",f("DGS10")-f("DGS3MO")),("10y-2y",f("DGS10")-f("DGS2"))):
        for n in (1260,2520):
            mu=h.nroll(y,n,1000); sd=np.sqrt(h.nroll(y*y,n,1000)-mu**2); z=np.nan_to_num(np.clip((y-mu)/sd,-1,1))
            W=np.zeros((T,N))
            for s in ("IEF","TLT"): W[:,IX[s]]=np.nan_to_num(z*np.minimum(.04/(h.VOLA[:,IX[s]]*252**.5),2))
            o[f"{nm}, {n//252} years"]=h.hold(W,21)
    return o
