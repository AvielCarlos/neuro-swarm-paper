import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
E=h.extra('fund'); R=h.extra('released'); print(E.shape,R.shape)
u=h.on&(h.rank<200)&(h.age>=30)
n=['fees','rev','hold','dex','tvl']
for d in ['2020-07-01','2021-01-01','2021-07-01','2022-01-01','2022-07-01','2023-01-01','2023-07-01','2023-12-30']:
    t=h.ti(d); e=E[t]; print(d,'univ',u[t].sum(),{n[k]:(int((u[t]&np.isfinite(e[:,k])).sum()),int((u[t]&(e[:,k]>1000)).sum()),int((u[t]&(e[:,k]>10000)).sum())) for k in range(5)},'rel',int((u[t]&(R[t]>0)).sum()),'rel&rev>1k',int((u[t]&(R[t]>0)&(e[:,1]>1000)).sum()))
t=h.ti('2023-12-01')
f=h.nroll(E,30,20)
for j in range(h.N):
    a=[np.where(np.isfinite(E[:,j,k])&(h.on[:,j]))[0] for k in range(5)]
    if any(len(x) for x in a):
        L=np.where(h.on[:,j])[0]
        print(h.S[j],'on',h.date[L[0]],h.date[L[-1]],'gap' if (np.diff(L)>1).any() else '',' '.join(f"{n[k]}:{str(h.date[x[0]])[2:]}>{str(h.date[x[-1]])[2:7]} z{(E[x,j,k]<=0).mean():.2f} m{np.nanmedian(E[x,j,k]):.0f} mx{np.nanmax(E[x,j,k])/max(np.nanmedian(E[x,j,k]),1):.0f}" for k,x in enumerate(a) if len(x)), 'volmed %.0fM'%(np.median(h.V[L,j])/1e6))
