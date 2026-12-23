from sig import *
for k in('end','start'):
    e=events(k)&(h.rank<9999)&(h.age>=60); y=h.date.astype('datetime64[Y]').astype(int)+1970
    print(k,{int(a):(int(e[y==a].sum()),int(e[y==a].any(0).sum())) for a in range(2020,2024)}, 'days covered (>=3 hits,60d)',{int(a):int(((h.nroll(e*1.,60)>0).sum(1)[y==a]>=3).sum()) for a in range(2020,2024)})
for q,w in {**heat(),**unit()}.items(): print(q,'active days',int((abs(w).sum(1)>.5).sum()),'first',h.date[np.argmax(abs(w).sum(1)>0)],'turn',round(abs(np.diff(w[600:],axis=0)).sum(1).mean(),3))
