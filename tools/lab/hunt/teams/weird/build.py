"""weird series on a daily calendar from 1992 -> msealed/t_weird, mdata/t_weird (to 2016), sealed/x_weird1.. data/ (to 2023). Row t holds only what was public that day."""
import csv,sys,json,gzip,os,numpy as np
sys.path.insert(0,'/home/user/hunt')
D0=8035;N=20812-D0;day=np.arange(N)+D0;o={}
def put(n,d,v,lag,stale=10):
    d=np.asarray(d);v=np.asarray(v,float);x=np.full(N,np.nan);i=d-D0+lag;g=(i>=0)&(i<N);x[i[g]]=v[g]
    f=np.where(np.isfinite(x),np.arange(N),-10**6);f=np.maximum.accumulate(f);o[n]=np.where(np.arange(N)-f<=stale,x[np.maximum(f,0)],np.nan)
# sky, computed (Meeus, short form); known forever in advance
j=day+2440587.5+.5-2451545.0;c=j/36525;rad=np.pi/180
D=(297.8502+445267.1115*c)*rad;Mm=(134.9634+477198.8676*c)*rad;M=(357.5291+35999.0503*c)*rad;L=(280.4665+36000.7698*c)*rad
el=D+rad*(6.289*np.sin(Mm)-2.1*np.sin(M)+1.274*np.sin(2*D-Mm)+.658*np.sin(2*D))
o['full_moon']=-np.cos(el);o['moon_growing']=np.sin(el);o['moon_near']=np.cos(Mm);o['tide']=np.abs(np.cos(el))*(1+.3*np.cos(Mm))
o['day_length_north']=np.sin(L);
for n,p,e in(('mercury_cycle',115.88,2451545-2451545+-12.),('venus_cycle',583.92,-120.),('mars_cycle',779.94,150.),('jupiter_cycle',398.88,-30.)): o[n]=np.cos(2*np.pi*(j-e)/p)
dn=lambda s:int((np.datetime64(f'{s[:4]}-{s[4:6]}-{s[6:8]}')-np.datetime64('1970-01-01')).astype(int))
for name,s in(('newyork','USW00094728'),('chicago','USW00094846'),('sanfrancisco','USW00023234'),('anchorage','USW00026451'),('germany','GME00111445'),('sydney','ASN00066037')):
    v={}
    for r in csv.reader(open(f'raw/{s}.csv')):
        if len(r)>5 and r[1]>='1988' and r[2] in('TMAX','TMIN','PRCP') and not r[5]: v.setdefault(r[2],{})[dn(r[1])]=float(r[3])/10
    a={d:(x+v['TMIN'][d])/2 for d,x in v['TMAX'].items() if d in v['TMIN']};k=np.array(sorted(a));t=np.array([a[q] for q in k])
    # unusual warmth: against the same time of year in earlier years only
    y=(k-D0)//365.25;w=np.full(len(k),np.nan);ph=(k%365.25)
    for i in np.where(k>=D0+365*3)[0]:
        lo=np.searchsorted(k,k[i]-365*12);q=np.arange(lo,np.searchsorted(k,k[i]-300));m=np.abs((ph[q]-ph[i]+182.6)%365.25-182.6)<=8
        if m.sum()>=30:w[i]=t[i]-t[q[m]].mean()
    g=np.isfinite(w);put('warmth_'+name,k[g],w[g],3);p=v['PRCP'];k=np.array(sorted(p));put('rain_'+name,k,np.log1p([p[q] for q in k]),3)
if os.path.exists('raw/weird.json.gz'):
    for n,r in json.load(gzip.open('raw/weird.json.gz')).items():
        if n.startswith(('heat_','rain_')) or not r: continue
        r=np.array(r,float);v=r[:,1];
        if n.startswith(('wiki','river')) or n in('sunspots','solar_radio','magnetic_storms','earthquakes'): v=np.log1p(v)
        put(n,r[:,0].astype(int),v,{'length_of_day':30,'co2':7,'sunspots':3}.get(n,2),20)
names=list(o);X=np.stack([o[n] for n in names],1);print(len(names),names);print('share of days 2005-26',np.isfinite(X[day>=12784]).mean(0).round(2))
for p in('msealed','mdata'):
    td=np.load(f'/home/user/hunt/{p}/funds.npz')['days'];np.savez_compressed(f'/home/user/hunt/{p}/t_weird.npz',days=td,v=X[td-D0],cols=names)
Y=X[18262-D0:].astype(np.float32)
for p,m in(('sealed',len(Y)),('data',19722-18262+1)): np.savez_compressed(f'/home/user/hunt/{p}/weird.npz',names=np.array(names),day0=18262,A=Y[:m])
