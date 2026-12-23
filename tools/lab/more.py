from big import *
import sys,json
sh=lambda x,a=A0,b=A2:x[a:b].mean()/(x[a:b].std()+1e-12)*365**.5
w=sys.argv[1];D='/home/user/neuro-swarm-paper/data/'
def judge(name,R,ov=False):
    """R: {setting:(returns, returns one day late with double fees)}. Passing bar fixed beforehand: grid mean sharpe > .3 on tune AND exam, and the pick still > 0.3 in the exam when a day late with double fees."""
    k=list(R);b=max(k,key=lambda q:sh(R[q][0],A0,A1));gt,ge=[np.mean([sh(R[q][0],*p) for q in k]) for p in((A0,A1),(A1,A2))];h=sh(R[b][1],A1,A2)
    print(f"\n## {name} [{'PASS' if gt>.3 and ge>.3 and h>.3 else 'fail'}] grid tune {gt:.2f} exam {ge:.2f} | pick {b} late+2x fees exam {h:.2f}\n tune {stat(R[b][0],A0,A1)}\n EXAM {stat(R[b][0],A1,A2)}",flush=True);np.save('/tmp/bn/m_'+name.split(':')[0].replace(' ','_')+'.npy',R[b][0])
P_=lambda W:(pnl(W),pnl(W,.002,1))
def rank_(name,sigs,ks=(50,150),hs=(7,21)): judge(name,{f'{n} top{k} hold{h}':P_(every(xs(s,(rank<k)&(age>=62)),h)) for n,s in sigs.items() for k in ks for h in hs})
def ser(f):   # daily series known by the end of day t: value stamped t-1
    d={int(k):float(v) for k,v in json.load(open(D+f)).items()};x=np.full(T,np.nan);last=np.nan
    for t in range(T): last=d.get(int(day[t])-1,last);x[t]=last
    return x
eq=np.where(rank<20,1.,0)*(age>=60);eq/=np.maximum(eq.sum(1,keepdims=True),1)
def timer(sig): return P_(eq*np.nan_to_num(sig)[:,None])
mk=(l*u100).sum(1)/np.maximum(u100.sum(1),1)
if w=='fee':     # both legs real prices, only when funding is extreme
    so=sp[:,:,0]>0;rs=np.zeros((T,N));b=so[1:]&so[:-1];rs[1:][b]=sp[:,:,0][1:][b]/sp[:,:,0][:-1][b]-1;fs=np.vstack([rs[1:],np.zeros((1,N))]);bas=np.where(so&on,C/np.maximum(sp[:,:,0],1e-12)-1,np.nan)
    def hv(n,en,late,c):
        m=roll(F,n)*365;pos=np.zeros(N);prev=np.zeros(N);o=np.zeros(T)
        for t in range(40,T-1):
            q=t-late;g=so[t]&on[t]&(rank[t]<150)&(np.abs(bas[q])<.03)&(age[t]>=30);pos=np.where(g&(m[q]>en),1,np.where(so[t]&on[t]&(m[q]>en/3),pos,0));ww=pos*min(.1,1/max(pos.sum(),1));d=np.clip(fs[t]-fwd[t],-.2,.2)*(so[t+1]&on[t+1]);o[t]=.5*((ww*(d+ff[t])).sum()-2*c*np.abs(ww-prev).sum());prev=ww
        return o
    judge('Fee collector high funding only',{f'{n}d >{int(100*e)}%/yr':(hv(n,e,0,.001),hv(n,e,1,.002)) for n in(1,3,7) for e in(.6,1.,2.)})
if w=='hot':
    sv=sp[:,:,3];ratio=lambda n:np.where((roll(sv,n)>0)&(roll(V,n)>0),np.log(roll(V,n)/np.maximum(roll(sv,n),1)),np.nan)
    rank_('Hot money: perp volume dwarfs spot',{f'{n}d':-ratio(n) for n in(7,30)});rank_('Hot money rising',{'7v60':-(ratio(7)-ratio(60)),'14v90':-(ratio(14)-ratio(90))})
if w=='peer':
    def peer(n,look=60,q=8):
        S_=np.full((T,N),np.nan);c=None
        for t in range(look,T):
            i=np.where((rank[t]<150)&(age[t]>=62))[0]
            if len(i)<20: continue
            if t%7==0 or c is None or len(i)!=len(ii) or (i!=ii).any():
                x=l[t-look+1:t+1][:,i]-mk[t-look+1:t+1,None];c=np.corrcoef(x.T);np.fill_diagonal(c,-9);nb=np.argsort(-c,1)[:,:q];ii=i
            S_[t,i]=l[t-n+1:t+1][:,i].sum(0)[nb].mean(1)
        return S_
    judge('Linked coins: follow what your closest peers did',{f'{n}d hold{h}':P_(every(xs(s,(rank<150)&(age>=62)),h)) for n in(3,7,30) for s in[peer(n)] for h in(3,7)})
