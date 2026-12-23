from diag import *
print('-----')
for a in ((14,90),(30,90),(14,180),(30,180)):
    s=newly_wild(*a); e=el(100,sum(a)); print('wild',a,'persist',rc(s,lead(s,a[0]),e),'mom',rc(s,mom,e),'beta',rc(s,b,e),'vol',rc(s,vol,e),'volgrowth',rc(s,vg,e),'cover',int((e&np.isfinite(s))[250::100].sum(1).min()))
for k,sg in (('UUP',-1),('TIP',1),('HYG',1)):
    for n in (20,60):
        s=easy(k,sg,n); m=h.roll(h.MK,30); g=np.isfinite(m); print(k,n,np.isfinite(s).all(),'corr past30',np.corrcoef(s[g],m[g])[0,1].round(2),[s[h.date.astype('datetime64[Y]')==np.datetime64(str(y))].mean().round(2) for y in range(2020,2024)])
