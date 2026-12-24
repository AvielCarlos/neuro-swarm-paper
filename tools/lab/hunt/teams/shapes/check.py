import sys,time; sys.path.insert(0,'/home/user/hunt/teams/shapes'); from ideas4 import *
f=sys.argv[1]; s=time.time(); W=ALL[f](); print(f,'secs',round(time.time()-s))
for k,w in W.items():
    a=np.abs(w).sum(1); i=np.where(a>0)[0]; print(k,'start',h.date[i[0]],'gross',a[h.A0:].mean().round(2),'net',w[h.A0:].sum(1).mean().round(2),'btc',w[h.A0:,h.btc].mean().round(2),'maxw',np.abs(w).max().round(2),'nan',int(np.isnan(w).sum()),'turn',np.abs(np.diff(w[h.A0:],axis=0)).sum(1).mean().round(3))
np.savez_compressed(f'/tmp/shapes_{f}{sys.argv[2] if len(sys.argv)>2 else ""}.npz',**{k:w.astype('f4') for k,w in W.items()})