if w=='timers':
    st=ser('alt/stablecoins.json');g=lambda n:np.r_[np.full(n,np.nan),np.log(st[n:]/st[:-n])]
    judge('New money: hold coins only while stablecoin supply grows',{f'{n}d >{th}':timer((g(n)>th*n/365)) for n in(14,30,60) for th in(0,.1)})
    mf=(F*u100).sum(1)/np.maximum(u100.sum(1),1);z=roll(mf,3);med=np.array([np.nanmedian(z[max(0,t-365):t+1]) if t>90 else np.nan for t in range(T)]);lo=np.array([np.nanpercentile(z[max(0,t-365):t+1],20) if t>90 else np.nan for t in range(T)])
    hold=lambda s,h:np.array([s[max(0,t-h+1):t+1].max() for t in range(T)])
    judge('Crowd fear: buy when the whole market pays to be short',{f'{nm} hold{h}':timer(hold(s,h)) for nm,s in(('low20',(z<lo)*1.),('neg',(z<0)*1.)) for h in(5,20)})
    fg=ser('ext/fng.json');judge('Fear and greed index: buy fear',{f'<{a} hold{h}':timer(hold((fg<a)*1.,h)) for a in(15,25) for h in(5,20)});judge('Fear and greed index: sell greed',{f'>{a} hold{h}':timer(-hold((fg>a)*1.,h)) for a in(75,85) for h in(5,20)})
    br=((l*0+(np.nan_to_num(roll(l,50))>0))*u100).sum(1)/np.maximum(u100.sum(1),1)
    judge('Breadth: long when most coins rise, short when few do',{f'{a}':timer((br>a)*1.-(br<1-a)*1.) for a in(.5,.6,.7)})
    mac={}
    sp5=ser('ext/SP500.json');vx=ser('ext/VIXCLS.json');ma=lambda x,n:np.array([np.nanmean(x[max(0,t-n+1):t+1]) for t in range(T)])
    judge('Stock market mood: hold coins while stocks rise and are calm',{f'{n}d vix<{v}':timer((sp5>ma(sp5,n))&(vx<v)) for n in(50,150) for v in(20,25)})
if w=='brake':
    import io,contextlib
    with contextlib.redirect_stdout(io.StringIO()): import combo
    W,_=combo.port(list(combo.K),.08);W=np.nan_to_num(W);b0=P_(W);print('four rules',stat(b0[0],A0,A2));vm=np.sqrt(roll(mk**2,7));v90=np.sqrt(roll(mk**2,120));c10=np.nan_to_num(roll(mk,10)*10);x=b0[0]
    ed=np.cumprod(1+x);R={'none':b0}
    for th in(1.25,1.75,2.5): R[f'half when vol>{th}x']=P_(W*np.where(np.nan_to_num(vm/v90)>th,.5,1)[:,None]);R[f'inverse vol, start {th}']=P_(W*np.clip(th/np.maximum(np.nan_to_num(vm/v90,nan=1),1e-3),.25,1)[:,None])
    dd=1-ed/np.maximum.accumulate(ed);dd=np.r_[0,dd[:-1]]
    for a in(.05,.1): R[f'half when own drop>{a}']=P_(W*np.where(dd>a,.5,1)[:,None])
    for a in(.15,.25): R[f'half after market falls {a} in 10d']=P_(W*np.where(c10<-a,.5,1)[:,None])
    for k,(y,z_) in R.items(): print(f'{k:36} tune sharpe {sh(y,A0,A1):.2f} exam {sh(y,A1,A2):.2f} | all {stat(y,A0,A2)[:70]}')

if w=='crowd':
    z=np.load('/tmp/bn/metrics.npz');M=np.zeros((T,N,5));sy={s_:i for i,s_ in enumerate(z['syms'])};A_=z['A'];off=d0-int(z['day0'])
    for j,s_ in enumerate(S):
        if s_ in sy: x=A_[off:off+T,sy[s_]];M[:len(x),j]=x
    M=np.where(M>0,M,np.nan);print('coverage',[int(np.isfinite(M[t,:,1]).sum()) for t in range(0,T,300)]);oi=M[:,:,1];lg=lambda x:np.log(x);lagd=lambda x,n:x-np.vstack([np.full((n,N),np.nan),x[:-n]])
    q=np.nan_to_num(roll(V,30));rat=np.where(q>0,oi/np.maximum(q,1),np.nan)
    rank_('Crowded bets: open interest large next to volume',{'level':-lg(rat)})
    rank_('Leverage build-up: open interest grew most',{f'{n}d':-lagd(lg(M[:,:,0]),n) for n in(7,30)})
    rank_('Small traders on the wrong side: fade the crowd',{'level':-lg(M[:,:,4]),'30d change':-lagd(lg(M[:,:,4]),30)})
    rank_('Follow big traders against small ones',{'gap':lg(M[:,:,3])-lg(M[:,:,4]),'gap change 14d':lagd(lg(M[:,:,3])-lg(M[:,:,4]),14)})
