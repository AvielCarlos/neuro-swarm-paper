"""Were the 10-40 day matches the same match in both periods? If a link is real, the timing between the two cycles should be the same in 1999-2007 and 2008-16."""
import sys;sys.path.insert(0,'/home/user/hunt')
import numpy as np,hm as h
rng=np.random.default_rng(5);mk=[s for s in 'SPY QQQ IWM EWJ XLE XLU XLF XLK XLP XLV'.split() if h.on[h.ti('1999-05-25'),h.IX[s]]];W=h.table('weird');c=h.columns('weird')
def band(a):
    n=a.shape[-1];f=np.fft.fftfreq(n);F=np.fft.fft(a,axis=-1);F[...,~((f>=1/40)&(f<=1/10))]=0;q=np.fft.ifft(2*F,axis=-1);return q/(np.abs(q)+1e-12)
def scram(s,R):
    F=np.fft.rfft(s);return np.fft.irfft(np.abs(F)*np.exp(2j*np.pi*rng.random((R,len(F)))),len(s))
Z=[]
for a,b in(('1999-06-01','2007-12-31'),('2008-01-02','2017-01-01')):
    i,j=h.ti(a),h.ti(b);n=j-i;L=np.log(h.ffill(h.P)[i:j][:,[h.IX[s] for s in mk]]);L=L-np.linspace(0,1,n)[:,None]*(L[-1]-L[0])-L[0];B=band(L.T);d={}
    for k,q in enumerate(c):
        s=W[i:j,k].copy();g=np.isfinite(s)
        if g.mean()<.95:continue
        s[~g]=np.interp(np.where(~g)[0],np.where(g)[0],s[g]);s-=s.mean();d[q]=band(np.vstack([s,scram(s,2000)]))@np.conj(B).T/n
    Z.append(d)
o=[]
for q in Z[0]:
    if q in Z[1]:
        v=np.real(Z[0][q]*np.conj(Z[1][q])).sum(1);o.append((float((1+(v[1:]>=v[0]).sum())/2001),q))   # strong and at the same angle in both
o.sort();print(len(mk),'markets',len(o),'series; best:',[(q,round(p,3)) for p,q in o[:6]]);print('under 5%:',sum(p<.05 for p,_ in o),'chance',round(.05*len(o),1),'| smallest needed for one real find among them',round(.05/len(o),4));print({q:round(p,3) for p,q in o if q in('length_of_day','river_potomac','air_nao','air_ao','rain_newyork')})
