import sys;ARG=sys.argv[:];sys.argv=['more.py','none'];from more import *
import gzip
TK=dict(x.split(':') for x in '''sei:SEI aave:AAVE sky:SKY sonic:S woofi:WOO solv-protocol:SOLV navi-protocol:NAVX xai-bridge:XAI meteora:MET layerzero:ZRO ronin-bridge:RONIN goldfinch:GFI solayer:LAYER zora-protocol:ZORA ethena:ENA celestia:TIA uniswap:UNI ether.fi:ETHFI sosovalue:SOSO metis:METIS curve-finance:CRV drift:DRIFT gmx:GMX basic-attention:BAT thorchain-dex:RUNE carv:CARV api3:API3 balancer:BAL bittensor:TAO big-time:BIGTIME compound-finance:COMP pudgy-penguins:PENGU flowswap:FLOW berachain:BERA ondo-finance:ONDO golem-network:GLM maverick-protocol:MAV safe:SAFE worldcoin:WLD justlend:JST sui-foundation:SUI movement:MOVE yearn:YFI rarible:RARE avalanche:AVAX lido:LDO dydx:DYDX babylon-protocol:BABY near-protocol:NEAR blur:BLUR across:ACX centrifuge:CFG maple-finance:SYRUP abracadabra:SPELL initia:INIT hashflow:HFT morpho:MORPHO sushi:SUSHI hyperliquid:HYPE data-network:IP the-graph:GRT cowswap:COW venice:VVV immutablex:IMX pendle:PENDLE forta:FORT polygon-bridge:POL memecoin:MEME apecoin:APE redstone-finance:RED renzo:REZ orderly:ORDER grass:GRASS chainlink:LINK jito:JTO kamino:KMNO ens:ENS starknet-bridge:STRK official-trump:TRUMP monad:MON mantle-bridge:MNT internet-computer:ICP swell:SWELL lighter:LIT moca-network:MOCA virtuals-protocol:VIRTUAL altlayer:ALT tezos:XTZ cyberconnect:CYBER stepn:GMT ankr:ANKR melania-meme:MELANIA zetachain:ZETA mantra-dao:OM aethir:ATH bouncebit:BB pump:PUMP magic-eden:ME osmosis-dex:OSMO frax-finance:FXS dymension:DYM celo:CELO portal:W injective-orderbook:INJ moonbeam:GLMR axelar-network:AXL dodo:DODOX venus:XVS sign:SIGN sanctum:CLOUD perpetual-protocol:PERP layer3:L3 eigencloud:EIGEN mode-bridge:MODE filecoin:FIL uxlink:UXLINK pyth:PYTH walrus-protocol:WAL cetus:CETUS stakestone:STO flare:FLR hedera:HBAR lista-dao:LISTA arbitrum-foundation:ARB spark:SPK raydium:RAYSOL aptos:APT aster:ASTER plasma:XPL sun:SUN zksync-era:ZK jupiter:JUP arkham:ARKM axie-infinity:AXS kaito:KAITO stargate-finance:STG saga:SAGA beam:BEAMX superfarm:SUPER resolv:RESOLV manta-pacific:MANTA polyhedra-network:ZKJ vana:VANA tensor:TNSR usual:USUAL ton:TON humanity:H synthetix:SNX optimism-foundation:OP blast-l2:BLAST merit-circle:BEAMX echelon-prime:PRIME stella:ALPHA liquity:LQTY'''.split())
U=json.loads(gzip.open('/tmp/bn/unlocks.json.gz').read());cum=np.full((T+61,N),np.nan);cl=np.zeros((T+61,N));got=0
for k,t in TK.items():
    s_=t+'USDT'
    if k not in U or s_ not in S: continue
    j=S.index(s_);tot=np.zeros(T+61)
    for q in U[k]['series']:
        d=np.array(q['d'],float)
        if len(d)<2: continue
        i=(d[:,0]//86400).astype(int)-d0;tot+=np.interp(np.arange(T+61),i,d[:,1],left=0)
    if tot.max()<=0: continue
    cum[:,j]=np.where(tot>0,tot,np.nan);got+=1
    for e in U[k]['meta'].get('events') or []:
        if e.get('unlockType')=='cliff' and e.get('kind')=='scheduled':
            i=int(float(e['timestamp'])//86400)-d0
            if 1<=i<T+61: cl[i,j]+=sum(e['noOfTokens'])/max(tot[i-1],tot[i]*.05,1)
print('coins with schedules',got,'cliffs >=1% while trading',[(y,int(((cl[:T]>=.01)&on)[ti(f'{y}-01-01'):min(ti(f'{y+1}-01-01'),T-1)].sum())) for y in range(2020,2027)])
ok_=on&(age>=30)&(rank<300);hedge=np.where((rank<30)&(age>365),1.,0);hedge/=np.maximum(hedge.sum(1,keepdims=True),1)
def event(pre,post,th,cap=.1,side=-1):   # position held from pre days before the unlock to post days after
    W=np.zeros((T,N))
    for i,j in zip(*np.where(cl>=th)): W[max(0,i-pre):min(T,max(0,i+post)),j]=1
    W=W*ok_;n=W.sum(1,keepdims=True);W=side*W*np.minimum(cap,.5/np.maximum(n,1));return W-W.sum(1,keepdims=True)*hedge
judge('Token unlocks: short before big releases',{f'{a}d before to {b}d after, >={int(100*h)}%':P_(event(a,b,h)) for a,b in((30,0),(14,0),(7,0),(14,7),(7,14)) for h in(.01,.03)})
judge('Token unlocks: buy the relief afterwards',{f'day 1 to {b}, >={int(100*h)}%':P_(event(-1,b,h,side=1)) for b in(7,14,30) for h in(.01,.03)})
inf=lambda n:np.where(cum[:T]>0,np.log(cum[n:n+T]/cum[:T]),np.nan)     # published growth in supply over the next n days
q=(rank<300)&(age>=62)&np.isfinite(cum[:T]);print('covered coins',q.sum(1)[::300])
judge('Dilution: short coins whose supply grows fastest',{f'next {n}d hold{h}':P_(every(xs(-inf(n),q),h)) for n in(7,30,60) for h in(7,21)})
# how prices move around the event, market removed
rel=l-mk[:,None]
for nm,a,b in(('2020-23',A0,A1),('2024-26',A1,A2)):
    E=[(i,j) for i,j in zip(*np.where(cl[:T]>=.01)) if a<=i<b-15 and i>31 and ok_[i-30,j] and ok_[i,j]]
    if E: print(nm,len(E),'events; average move vs market: 30d before %.1f%%, 7d before %.1f%%, 14d after %.1f%%'%tuple(100*np.mean([rel[i+x:i+y,j].sum() for i,j in E]) for x,y in((-30,0),(-7,0),(1,15))))
if len(ARG)>1:   # attack the dilution idea
    print('\n=== ATTACK: average of all 6 settings'); G=np.mean([every(xs(-inf(n),q),h) for n in(7,30,60) for h in(7,21)],0);np.save('/tmp/bn/W_dil.npy',G)
    r0=pnl(G);r1_=pnl(G,.002,1);print('base',stat(r0,A1,A2));print('late+2x fees',stat(r1_,A1,A2));print('2022-23 only',stat(r0,ti('2022-01-01'),A1))
    p,f,c=pnl(G,parts=True);y=(A2-A1)/365;print('exam per year: price %.1f funding %.1f fees %.1f'%tuple(100*x[A1:A2].sum()/y for x in(p,f,c)))
    con=(G*fwd-G*ff)[A1:A2].sum(0);o=np.argsort(-con);print('best',[(S[j],round(100*con[j],1)) for j in o[:6]])
    for n in(5,10): w_=G.copy();w_[:,o[:n]]=0;print('without',n,'best coins',stat(pnl(w_),A1,A2))
    for nm,sg in(('long leg',1),('short leg',-1)): h_=np.where(G*sg>0,G,0);h_=h_-h_.sum(1,keepdims=True)*hedge;print(nm,'hedged',stat(pnl(h_),A1,A2))
    rng=np.random.default_rng(1);print('random halves',np.round(sorted(sh(pnl(G*(rng.random(N)<.5)),A1,A2) for _ in range(20)),2))
    sig=-inf(30);cov=np.where(np.isfinite(cum[:T]).any(0))[0];tw=[]
    for i in range(40):
        s2=np.full((T,N),np.nan);s2[:,cov]=sig[:,rng.permutation(cov)];s2=np.where(q&~np.isfinite(s2),0,s2);tw.append(sh(pnl(every(xs(s2,q),7),0),A1,A2))
    print('coins shuffled, no fees: mean %.2f sd %.2f max %.2f | real %.2f'%(np.mean(tw),np.std(tw),max(tw),sh(pnl(every(xs(sig,q),7),0),A1,A2)))
    rows=xs(-np.where(np.isfinite(cum[:T]),np.minimum(age,2000),np.nan).astype(float)*-1,q);print('is it only young coins? long old, short young:',stat(pnl(every(rows,7)),A1,A2),'corr',round(np.corrcoef(pnl(every(rows,7))[A1:A2],r0[A1:A2])[0,1],2))
    vol_=stat(pnl(every(xs(lv_:=np.log(v30+1),q),7)),A1,A2);print('is it only size? long big, short small:',vol_)
    k0=np.load('/tmp/bn/r_Coin_vs_coin_momentum_whole_market.npy');print('corr with momentum',round(np.corrcoef(k0[A1:A2],r0[A1:A2])[0,1],2))
