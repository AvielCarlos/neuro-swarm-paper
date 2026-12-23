import os,subprocess,sys,numpy as np
if len(sys.argv)>1:
    sys.path[:0]=['/home/user/hunt','/home/user/hunt/ideas']; import earnings_cheap_own as I
    np.savez(sys.argv[1],**{k.replace(' ','_'):w for k,w in I.settings().items()}); sys.exit()
for e in('','2021-09-10','2022-06-20','2023-07-05'):
    subprocess.run([sys.executable,'-W','ignore',__file__,f'/tmp/ec{e}.npz'],env={**os.environ,'HUNT_END':e},check=True)
F=np.load('/tmp/ec.npz')
for e in('2021-09-10','2022-06-20','2023-07-05'):
    c=np.load(f'/tmp/ec{e}.npz'); print(e,max(float(np.abs(c[k]-F[k][:len(c[k])]).max()) for k in c))
