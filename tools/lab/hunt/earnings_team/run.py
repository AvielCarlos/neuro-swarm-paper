import sys; sys.path.insert(0,'/home/user/hunt/teams/earnings'); from sig import *
NM=dict(fee_growth="Fees growing faster than price explains",cheap_own="Cheap against own past price-to-fees, recent return taken out",use_vs_spec="Real fees large next to speculative trading, recent return taken out",tvl_growth="Value locked growing beyond what the coin's price explains",fee_timer="Total fee growth beyond price as market timer")
for k,f in IDEAS.items(): h.score(NM[k],f(),'earnings')
