from lib import *
N={"levels":"Bounce at earlier highs and lows (support and resistance)","volprice":"Price levels where a lot of money traded (volume at price)","residmom":"Momentum of what the group does not explain, sectors and countries","longrev":"Countries that lagged for years catch up","lowbeta":"Calm sectors and countries over jumpy ones, equal market risk"}
for f in (levels,volprice,residmom,longrev,lowbeta): h.score(N[f.__name__],f(),"stocks","settings fixed before any result was seen; code in teams/stocks/lib.py")
