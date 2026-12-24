from lib import *
Q=positions(); d=h.date
print('names with data per year',{y:int(np.isfinite(Q[h.ti(f'{y}-07-01'),:,0]).sum()) for y in range(2004,2017)}, 'and tradable',{y:int((np.isfinite(Q[h.ti(f'{y}-07-01'),:,0])&np.isfinite(h.VOLA[h.ti(f'{y}-07-01')])).sum()) for y in range(2004,2017)})
print('sum of three groups',np.nanmax(np.abs(Q.sum(2))))
i0=h.ti('2005-01-03'); wd=(h.day+3)%7
for s in ('SPY','IEF','FX_JPY','GLD','USO','UNG','UGA','CORN','IWM'):
    j=h.IX[s]; q=Q[:,j]; ch=[t for t in range(i0,h.T) if np.isfinite(q[t-1:t+1,0]).all() and q[t,0]!=q[t-1,0]]
    out=[]
    for g in (0,1,2):
        # known past only: change vs the week's price move ending n rows before it became usable
        out.append([round(float(np.corrcoef([q[t,g]-q[t-1,g] for t in ch],[h.l[t-n-4:t-n+1,j].sum() for t in ch])[0,1]),2) for n in (0,2,4,6,9)])
    print(s,len(ch),'weekday',np.bincount(wd[ch],minlength=5),'spec/com/small corr by lag 0,2,4,6,9:',out)
b=h.ti('2006-09-25'); print('UGA join',np.round(Q[b-60:b+80:7,h.IX['UGA']],3)[:, [0,2]].tolist()); b=h.ti('2008-09-10'); print('IWM join',np.round(Q[b-40:b+50:5,h.IX['IWM']],3)[:,[0,2]].tolist())
for a,bb in (('USL','USO'),('DBO','USO'),('UNL','UNG'),('DBC','GSG'),('USCI','GSG')):
    A,B=h.IX[a],h.IX[bb]; g=(h.age[:,A]>1)&(h.age[:,B]>1); print(a,bb,g.sum(),'same-day corr',round(np.corrcoef(h.l[g,A],h.l[g,B])[0,1],3),'zero days',round((h.l[g,A]==0).mean(),3))
