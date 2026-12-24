import sys;sys.path[:0]=['/home/user/hunt','/home/user/hunt/teams/weird']
import lib,json
k,f=sys.argv[1:3]
if k=='crypto':import h
else:import hm as h
h.score(lib.NAME[f],lib.settings(k,f),'weird','settings fixed before any result was seen; code in teams/weird/lib.py')
