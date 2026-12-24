import h, re, numpy as np
np.seterr(all="ignore"); T, N, nan = h.T, h.N, np.nan
NAME = "Slowly learned votes: every idea starts equal, past losers fade out, signs never flip"; TEAM = "mixes"
WHY = "Weekend and Asian-hours gamblers, chasers of wild coins and holders demanding pay for illiquid coins repeat their habits for years, so an idea that has paid keeps paying a while. Many small bets on such habits cancel each other's noise; one alone is too weak."
MARKET = "any"
LIVE = "Binance's free keyless archive (futures and spot daily and hourly candles, premium index, open interest, funding), next morning; project fees and value locked from DefiLlama's free keyless API, one day late"
# 33 members: the per-coin ideas in the ledger and idea log, with the sign reasoned beforehand, losers included. Left out: anything close to a running rule,
# 'Follow buyers in a hurry' (its sign came from results), and three small ones not rebuilt: linked coins, pairs that snap back, coins losing popularity.
# Where the log does not state a direction (open interest, hot money, US against Asian hours) the sign is this team's own reasoning.
EL = h.on & (h.rank < 100) & (h.age >= 60); NC = 100
_o = np.argsort(~EL, 1, kind="stable")[:, :NC]; _g = np.take_along_axis(EL, _o, 1)          # the day's eligible coins, packed in 100 columns
pack = lambda x: np.take_along_axis(x, _o, 1)
def unpack(p, fill=nan):
    x = np.full((T, N), fill); np.put_along_axis(x, _o, np.where(_g, p, fill), 1); return x
def rk(p):
    """packed: rank -0.5..0.5, ties share the middle, fewer than 10 coins = none"""
    g = _g & np.isfinite(p); n = g.sum(1, keepdims=True); y = np.where(g, p, np.inf); f = lambda a: np.argsort(np.argsort(a, 1, kind="stable"), 1)
    return np.where(g & (n >= 10), ((f(y) + f(y[:, ::-1])[:, ::-1]) / 2. + .5) / np.maximum(n, 1) - .5, nan)
def neutral(z, X):
    """packed: take the running rules' traits out, day by day, then scale to spread 1"""
    g = np.isfinite(z); q = np.where(g, z, 0.); Xg = X * g[:, :, None]; A = np.matmul(Xg.transpose(0, 2, 1), Xg) + np.eye(X.shape[2]) * .05; B = np.einsum("tnj,tn->tj", Xg, q)
    c = np.linalg.solve(A, B[:, :, None]); e = np.where(g, q - np.matmul(X, c)[:, :, 0], 0); n = g.sum(1); sd = np.sqrt((e ** 2).sum(1) / np.maximum(n, 1))[:, None]
    return np.clip(np.where(g & (sd > .02) & (n >= 10)[:, None], e / np.maximum(sd, 1e-6), 0), -3, 3)
def beta(n):
    w = h.on * 1.; m = h.MK[:, None]; R = lambda a: np.nan_to_num(h.roll(a, n)); k = R(w); mx, my = R(w * m) / k, R(w * h.r) / k
    return (R(w * m * h.r) / k - mx * my) / (R(w * m * m) / k - mx * mx)
def controls(b):
    s = h.extra("released"); s = np.where(s > 0, s, nan)
    L = [h.roll(h.l, n) for n in (7, 30, 90)] + [b, h.nroll(h.F, 14), h.M[:, :, 4], h.lagd(np.log(h.nroll(h.M[:, :, 4], 3, 1)), 30), h.lagd(np.log(s), 30)]
    return np.stack([np.nan_to_num(rk(pack(x))) for x in L] + [_g * 1.], 2)
# --- order flow
def _xr(a, g):
    g = g & np.isfinite(a); n = g.sum(1, keepdims=True); q = np.argsort(np.argsort(np.where(g, a, np.inf), 1, kind="stable"), 1); return np.where(g, 2 * (q + .5) / np.maximum(n, 1) - 1, nan)
def _less(a, b, g):
    g = g & np.isfinite(a) & np.isfinite(b); A, B = np.nan_to_num(_xr(a, g)), np.nan_to_num(_xr(b, g)); return np.where(g, A - (A * B).sum(1, keepdims=True) / np.maximum((B * B).sum(1, keepdims=True), 1e-9) * B, nan)
