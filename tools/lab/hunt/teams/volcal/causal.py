import subprocess,sys,os,pickle
code="import sys;sys.path.insert(0,'.');from lib import *;import pickle;pickle.dump({n+k:w[:h.ti('2012-08-14')] for n,f in (('d',dates),('r',rebal),('v',vrp),('s',same)) for k,w in f().items()},open(sys.argv[1],'wb'))"
r=[]
for e in ("2012-08-13","2014-03-31",""):
    env=dict(os.environ,**({"HUNT_END":e} if e else {})); subprocess.run([sys.executable,"-W","ignore","-c",code,"c.pkl"],env=env,check=True); r.append(pickle.load(open("c.pkl","rb")))
os.remove("c.pkl")
print([(k,abs(r[0][k]-r[2][k]).max(),abs(r[1][k]-r[2][k]).max()) for k in r[2] if abs(r[0][k]-r[2][k]).max()+abs(r[1][k]-r[2][k]).max()>1e-9] or "all identical under cut")
