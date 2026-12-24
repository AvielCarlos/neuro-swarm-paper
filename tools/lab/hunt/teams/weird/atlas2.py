"""Do weird series move with markets? Tuning years only. Three tests per pair, each against 500 scrambled copies of the weird series
(same rhythm and size of swings, timing destroyed). 1 lead: does today's level or 5-day change go with the return from t+1 to t+6?
2 locked cycles: phase-locking of the 10-40 and 40-130 day swings. 3 cross mapping: can the weird series be read off the market's rebuilt attractor?"""
import sys,numpy as np
sys.path.insert(0,'/home/user/hunt')
from scipy.spatial import cKDTree
rng=np.random.default_rng(7);R=300
def scram(s):
    F=np.fft.rfft(s-s.mean());p=np.exp(2j*np.pi*rng.random((R,len(F))));X=np.fft.irfft(np.abs(F)*p,len(s));return np.vstack([s-s.mean(),X])
z=lambda a:(a-a.mean(-1,keepdims=True))/(a.std(-1,keepdims=True)+1e-12)
def band(a,lo,hi):
    n=a.shape[-1];f=np.fft.fftfreq(n);F=np.fft.fft(a,axis=-1);F[...,~((f>=1/hi)&(f<=1/lo))]=0;q=np.fft.ifft(2*F,axis=-1);return q/(np.abs(q)+1e-12)
OLD='full_moon moon_growing moon_near tide day_length_north'.split()
def run(name,W,cols,L,mk,vol):
    """W days x weird, L days x markets log price"""
    n=len(L);res=[];tot={}
    lib=[]
    for j in range(L.shape[1]):
        x=np.stack([(L[20:,j]-L[15:-5,j]),(L[15:-5,j]-L[10:-10,j]),(L[10:-10,j]-L[5:-15,j]),(L[5:-15,j]-L[:-20,j])],1);x/=x.std();m=len(x);t=cKDTree(x);d,i=t.query(x,60)
        ok=np.abs(i-np.arange(m)[:,None])>30;w=np.where(ok&(np.cumsum(ok,1)<=5),1,0.);lib.append((i,w/np.maximum(w.sum(1,keepdims=True),1),w.sum(1)>=3))
    fut=np.full(L.shape,np.nan);fut[:-6]=L[6:]-L[1:-5];g=np.arange(5,n-6);Y=z(fut[g].T);D=L-np.apply_along_axis(lambda v:np.interp(np.arange(n),[0,n-1],[v[0],v[-1]]),0,L)
    B={b:band(D.T,*b) for b in((10,40),(40,130))}
    for k,c in enumerate(cols):
        s=W[:,k].copy();b=~np.isfinite(s)
        if b.mean()>.05 or c in OLD or c.startswith(('warmth_','rain_')) or c.endswith('_cycle') and '--new' in sys.argv: continue
        s[b]=np.interp(np.where(b)[0],np.where(~b)[0],s[~b]);X=scram(s);T={}
        T['level leads']=np.abs(z(X[:,g])@Y.T/len(g));T['change leads']=np.abs(z(X[:,g]-X[:,g-5])@Y.T/len(g))
        for q in B:T[f'cycles {q[0]}-{q[1]}d']=np.abs(band(X,*q)@np.conj(B[q]).T)/n
        V=X[:,20:];cm=[]
        for i,w,ok in lib:
            h=np.zeros((R+1,V.shape[1]))
            for a in range(0,i.shape[1]):
                u=w[:,a]
                if u.any():h+=V[:,i[:,a]]*u
            cm.append((z(h[:,ok])*z(V[:,ok])).mean(1))
        T['cross mapping']=np.stack(cm,1)
        for tn,v in T.items():
            rk=(v.shape[0]-np.argsort(np.argsort(v,0),0))/v.shape[0];tot[tn]=tot.get(tn,0)+(rk<.05).sum(1);
            p=(1+(v[1:]>=v[0]).sum(0))/(R+1);best=(1+(np.max(z(v[1:].T).T if 0 else v[1:],1)>=v[0].max()).sum())/(R+1)
            for j,m in enumerate(mk):res.append((p[j],tn,c,m,v[0,j]))
    print('==',name,'days',n,'weird',len(cols),'markets',len(mk))
    for tn in dict.fromkeys(r[1] for r in res):
        p=np.array([r[0] for r in res if r[1]==tn]);print(f'{tn:16s} pairs {len(p)}  under 5%: {(p<.05).sum()} (chance {len(p)*.05:.0f})  under 1%: {(p<.01).sum()} (chance {len(p)*.01:.0f})')
    for tn,q in tot.items():print(f'  {tn:16s} hits {q[0]} , scrambled worlds usually {np.percentile(q[1:],5):.0f} to {np.percentile(q[1:],95):.0f}, share with as many: {(q[1:]>=q[0]).mean():.2f}')
    np.save('/tmp/res_'+'_'.join(sys.argv[1:4])+'.npy',np.array([(r[1],r[2],r[3],r[0]) for r in res],object),allow_pickle=True)
    for r in sorted(res)[:6]:print('  p %.3f  %-16s %-20s %-8s %.3f'%r)
    return res
if sys.argv[1]=='m':
    import hm as h
    mk=[s for s in 'SPY QQQ IWM EFA EEM EWJ TLT IEF LQD GLD SLV USO UNG DBA UUP FXE FXY XLE XLU VNQ'.split() if s in h.IX and h.on[h.ti(sys.argv[2])-5,h.IX[s]]]
    W=h.table('weird');c=h.columns('weird');a,b=(h.ti(q) for q in sys.argv[2:4]);L=np.log(h.ffill(h.P)[a:b][:,[h.IX[s] for s in mk]]);run('stocks, bonds, commodities, currencies '+' to '.join(sys.argv[2:4]),W[a:b],c,L,mk,0)
else:
    import h
    zz=np.load(f'{h.DIR}/weird.npz');i=h.d0-int(zz['day0']);A=zz['A'];a=h.ti('2020-07-01');b=h.A1;W=np.full((h.T,A.shape[1]),np.nan);W[max(0,-i):min(h.T,len(A)-i)]=A[max(0,i):i+h.T];co=['BTCUSDT','ETHUSDT','XRPUSDT','BNBUSDT','LTCUSDT','DOGEUSDT']
    L=np.stack([np.log(h.C[a:b,h.IX[s]]) for s in co if (h.C[a:b,h.IX[s]]>0).all()]+[np.cumsum(np.log1p(h.MK))[a:b]],1);co=[s[:-4] for s in co if (h.C[a:b,h.IX[s]]>0).all()]+['average coin'];run('crypto mid 2020-23',W[a:b],list(zz['names']),L,co,0)
