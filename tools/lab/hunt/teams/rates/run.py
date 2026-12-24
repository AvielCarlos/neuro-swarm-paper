import sys; sys.path.insert(0,'/home/user/hunt/teams/rates'); from ideas_r import *
NM={"curve":"Short Treasuries sized up against long ones","auction":"Treasury auction cycle: short before mid-month sales, long after","late":"Stock moves reach credit late (credit net of stocks and Treasuries)"}
for k in ("curve","auction","late"): h.score(NM[k],globals()[k](),"rates")
