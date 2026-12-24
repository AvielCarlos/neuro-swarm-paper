import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np
print(h.T,h.N,h.date[0],h.date[-1])
for n in ("index","vixfutures"):
    c=h.columns(n);t=h.table(n);t=t.reshape(h.T,-1)
    print(n,t.shape);
    if n=="index":
        for i,s in enumerate(c):
            k=np.where(np.isfinite(t[:,i]))[0]; 
            if len(k): print(s,h.date[k[0]],h.date[k[-1]],round(len(k)/(k[-1]-k[0]+1),3))
f=[(str(h.date[np.argmax(h.on[:,i])])[:7],s) for i,s in enumerate(h.S) if h.on[:,i].any()]
print(' '.join(f'{s}:{d}' for d,s in sorted(f)))
