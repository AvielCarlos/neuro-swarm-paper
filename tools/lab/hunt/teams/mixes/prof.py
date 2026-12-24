import time;t=time.time()
import h,lib;print('h',time.time()-t,h.T,h.N)
for k in('events','flow','attention','earnings'):
    t=time.time();m=lib.imp(k);print(k,time.time()-t)
t=time.time();K,Z,b=lib.build();print('build',time.time()-t);t=time.time();X=lib.controls(b);print('ctl',time.time()-t);t=time.time();lib.neutral(Z,X);print('neu',time.time()-t)
