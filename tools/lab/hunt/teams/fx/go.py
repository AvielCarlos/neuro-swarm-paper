from lib import *
for n,f in (('Currency carry, sized to volatility, with and without crash guard',carry),('Dollar carry: all currencies long or short by the average rate gap',dollar),('Currencies whose rate gap is rising against those falling',change),('Currency carry plus long-run value, equal ranks',carryvalue)):
    W=f(); assert 4<=len(W)<=8 and all(np.isfinite(w).all() for w in W.values()); h.score(n,W,'fx')
