import lib,numpy as np,h,time
K,Z,raw=lib.get(); i0=h.A0
for a,k in enumerate(K): 
    s=np.where(raw[a]>=10)[0]; print(k,'from',h.date[s[0]] if len(s) else None,'coins',[int(raw[a][h.ti(f'{y}-12-01')]) for y in (2020,2021,2022,2023)])
F=[k[0] for k in K]; C=np.corrcoef(Z[:,h.A0::7].reshape(len(K),-1)); n=len(K)
for a in range(n):
    for b in range(a): 
        if abs(C[a,b])>.4: print(K[a],K[b],C[a,b].round(2))
print('mean abs corr',np.abs(C[np.triu_indices(n,1)]).mean())
