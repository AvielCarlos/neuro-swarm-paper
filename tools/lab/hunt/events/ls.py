import urllib.request,re,json,urllib.parse
B="https://s3-ap-northeast-1.amazonaws.com/data.binance.vision"
def pre(p):
    out=[];m=''
    while 1:
        x=urllib.request.urlopen(f"{B}?delimiter=/&prefix={p}"+(f"&marker={urllib.parse.quote(m)}" if m else ''),timeout=60).read().decode()
        c=re.findall(r'<CommonPrefixes><Prefix>([^<]+)',x);out+=c
        if '<IsTruncated>true' not in x:break
        m=re.search(r'<NextMarker>([^<]+)',x).group(1)
    return [q.split('/')[-2] for q in out]
o={k:pre(f"data/{k}/monthly/klines/") for k in('spot','futures/um','futures/cm')}
json.dump(o,open('syms.json','w'));print({k:(len(v),v[:5]) for k,v in o.items()})
