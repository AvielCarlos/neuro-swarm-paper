import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np
T,N=h.T,h.N; D=lambda s:np.datetime64(s)
def nth(y,m,wd,n):   # n-th weekday (Mon=0) of a month, n=-1 last
    a=D(f"{y}-{m:02d}-01"); b=(a.astype('datetime64[M]')+1).astype('datetime64[D]'); q=np.arange(a,b); q=q[(q.astype(int)+3)%7==wd]; return q[n-1 if n>0 else -1]
def easter(y):
    a=y%19;b=y//100;c=y%100;d=b//4;e=b%4;f=(b+8)//25;g=(b-f+1)//3;i=(19*a+b-d-g+15)%30;k=c//4;l=c%4;m=(32+2*e+2*k-i-l)%7;n=(a+11*i+22*m)//451
    p=(i+m-7*n+114); return D(f"{y}-{p//31:02d}-{p%31+1:02d}")
def nyse():
    o=[]
    for y in range(1993,2029):
        def fix(m,d,sat=True):
            q=D(f"{y}-{m:02d}-{d:02d}"); w=(int(q.astype(int))+3)%7
            if w==6: o.append(q+1)
            elif w==5: o.extend([q-1] if sat else [])
            else: o.append(q)
        fix(1,1,False); o.append(nth(y,2,0,3)); o.append(easter(y)-2); o.append(nth(y,5,0,-1)); fix(7,4); o.append(nth(y,9,0,1)); o.append(nth(y,11,3,4)); fix(12,25)
        if y>=1998: o.append(nth(y,1,0,3))
        if y>=2022: fix(6,19)
    return np.array(sorted(o))
HOL=nyse()
off=lambda d,n:np.busday_offset(d,n,roll='forward',holidays=HOL)
D2=off(h.date,2)                      # the day whose return a weight set today earns first (planned, no future rows)
_m=D2.astype('datetime64[M]'); M0=_m.astype('datetime64[D]'); M1=(_m+1).astype('datetime64[D]')
FS=np.busday_count(M0,D2,holidays=HOL)+1      # 1 = first trading day of month
FE=np.busday_count(D2,M1,holidays=HOL)        # 1 = last trading day of month
PREHOL=(np.busday_count(D2,off(D2,1))>1)      # a weekday market holiday lies between that day and the next
VT=np.minimum(.10/(np.nan_to_num(h.VOLA,nan=9)*252**.5),1.5)*np.isfinite(h.VOLA)
def book(s,z):
    W=np.zeros((T,N)); W[:,h.IX[s]]=np.nan_to_num(z)*VT[:,h.IX[s]]; return W
# scheduled FOMC announcement days, as announced beforehand (typed from memory; Fed site not reachable here)
_F={2005:"0202 0322 0503 0630 0809 0920 1101 1213",2006:"0131 0328 0510 0629 0808 0920 1025 1212",2007:"0131 0321 0509 0628 0807 0918 1031 1211",2008:"0130 0318 0430 0625 0805 0916 1029 1216",
2009:"0128 0318 0429 0624 0812 0923 1104 1216",2010:"0127 0316 0428 0623 0810 0921 1103 1214",2011:"0126 0315 0427 0622 0809 0921 1102 1213",2012:"0125 0313 0425 0620 0801 0913 1024 1212",
2013:"0130 0320 0501 0619 0731 0918 1030 1218",2014:"0129 0319 0430 0618 0730 0917 1029 1217",2015:"0128 0318 0429 0617 0729 0917 1028 1216",2016:"0127 0316 0427 0615 0727 0921 1102 1214",
2017:"0201 0315 0503 0614 0726 0920 1101 1213",2018:"0131 0321 0502 0613 0801 0926 1108 1219",2019:"0130 0320 0501 0619 0731 0918 1030 1211",2020:"0129 0318 0429 0610 0729 0916 1105 1216",
2021:"0127 0317 0428 0616 0728 0922 1103 1215",2022:"0126 0316 0504 0615 0727 0921 1102 1214",2023:"0201 0322 0503 0614 0726 0920 1101 1213",2024:"0131 0320 0501 0612 0731 0918 1107 1218",
2025:"0129 0319 0507 0618 0730 0917 1029 1210",2026:"0128 0318 0429 0617 0729 0916 1028 1209"}
FED=np.array([D(f"{y}-{s[:2]}-{s[2:]}") for y,v in _F.items() for s in v.split()])

