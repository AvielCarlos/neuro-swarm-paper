from sig import *
g=el(100);beta=h.nroll(h.l*np.log1p(h.MK)[:,None],60)
R={'ret30':ret(30),'ret7':ret(7),'vol':h.VOL,'fund':h.nroll(h.F,14),'beta':beta,'size':-h.rank*1.}
R={k:np.nan_to_num(xr(v,g))[200:] for k,v in R.items()}
first={}
for f in(A,B,C,D):
    q=f();k=[a for a in q if 'top100' in a]
    for a in k:
        z=np.nan_to_num(xr(q[a],g));ac=[np.corrcoef(z[200:-d].ravel(),z[200+d:].ravel())[0,1] for d in(7,30)]
        print(f.__name__,a,'cover',int(np.isfinite(q[a][200:]).sum(1).mean()),'stays 7/30d',np.round(ac,2),{b:round(float(np.corrcoef(z[200:].ravel(),c.ravel())[0,1]),2) for b,c in R.items()})
    first[f.__name__]=z
