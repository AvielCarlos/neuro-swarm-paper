import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
print(h.T,h.N,h.date[0],h.date[-1])
for k in "wiki_bitcoin wiki_crypto wiki_ethereum defi_tvl hn_stories sp500 vix us10y dollar nasdaq".split():
    x=h.extra(k); g=np.isfinite(x); i=np.where(g)[0]; print(k,g.sum(),h.date[i[0]],h.date[i[-1]], 'chg days',(np.diff(x[i])!=0).mean().round(2), x[i][[0,len(i)//2,-1]])
w=h.extra('wiki_coins'); g=np.isfinite(w)
print([(str(h.date[t])[:7],int((g[t]&h.on[t]).sum()),int((h.on[t]).sum()),int(((h.rank[t]<100)&(h.age[t]>60)).sum())) for t in range(200,h.T,120)])
print([s for j,s in enumerate(h.S) if g[:,j].any()])
z=np.load('/home/user/hunt/data/x_markets_raw.npz'); 
for k in z.files: print(k,z[k].shape,z[k] if z[k].size<60 else '')
e=np.datetime64('1970-01-01')+int(z['day0']); A=z['A']; print(e,e+len(A)-1)