def dates():
    tom=(FE==1)|(FS<=3); wide=(FE<=4)|(FS<=3)
    small=lambda z:(book("IWM",z)+book("EFA",z)+book("EEM",z))/3
    return {"month turn -1..+3, US":book("SPY",tom),"month turn -1..+3, small, foreign, emerging":small(tom),"month turn -4..+3, US":book("SPY",wide),
            "month turn -4..+3, small, foreign, emerging":small(wide),"day before market holidays, US large and small":(book("SPY",PREHOL)+book("IWM",PREHOL))/2,"scheduled Fed day, US":book("SPY",np.isin(D2,FED))}
def rebal():
    out={}; lp=np.cumsum(np.log1p(h.x),0)
    for st,bo in (("SPY","IEF"),("SPY","TLT")):
        a,b=h.IX[st],h.IX[bo]; g=lp[:,a]-lp[:,b]; v=np.sqrt(h.roll((h.x[:,a]-h.x[:,b])**2,60))
        mo=h.date.astype('datetime64[M]'); last=np.searchsorted(mo,mo)-1    # last row of the previous month
        for K in (4,6):
            z=np.zeros(T); key=None; cur=0.
            for t in range(300,T):
                if FE[t]<=K:
                    if key!=_m[t]:
                        key=_m[t]; n=t-last[t]; s=(g[t]-g[last[t]])/(v[t]*n**.5+1e-9); cur=-float(np.clip(np.nan_to_num(s),-1,1))
                    z[t]=cur
            z*=(h.age[:,b]>60); out[f"{st} against {bo}, last {K} days"]=book(st,z)-book(bo,z)
    return out
def vrp():
    ix=h.table("index",True); c=h.columns("index"); sp=np.log(ix[:,c.index("^GSPC")]); vix=ix[:,c.index("^VIX")]/100
    q=np.r_[0,np.diff(sp)]**2; rv=h.roll(q,21)*252; out={}
    for nm,s in (("difference",vix**2-rv),("ratio",np.log(vix**2/rv))):
        z=np.full(T,np.nan)
        for t in range(1300,T):
            w=s[max(0,t-2519):t+1]; w=w[np.isfinite(w)]; z[t]=2*np.mean(w<=s[t])-1
        z*=(h.age[:,h.IX["IEF"]]>60)
        for k in (21,63): out[f"{nm}, held {k} days"]=h.hold(book("SPY",z)-book("IEF",z),k)
    return out
GR={"countries":"EWA EWC EWD EWG EWH EWI EWJ EWK EWL EWM EWN EWO EWP EWQ EWS EWU EWW EWY EWT EWZ EZA FXI EPI ECH TUR THD EIS EPU NORW VNM EIDO EPOL EIRL ENZL EPHE ARGT GREK EDEN EFNL QAT UAE KSA".split(),
    "sectors":"XLB XLE XLF XLI XLK XLP XLU XLV XLY XLRE".split(),"commodities":"GLD SLV USO DBA DBB DBC UNG UGA CORN WEAT SOYB CANE CPER PPLT PALL BNO".split()}
def same():
    lp=np.log(h.ffill(h.P)); y=h.date.astype('datetime64[M]').astype(int); u=np.unique(y); e=np.searchsorted(y,u,'right')-1
    R=np.full((u[-1]+1,N),np.nan); R[u[1:]]=lp[e[1:]]-lp[e[:-1]]
    out={}; tm=_m.astype(int); first=np.r_[True,tm[1:]!=tm[:-1]]
    for g,L in GR.items():
        el=np.zeros((T,N),bool); el[:,[h.IX[s] for s in L if s in h.IX]]=True
        for nm,mx in (("all years",20),("last 5 years",5)):
            sig=np.full((T,N),np.nan)
            for t in np.where(first)[0]:
                m=tm[t]; k=[m-12*j for j in range(1,mx+1) if m-12*j>=u[1]]
                if len(k)<5: continue
                w=R[k]; al=R[[i for j in k for i in range(j-j%12,j-j%12+12) if u[1]<=i<min(len(R),m-m%12)]]
                ok=np.isfinite(w).sum(0)>=5; sig[t]=np.where(ok,np.nanmean(w,0)-np.nanmean(al,0),np.nan)
            W=h.scale(h.xs(sig,el)[np.maximum.accumulate(np.where(first,np.arange(T),0))]); 
            out[f"{g}, {nm}"]=W[np.maximum.accumulate(np.where(first,np.arange(T),0))]
    return out
