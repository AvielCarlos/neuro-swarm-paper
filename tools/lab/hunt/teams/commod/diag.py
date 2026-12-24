from ideas import *
i=h.A0
for f in (crowd,hedgers,rush,roll):
    G=np.mean(list(f().values()),0); a=h.pnl(G,0.); i=max(h.A0,int(np.where(np.abs(G).sum(1)>0)[0][0])); np.save(f'{f.__name__}{h.T}.npy',G); print(f.__name__,'before fees t',round(h.tt(a[i:h.A1]),2),'fees %/yr',round(252*100*float((a-h.pnl(G))[i:h.A1].mean()),1))
