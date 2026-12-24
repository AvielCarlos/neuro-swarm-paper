import sys; sys.path.insert(0,'/home/user/hunt'); import hm as h, numpy as np
# fund -> [(contract code, size relative to the main contract)]; splits, minis and renamed contracts are added together
MAP={'SPY':[('138741',1),('13874A',.2)],'QQQ':[('209741',1),('209742',.2)],'IWM':[('239742',1),('23977A',1)],'MDY':[('33874A',1)],'EFA':[('244041',1)],'EEM':[('244042',1)],
'EWJ':[('240741',1),('240743',1)],'IEI':[('044601',1)],'IEF':[('043602',1)],'TLT':[('020601',1)],
'FX_EUR':[('099741',1)],'FX_JPY':[('097741',1)],'FX_GBP':[('096742',1)],'FX_CHF':[('092741',1)],'FX_CAD':[('090741',1)],'FX_AUD':[('232741',1)],'FX_NZD':[('112741',1)],'FX_MXN':[('095741',1)],
'GLD':[('088691',1)],'SLV':[('084691',1)],'PPLT':[('076651',1)],'PALL':[('075651',1)],'CPER':[('085692',1)],'USO':[('067651',1)],'UNG':[('023651',1)],'UGA':[('111652',1),('111659',1)],
'CORN':[('002602',1)],'WEAT':[('001602',1)],'SOYB':[('005602',1)],'CANE':[('080732',1)]}
HARD=[s for s in MAP if s not in 'SPY QQQ IWM MDY EFA EEM EWJ IEI IEF TLT'.split()]   # commodities and currencies
def positions():
    """(T,N,3) speculators, commercials, small traders: net / open interest"""
    c={q.split('|')[0]:i for i,q in enumerate(h.columns('cot'))}; C=h.table('cot'); Q=np.full((h.T,h.N,3),np.nan)
    # CFTC published nothing during these stops: the numbers of the stop came out weeks late, so freeze the last one known
    for a,b in (("2013-10-04","2013-11-08"),("2018-12-24","2019-03-08"),("2023-02-03","2023-03-17"),("2025-10-03","2026-01-02")):
        i,j=h.ti(a),h.ti(b)
        if i<h.T and i>0: C[i:j]=C[i-1]
    for s,l in MAP.items():
        n=np.zeros((h.T,3)); o=np.zeros(h.T)
        for k,m in l:
            z=C[:,c[k]]; g=np.isfinite(z).all(1); n+=np.where(g[:,None],z[:,:3]*z[:,3:]*m,0); o+=np.where(g,z[:,3]*m,0)
        Q[:,h.IX[s]]=np.where(o[:,None]>0,n/np.maximum(o,1)[:,None],np.nan)
    return Q
def lastk(a,k=10):   # carry over holes of up to k days
    f=h.ffill(a); i=np.where(np.isfinite(a),np.arange(h.T)[:,None],-10**6); i=np.maximum.accumulate(i,0); return np.where(np.arange(h.T)[:,None]-i<=k,f,np.nan)
def sd(a,n): m=h.nroll(a,n,n*.7); return np.sqrt(np.maximum(h.nroll(a*a,n,n*.7)-m*m,1e-8))
def book(sig,names,k):
    """equal-risk ranks: best high, worst low, summing to zero in risk units; held k days, sized to 8% swings"""
    el=np.zeros(h.N,bool); el[[h.IX[s] for s in names]]=1; g=el&np.isfinite(sig)&np.isfinite(h.VOLA)&(h.age>60); n=g.sum(1,keepdims=True)
    p=np.argsort(np.argsort(np.where(g,sig,np.inf),1,kind='stable'),1); w=np.where(g&(n>=8),(p-(n-1)/2)/np.maximum(n,1)/np.nan_to_num(h.VOLA,nan=1.),0)
    return h.scale(h.hold(w/np.maximum(np.abs(w).sum(1,keepdims=True),1e-9),k))
