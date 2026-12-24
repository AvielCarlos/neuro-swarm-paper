import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np
X=h.table('fxspot'); fc=h.columns('fxspot')
for s in [s for s in h.S if s.startswith('FX_')]:
    c=h.IX[s]; d=h.r[:,c]; j=[k for k,n in enumerate(fc) if s[3:] in n][0]; f=np.where(np.isfinite(X[:,j]))[0]
    # single-day spikes that reverse
    b=[(str(h.date[t]),round(d[t],3),round(d[t+1],3)) for t in range(1,h.T-1) if abs(d[t])>.03 and d[t]*d[t+1]<0 and abs(d[t+1])>.6*abs(d[t])]
    g=np.diff(np.where(h.on[:,c])[0]).max(); print(s,'spot from',h.date[f[0]],'n',len(f),'maxgap',g,'reversing',b[:6],len(b))
c=h.IX['FX_AUD']; o=h.on[:,c]; print('AUD by year',{y:int(o[(h.date>=np.datetime64(f'{y}-01-01'))&(h.date<np.datetime64(f'{y+1}-01-01'))].sum()) for y in range(2003,2012)}, np.sort(h.r[:,c])[[0,1,2,-3,-2,-1]])
R=h.table('rates',True); print('avg gap G10-USD by year',{y:round(float(np.nanmean(R[h.ti(f'{y}-07-01'),:9])-R[h.ti(f'{y}-07-01'),16]),2) for y in range(2003,2017)})
