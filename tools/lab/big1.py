from big import *
import sys
w=sys.argv[1]
if w=='new':   # new listings fade: short coins age a..b days, hedged long BTC or the whole market
    def nl(a,b,h,n=200):
        W=np.zeros((T,N));e=(age>=a)&(age<b)&(rank<n)&on
        for t in range(T):
            if date[t]<np.datetime64('2020-03-01'): continue
            i=np.where(e[t])[0]
            if len(i)<3: continue
            W[t,i]=-.5/max(len(i),10);g=-W[t].sum()
            if h=='btc': W[t,btc]+=g
            else: q=np.where((rank[t]<30)&(age[t]>365))[0];W[t,q]+=g/max(len(q),1)
        return W
    family('New listings fade',{f'age {a}-{b} hedge {h}':nl(a,b,h) for a,b in((3,30),(3,90),(30,180),(90,365)) for h in('btc','old')})
    def shr(n):  # coins losing popularity: volume rank slipping
        rk=np.where(rank<900,rank,np.nan);return -(np.log(rk+5)-np.log(np.vstack([np.full((n,N),np.nan),rk[:-n]])+5))
    family('Coins losing popularity',{f'{n}d hold{h}':every(xs(shr(n),u100),h) for n in(30,90) for h in(7,21)})
if w=='risk':
    family('Low volatility whole market',{f'{n}d top{k} hold{h}':every(xs(-vol(n),(rank<k)&(age>=n)),h) for n in(30,60) for k in(50,100,200) for h in(7,21)})
    m=(l*u100).sum(1)/np.maximum(u100.sum(1),1);mm=m[:,None]
    be=(roll(l*mm,60)-roll(l,60)*roll(mm,60))/np.maximum(roll(mm*mm,60)-roll(mm,60)**2,1e-9)
    def bab(k):
        b=np.clip(.6*be+.4,.3,3);W=np.zeros((T,N))
        for t in range(T):
            i=np.where((rank[t]<k)&(age[t]>=60)&np.isfinite(b[t]))[0]
            if len(i)<15: continue
            o=i[np.argsort(b[t][i])];q=len(i)//5;W[t,o[:q]]=.5/q/b[t][o[:q]].mean();W[t,o[-q:]]=-.5/q/b[t][o[-q:]].mean()
        return W
    family('Betting against beta whole market',{f'top{k} hold{h}':every(bab(k),h) for k in(50,100,200) for h in(7,21)})
if w=='mom':
    family('Coin vs coin momentum whole market',{f'{n}d top{k} hold{h}':every(xs(roll(l,n),(rank<k)&(age>=n+2)),h) for n in(14,30,60) for k in(50,150) for h in(7,21)})
    fr=roll(F,7);family('Funding rank whole market',{f'{n}d top{k} hold{h}':every(xs(-roll(F,n),(rank<k)&(age>=n+2)),h) for n in(3,7,30) for k in(50,150) for h in(3,14)})
if w=='trend':
    def tr(sp,k,short):
        s=np.mean([np.sign(np.nan_to_num(roll(l,n))) for n in sp],0);s=np.where(s<0,s*short,s);e=(rank<k)&(age>=max(sp));W=np.nan_to_num(s/vol())*e*.8/365**.5/np.maximum(e.sum(1,keepdims=True),1)
        g=np.abs(W).sum(1,keepdims=True);return every(W/np.maximum(g/1.5,1),5)
    family('Trend whole market',{f'{sp} top{k} {"both" if s else "long"}':tr(sp,k,s) for sp in((10,20,40),(20,40,80),(30,60,120)) for k in(20,50,150) for s in(0,1)})
    # funding squeeze: crowd is short (very negative funding) and price rising -> long, hedged
    z=roll(F,3);W={}
    for th in(.001,.003):
        for h in(3,10):
            e=(rank<150)&(age>30);A=np.where(e&(z<-th)&(roll(l,3)>0),1.,0);B=np.where(e&(z>th)&(roll(l,3)<0),-1.,0);w_=(A+B)/20;w_[:,btc]-=w_.sum(1);W[f'{th} hold{h}']=every(w_,h)
    family('Crowded side gets squeezed',W)
if w=='harv':   # long spot + short perp, real prices of both legs, half the capital each, 0.1% a side on each leg
    so=sp[:,:,0]>0;rs=np.zeros((T,N));b=so[1:]&so[:-1];rs[1:][b]=sp[:,:,0][1:][b]/sp[:,:,0][:-1][b]-1;fs=np.vstack([rs[1:],np.zeros((1,N))])
    bas=np.where(so&on,C/np.maximum(sp[:,:,0],1e-12)-1,np.nan)
    def hv(n,en,mx,topk,c=.001):
        m=roll(F,n)*365;pos=np.zeros(N);prev=np.zeros(N);o=np.zeros(T)
        for t in range(n,T-1):
            g=so[t]&on[t]&(rank[t]<topk)&(np.abs(bas[t])<.02)&(age[t]>=n);pos=np.where(g&(m[t]>en),1,np.where(so[t]&on[t]&(m[t]>en/3),pos,0));w=pos*min(mx,1/max(pos.sum(),1))
            d=np.clip(fs[t]-fwd[t],-.2,.2)*(so[t+1]&on[t+1]);o[t]=.5*((w*(d+ff[t])).sum()-2*c*np.abs(w-prev).sum());prev=w
        return o
    R={f'{n}d >{int(100*e)}% top{k}':hv(n,e,.1,k) for n in(3,7,14) for e in(.1,.2,.4) for k in(30,150)};s=lambda x:x[A0:A1].mean()/x[A0:A1].std();b=max(R,key=lambda k:R[k][A0:A1].sum())
    print('\n## Funding harvest, both legs real prices');print('most income',b,'\n tune',stat(R[b],A0,A1),'\n EXAM',stat(R[b],A1,A2));b=max(R,key=lambda k:s(R[k]));print('best sharpe',b,'\n tune',stat(R[b],A0,A1),'\n EXAM',stat(R[b],A1,A2));print('exam range over settings',[round(100*(np.prod(1+x[A1:A2])**(365/(A2-A1))-1),1) for x in R.values()]);np.save('/tmp/bn/r_harvest.npy',R[b])
