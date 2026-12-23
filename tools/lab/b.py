from base import *
btc=P.index('BTC-USD');eth=P.index('ETH-USD');mk=(r1*ok).sum(1)/np.maximum(ok.sum(1),1)
lev=lambda w,tv,cap=2:np.nan_to_num(np.clip(tv/np.maximum(w,1e-4),0,cap))
eqw=ok/np.maximum(ok.sum(1,keepdims=True),1);mv=np.sqrt(roll(mk**2,30));cm=np.cumsum(mk)
# multi speed trend, long or cash
def lf(sp,short,tv):
    s=np.mean([np.sign(np.nan_to_num(roll(r1,n))) for n in sp],0);s=np.clip(s,-1 if short else 0,1);v=vol()
    W=np.nan_to_num(s*tv/np.sqrt(365)/v)*elig(60);W/=np.maximum(ok.sum(1,keepdims=True),1)
    g=np.abs(W).sum(1,keepdims=True);return W/np.maximum(g/1.5,1)
family('* Rising or cash (long only trend blend)',{f'{sp} tv{tv} h{h}':pnl(every(lf(sp,0,tv),h)) for sp in((10,20,40),(20,40,80),(30,60,120)) for tv in(.6,1.) for h in(1,5)})
# long BTC short alts : structural alt decay
def dom(tr,k):
    W=np.zeros((T,N));alt=elig(100).copy();alt[:,[btc,eth]]=False
    for t in range(200,T):
        i=np.where(alt[t])[0]
        if len(i)<5: continue
        rel=r1[t-tr+1:t+1,btc].sum()-r1[t-tr+1:t+1][:,i].mean(1).sum() if tr else 1
        if k=='onlywhen' and rel<0: continue
        s=np.sign(rel) if k=='flip' else 1
        W[t,btc]=.5*s;W[t,i]=-.5*s/len(i)
    return W
family('Bitcoin vs altcoins',{f'{k}{tr}':pnl(every(dom(tr,k),7)) for tr,k in((0,'always'),(30,'onlywhen'),(60,'onlywhen'),(120,'onlywhen'),(30,'flip'),(60,'flip'),(120,'flip'))})
# crash bounce
def bounce(th,h,n):
    z=roll(mk[:,None],n)[:,0]*n/(mv*np.sqrt(n));W=np.zeros((T,N))
    for t in np.where(np.nan_to_num(z)<-th)[0]: W[t:t+h]=np.maximum(W[t:t+h],eqw[t])
    return W
family('* Buy after crashes',{f'z{th} hold{h} n{n}':pnl(bounce(th,h,n)) for th in(2,3) for h in(3,10) for n in(1,5)})
# weekday
wd=(day+4)%7   # 0=Sunday for the decision day (closes 00:00 next day)
def wk(days,s): W=np.zeros((T,N));m=np.isin((wd+1)%7,days);W[m]=s*eqw[m];return W
def adapt(n):   # trade weekday whose own past was best/worst
    W=np.zeros((T,N))
    for t in range(n*7,T): x=mkt[t-2-np.arange(0)] if 0 else mkt[t-7:t-n*7-1:-7];W[t]=eqw[t]*(1 if x.mean()/(x.std()/len(x)**.5)>1 else -1 if x.mean()/(x.std()/len(x)**.5)<-1 else 0)
    return W
family('Day of week',{'weekend':pnl(wk([0,6],1)),'monday':pnl(wk([1],1)),'wed-fri':pnl(wk([3,4,5],1)),'adaptive26':pnl(adapt(26)),'adaptive52':pnl(adapt(52))})
# breakout + ATR trailing stop, both sides
def brk(n,k,short):
    px=np.stack([cL[d] for d in D]);v=np.nan_to_num(vol(),nan=.05);pos=np.zeros(N);ext=np.zeros(N);W=np.zeros((T,N))
    for t in range(n+1,T):
        hi=px[t-n:t].max(0);lo=px[t-n:t].min(0);ext=np.where(pos>0,np.maximum(ext,px[t]),np.where(pos<0,np.minimum(ext,px[t]),px[t]))
        out=((pos>0)&(px[t]<ext-k*v[t]))|((pos<0)&(px[t]>ext+k*v[t]));pos=np.where(out,0,pos)
        e=elig(100)[t] if 0 else ok[t]&(age[t]>=100);nl=(pos==0)&(px[t]>hi)&e;ns=(pos==0)&(px[t]<lo)&e&short;pos=np.where(nl,1,np.where(ns,-1,pos))*ok[t];ext=np.where(nl|ns,px[t],ext)
        W[t]=pos*.03/v[t]/max(ok[t].sum(),1)
    g=np.abs(W).sum(1,keepdims=True);return W/np.maximum(g/1.5,1)
family('Breakout with trailing stop',{f'{n}d stop{k} {"both" if s else "long"}':pnl(brk(n,k,s)) for n in(20,55) for k in(3,6) for s in(0,1)})
# funding harvest: long spot + short perp (price cancels, assume 0.05% basis noise cost inside fees), 4 sides of fee per round trip
fk=np.stack([Fh[d-23:d+1] for d in D]);known=(np.abs(fk)>0).mean(1)>.5
def harv(n,enter,maxw,cost=.001):
    m=roll(fpast,n)*365;pos=np.zeros(N);o=np.zeros(T);prev=np.zeros(N)
    for t in range(n,T):
        good=known[t]&ok[t];pos=np.where(good&(m[t]>enter),1,np.where(good&(m[t]>enter/3),pos,0));w=pos*min(maxw,1/max(pos.sum(),1))
        o[t]=.5*((w*fund[t]).sum()-2*cost*np.abs(w-prev).sum());prev=w     # half the money in each leg
    return o
c={f'{n}d enter{int(e*100)}%':harv(n,e,.2) for n in(3,7,14) for e in(.1,.2,.4)}
a0=yr(2023)+150;mid=yr(2025)
print('\n## Funding harvest (own split: tune mid-2023..2024, exam 2025+)');b=max(c,key=lambda k:c[k][a0:mid].mean());print(b,stat(c[b],a0,mid),'\n EXAM',stat(c[b],mid,T));np.save('/tmp/harv.npy',c[b])
