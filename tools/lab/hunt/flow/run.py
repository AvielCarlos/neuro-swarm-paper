import sys
from sig import *
def go(q,out=False):
    if out: q={k:less(v,ret(int(''.join(c for c in k.split('d top')[0] if c.isdigit()))),np.isfinite(v)) for k,v in q.items()}
    return {k:h.every(h.xs(v,np.isfinite(v)),7) for k,v in q.items()}
if __name__=='__main__':
    for w in sys.argv[1:]:
        if w=='A':h.score('Fade impatient buyers: heavy taker buying that did not lift the price',go(A()),'flow')
        if w=='B':h.score('Spot-led buying over perpetual-led buying (taker flow, return out)',go(B(),True),'flow')
        if w=='C':h.score('Follow big-ticket days: gains made on days of unusually large trades',go(C(),True),'flow')
        if w=='D':h.score('Short sudden-jump gains (hourly good minus bad volatility)',go(D()),'flow')
