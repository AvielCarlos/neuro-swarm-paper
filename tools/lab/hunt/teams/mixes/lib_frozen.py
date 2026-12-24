"""Vote library. Members = EVERY per-coin idea in the ledger and idea log that this bench can compute and that is not momentum, beta, trend,
funding, supply or crowd, each with the sign its author reasoned BEFORE scoring (losers included; 'Follow buyers in a hurry' left out: its sign came from results)."""
import sys, os, importlib.util; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
np.seterr(all='ignore'); T,N=h.T,h.N; nan=np.nan
def imp(t):
    os.chdir(f'/home/user/hunt/teams/{t}'); s=importlib.util.spec_from_file_location('sig_'+t,f'{t and os.getcwd()}/sig.py'); m=importlib.util.module_from_spec(s); s.loader.exec_module(m); return m
EL=h.on&(h.rank<100)&(h.age>=60)
def rk(x,g=EL):
    """rank -0.5..0.5 among g, ties share the middle (else column order leaks in)"""
    g=g&np.isfinite(x); n=g.sum(1,keepdims=True); y=np.where(g,x,np.inf); f=lambda y:np.argsort(np.argsort(y,1,kind='stable'),1)
    q=(f(y)+f(np.where(g,x,np.inf)[:,::-1])[:,::-1])/2.; bad=~g; q2=(q+.5)/np.maximum(n,1)-.5
    return np.where(g&(n>=10),q2,nan)
mean=lambda L:np.nanmean(np.stack(L),0)
def build():
    m={}; R=h.roll; NR=h.nroll
    wd=(h.day+3)%7; we=(wd>=5)[:,None]; u=h.l-np.where(h._u,h.l,0).sum(1,keepdims=True)/np.maximum(h._u.sum(1,keepdims=True),1)
    X=h.extra('sessions'); v=np.nan_to_num(X[:,:,4:]); tot=v.sum(2)
    m['hours','weekday winners']=R(u*~we,56)*56/40**.5-R(u*we,56)*56/16**.5
    m['hours','weekend share']=-R(h.V*we,56)/np.maximum(R(h.V*~we,56),1)
    q=R(tot,56); m['hours','Asia share']=-np.where(q>0,R(v[:,:,0],56)/np.maximum(q,1),nan)
    x=X[:,:,:4]; g=h._u[:,:,None]&np.isfinite(x); Y=x-(np.where(g,x,0).sum(1)/np.maximum(g.sum(1),1))[:,None,:]
    f=np.where(np.isfinite(Y[:,:,0]),((Y[:,:,0]>0)&(Y[:,:,2]<0))*1.,nan); m['hours','tug']=NR(f,45)-NR(f,180,150)
    m['hours','US over Asia gains']=NR(Y[:,:,2]-Y[:,:,0],30)
    P=h.extra('prem'); p=P[:,:,0]
    m['futures','hidden premium']=-NR(p-h.F/3,14)
    m['futures','wick']=-NR(P[:,:,1]+P[:,:,2]-2*p,7)/np.maximum(NR(P[:,:,2]-P[:,:,1],30),1e-5)
    m['futures','coin-margined gap']=-NR(h.extra('premcm')[:,:,0]-p,14)
    oi=h.M[:,:,1]; vv=np.where(h.V>0,h.V,nan); m['futures','OI to volume']=-np.log(NR(oi,7)/NR(vv,30)); m['futures','OI growth']=-h.lagd(np.log(NR(h.M[:,:,0],7)),30)
    sv=np.where(h.SV>0,h.SV,nan); hot=lambda n:np.log(NR(vv,n)/NR(sv,n)); m['futures','hot money level']=-hot(30); m['futures','hot money rise']=-(hot(7)-hot(90))
    e=imp('events'); A=e.A; tv=A.sum(2); w=A[:,:,[e.Q.index(k) for k in e.EM]].sum(2); q=R(tv,30)
    m['listings','weak currencies']=np.where((R((w>0)*1.,60)>.9)&(q>0),-R(w,30)/np.maximum(q,1),nan)
    for k,nm in (('end','lost pair'),('new','new pair')): m['listings',nm]=np.where(EL,np.where(np.nan_to_num(R(e.events(k)*1.,30))>0,-1.,0.),nan)
    import re; mult=np.array([float({'1M':'1e6'}.get(a,a)) if (a:=(re.match(r'^(1000000|10000|1000|1M)(?=[A-Z])',s) or [''])[0]) else 1. for s in h.S])
    m['listings','unit price']=NR(np.log(np.where(h.C>0,h.C,nan)/mult),7); m['listings','young coins']=h.age*1.
    del P,X,Y,v,A,x,g
    f=imp('flow')
    for k,nm in (('A','impatient buyers'),('B','spot-led'),('C','big tickets'),('D','jumps')): m['flow',nm]=mean([rk(z) for s,z in getattr(f,k)().items() if 'top100' in s])
    a=imp('attention'); m['risk','newly wild']=-a.newly_wild(30,90)
    b=a.beta_on(np.ones(T,bool),60); ex=np.where(h.on,h.r-np.where(np.isfinite(b),np.clip(b,-1,4),1)*h.MK[:,None],nan); iv=np.sqrt(NR(ex**2,30)-NR(ex,30)**2)
    m['risk','low own volatility']=-iv; m['risk','skew']=-(NR(ex**3,60)-3*NR(ex,60)*NR(ex**2,60)+2*NR(ex,60)**3)/np.maximum(NR(ex**2,60)-NR(ex,60)**2,1e-9)**1.5
    sw=np.lib.stride_tricks.sliding_window_view(np.nan_to_num(h.r),30,axis=0); mx=np.full((T,N),nan); mx[29:]=np.sort(sw,-1)[...,-3:].mean(-1); m['risk','lottery']=-mx
    m['liquidity','hard to trade']=np.log(NR(np.abs(h.r)/vv,30)); m['liquidity','small']=-np.log(NR(vv,30)); m['liquidity','volume growth']=np.log(NR(vv,14)/NR(vv,90))
    m['risk','own moves snap back']=-NR(ex,7)
    r_=imp('earnings'); m['earnings','fee growth']=r_.growth(r_.fees,r_.fok,r_.fj,60); m['earnings','value locked growth']=r_.growth(r_.tvl,r_.tok,r_.tj,60)
    m['earnings','cheap to own past']=r_.cheap(365); m['earnings','fees to volume']=r_.use(60)
    os.chdir('/home/user/hunt/teams/mixes'); K=list(m); return K,np.stack([rk(m[k]).astype(np.float32) for k in K]),b
