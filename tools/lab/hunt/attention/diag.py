from sig import *
from scipy.stats import rankdata
def rc(a,b,e,step=30,t0=250):
    o=[]
    for t in range(t0,T,step):
        g=e[t]&np.isfinite(a[t])&np.isfinite(b[t])
        if g.sum()>=15: o.append(np.corrcoef(rankdata(a[t][g]),rankdata(b[t][g]))[0,1])
    return round(float(np.mean(o)),2),len(o)
lead=lambda x,k: np.vstack([x[k:],np.full((k,N),np.nan)])
mom=h.roll(h.l,30); b=beta_on(np.ones(T,bool),90); vol=h.VOL
va=h.roll(np.log(np.maximum(h.V,1)),14); vg=va-np.vstack([np.full((14,N),np.nan),h.roll(np.log(np.maximum(h.V,1)),90)[:-14]])
for nm,s,n,a in (('updown90',updown(90),90,90),('updown180',updown(180),180,180),('tail90',tail(90),90,90),('tail180',tail(180),180,180),('stock90',stockbeta(90),90,90),('stock180',stockbeta(180),180,180),('liq14/90',liq(14,90),14,110),('liq30/90',liq(30,90),30,125)):
    e=el(100,a); print(nm,'persist',rc(s,lead(s,n),e),'mom',rc(s,mom,e),'beta',rc(s,b,e),'vol',rc(s,vol,e),'volgrowth',rc(s,vg,e),'cover',int((e&np.isfinite(s))[250::100].sum(1).min()))
print('beta persist',rc(b,lead(b,90),el(100,90)))
for a in ((7,28),(14,56)):
    o,y=attention(*a); m=h.roll(h.MK,30); g=np.isfinite(o)&np.isfinite(m); i=np.where(g)[0]
    print(a,h.date[i[0]],'corr past 30d ret raw/resid',np.corrcoef(y[g],m[g])[0,1].round(2),np.corrcoef(o[g],m[g])[0,1].round(2),'mean',o[g].mean().round(2),'autocorr 7/14',[np.corrcoef(o[i[:-k]],o[i[k:]])[0,1].round(2) for k in(7,14)],'yr',[o[(h.date.astype('datetime64[Y]')==np.datetime64(str(y_)))&g].mean().round(2) for y_ in range(2020,2024)])
