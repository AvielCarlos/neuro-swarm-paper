import sys; sys.path[:0]=['/home/user/hunt','/home/user/hunt/ideas','/home/user/hunt/teams/earnings']; import earnings_cheap_own as I, h, numpy as np
import sig
G=lambda s:np.mean([np.nan_to_num(w)*h.on for w in s.values()],0)
g=G(I.settings()); print('same as scored',np.abs(g-G(sig.cheap_own())).max())
a=max(h.A0,int(np.argmax(np.abs(g).sum(1)>0))); b=h.A1
def rep(n,W,a=a): x=h.pnl(W)[a:b]; print(n,'sharpe %.2f t %.2f'%(h.sh(x),h.tt(x)),h.years(h.pnl(W),a,b)); return x
rep('real',g)
def book(f): 
    U,s=I.signals(f); return G({(L,k):h.every(h.xs(s[L],U,.33),k) for L in(180,365) for k in(7,28)})
F=h.extra('fund')[:,:,0]
for d in(7,30): rep(f'fees {d} more days late',book(sig.back(F,d)))
rep('price only: fees flat at 10000 on same days',book(np.where(np.isfinite(F)&(F>0),1e4,np.nan)))
rng=np.random.default_rng(0); U=I.universe(); cols=np.where((np.isfinite(F)&U).any(0))[0]; o=[]
for _ in range(20):
    f=F.copy(); m=F[:,rng.permutation(cols)]; f[:,cols]=np.where(np.isfinite(F[:,cols]),m,np.nan); o.append(h.sh(h.pnl(book(f))[a:b]))
print('fees handed to wrong coins x20: mean %.2f best %.2f'%(np.mean(o),max(o)))
o=[h.sh(h.pnl(g*rng.permutation(np.arange(h.N)%2)[None])[a:b]) for _ in range(20)]; print('random half of coins: positive',sum(v>0 for v in o),'of 20')
c=(g*h.fwd-g*h.ff)[a:b].sum(0); i=np.argsort(-c); print('best',[(h.S[j],round(c[j],3)) for j in i[:10]]); print('worst',[(h.S[j],round(c[j],3)) for j in i[::-1][:6]])
rep('long side',np.maximum(g,0)); rep('short side',np.minimum(g,0)); print('coins held',np.median((g!=0).sum(1)[a:b]))
x=h.pnl(g)[a:b]; nm,K=h.known(); K=K[a:b]; print({n:round(float(np.corrcoef(x,K[:,i])[0,1]),2) for i,n in enumerate(nm) if K[:,i].std()>0},'mkt',round(float(np.corrcoef(x,h.mkt[a:b])[0,1]),2))
