"""Attractor ideas, one code for both benches. All settings fixed before any result was seen. Row t uses data up to the close of day t only."""
import numpy as np
from scipy.spatial import cKDTree
class Bench:
    def __init__(s,kind):
        s.kind=kind
        if kind=='crypto':
            import h;s.h=h;s.el=(h.rank<60)&(h.age>=90)&np.isfinite(h.VOL);s.vol=h.VOL;s.l=h.l;s.xs=lambda g,e:h.xs(g,e);s.hold=h.every;s.scale=lambda W:W;s.lag=0
        else:
            import hm as h;s.h=h;v=h.nroll(np.where(h.on,h.CL*h.VOL,np.nan),60,30);bad=set('UVXY SVXY VIXY VXX VIXM VXZ SH PSQ TBT TBF BTAL DBMF KMLM CTA WTMF MNA HDGE'.split())
            ok=np.array([not(q.startswith('FX_') or q in bad) for q in h.S]);s.el=(np.nan_to_num(v)>2e6)&(h.age>=300)&ok&(np.nan_to_num(h.VOLA)*252**.5>.03);s.vol=h.VOLA;s.l=h.l;s.xs=lambda g,e:h.xs(g,e,.2,10);s.hold=h.hold;s.scale=h.scale;s.lag=1
        s.T,s.N=s.l.shape;s.CL=np.cumsum(s.l,0);e=s.el;m=np.where(e.sum(1)>0,(s.l*np.r_[e[:1]*0,e[:-1]]).sum(1)/np.maximum(np.r_[0,e.sum(1)[:-1]],1),0);s.m=m;s.CM=np.cumsum(m)
        s.sd=np.where(np.isfinite(s.vol),s.vol,np.nan)
    def blocks(s,w,n=5):
        """the last w days of each market as n moves in units of its own swings: a point on its rebuilt attractor"""
        b=w//n;out=[]
        for k in range(n):
            a=np.full(s.l.shape,np.nan);q=k*b;a[q+b:]=s.CL[b:s.T-q]-s.CL[:s.T-q-b];out.append(a/(s.sd*b**.5))
        return np.stack(out,-1)
def past_own(B,w,hz,step=3,K=150):
    """1 For each market, find the 150 past cases (any market) whose last w days looked most alike; bet on what followed, next to the average market"""
    X=B.blocks(w);T,N=B.T,B.N;g=B.el&np.isfinite(X).all(-1)&(B.lag+hz>0);Y=np.full((T,N),np.nan);k=hz+B.lag
    Y[:-k]=((B.CL[k:]-B.CL[B.lag-1+1:T-hz])-(B.CM[k:]-B.CM[B.lag:T-hz])[:,None])/(B.sd[:-k]*hz**.5)
    S=np.full((T,N),np.nan);day,col=np.where(g&np.isfinite(Y)&(np.arange(T)%step==0)[:,None]);P=X[day,col];V=np.clip(Y[day,col],-4,4);every=63;tr=None
    for t in range(T):
        if t%every==0:
            m=day+k<=t;n=int(m.sum())
            if n>5000:tr=cKDTree(P[m]);v=V[m]
        if tr is not None and t%step==0 and g[t].any():
            j=np.where(g[t])[0];S[t,j]=v[tr.query(X[t,j],K,eps=.5)[1]].mean(1)
        elif t:S[t]=S[t-1]
    return B.scale(B.hold(B.xs(S,B.el),hz))
