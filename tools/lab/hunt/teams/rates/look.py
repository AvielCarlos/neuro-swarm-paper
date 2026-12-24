import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np
print(len(h.S), h.date[0], h.date[-1])
for s in h.S:
    i=np.where(h.on[:,h.IX[s]])[0]
    if len(i): 
        a=h.l[i[60]:,h.IX[s]] if len(i)>60 else np.array([0.]); print(s,h.date[i[0]].astype('datetime64[M]'),h.date[i[-1]].astype('datetime64[M]'),round(a.std()*252**.5*100,1),end=' | ')
print()
for n in ['macro','longrates','rates']:
    t=h.table(n); c=h.columns(n); print(n)
    for k,s in enumerate(c):
        i=np.where(np.isfinite(t[:,k]))[0]; print(s,h.date[i[0]] if len(i) else None,len(i),t[i[-1],k] if len(i) else '',end=' | ')
    print()
