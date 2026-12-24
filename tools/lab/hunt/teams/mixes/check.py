import time,sys,importlib.util,numpy as np; sys.path.insert(0,'/home/user/hunt'); import h
t=time.time();sp=importlib.util.spec_from_file_location('i','/home/user/hunt/ideas/mixes_learned_votes.py');m=importlib.util.module_from_spec(sp);sp.loader.exec_module(m);W=m.settings();G=np.mean(list(W.values()),0);print('secs',round(time.time()-t,1),'sh',h.sh(h.pnl(G)[h.A0:h.A1]))
b=np.load('/home/user/hunt/teams/mixes/full_learned.npy')[:h.T];d=np.abs(G-b).max(1);print(h.T,'max diff to scored',d.max(),'mean',d.mean(),'first',np.where(d>1e-6)[0][:3])
if len(sys.argv)>1: np.save(sys.argv[1],G)
