import sys,time,pickle;sys.path[:0]=['/home/user/hunt/ideas','/home/user/hunt'];import poolfunds_votes as p,numpy as np,hm as h
t=time.time();c=p.members();print(round(time.time()-t),'s members');W=p.settings(c);G=np.mean(list(W.values()),0);print(round(time.time()-t),'s all')
for n,m in zip(*c): g=np.abs(m).sum(1);print(n,h.date[np.argmax(g>0)],round(g[h.A0:].mean(),2),np.isfinite(m).all())
a=np.abs(G).sum(1);print('start',h.date[np.argmax(a>0)],'gross',a[h.A0:].mean(),'turn',np.abs(np.diff(G[h.A0:],axis=0)).sum(1).mean(),np.isfinite(G).all(),G.shape)
np.save(f'G{h.END or ""}.npy',G); 
if not h.END: pickle.dump(c,open('mem.pkl','wb'))
