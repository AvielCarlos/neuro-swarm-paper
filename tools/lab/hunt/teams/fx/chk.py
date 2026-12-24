import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np
F=[s for s in h.S if s.startswith('FX_')]; print(F)
rc=h.columns('rates'); R=h.table('rates',True); print(rc,R.shape); fc=h.columns('fxspot'); X=h.table('fxspot',True); print(fc)
print(h.columns('longrates'),h.columns('cot'))
z=np.load(h.DIR+'/t_rates.npz'); print(z['days'][:3].astype('datetime64[D]'),len(z['days']))
print(h.date[0],h.date[-1])
i0=h.ti('2005-01-03')
for s in F:
    c=h.IX[s]; k=s[3:]; f=np.where(h.on[:,c])[0]; rr=h.r[i0:,c]
    m=[j for j,n in enumerate(fc) if k in n]; q=[j for j,n in enumerate(rc) if k in n]
    o=''
    for j in m:
        lx=np.r_[0,np.diff(np.log(X[:,j]))]; a=np.log(h._f[-1,c]/h._f[i0,c]); b=np.log(X[-1,j]/X[i0,j]); 
        o+=f"{fc[j]} corr0 {np.corrcoef(h.l[i0:,c],np.nan_to_num(lx[i0:]))[0,1]:.2f} cum {a:.2f} spot {b:+.2f}"
    ra=np.nanmean(R[i0:,q[0]]) if q else np.nan
    print(s,h.date[f[0]],len(f),'zero%',round(100*(rr==0).mean(),1),'max',round(abs(rr).max(),3),'vol',round(rr.std()*252**.5,3),o,'rate avg',round(ra,2),'yrs*rate',round(ra*12/100,2), 'last rate ok',[h.date[np.where(np.isfinite(h.table('rates')[:,q[0]]))[0][[0,-1]]]] if q else '', 'usd-ex 08',[round(float(R[h.ti(d),q[0]]),2) for d in ('2005-01-03','2008-09-15','2012-01-03','2016-12-01')] if q else '')
print('USD',[ (rc[j],[round(float(R[h.ti(d),j]),2) for d in ('2005-01-03','2008-09-15','2012-01-03','2016-12-01')]) for j in range(len(rc)) if 'US' in rc[j]])
