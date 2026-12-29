import sys,numpy as np,time;sys.path.insert(0,'/home/user/neuro-swarm-paper');from swarm import allcoins as A
t=time.time();s,d,C,V,F=A.fetch();np.savez_compressed('d.npz',s=np.array(s),d=d,C=C,V=V,F=F);print(round(time.time()-t),C.shape,A.iso(d[-1]))
