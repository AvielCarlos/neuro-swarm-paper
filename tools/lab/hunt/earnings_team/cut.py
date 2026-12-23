import os,subprocess,sys,numpy as np
if len(sys.argv)>1:
    sys.path.insert(0,'/home/user/hunt/teams/earnings'); from sig import *
    np.savez('/tmp/earn_%s.npz'%sys.argv[1],**{k:np.mean([np.nan_to_num(w) for w in f().values()],0) for k,f in IDEAS.items()}); sys.exit()
for e in('','2022-03-15','2023-02-10'):
    subprocess.run([sys.executable,'-W','ignore',__file__,e or 'full'],env={**os.environ,'HUNT_END':e},check=True)
F=np.load('/tmp/earn_full.npz')
for e in('2022-03-15','2023-02-10'):
    c=np.load(f'/tmp/earn_{e}.npz'); print(e,{k:float(np.abs(c[k]-F[k][:len(c[k])]).max()) for k in c})
sys.path.insert(0,'/home/user/hunt'); import h
print('LUNAUSDT' in h.IX, [ (s,int(np.isfinite(h.extra('fund')[:,h.IX[s]]).sum())) for s in ('LUNAUSDT','LUNA2USDT','1000LUNCUSDT','LITUSDT','FTTUSDT') if s in h.IX])
for k in F: print(k,'gross',np.abs(F[k]).sum(1).mean().round(2),'first',h.date[np.argmax(np.abs(F[k]).sum(1)>0)])
