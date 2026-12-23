from base import *
import lightgbm as lgb
mk=(r1*ok).sum(1)/np.maximum(ok.sum(1),1);px=np.stack([cL[d] for d in D])
f=[]
for n in(1,2,3,5,7,14,21,30,60,90): f.append(roll(r1,n)*n)
v={n:np.sqrt(roll(r1**2,n)) for n in(7,30,90)};f+=[v[7],v[30],v[90],v[7]/v[30],v[30]/v[90]]
f+=[np.log((roll(dv,a)+1)/(roll(dv,b)+1)) for a,b in((1,30),(7,30),(30,90))];f+=[np.log(roll(dv,30)+1),roll(fpast,3),roll(fpast,14),np.log(roll(np.abs(r1)/np.maximum(dv,1e3),30)+1e-15)]
f+=[np.stack([px[t]-px[max(0,t-n):t+1].max(0) for t in range(T)]) for n in(7,30,90)]
f+=[np.stack([r1[max(0,t-n+1):t+1].max(0) for t in range(T)]) for n in(14,60)]
X=np.stack(f,2)
def rk(x,e): 
    o=np.full(x.shape,np.nan)
    for t in range(T):
        i=np.where(e[t]&np.isfinite(x[t]))[0]
        if len(i)>9:o[t,i]=np.argsort(np.argsort(x[t,i]))/(len(i)-1)-.5
    return o
e=elig(100);Z=np.stack([rk(X[:,:,k],e) for k in range(X.shape[2])],2)
ctx=np.stack([np.nan_to_num(roll(mk[:,None],n)[:,0]*n) for n in(7,30,90)]+[np.nan_to_num(np.sqrt(roll(mk[:,None]**2,30))[:,0])],1)
cf=np.cumsum(np.log1p(np.clip(fwd,-.95,None)),0)
def tgt(h): y=np.full((T,N),np.nan);y[:T-h]=np.vstack([cf[h-1:h],cf[h:T-1]-cf[:T-1-h]])[:T-h];return y
def wf(h,kind):
    y=rk(tgt(h),e);S=np.full((T,N),np.nan);tt=np.arange(T)[:,None].repeat(N,1)
    A=np.concatenate([Z,np.repeat(ctx[:,None],N,1)],2) if kind!='ridge' else np.nan_to_num(Z)
    for s in range(START,T,60):
        tr=np.isfinite(y)&e&(tt<s-h-2)&(tt>100);te=e&(tt>=s)&(tt<s+60)
        if tr.sum()<2000 or not te.any(): continue
        if kind=='ridge': a=A[tr];S[te]=A[te]@np.linalg.solve(a.T@a+300*np.eye(a.shape[1]),a.T@y[tr])
        else: S[te]=lgb.train(dict(objective='l2',num_leaves=15,learning_rate=.03,min_data_in_leaf=400,feature_fraction=.5,bagging_fraction=.6,bagging_freq=1,num_threads=1,verbose=-1,seed=1),lgb.Dataset(A[tr],y[tr]),150).predict(A[te])
    return S
r={}
for h in(3,7,14,28):
    for k in('ridge','trees'): r[f'{k} {h}d']=pnl(every(xs(wf(h,k),e),h))
family('Machine learning ranks coins (walk-forward)',r)