def past_world(B,w,hz,K=40):
    """2 Find the 40 past days when the whole market picture (moves, spread, calm or wild, together or not) looked most like today; own what did well after those days"""
    T,N=B.T,B.N;e=B.el;n=np.maximum(e.sum(1),1);b=w//4;F=[]
    sv=np.sqrt(np.maximum(np.convolve(B.m**2,np.ones(60)/60)[:T],1e-10))
    for q in range(4):a=np.full(T,np.nan);a[(q+1)*b:]=B.CM[b:T-q*b]-B.CM[:T-(q+1)*b];F.append(a/(sv*b**.5))
    disp=(np.where(e,np.abs(B.l-B.m[:,None]),0)).sum(1)/n;c=lambda a,k:np.convolve(a,np.ones(k)/k)[:T]
    long=min(250,250);F.append(np.log(c(disp,w)+1e-9)-np.log(c(disp,long)+1e-9));F.append(np.log(np.sqrt(c(B.m**2,w))+1e-9)-np.log(np.sqrt(c(B.m**2,long))+1e-9));F.append(np.sqrt(c(B.m**2,w))/(c(disp,w)+1e-9))
    up=np.where(e,np.sign(B.l),0).sum(1)/n;F.append(c(up,w)*2);F=np.stack(F,1);first=int(np.argmax(e.sum(1)>=10))+260;k=hz+B.lag;S=np.full((T,N),np.nan)
    Y=np.full((T,N),np.nan);Y[:-k]=((B.CL[k:]-B.CL[B.lag:T-hz])-(B.CM[k:]-B.CM[B.lag:T-hz])[:,None])/(B.sd[:-k]*hz**.5);Y=np.where(e,np.clip(Y,-4,4),np.nan)
    for t in range(first+400 if B.kind!='crypto' else first+200,T):
        L=np.arange(first-200,t-k+1);A=F[L];sd=np.nanstd(A,0)+1e-9;d=np.nansum(((A-F[t])/sd)**2,1);d[~np.isfinite(A).all(1)]=np.inf;o=np.argsort(d);pick=[]
        for i in o[:600]:
            if not np.isfinite(d[i]):break
            if all(abs(i-p)>=3 for p in pick):pick.append(i)
            if len(pick)==K:break
        y=Y[L[pick]];c_=np.isfinite(y).sum(0);S[t]=np.where(c_>=K//2,np.nansum(y,0)/np.maximum(c_,1),np.nan)
    return B.scale(B.hold(B.xs(S,B.el),hz))
def locked(B,lo,hi,look):
    """3 Rebuild each market's cycle (swings of lo to hi days, past data only), measure who is locked to whom and who runs ahead; bet that laggards go where their leaders already are"""
    T,N=B.T,B.N;def_=lambda a,n:(lambda c:np.vstack([np.full((n,a.shape[1]),np.nan),c[n:]-c[:-n]])/n)(np.cumsum(a,0))
    R=B.CL-B.CM[:,None];x=def_(R,lo//2)-def_(R,hi);v=x-np.vstack([np.full((lo//2,N),np.nan),x[:-(lo//2)]])
    sx=np.sqrt(def_(np.nan_to_num(x)**2,look))+1e-9;sv=np.sqrt(def_(np.nan_to_num(v)**2,look))+1e-9;q=x/sx-1j*v/sv;u=np.nan_to_num(q/(np.abs(q)+1e-9));S=np.full((T,N),np.nan);C=None
    for t in range(look+hi,T):
        j=np.where(B.el[t]&np.isfinite(x[t]))[0]
        if len(j)<10:continue
        if t%5==0 or C is None:C=(u[t-look+1:t+1].conj().T@u[t-look+1:t+1])/look     # C[i,j] = mean exp(i(phase j - phase i))
        c=C[np.ix_(j,j)];lead=np.abs(c)*np.where(np.abs(np.angle(c))<np.pi/2,np.sin(np.angle(c)),0);lead=np.where(np.abs(c)>.2,np.maximum(lead,0),0)
        s=lead.sum(1);mv=np.real(q[t,j]);S[t,j]=np.where(s>.1,(lead@np.clip(mv,-2,2))/np.maximum(s,1e-9)-mv,np.nan)
    return B.scale(B.hold(B.xs(S,B.el),lo//2))
def driven(B,look,mv,E=4,K=6):
    """4 Cross mapping: if B's past can be read off A's rebuilt attractor, B pushes A. Follow the recent moves of each market's one-way drivers"""
    T,N=B.T,B.N;R=B.l-B.m[:,None];Z=np.nan_to_num(R/B.sd);c=np.cumsum(Z,0);five=np.vstack([np.zeros((5,N)),c[5:]-c[:-5]]);rec=np.vstack([np.zeros((mv,N)),c[mv:]-c[:-mv]])/mv**.5;S=np.full((T,N),np.nan);G=None
    for t in range(look+25,T):
        if t%21==0 or G is None:
            j=np.where(B.el[t]&(np.isfinite(B.sd[max(0,t-look-20):t+1]).mean(0)>.95))[0]
            if len(j)<10:G=None;continue
            d=np.arange(t-look+1,t+1);A=np.zeros((len(j),len(j)));Yv=five[np.ix_(d,j)];Yz=(Yv-Yv.mean(0))/(Yv.std(0)+1e-9)
            for a,i in enumerate(j):
                X=np.stack([five[d-5*k,i] for k in range(E)],1);D=((X[:,None]-X[None])**2).sum(-1);D[np.abs(d[:,None]-d[None])<=25]=1e9;o=np.argpartition(D,K,1)[:,:K];H=Yz[o].mean(1);H=(H-H.mean(0))/(H.std(0)+1e-9);A[a]=(H*Yz).mean(0)
            np.fill_diagonal(A,0);G=np.maximum(A,0)*(A>A.T+.05)*(A>.1);J=j
        s=G.sum(1);S[t,J]=np.where(s>0,(G@np.clip(rec[t,J],-3,3))/np.maximum(s,1e-9),np.nan)
    return B.scale(B.hold(B.xs(S,B.el),mv))
SET={'crypto':{'own':[(15,5),(15,10),(30,5),(30,10)],'world':[(20,5),(20,10),(40,5),(40,10)],'locked':[(10,40,125),(10,40,250),(20,80,125),(20,80,250)],'driven':[(180,5),(180,10),(365,5),(365,10)]},
 'markets':{'own':[(20,5),(20,20),(60,5),(60,20)],'world':[(20,5),(20,20),(60,5),(60,20)],'locked':[(10,40,125),(10,40,250),(20,80,125),(20,80,250)],'driven':[(250,5),(250,20),(500,5),(500,20)]}}
FN=dict(own=past_own,world=past_world,locked=locked,driven=driven)
NAME=dict(own='Closest past patterns: bet on what followed the most similar charts',world="History's nearest days: own what did well after days that looked like today",locked='Locked cycles: laggards follow the markets they are in sync with',driven='Hidden drivers (cross mapping): follow the markets that push this one')
def settings(kind,f):
    B=Bench(kind);return {f"{f} {p}":FN[f](B,*p) for p in SET[kind][f]}
