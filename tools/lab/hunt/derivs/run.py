from sig import *
for k in NAMES: h.score(NAMES[k],globals()[k](),"derivs")
