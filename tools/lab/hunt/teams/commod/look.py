import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np, json
print([(s,str(h.date[np.argmax(h.on[:,i])])[:7]) for i,s in enumerate(h.S)])
c=h.columns('cot'); C=h.table('cot'); print(C.shape)
F=h.table('cot',fill=True)
for i,n in enumerate(c):
    g=np.where(np.isfinite(C[:,i,0]))[0]
    if len(g): print(n,str(h.date[g[0]]),str(h.date[g[-1]]),len(g),'maxgap',np.diff(g).max() if len(g)>1 else 0,'mean',np.round(np.nanmean(C[:,i],0),2), 'oi first/last',C[g[0],i,3],C[g[-1],i,3])
    else: print(n,'none')
g=np.where(np.isfinite(C).any((1,2)))[0]; print(np.unique((h.day[g]+3)%7,return_counts=True), h.date[g[-5:]])
for l in open('/home/user/hunt/ledger.jsonl'):
    o=json.loads(l)
    if o.get('bench')=='markets': print(o['idea'],o['t'],o['team'])
