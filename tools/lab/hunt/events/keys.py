import json,re,pickle,sys,urllib.request,urllib.parse
from concurrent.futures import ThreadPoolExecutor
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
s=json.load(open('syms.json'))
strip=lambda b:re.sub(r'^(1000000|10000|1000|1M)(?=[A-Z])','',b)
Q=['USDT','BTC','ETH','BNB','BUSD','USDC','FDUSD','TUSD','TRY','EUR','BRL','GBP','AUD','RUB','UAH','NGN','ZAR','IDRT','BIDR','PLN','RON','ARS','JPY','MXN','CZK','COP','BKRW','DAI','VAI','PAX','USDS','DOGE','DOT','TRX','XRP','USD1','AEUR','EURI','KZT','BVND']
bases={strip(x[:-4]) for x in s['futures/um'] if x.endswith('USDT')}
def split(x):
    for q in sorted(Q,key=len,reverse=True):
        if x.endswith(q) and strip(x[:-len(q)]) in bases: return strip(x[:-len(q)]),q
P={x:split(x) for x in s["spot"] if x.isascii() and split(x)}
P['USDTTRY']=('USDT','TRY');P['USDTBRL']=('USDT','BRL')
def ls(x):
    for k in range(5):
        try:
            t=urllib.request.urlopen(f"{B}?prefix=data/spot/monthly/klines/{x}/1d/&max-keys=1000",timeout=30).read().decode();break
        except Exception as e:
            if k==4: raise
    return x,re.findall(r'-(\d{4}-\d\d)\.zip</Key>',t)
with ThreadPoolExecutor(24) as ex: K=dict(ex.map(ls,P))
pickle.dump((P,K),open('keys.pkl','wb'))
print(len(P),sum(len(v) for v in K.values()))
from collections import Counter
print(Counter(q for x,(b,q) in P.items() if K[x] and K[x][0]<'2024'))
print('files by quote',Counter({q:sum(len(K[x]) for x in P if P[x][1]==q) for q in Q}))
