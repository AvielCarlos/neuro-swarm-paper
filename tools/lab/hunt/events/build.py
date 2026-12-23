import sys;sys.path.insert(0,'/home/user/hunt')
import pickle,os,re,json,numpy as np,h
P,K=pickle.load(open('keys.pkl','rb'))
strip=lambda b:re.sub(r'^(1000000|10000|1000|1M)(?=[A-Z])','',b)
um=[x for x in json.load(open('syms.json'))['futures/um'] if x.endswith('USDT') and x.isascii()]
by={}
for i,s in enumerate(um): by.setdefault(strip(s[:-4]),[]).append(i)
Q=['USDT','BTC','ETH','BNB','BUSD','USDC','FDUSD','TUSD','PAX','DAI','TRY','EUR','BRL','GBP','AUD','RUB','UAH','NGN','ZAR','IDRT','BIDR','BKRW','PLN','RON','ARS','JPY','MXN','TRX','XRP','DOGE','USD1','USDS']
last=max(m for v in K.values() for m in v)
end=int((np.datetime64(last)+1).astype('datetime64[D]').astype(int))-1
n=end-h.d0+1; A=np.zeros((n,len(um),len(Q)),np.float32)
bad=0;gap=0
for x,(b,q) in P.items():
    f=f'raw/{x}.npy'
    if q not in Q or b not in by or not os.path.exists(f): continue
    r=np.load(f); 
    if not len(r): continue
    d=r[:,0].astype(int)-h.d0; g=(d>=0)&(d<n)
    for i in by[b]: A[d[g],i,Q.index(q)]=r[g,2]
np.save('quotes.npy',np.array(Q))
h.save_extra('ev_quotevol',um,h.d0,A.reshape(n,len(um),len(Q)))
print('saved',A.shape[1:], 'covers past 2023:',end>19722)
