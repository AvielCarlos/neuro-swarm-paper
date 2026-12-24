"""no results: time, coverage and a look-ahead check only"""
import sys,time,os;sys.path[:0]=['/home/user/hunt','/home/user/hunt/teams/weird']
import numpy as np,lib
k,f=sys.argv[1:3];t=time.time();B=lib.Bench(k);p=lib.SET[k][f][0];W=lib.FN[f](B,*p);np.save(f'/tmp/w_{k}_{f}_{os.environ.get("HUNT_END","full")}.npy',W)
g=np.abs(W).sum(1);print(k,f,'secs',round(time.time()-t,1),'eligible',B.el.sum(1)[[B.T//3,B.T//2,-1]],'first',B.h.date[np.argmax(g>0)],'gross',g[g>0].mean().round(2),'turnover',np.abs(np.diff(W,axis=0)).sum(1)[g[1:]>0].mean().round(3))
