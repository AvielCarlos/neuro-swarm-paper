"""raw hourly -> x_sessions (days, coins, 8): log return in Asia 00-08 UTC, Europe 08-US open, US stock hours (New York 9-16, clock-change aware), late (US close-24); then dollar volume of the same 4"""
import sys; sys.path.insert(0,'/home/user/hunt'); import h, numpy as np, os, datetime as dt
from zoneinfo import ZoneInfo
D="/home/user/hunt/teams/calendar/raw/"; f=sorted(x for x in os.listdir(D) if x.endswith("USDT.npz")); NY=ZoneInfo("America/New_York")
d0=18262; n=0
for x in f: z=np.load(D+x); n=max(n,int(z["day0"])+len(z["X"])-d0)
op=[9-int(dt.datetime(1970,1,1,15,tzinfo=dt.timezone.utc).__add__(dt.timedelta(days=d0+i)).astimezone(NY).utcoffset().total_seconds()/3600) for i in range(n)]
sess=np.zeros((n,24),int)
for i,o in enumerate(op): sess[i,8:o]=1; sess[i,o:o+7]=2; sess[i,o+7:]=3
A=np.full((n,len(f),8),np.nan,np.float32)
for j,x in enumerate(f):
    z=np.load(D+x); X=z["X"].astype(float); a=int(z["day0"])-d0
    if a<0: X=X[-a:]; a=0
    g=np.isfinite(X[:,:,1])&(X[:,:,0]>0); R=np.where(g,np.log(np.where(g,X[:,:,1],1)/np.where(g,X[:,:,0],1)),0); Q=np.where(g,X[:,:,2],0); s=sess[a:a+len(X)]; full=g.sum(1)>=20
    for k in range(4):
        A[a:a+len(X),j,k]=np.where(full,(R*(s==k)).sum(1),np.nan); A[a:a+len(X),j,4+k]=np.where(full,(Q*(s==k)).sum(1),np.nan)
h.save_extra("sessions",[x[:-4] for x in f],d0,A)
