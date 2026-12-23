from sig import *
# listing wave = the crypto version of "many IPOs mark hot markets"
fp=h.on&(h.age==1); fp[0]=False
seen=np.cumsum(act,0); fs=(act&(seen==1)); fs[:30]=False; fs=fs&h.on[:,:,None]
def rate(x,base,n): return h.roll(x*1.,n)*n/np.maximum(np.vstack([np.full((n,1),np.nan),base[:-n,None]])[:,0],20)
cnt=h.on.sum(1)*1.; pc=(act&h.on[:,:,None]).sum((1,2))*1.
def z(x,L=365):
    m=h.nroll(x[:,None],L,120)[:,0]; s=np.sqrt(np.maximum(h.nroll(((x-m)**2)[:,None],L,60)[:,0],1e-12))
    return np.clip((x-m)/s,-1,1)
S={}
for n in (30,60):
    S[f'new perpetuals {n}d']=h.every(h.timer(-z(rate(fp.sum(1),cnt,n))),7)
    S[f'new spot pairs {n}d']=h.every(h.timer(-z(rate(fs.sum((1,2)),pc,n))),7)
if len(sys.argv)<2:
    for k,w in S.items(): print(k,h.date[np.argmax(abs(w).sum(1)>0)],'gross',abs(w[250:]).sum(1).mean().round(2),'sign flips',int((np.diff(np.sign(w[250:].sum(1)))!=0).sum()))
    # who are the extra-pair coins? no returns looked at
    e=events('start'); hit=(np.nan_to_num(h.roll(e*1.,60))>0)&h.on&(h.rank<200)&(h.age>=60); o=h.on&(h.rank<200)&(h.age>=60)&~hit
    for nm,x in (('perp age',h.age),('spot age since 2020',np.cumsum(act.any(2),0)),('rank',h.rank),('30d vol',h.VOL),('90d past return',h.roll(h.l,90)*90)): print(nm,'hit',np.nanmedian(x[hit]).round(3),'others',np.nanmedian(x[o]).round(3))
    print('avg coins short per day',hit[200:].sum(1).mean())
else: h.score('Listing wave: short the market when unusually many perpetuals and pairs are added, long when few',S,'events')
