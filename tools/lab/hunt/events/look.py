import sys;sys.path.insert(0,'/home/user/hunt')
import h,numpy as np
Q=list(np.load('quotes.npy'));A=h.extra('ev_quotevol',0.)
print(A.shape,h.T,h.N,h.date[0],h.date[-1])
u=(h.rank<150)&(h.age>=30)
act=A>0
for d in ['2020-07-01','2021-01-01','2021-07-01','2022-01-01','2022-07-01','2023-01-01','2023-07-01','2023-12-01']:
    t=h.ti(d);print(d,'perps',h.on[t].sum(),'nospot',(h.on[t]&~act[t].any(1)).sum(),{q:int((act[t,:,i]&h.on[t]).sum()) for i,q in enumerate(Q) if (act[t,:,i]&h.on[t]).sum()})
tot=A.sum(2)
i=Q.index('TRY')
for y in range(2020,2024):
    a,b=h.ti(f'{y}-01-01'),h.ti(f'{y}-12-31')
    s=(A[a:b,:,i]/np.where(tot[a:b]>0,tot[a:b],np.nan)); s=s[(A[a:b,:,i]>0)&h.on[a:b]]
    print(y,'TRY share q10/50/90',np.round(np.percentile(s,[10,50,90]),4))
# one-day gaps then return
g=act[:-2]&~act[1:-1]&act[2:];print('1day gaps',g.sum(), 'pairdays',act.sum())
# pair ends: last active day before end-2023 with 14d silence
la=act&(np.cumsum(act[::-1],0)[::-1]==1)
la[-14:]=0
yr=h.date.astype('datetime64[Y]').astype(int)+1970
for j,q in enumerate(Q):
    c={int(y):int((la[yr==y][:,:,j]&h.on[yr==y]).sum()) for y in range(2020,2024)}
    f=act&(np.cumsum(act,0)==1);f[0]=0;c2={int(y):int((f[yr==y][:,:,j]&h.on[yr==y]).sum()) for y in range(2020,2024)}
    if sum(c.values())+sum(c2.values()):print(q,'ends',c,'starts after perp',c2)
