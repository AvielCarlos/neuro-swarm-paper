import sys; sys.path.insert(0,'/home/user/hunt/teams/rates'); from ideas_r import *
for f in (curve,auction,late,credit,slope):
    for k,W in f().items():
        i=np.where(np.abs(W).sum(1)>0)[0]; a=W[max(i[0],h.A0):]; u=np.where(np.abs(a).sum(0)>0)[0]
        print(f.__name__,k,h.date[i[0]],'gross',round(np.abs(a).sum(1).mean(),2),'turn',round(np.abs(np.diff(a,axis=0)).sum(1).mean(),3),{h.S[j]:round(a[:,j].mean(),2) for j in u})
W=auction()["TLT 5 days"][:,IX["TLT"]]; s=slice(h.ti('2015-03-01'),h.ti('2015-03-28'))
print([(str(d)[5:],round(w,2)) for d,w in zip(h.date[s],W[s])])
