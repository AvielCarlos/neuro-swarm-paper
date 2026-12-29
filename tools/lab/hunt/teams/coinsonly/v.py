import sys,time,numpy as np;sys.path.insert(0,'/home/user/neuro-swarm-paper');from swarm import allcoins as A,trials as R
sh=lambda x:round(x.mean()/x.std()*365**.5,2);tot=lambda x:round(100*(np.prod(1+x)-1),2)
def run(W,r,on,F,lag=1):
    W=np.vstack([0*W[:lag],W[:-lag]])*on;f=np.vstack([r[1:],0*r[:1]]);g=np.vstack([F[1:],0*F[:1]]);pr=np.vstack([0*W[:1],(W*(1+f))[:-1]]);return (W*(f-g)-A.COST*np.abs(W-pr)).sum(1)
def go(s,d,C,V,F,per):
    t=time.time();W,r,_=A.targets(C,V,F);t1=time.time();Wc=R.coins_only(C,V,F,d);print('sec',round(t1-t),round(time.time()-t1))
    x,y=run(W,r,C>0,F),run(Wc,r,C>0,F)
    for a,b in per:
        i,j=[int(np.datetime64(q,'D').astype(int)-d[0])-1 for q in (a,b)];j=min(j,len(x)-1);u,v=x[i:j],y[i:j];z=v-u;print(a,b,'team',tot(u),sh(u),'coins only',tot(v),sh(v),'t diff',round(z.mean()/z.std()*len(z)**.5,2),'corr',round(np.corrcoef(u,v)[0,1],2))
    return Wc
z=np.load('d.npz');s=z['s'];d,C,V,F=(z[k] for k in 'dCVF')
G=R.real_coins(C,V,d);B=np.load('q.npz')['B'];v=V[-30:].mean(0);o=[j for j in np.argsort(-v)[:250] if (C[:,j]>0).sum()>62]
print('top 250: hand label not coin but passes',[s[j] for j in o if B[j] and G[-1,j]],'| hand label coin, dropped',[s[j] for j in o if not B[j] and not G[-1,j]])
Wc=go(s,d,C,V,F,[('2026-02-01','2026-12-28'),('2026-06-01','2026-12-28')]);w=Wc[-1];print('book now gross',round(np.abs(w).sum(),3),'n',(np.abs(w)>1e-5).sum(),'not coins left',round(np.abs(w[B]).sum(),4))
# future cut off
c=len(d)-60;print('look-ahead',np.abs(R.coins_only(C[:c],V[:c],F[:c],d[:c])[-1]-Wc[c-1]).max())
z=np.load('/home/user/hunt/sealed/perp.npz');f=np.load('/home/user/hunt/sealed/fund.npz');k=[i for i,q in enumerate(z['syms']) if q not in A.SKIP];s=z['syms'][k];AA=z['A'][:,k].astype(float);d=np.arange(len(AA))+int(z['day0']);F=np.zeros(AA.shape[:2])
fi={q:i for i,q in enumerate(f['syms'])};fa=f['A'].reshape(len(f['A']),len(f['syms']),-1)[:,:,0];off=int(f['day0'])-int(z['day0']);assert off==0,off
for j,q in enumerate(s):
    if q in fi:F[:min(len(fa),len(F)),j]=np.nan_to_num(fa[:len(F),fi[q]])
go(s,d,AA[:,:,0],AA[:,:,3],F,[('2020-07-01','2024-01-01'),('2024-01-01','2026-01-01'),('2026-01-01','2026-12-01'),('2020-07-01','2026-12-01'),('2024-01-01','2026-12-01')])
