import sys;PART=sys.argv[1];sys.argv=['more.py','none'];from more import *
z=np.load('/tmp/bn/metrics.npz');X=np.full((T,N),np.nan);sy={s_:i for i,s_ in enumerate(z['syms'])};off=d0-int(z['day0'])
for j,s_ in enumerate(S):
    if s_ in sy: x=z['A'][off:off+T,sy[s_],4];X[:len(x),j]=np.where(x>0,x,np.nan)
lg=np.log(X);ch=lg-np.vstack([np.full((30,N),np.nan),lg[:-30]]);ok={k:(rank<k)&(age>=62) for k in(50,150)}
def grid(a,b): return np.mean([every(xs(s,ok[k]),h) for s in(-a,-b) for k in(50,150) for h in(7,21)],0)
if PART=='a':
    G=grid(lg,ch);np.save('/tmp/bn/W_crowd.npy',G);r0=pnl(G)
    for s,nm in((-lg,'level'),(-ch,'change')):
        for k in(50,150):
            for h in(7,21): x=pnl(every(xs(s,ok[k]),h));print(nm,k,h,'tune %.2f exam %.2f'%(sh(x,A0,A1),sh(x,A1,A2)))
    print('avg tune from 2022',stat(r0,ti('2022-01-01'),A1));print('avg EXAM',stat(r0,A1,A2));print('late+2x fees',stat(pnl(G,.002,1),A1,A2))
    p,f,c=pnl(G,parts=True);y=(A2-A1)/365;print('exam per year: price %.1f funding %.1f fees %.1f'%tuple(100*x[A1:A2].sum()/y for x in(p,f,c)))
    con=(G*fwd-G*ff)[A1:A2].sum(0);o=np.argsort(-con);print('best',[(S[j],round(100*con[j],1)) for j in o[:6]],'worst',[(S[j],round(100*con[j],1)) for j in o[-4:]])
    for n in(5,10): w_=G.copy();w_[:,o[:n]]=0;print('without',n,'best coins',stat(pnl(w_),A1,A2))
    rng=np.random.default_rng(1);print('random halves',np.round(sorted(sh(pnl(G*(rng.random(N)<.5)),A1,A2) for _ in range(20)),2))
if PART=='c':
    G=grid(lg,ch);r0=pnl(G)
    hedge=np.where((rank<30)&(age>365),1.,0);hedge/=np.maximum(hedge.sum(1,keepdims=True),1)
    for nm,sg in(('long leg',1),('short leg',-1)): h_=np.where(G*sg>0,G,0);h_=h_-h_.sum(1,keepdims=True)*hedge;print(nm,'hedged',stat(pnl(h_),A1,A2))
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): import combo
    WT,_=combo.port(list(combo.K),.08);WT=np.nan_to_num(WT);xt=pnl(WT);R={**combo.R,'team':xt,'supply':pnl(np.load('/tmp/bn/W_dil.npy'))}
    print('exam corr',{k:round(np.corrcoef(v[A1:A2],r0[A1:A2])[0,1],2) for k,v in R.items()})
    a=ti('2022-01-01');Q=np.c_[np.ones(A2-a),*[R[k][a:A2] for k in combo.K]];b,*_=np.linalg.lstsq(Q,r0[a:A2],rcond=None);e=r0[a:A2]-Q[:,1:]@b[1:]
    for nm,u in(('2022-23',slice(0,A1-a)),('exam',slice(A1-a,None))): print('left after removing the 4 rules',nm,'sharpe %.2f t %.2f'%(e[u].mean()/e[u].std()*365**.5,e[u].mean()/e[u].std()*len(e[u])**.5))
    # vol scaled to 8%
    def sc(W):
        x=pnl(W);pv=np.sqrt(np.nan_to_num(roll(np.r_[0,x[:-1]]**2,90),nan=1)+1e-8);W=W*np.clip(.08/365**.5/pv,0,20)[:,None];return W/np.maximum(np.abs(W).sum(1,keepdims=True)/2,1)
    s8=sc(G);print('8% vol late',stat(pnl(s8,.001,1),A1,A2));d8=sc(np.load('/tmp/bn/W_dil.npy'))
    for nm,W in(('team',WT),('team+crowd 50/50',.5*WT+.5*s8),('team+crowd+supply',(WT+s8+d8)/3)): x=pnl(W);print(nm,'\n  tune22-23',stat(x,a,A1),'\n  exam',stat(x,A1,A2))
if PART[0]=='t':   # coins shuffled: same signals handed to the wrong coins
    rng=np.random.default_rng(int(PART[1:]));cov=np.where(np.isfinite(lg).any(0))[0]
    def f(p):
        a,b=lg.copy(),ch.copy()
        if p is not None: a[:,cov],b[:,cov]=lg[:,p],ch[:,p]
        a=np.where(np.isfinite(lg)&~np.isfinite(a),np.nanmedian(lg,1,keepdims=True),a);a[~np.isfinite(lg)]=np.nan
        b=np.where(np.isfinite(ch)&~np.isfinite(b),0,b);b[~np.isfinite(ch)]=np.nan
        return np.mean([every(xs(s,ok[k]),7) for s in(-a,-b) for k in(50,150)],0)
    if PART=='t0': x=pnl(f(None),0);print('real no fees',round(sh(x,A1,A2),2),round(sh(x,ti('2022-01-01'),A1),2))
    print('shuf',[ (round(sh(x,A1,A2),2),round(sh(x,ti('2022-01-01'),A1),2)) for _ in range(6) for x in[pnl(f(rng.permutation(cov)),0)]])
