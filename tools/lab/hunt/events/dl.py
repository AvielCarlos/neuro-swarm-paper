import pickle,os,io,zipfile,numpy as np,urllib3,time,sys
from concurrent.futures import ThreadPoolExecutor
P,K=pickle.load(open('keys.pkl','rb'))
H=urllib3.ProxyManager(os.environ['HTTPS_PROXY'],maxsize=26,ca_certs=os.path.expanduser('~/.ccr/ca-bundle.crt')) if os.environ.get('HTTPS_PROXY') else urllib3.PoolManager(maxsize=26)
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision/data/spot/monthly/klines/"
def get(a):
    x,m=a
    for k in range(8):
        try:
            r=H.request('GET',f"{B}{x}/1d/{x}-1d-{m}.zip",timeout=30)
            if r.status==200:
                z=zipfile.ZipFile(io.BytesIO(r.data));L=z.read(z.namelist()[0]).decode().split('\n');o=[]
                for q in L:
                    c=q.split(',')
                    if len(c)<11 or not c[0].isdigit(): continue
                    t=int(c[0]);t=t//1000 if t>10**14 else t
                    o.append((t//86400000,float(c[4]),float(c[5]),float(c[7]),float(c[8]),float(c[9])))
                return o
        except Exception as e: pass
        time.sleep(.5*2**k)
    raise RuntimeError(a)
n=0;t0=time.time()
with ThreadPoolExecutor(24) as ex:
    for x in sorted(P):
        f=f'raw/{x}.npy'
        if os.path.exists(f) or not K[x]: continue
        try: r=[q for m in ex.map(get,[(x,m) for m in K[x]]) for q in m]
        except RuntimeError as e: print('FAIL',e,flush=True);continue
        np.save('raw/tmp.npy',np.array(r));os.replace('raw/tmp.npy',f)
        n+=len(K[x])
        if n%50<len(K[x])%50: print(n,round(time.time()-t0),flush=True)
print('DONE')
