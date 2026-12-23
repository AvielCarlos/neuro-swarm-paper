import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
P=h.extra("prem"); cm=h.extra("premcm"); D=h.extra("dated")
for y in range(2020,2024):
    for m in ("01","07"):
        t=h.ti(f"{y}-{m}-15"); e=(h.rank[t]<150)&h.on[t]
        p=P[t,:,0]; hid=p-h.F[t]/3
        print(y,m,"on",h.on[t].sum(),"prem cov",np.isfinite(p[h.on[t]]).mean().round(2),"cm",np.isfinite(cm[t,:,0]).sum(),"dated",np.isfinite(D[t,:,0]).sum(),"far",np.isfinite(D[t,:,1]).sum(),
         "prem q bp",(np.nanquantile(p[e],[.05,.25,.5,.75,.95])*1e4).round(1),"hid",(np.nanquantile(hid[e],[.05,.5,.95])*1e4).round(1),"F==.01%x3",(np.abs(h.F[t][e]-3e-4)<1e-7).mean().round(2),
         "btc near/far",(D[t,h.btc,:2]).round(3))
g=h.on&(h.rank<150)&(h.age>30)
def cc(a,b):
    o=[]
    for t in range(200,h.T,10):
        k=g[t]&np.isfinite(a[t])&np.isfinite(b[t])
        if k.sum()>14: o.append(np.corrcoef(np.argsort(np.argsort(a[t][k])),np.argsort(np.argsort(b[t][k])))[0,1])
    return round(float(np.mean(o)),2)
r=h.nroll; hid=P[:,:,0]-h.F/3
print("hid7~F7",cc(r(hid,7),r(h.F,7)),"prem7~F7",cc(r(P[:,:,0],7),r(h.F,7)),"hid7~hid7 a week ago",cc(r(hid,7),np.vstack([np.full((7,h.N),np.nan),r(hid,7)[:-7]])),"hid7~ret30",cc(r(hid,7),h.roll(h.l,30)),"~vol",cc(r(hid,7),h.VOL))
gap=cm[:,:,0]-P[:,:,0]; print("cmgap bp med/sd",np.nanmedian(gap)*1e4,np.nanstd(gap)*1e4,"persist",cc(r(gap,7),np.vstack([np.full((7,h.N),np.nan),r(gap,7)[:-7]])),"~F",cc(r(gap,7),r(h.F,7)))
w=np.where(np.isfinite(P[:,:,1]),P[:,:,1]+P[:,:,2]-2*P[:,:,0],np.nan); print("wick~ret7",cc(r(w,7),h.roll(h.l,7)),"~F",cc(r(w,7),r(h.F,7)),"~hid",cc(r(w,7),r(hid,7)))
t0=h.ti("2020-08-15"); a50=(h.rank<50)&(h.age>=30)
print("top100 coverage by year",[ (y,round(float(np.isfinite(P[:,:,0])[(h.rank<100)&(h.date.astype('datetime64[Y]').astype(int)[:,None]+1970==y)].mean()),3)) for y in range(2020,2024)])
z=np.load('/home/user/hunt/data/x_markets_raw.npz'); s=list(z['syms']); a=int(z['day0'])
for n in ('DVOL_BTC','DVOL_ETH'):
    x=z['A'][:,s.index(n)]; i=np.where(np.isfinite(x)&(x>0))[0]; print(n,np.datetime64(a+int(i[0]),'D'),np.datetime64(a+int(i[-1]),'D'),len(i),x[i[:3]])
