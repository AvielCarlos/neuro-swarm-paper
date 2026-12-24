"""after scoring: same books with no fees; and are market cycles really in sync, against copies with scrambled timing?"""
import sys;sys.path[:0]=['/home/user/hunt','/home/user/hunt/teams/weird']
import numpy as np,lib
k=sys.argv[1]
B=lib.Bench(k);h=B.h
for f in ('own','world','locked')+(('driven',) if k=='crypto' else ()):
    G=np.mean([np.nan_to_num(w) for w in lib.settings(k,f).values()],0);a=h.pnl(G,0.);i=max(h.A0,int(np.argmax(np.abs(G).sum(1)>0)));print(k,f,'before fees sharpe',round(h.sh(a[i:h.A1]),2),'t',round(h.tt(a[i:h.A1]),2),flush=True)
i=h.ti('2021-01-01' if k=='crypto' else '2010-01-04');R=(B.l-B.m[:,None])[i:h.A1];j=np.where(B.el[i:h.A1].mean(0)>.95)[0];R=R[:,j];R=R-R.mean(0);n=len(R);rng=np.random.default_rng(1)
fr=np.fft.fftfreq(n);keep=(fr>=1/80)&(fr<=1/10);F=np.fft.fft(R,axis=0)
def lock(F):
    q=np.fft.ifft(np.where(keep[:,None],F,0),axis=0);q/=np.abs(q)+1e-12;c=np.abs(q.conj().T@q)/n;return c[np.triu_indices(len(j),1)]
p=lock(F);s=np.concatenate([lock(F*np.exp(2j*np.pi*rng.random(F.shape))) for _ in range(20)]);c=np.percentile(s,99);print(k,'markets',len(j),'pairs',len(p),'locked beyond 99% of scrambled:',round((p>c).mean()*100),'%  (chance 1%)')