def flow():
    NR = h.nroll; p, s, x = (h.extra("flow_" + k) for k in ("perp", "spot", "shape")); own = lambda a, n=90: a - NR(a, n); ret = lambda n: h.roll(h.l, n) * n
    imb = lambda t, n: NR(2 * t[..., 2] - t[..., 0], n) / NR(t[..., 0], n); e = (h.rank < 100) & (h.age >= 100); av = lambda L: np.nanmean(np.stack([rk(pack(np.where(e, z, nan))) for z in L]), 0); A, B, C, D = [], [], [], []
    sp = np.where((s[..., 0] > 0)[..., None], s, nan)
    for n in (14, 30):
        i = imb(p, n); A += [-_less(z, ret(n), e) for z in (i, own(i))]; j = imb(sp, n) - i; B += [j, own(j)]
    ex = (h.l - np.log1p(h.MK)[:, None]) / h._vv
    for t in (p, s):
        L = np.where((t[..., 1] > 0) & (t[..., 0] > 0), np.log(t[..., 0] / t[..., 1]), nan); Q = np.where(np.isfinite(L), np.log(t[..., 0]), nan); Lo, Qo = own(L, 60), own(Q, 60)
        r = Lo - NR(Lo * Qo, 60) / NR(Qo * Qo, 60) * Qo; z = np.clip(r / np.sqrt(NR(r * r, 60)), -2.5, 2.5); C += [NR(ex * z, n) for n in (20, 40)]
    rv = x[..., 0]; j = np.where(rv > 0, 1 - 2 * x[..., 3] / rv, nan)
    for n in (7, 14): a = NR(j, n); D += [-a, -_less(a, ret(n), e)]
    return av(A), av(B), av(C), av(D)
# --- listings
def pairs(A, kind):
    """unexpected pair ends or starts; waves over a fifth of a currency's pairs within a week are ignored"""
    act = A > 0; p = lambda n: np.concatenate([np.zeros((n,) + act.shape[1:], bool), act[:-n]])
    if kind == "end": e = p(2) & ~p(1) & ~act
    else: e = act & (np.cumsum(act, 0) == 1); e[:30] = False
    n = act.sum(1).astype(float); base = np.maximum(np.vstack([np.zeros((9, n.shape[1])), n[:-9]]), 1); wk = np.nan_to_num(h.roll(e.sum(1) * 1., 7) * 7); mass = (wk / base > .2) & (wk >= 5)
    if kind == "end": old = np.vstack([np.zeros((60, n.shape[1])), n[:-60]]); mass |= (old - n >= 5) & (n < .85 * old)
    alive = act.any(2); e = (e & ~mass[:, None, :]).any(2) & h.on & (np.cumsum(alive, 0) >= 90); return e & alive if kind == "end" else e
