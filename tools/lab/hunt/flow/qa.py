import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np
p=h.extra('flow_perp');s=h.extra('flow_spot');x=h.extra('flow_shape')
print('days traded with flow',[round(float(np.isfinite(p[a:b,:,0])[h.on[a:b]].mean()),4) for a,b in ((0,366),(366,731),(731,1096),(1096,1461))])
q=p[...,0]/h.V; g=h.on&(h.V>0)&np.isfinite(q); print('vol ratio pct',np.percentile(q[g],[0,.1,1,50,99,99.9,100])); print('hours<24',(p[...,3][g]<24).mean())
b=p[...,2]/p[...,0]; print('perp buy share',np.nanpercentile(b[g],[1,5,50,95,99])); 
gs=h.on&(h.SC>0); print('spot cover',np.isfinite(s[...,0])[gs].mean(), 'spot vol ratio',np.nanpercentile((s[...,0]/h.SV)[gs&(h.SV>0)],[1,50,99]))
print('spot buy share',np.nanpercentile((s[...,2]/s[...,0])[gs],[1,5,50,95,99]))
for y in range(2020,2024):
  m=(h.date.astype('datetime64[Y]').astype(int)+1970==y)[:,None]&(h.rank<100); print(y,'coins/day',(m&g).sum()/365,'with spot',(m&gs).sum()/365,'med buy perp',np.nanmedian(b[m]),'spot',np.nanmedian((s[...,2]/s[...,0])[m]),'trade $',np.nanmedian((p[...,0]/p[...,1])[m]),'spot',np.nanmedian((s[...,0]/s[...,1])[m]))
rr=h.r; e=np.nansum; print('corr daily imb & r',np.corrcoef((2*b-1)[g],np.clip(rr[g],-.5,.5))[0,1])