def controls(b):
    lt=h.lagd(np.log(h.nroll(h.M[:,:,4],3,1)),30); s=h.extra('released'); s=np.where(s>0,s,nan)
    L=[h.roll(h.l,n) for n in (7,30,90)]+[b,h.nroll(h.F,14),h.M[:,:,4],lt,h.lagd(np.log(s),30)]
    return np.stack([np.nan_to_num(rk(x)) for x in L]+[EL*1.],2)
def neutral(Z,X):
    """take the running rules' characteristics out of each vote, day by day, only over coins that have the vote"""
    o=np.zeros(Z.shape,np.float32)
    for i,z in enumerate(Z):
        g=np.isfinite(z); q=np.where(g,z,0.); Xg=X*g[:,:,None]; A=np.einsum('tnj,tnk->tjk',Xg,Xg)+np.eye(X.shape[2])*.05; B=np.einsum('tnj,tn->tj',Xg,q)
        c=np.linalg.solve(A,B[:,:,None])[:,:,0]; e=np.where(g,q-np.einsum('tnj,tj->tn',X,c),0); sd=np.sqrt((e**2).sum(1)/np.maximum(g.sum(1),1))[:,None]; o[i]=np.where(g&(sd>.02)&(g.sum(1)>=10)[:,None],e/np.maximum(sd,1e-6),0)
    return np.clip(o,-3,3)
def get():
    f='lib.npz'
    if not os.path.exists(f):
        K,Z,b=build(); np.savez(f,K=np.array(K),raw=np.isfinite(Z).sum(2),Z=neutral(Z,controls(b)))
    z=np.load(f); return [tuple(k) for k in z['K']],z['Z'],z['raw']