# --- project earnings
def earnings():
    NR = h.nroll; back = lambda x, n: np.vstack([np.full((n, x.shape[1]), nan), x[:-n]]); F = h.extra("fund"); P = np.where(h.on, h.C, nan); lm = lambda x, n: np.log(NR(x, n, n * 2 // 3))
    def med(x, n, least):
        o = np.full(x.shape, nan); has = np.where(np.isfinite(x).any(0))[0]
        if len(has): w = np.lib.stride_tricks.sliding_window_view(x[:, has], n, axis=0); o[n - 1:, has] = np.where(np.isfinite(w).sum(-1) >= least, np.nanmedian(w, -1), nan)
        return o
    def clean(k, floor):
        x = np.where(F[:, :, k] > 0, F[:, :, k], nan); m = med(x, 30, 10); x = np.where(np.isfinite(m), np.minimum(x, 5 * m), x); m7 = med(x, 7, 4); return x, np.nan_to_num(m) > floor, np.abs(np.log(m7 / back(m7, 7))) > np.log(5)
    def calm(j, n): c = np.vstack([np.zeros((1, N)), np.cumsum(j, 0)]); i = np.arange(T); return c[i + 1] - c[np.maximum(0, i + 1 - n)] == 0
    def resid(y, x, el):
        g = el & np.isfinite(y) & np.isfinite(x); o = np.full(y.shape, nan); q = lambda v: (np.argsort(np.argsort(v)) + .5) / len(v) - .5
        for t in np.where(g.sum(1) >= 15)[0]:
            i = np.where(g[t])[0]; a, b = q(y[t, i]), q(x[t, i]); o[t, i] = a - (a * b).sum() / (b * b).sum() * b
        return o
    last = np.full(N, -1); rel = np.full(N, -9999); U = np.zeros((T, N), bool)                # a ticker back after 20+ missing days may be another coin: out for 400 days
    for t in range(T): rel = np.where(h.on[t] & (last >= 0) & (t - last > 20), t, rel); U[t] = t - rel >= 400; last = np.where(h.on[t], t, last)
    U &= (h.rank < 200) & (h.age >= 60); fee, fok, fj = clean(0, 1000); tvl, tok, tj = clean(4, 1e7); r30 = lm(P, 7); r30 = r30 - back(r30, 30)
    def growth(x, ok, j, n): f, p = lm(x, 30), lm(P, 30); return resid(f - back(f, n), p - back(p, n), U & ok & calm(j, n + 30))
    a = np.log(NR(fee, 30, 20) / NR(P, 30, 20)); vv = np.where(h.on & (h.V > 0), h.V, nan)
    return growth(fee, fok, fj, 60), growth(tvl, tok, tj, 60), resid(a - NR(a, 365, 121), r30, U & fok & calm(fj, 60)), resid(lm(fee, 60) - lm(vv, 60), r30, U & fok)
def members():
    R, NR = h.roll, h.nroll; m = []; add = lambda *L: m.extend(rk(pack(x)) for x in L)
    we = ((h.day + 3) % 7 >= 5)[:, None]; u = h.l - np.where(h._u, h.l, 0).sum(1, keepdims=True) / np.maximum(h._u.sum(1, keepdims=True), 1); X = h.extra("sessions"); v = np.nan_to_num(X[:, :, 4:]); q = R(v.sum(2), 56)
    x = X[:, :, :4]; g = h._u[:, :, None] & np.isfinite(x); Y = x - (np.where(g, x, 0).sum(1) / np.maximum(g.sum(1), 1))[:, None, :]; f = np.where(np.isfinite(Y[:, :, 0]), ((Y[:, :, 0] > 0) & (Y[:, :, 2] < 0)) * 1., nan)
    # hours: weekday over weekend winners, few weekend trades, few Asian-hours trades, Asian gains sold in US hours more than usual, US over Asian gains
    add(R(u * ~we, 56) * 56 / 40 ** .5 - R(u * we, 56) * 56 / 16 ** .5, -R(h.V * we, 56) / np.maximum(R(h.V * ~we, 56), 1), -np.where(q > 0, R(v[:, :, 0], 56) / np.maximum(q, 1), nan), NR(f, 45) - NR(f, 180, 150), NR(Y[:, :, 2] - Y[:, :, 0], 30))
    P = h.extra("prem"); p = P[:, :, 0]; oi = h.M[:, :, 1]; vv = np.where(h.V > 0, h.V, nan); sv = np.where(h.SV > 0, h.SV, nan); hot = lambda n: np.log(NR(vv, n) / NR(sv, n))
    # futures: low hidden premium, no upward wicks, low coin-margined premium, little open interest, shrinking open interest, little hot money (level, rise)
    add(-NR(p - h.F / 3, 14), -NR(P[:, :, 1] + P[:, :, 2] - 2 * p, 7) / np.maximum(NR(P[:, :, 2] - P[:, :, 1], 30), 1e-5), -NR(h.extra("premcm")[:, :, 0] - p, 14), -np.log(NR(oi, 7) / NR(vv, 30)), -h.lagd(np.log(NR(h.M[:, :, 0], 7)), 30), -hot(30), -(hot(7) - hot(90)))
    Q = [str(q_) for q_ in np.load(h.ROOT + "/teams/events/quotes.npy")]; A = h.extra("ev_quotevol", 0.); w = A[:, :, [Q.index(k) for k in "TRY BRL BIDR IDRT RUB UAH NGN ZAR ARS MXN".split()]].sum(2); q = R(A.sum(2), 30)
    hit = lambda k: np.where(EL, np.where(np.nan_to_num(R(pairs(A, k) * 1., 30)) > 0, -1., 0.), nan)
    mult = np.array([float({"1M": "1e6"}.get(a, a)) if (a := (re.match(r"^(1000000|10000|1000|1M)(?=[A-Z])", s) or [""])[0]) else 1. for s in h.S])
    # listings: little weak-currency trading, no pair just lost, no pair just added, high unit price, long listed
    add(np.where((R((w > 0) * 1., 60) > .9) & (q > 0), -R(w, 30) / np.maximum(q, 1), nan), hit("end"), hit("new"), NR(np.log(np.where(h.C > 0, h.C, nan) / mult), 7), h.age * 1.)
    m.extend(rk(z) for z in flow())                                                         # impatient buyers faded, spot-led buying, big-ticket days, no sudden jumps
    b = beta(60); bb = np.where(np.isfinite(b), np.clip(b, -1, 4), 1.); e = np.where(h.on, h.r - bb * h.MK[:, None], nan)
    e2 = np.clip(np.where(h.on, h.r - np.vstack([np.ones((1, N)), bb[:-1]]) * h.MK[:, None], nan), -.5, .5); s30 = NR(e2 * e2, 30); s90 = np.vstack([np.full((30, N), nan), NR(e2 * e2, 90)[:-30]])
    sk = -(NR(e ** 3, 60) - 3 * NR(e, 60) * NR(e ** 2, 60) + 2 * NR(e, 60) ** 3) / np.maximum(NR(e ** 2, 60) - NR(e, 60) ** 2, 1e-9) ** 1.5
    top3 = np.zeros((3, T, N)) - 9.; r0 = np.nan_to_num(h.r)
    for k in range(30): top3 = np.sort(np.concatenate([top3, np.vstack([np.full((k, N), -9.), r0[:T - k]])[None]]), 0)[1:]
    top3[:, :29] = nan
    # risk: not newly wild, low own volatility, no positive skew, not lottery-like
    add(-.5 * np.log(np.maximum(s30, 1e-9) / np.maximum(s90, 1e-9)), -np.sqrt(NR(e ** 2, 30) - NR(e, 30) ** 2), sk, -top3.mean(0))
    # liquidity: hard to trade, small, growing volume; own moves snap back; then project earnings (4)
    add(np.log(NR(np.abs(h.r) / vv, 30)), -np.log(NR(vv, 30)), np.log(NR(vv, 14) / NR(vv, 90)), -NR(e, 7), *earnings()); return m, b
def settings():
    m, b = members(); X = controls(b); alive = np.stack([np.isfinite(z).sum(1) >= 10 for z in m], 1); Z = [neutral(z, X) for z in m]; n = len(m); x = np.zeros((T, n)); vol = pack(h._vv); on = pack(h.on)
    for i, z in enumerate(Z):                                                                # each idea's own fee-free paper return, known by the close of day t, in units of its past swing
        w = np.where((z != 0) & on, z, nan) / vol; w = np.nan_to_num(w - np.nanmean(w, 1, keepdims=True)); w /= np.maximum(np.abs(w).sum(1, keepdims=True), 1e-9); W = h.every(unpack(w, 0.), 14) * h.on
        y = (W * h.fwd - W * h.ff).sum(1); y = np.r_[0, y[:-1]]; sd = np.sqrt(np.maximum(h.nroll(y[:, None] ** 2, 60, 30)[:, 0], 1e-9)); sd = np.r_[nan, sd[:-1]]; x[:, i] = np.where(np.isfinite(sd) & (np.abs(W).sum(1) > 0), np.clip(y / sd, -4, 4), 0)
    Z = np.stack(Z); few = (Z != 0).sum(0) >= 8; o = {}
    for prior in (365, 1095):
        for half in (0, 365):
            d = .5 ** (1 / half) if half else 1.; s = np.zeros(n); c = np.zeros(n); w = np.zeros((T, n))
            for t in range(T): s = s * d + x[t]; c = c * d + (x[t] != 0); w[t] = np.maximum(0, (prior * .5 / 365 ** .5 + s) / (prior + c))     # starts at a yearly Sharpe of 0.5 for all; never below zero
            q = np.einsum("itn,ti->tn", Z, np.where(alive, w, 0)); g = _g & few; f = unpack(np.where(g, neutral(np.where(g, q, nan), X), nan)); B = h.xs(f, np.isfinite(f))
            for k in (14, 28): o[f"prior {prior}d, {'fade 1y' if half else 'all past'}, hold {k}"] = h.every(B, k)
    return o
