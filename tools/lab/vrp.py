# selling BTC/ETH volatility: 30-day variance swap struck at DVOL minus 3 vol points (cost), daily overlapping, sized to 1/30 a day
from multi import D;import numpy as np
from base import P,rh,day,r1
for c in('BTC','ETH'):
    j=P.index(c+'-USD');rv=(np.sum(rh[:,:,j]**2,1));o=[];dd=[]
    for t in range(len(day)-31):
        iv=D['DVOL_'+c].get(int(day[t]))
        if iv: k=(iv-3)/100;real=np.sqrt(r1[t+2:t+32,j].var()*365) if 0 else np.sqrt((r1[t+1:t+31,j]**2).mean()*365);o.append((k*k-real**2)/(2*k));dd.append(day[t])
    o=np.array(o);dd=np.array(dd);n=len(o);bl=o[:n//30*30].reshape(-1,30).mean(1);h=len(bl)//2
    for nm,x in(('first half',bl[:h]),('second half',bl[h:])): print(c,nm,f'months {len(x)} avg {100*x.mean():.1f} vol pts, t {x.mean()/x.std()*len(x)**.5:.2f}, worst {100*x.min():.0f}, months won {100*(x>0).mean():.0f}%')
