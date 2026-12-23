"""Neural genomes and the paper-trading simulator shared by evolution and live runs.

Genome = flat vector: a small recurrent net (features + own position + memory -> tanh
hidden -> tanh output, and hidden -> new memory carried to the next hour)
shared across assets, three behaviour genes (leverage appetite, trade dead-band, market
neutrality: how much the book hedges out the overall market) and one
attention gate per input signal, so evolution decides which methods each agent listens to.
The output is a target weight per asset; hard limits are applied after the brain speaks,
so no genome can exceed them.
"""
import numpy as np
from swarm import clock

from .features import N_FEATURES

MEM = 4                    # recurrent memory cells per agent per asset
IN = N_FEATURES + 1 + MEM


NB = 8                     # behaviour genes: leverage, dead-band, neutrality, vol-target strength,
                           # vol target, drawdown brake, stop distance, decision clock
RISK_NAMES = ["Leverage", "Dead-band", "Market neutrality", "Vol targeting", "Vol target",
              "Drawdown brake", "Stop distance", "Decision clock"]
# Bars between decisions (evolved): 1h, 4h, 12h, 1 day, 3 days, 1 week. On 5-minute bars: 5m to 1 day.
CLOCKS = np.array([1, 4, 12, 24, 72, 168]) if clock.BAR >= 3600 else np.array([1, 3, 6, 12, 48, 288])


def clock_gene(every):
    """Gene value whose clock is `every` bars (the middle of its slot)."""
    p = (int(np.argmin(np.abs(CLOCKS - every))) + 0.5) / len(CLOCKS)
    return float(np.log(p / (1 - p)))


def genome_len(H):
    return IN * H + H + H + 1 + H * MEM + MEM + NB + N_FEATURES


def behaviour(B):
    """B (P, NB) raw genes -> behaviour + risk-management parameters (shared by every species)."""
    sg = lambda x: 1 / (1 + np.exp(-x))
    return dict(lev=0.25 + 1.75 * sg(B[:, 0]),            # 0.25x .. 2.0x
                band=0.02 + 0.30 * sg(B[:, 1]),           # rebalance dead-band
                neut=sg(2 * B[:, 2]),                     # 1 = market-neutral long/short book
                vt=sg(2 * B[:, 3]),                       # 0 = ignore vol, 1 = full volatility targeting
                vtgt=(0.10 + 0.90 * sg(B[:, 4])) / np.sqrt(clock.BPY),   # target vol 10%..100%/yr, per bar
                brake=4.0 * sg(B[:, 5]),                  # exposure x (1 - brake x drawdown)
                stop=1.5 + 6.5 * sg(B[:, 6]),             # flatten a coin that moved > stop sigma against us in 24h
                every=CLOCKS[np.minimum((sg(B[:, 7]) * len(CLOCKS)).astype(int), len(CLOCKS) - 1)])   # bars between decisions


def risk_overlay(net, tgt, eq_dd, sig, r24):
    """Evolved risk management applied after the brain speaks (before hard limits).
    tgt (P, A); eq_dd (P,) current drawdown; sig (A,) hourly vol; r24 (A,) realised 24h return."""
    sig = np.maximum(sig, 1e-4)
    pv = (np.abs(tgt) * sig[None, :]).sum(1)
    s_vt = np.clip(net["vtgt"] / np.maximum(pv, 1e-9), 0.25, 3.0) ** net["vt"]
    s_br = np.clip(1 - net["brake"] * eq_dd, 0.2, 1.0)
    tgt = tgt * (s_vt * s_br)[:, None]
    adverse = -np.sign(tgt) * (r24 / (sig * np.sqrt(24)))[None, :]
    return np.where(adverse > net["stop"][:, None], 0.0, tgt)


def risk_inputs(R, t):
    """hourly vol and realised 24h return per asset known at bar t (from R[t-24:t])."""
    w = R[max(0, t - 24):t]
    if len(w) < 2:
        return np.full(R.shape[1], 0.01), np.zeros(R.shape[1])
    return np.sqrt((w * w).mean(0)), w.sum(0)


def risk_arrays(R):
    """Vectorised risk_inputs for every bar."""
    Rp = np.vstack([np.zeros((1, R.shape[1])), R[:-1]])
    c1 = np.cumsum(np.vstack([np.zeros((1, R.shape[1])), Rp]), 0)
    c2 = np.cumsum(np.vstack([np.zeros((1, R.shape[1])), Rp * Rp]), 0)
    T = len(R)
    lo = np.maximum(np.arange(T) - 23, 0)
    n = (np.arange(T) + 1 - lo)[:, None]
    r24 = c1[1:] - c1[lo]
    sig = np.sqrt((c2[1:] - c2[lo]) / n)
    sig[:2] = 0.01
    return sig, r24


def decode(G, H):
    """G (P, L) -> dict of batched weights. A formula-species genome is recognised by its length."""
    from . import formula, styles
    if G.shape[1] == formula.LEN:
        return formula.decode(G, N_FEATURES)
    if G.shape[1] == styles.LEN:
        return styles.decode(G)
    P = G.shape[0]
    i = 0
    W1 = G[:, i:i + IN * H].reshape(P, IN, H); i += IN * H
    b1 = G[:, i:i + H]; i += H
    W2 = G[:, i:i + H]; i += H
    b2 = G[:, i]; i += 1
    Wm = G[:, i:i + H * MEM].reshape(P, H, MEM); i += H * MEM
    bm = G[:, i:i + MEM]; i += MEM
    beh = behaviour(G[:, i:i + NB]); i += NB
    gate = 1 / (1 + np.exp(-3 * G[:, i:i + N_FEATURES]))       # 0 = ignore signal, 1 = use it
    return dict(W1=W1, b1=b1, W2=W2, b2=b2, Wm=Wm, bm=bm, gate=gate, **beh)


def clock_text(every):
    h = int(every) * clock.BAR / 3600
    return " (every bar)" if every == 1 else f" (every {h:g}h)" if h < 24 else f" (every {h / 24:g}d)"


def random_genomes(rng, P, H, scale=0.5, species="neural", ledger=None):
    if species == "formula":
        from . import formula
        return formula.random(rng, P, N_FEATURES, ledger)
    if species == "style":
        from . import styles
        return styles.random(rng, P)
    G = rng.normal(0, scale, (P, genome_len(H)))
    if ledger is not None and len(ledger) == N_FEATURES:   # signals that worked before start more open
        G[:, -N_FEATURES:] += 0.5 * np.clip(np.asarray(ledger, float), -2, 2)
    G[:, -(NB + N_FEATURES):-N_FEATURES] = random_behaviour(rng, P)
    return G


def random_behaviour(rng, P):
    B = rng.normal(0, 1.0, (P, NB))
    B[:, 0] = rng.normal(1.0, 0.5, P)     # start with real leverage appetite, not a flat book
    return B


class Book:
    """Batched paper accounts. Weights are fractions of equity per asset."""

    def __init__(self, P, A, equity=1.0):
        self.pos = np.zeros((P, A))
        self.eq = np.full(P, float(equity))
        self.peak = self.eq.copy()
        self.alive = np.ones(P, bool)
        self.mem = np.zeros((P, A, MEM))


def decide(net, X_t, pos, max_gross, mem=None, risk=None, age=None):
    """X_t (A, F), pos (P, A) -> target weights (P, A) within hard limits.
    `mem` (P, A, MEM) is the agent's recurrent memory; it is read and then overwritten in place.
    `age`: bars since each account started; agents only change positions every net["every"] bars and
    hold in between (None = decide now)."""
    P, A = pos.shape
    if net.get("kind") == "formula":
        from . import formula
        out = formula.raw_output(net, X_t)
    elif net.get("kind") == "style":
        from . import styles
        out = styles.raw_output(net, X_t)
    else:
        if mem is None:
            mem = np.zeros((P, A, MEM))
        inp = np.concatenate([X_t[None, :, :] * net["gate"][:, None, :], pos[..., None], mem], -1)
        h = np.tanh(np.matmul(inp, net["W1"]) + net["b1"][:, None, :])
        mem[...] = np.tanh(np.matmul(h, net["Wm"]) + net["bm"][:, None, :])
        out = np.tanh(np.matmul(h, net["W2"][:, :, None])[..., 0] + net["b2"][:, None])
    av = np.asarray(X_t).any(-1)
    tgt = finish(net, out, pos, max_gross, risk, avail=av)
    if age is not None:
        tgt = np.where((np.asarray(age) % net["every"] == 0)[:, None], tgt, np.where(av[None, :], pos, 0.0))
    return tgt


def finish(net, out, pos, max_gross, risk=None, avail=None):
    """Brain output (P, A) in [-1, 1] -> target weights: neutrality, leverage, risk genes,
    hard gross cap, then the dead-band (small changes are not traded).
    `avail` (A,) bool: coins that are listed; the rest get weight 0 and sizing uses the listed count."""
    A = pos.shape[1]
    av = np.ones(A, bool) if avail is None else np.asarray(avail, bool)
    n = max(int(av.sum()), 1)
    out = np.where(av[None, :], out, 0.0)
    out = out - net["neut"][:, None] * (out.sum(1, keepdims=True) / n)   # evolved market neutrality
    target = np.where(av[None, :], out * net["lev"][:, None] / n, 0.0)
    if risk is not None:
        target = risk_overlay(net, target, *risk)
    gross = np.abs(target).sum(1, keepdims=True)
    target = target * np.minimum(1.0, max_gross / np.maximum(gross, 1e-12))
    move = target - pos
    small = (np.abs(move) < (net["band"][:, None] / n)) & av[None, :]
    return np.where(small, pos, target)


def apply(book, target, R_t, cost, fin, max_dd, halted=False):
    """Trade to target, hold one bar, update equity. Returns per-account bar return."""
    if halted:
        target = np.zeros_like(book.pos)
    target = np.where(book.alive[:, None], target, 0.0)
    turnover = np.abs(target - book.pos).sum(1)
    borrowed = np.maximum(np.abs(target).sum(1) - 1.0, 0) + np.clip(-target, 0, None).sum(1)
    gross_ret = (target * R_t[None, :]).sum(1)
    ret = gross_ret - turnover * cost - borrowed * fin
    book.eq *= 1 + ret
    # weights drift with prices
    denom = np.where(np.abs(1 + gross_ret) > 1e-9, 1 + gross_ret, 1.0)
    book.pos = target * (1 + R_t[None, :]) / denom[:, None]
    book.peak = np.maximum(book.peak, book.eq)
    dd = 1 - book.eq / book.peak
    breach = book.alive & (dd >= max_dd)
    if breach.any():  # hard drawdown limit: flatten and freeze for good
        book.alive[breach] = False
        book.pos[breach] = 0
    return ret, breach


def simulate(G, H, X, R, cost, fin, max_gross, max_dd, resets=(), every=1):
    """Run a population over a window. Returns bar returns (T, P).
    `resets`: bar indices where every account restarts fresh (independent 30-day trials)."""
    T, A, _ = X.shape
    net = decode(G, H)
    book = Book(G.shape[0], A)
    out = np.zeros((T, G.shape[0]))
    resets = set(resets)
    clk, t0 = np.maximum(net["every"], every).astype(np.int64), 0       # each genome's own decision clock
    expo = np.zeros(G.shape[0])
    ntr = np.zeros(G.shape[0])
    cpnl = np.zeros((G.shape[0], A))
    SIG, R24 = risk_arrays(R)
    R = np.ascontiguousarray(R, dtype=np.float64)
    AV = np.ascontiguousarray(X.any(-1), dtype=np.float64)    # (T, A) 1 = listed, 0 = not tradable
    K = tuple(np.ascontiguousarray(net[k], dtype=np.float64) for k in ("neut", "lev", "band", "vt", "vtgt", "brake", "stop"))
    if net.get("kind") in ("formula", "style"):
        # the rule's raw signal doesn't depend on the account, so it is computed for a chunk of
        # hours at once; only the cheap position/risk bookkeeping runs hour by hour
        from . import formula, styles
        raw_T = formula.raw_output_T if net["kind"] == "formula" else styles.raw_output_T
        CH = 128
        for t in range(T):
            if t % CH == 0:
                OUT = raw_T(net, X[t:t + CH])
            if t in resets:
                book, t0 = Book(G.shape[0], A), t
            hold = (t - t0) % clk != 0
            if HAVE_NUMBA:
                _book_step(np.ascontiguousarray(OUT[t % CH], dtype=np.float64), book.pos, book.eq, book.peak, book.alive,
                           *K, SIG[t], R24[t], R[t], AV[t], cost, fin, max_gross, max_dd, hold, out[t], expo, ntr, cpnl)
                continue
            tgt = finish(net, OUT[t % CH], book.pos, max_gross, (1 - book.eq / book.peak, SIG[t], R24[t]), AV[t] > 0)
            tgt = np.where(hold[:, None], book.pos, tgt)       # hold between decisions
            tgt = np.where(AV[t][None, :] > 0, tgt, 0.0)
            tgt_a = np.where(book.alive[:, None], tgt, 0.0)
            ntr += _new_bets(tgt_a, book.pos)
            cpnl += tgt_a * R[t][None, :]
            out[t], _ = apply(book, tgt, R[t], cost, fin, max_dd)
            expo += np.abs(book.pos).sum(1)
    else:
        # fast path: the feature part of layer 1 doesn't depend on the agent's state, so it is
        # computed for a whole chunk of hours in one big matrix multiply; only the small
        # recurrent part (own position + memory) runs hour by hour. Same maths as decide().
        F = X.shape[-1]
        P = G.shape[0]
        Weff = (net["gate"][:, :, None] * net["W1"][:, :F, :]).astype(np.float32)   # (P, F, H)
        Wf = Weff.transpose(1, 0, 2).reshape(F, -1)                                 # (F, P*H)
        f32 = lambda a: np.ascontiguousarray(a, dtype=np.float32)
        wpos = f32(net["W1"][:, F, :][:, None, :])
        Wmem = f32(net["W1"][:, F + 1:, :])
        b1 = f32(net["b1"][:, None, :])
        Wout = f32(np.concatenate([net["Wm"], net["W2"][:, :, None]], 2))        # memory + output heads
        bout = f32(np.concatenate([net["bm"], net["b2"][:, None]], 1)[:, None, :])
        nm = net["Wm"].shape[2]
        neut, lev, band = net["neut"][:, None], net["lev"][:, None] / A, net["band"][:, None] / A
        CH = 256
        for c0 in range(0, T, CH):
            Xc = X[c0:c0 + CH].astype(np.float32)
            n = len(Xc)
            Z = (Xc.reshape(n * A, F) @ Wf).reshape(n, A, P, -1).transpose(0, 2, 1, 3)   # (n, P, A, H)
            for k in range(n):
                t = c0 + k
                if t in resets:
                    book, t0 = Book(P, A), t
                hold = (t - t0) % clk != 0
                pos = book.pos
                h = np.tanh(Z[k] + pos.astype(np.float32)[..., None] * wpos
                            + np.matmul(book.mem.astype(np.float32), Wmem) + b1)
                y = np.tanh(np.matmul(h, Wout) + bout)
                book.mem = y[..., :nm]
                o = y[..., nm].astype(np.float64)
                if HAVE_NUMBA:
                    _book_step(o, book.pos, book.eq, book.peak, book.alive, *K, SIG[t], R24[t], R[t], AV[t],
                               cost, fin, max_gross, max_dd, hold, out[t], expo, ntr, cpnl)
                    continue
                av = AV[t][None, :] > 0
                na = max(float(AV[t].sum()), 1.0)
                o = np.where(av, o, 0.0)
                o = o - neut * (o.sum(1, keepdims=True) / na)
                tgt = risk_overlay(net, np.where(av, o * lev * A / na, 0.0), 1 - book.eq / book.peak, SIG[t], R24[t])
                gross = np.abs(tgt).sum(1, keepdims=True)
                tgt = tgt * np.minimum(1.0, max_gross / np.maximum(gross, 1e-12))
                tgt = np.where((np.abs(tgt - pos) < band * A / na) & av, pos, tgt)
                tgt = np.where(hold[:, None], pos, tgt)
                tgt = np.where(av, tgt, 0.0)
                tgt_a = np.where(book.alive[:, None], tgt, 0.0)
                ntr += _new_bets(tgt_a, book.pos)
                cpnl += tgt_a * R[t][None, :]
                out[t], _ = apply(book, tgt, R[t], cost, fin, max_dd)
                expo += np.abs(book.pos).sum(1)
    simulate.last_expo = expo / max(T, 1)   # mean gross exposure per genome
    simulate.last_trades = ntr               # number of new bets (opens and flips) per genome
    simulate.last_coin_pnl = cpnl            # (P, A) summed P&L contribution of each coin
    return out


TRADE_MIN = 0.002      # a position under 0.2% of equity in a coin doesn't count as a bet


def _new_bets(tgt, pos):
    return ((np.abs(tgt) > TRADE_MIN) & ((np.abs(pos) <= TRADE_MIN) | ((tgt > 0) != (pos > 0)))).sum(1)


def metrics(rets):
    """rets (T,) or (T, P) hourly returns -> sharpe, max drawdown, total return."""
    r = rets if rets.ndim == 2 else rets[:, None]
    mu = r.mean(0)
    sd = r.std(0)
    sharpe = np.where(sd > 1e-12, mu / np.maximum(sd, 1e-12) * np.sqrt(clock.BPY), 0.0)
    eq = np.cumprod(1 + r, 0)
    peak = np.maximum.accumulate(np.vstack([np.ones((1, r.shape[1])), eq]), 0)[1:]
    mdd = (1 - eq / peak).max(0)
    total = eq[-1] - 1
    if rets.ndim == 1:
        return float(sharpe[0]), float(mdd[0]), float(total[0])
    return sharpe, mdd, total


RISK_OFF = [-1.5, 0.0, -3.0, 3.0]      # new risk genes for carried-over genomes: start (almost) off
CLOCK_OFF = [-3.0]                     # carried-over genomes keep deciding every bar


def migrate(G, H):
    """Carry genomes from any earlier layout to the current one. Earlier layouts had fewer signals
    (always a prefix of today's list, new ones are appended) and 3, 7 or 8 behaviour genes.
    New signals get zero weights and nearly closed gates, new risk genes start almost off,
    so a carried-over genome trades as before and evolution can switch the new parts on."""
    from . import formula, styles
    G = np.asarray(G, float)
    if G.ndim != 2 or not len(G):
        return G
    L = G.shape[1]
    if L in (genome_len(H), formula.LEN, styles.LEN):
        return G
    P = len(G)
    if L == formula.K * 4 + 1 + 3:                          # formula genome from before the risk genes
        return np.hstack([G, np.tile(RISK_OFF + CLOCK_OFF, (P, 1))])
    if L in (formula.LEN - 1, styles.LEN - 1):              # from before the decision clock
        return np.hstack([G, np.tile(CLOCK_OFF, (P, 1))])
    for old_NB in (8, 7, 3):
        for old_F in range(40, N_FEATURES + 1):
            old_IN = old_F + 1 + MEM
            if L != old_IN * H + H + H + 1 + H * MEM + MEM + old_NB + old_F:
                continue
            nf = N_FEATURES - old_F
            W1 = G[:, :old_IN * H].reshape(P, old_IN, H)
            W1 = np.concatenate([W1[:, :old_F], np.zeros((P, nf, H)), W1[:, old_F:]], 1).reshape(P, -1)
            i = old_IN * H
            rest = G[:, i:i + H + H + 1 + H * MEM + MEM]; i += rest.shape[1]
            beh = G[:, i:i + old_NB]; i += old_NB
            if old_NB == 3:
                beh = np.hstack([beh, np.tile(RISK_OFF, (P, 1))])
            if old_NB < 8:
                beh = np.hstack([beh, np.tile(CLOCK_OFF, (P, 1))])
            gates = np.hstack([G[:, i:i + old_F], np.full((P, nf), -1.0)])
            out = np.hstack([W1, rest, beh, gates])
            assert out.shape[1] == genome_len(H)
            return out
    return None


# ---------------------------------------------------------------- compiled bookkeeping (numba)
# One hour of: neutrality, leverage, risk genes, gross cap, dead-band, trading costs, financing,
# equity, drift and the hard drawdown kill, for every account at once. Same maths as
# finish() + apply(); compiled, it is ~20x faster than the numpy version.
try:
    import numba as _nb

    @_nb.njit(cache=True, fastmath=False)
    def _book_step(out, pos, eq, peak, alive, neut, lev, band, vt, vtgt, brake, stop,
                   sig, r24, R_t, av, cost, fin, max_gross, max_dd, hold, ret, expo, ntr, cpnl):
        P, A = out.shape
        tgt = np.empty(A)
        na = 0.0
        for a in range(A):
            na += av[a]
        if na < 1.0:
            na = 1.0
        for p in range(P):
            if hold[p]:
                for a in range(A):
                    tgt[a] = pos[p, a]
            else:
                m = 0.0
                for a in range(A):
                    m += out[p, a] * av[a]
                m /= na
                dd = 1.0 - eq[p] / peak[p]
                pv = 0.0
                for a in range(A):
                    tgt[a] = (out[p, a] - neut[p] * m) * lev[p] / na * av[a]
                    pv += abs(tgt[a]) * max(sig[a], 1e-4)
                s_vt = vtgt[p] / max(pv, 1e-9)
                s_vt = min(max(s_vt, 0.25), 3.0) ** vt[p]
                s_br = min(max(1.0 - brake[p] * dd, 0.2), 1.0)
                g = 0.0
                for a in range(A):
                    tgt[a] *= s_vt * s_br
                    sa = max(sig[a], 1e-4)
                    sg = 1.0 if tgt[a] > 0 else (-1.0 if tgt[a] < 0 else 0.0)
                    if -sg * r24[a] / (sa * np.sqrt(24.0)) > stop[p]:
                        tgt[a] = 0.0
                    g += abs(tgt[a])
                sc = min(1.0, max_gross / max(g, 1e-12))
                for a in range(A):
                    tgt[a] *= sc
                    if av[a] > 0 and abs(tgt[a] - pos[p, a]) < band[p] / na:
                        tgt[a] = pos[p, a]
            for a in range(A):
                if av[a] <= 0:
                    tgt[a] = 0.0
            if not alive[p]:
                for a in range(A):
                    tgt[a] = 0.0
            turn = 0.0
            gross = 0.0
            short = 0.0
            gr = 0.0
            for a in range(A):
                turn += abs(tgt[a] - pos[p, a])
                gross += abs(tgt[a])
                # a new bet: a meaningful position opened from flat, or flipped to the other side
                if abs(tgt[a]) > TRADE_MIN and (abs(pos[p, a]) <= TRADE_MIN or (tgt[a] > 0) != (pos[p, a] > 0)):
                    ntr[p] += 1.0
                if tgt[a] < 0:
                    short -= tgt[a]
                gr += tgt[a] * R_t[a]
                cpnl[p, a] += tgt[a] * R_t[a]
            borrowed = max(gross - 1.0, 0.0) + short
            r = gr - turn * cost - borrowed * fin
            eq[p] *= 1.0 + r
            den = 1.0 + gr if abs(1.0 + gr) > 1e-9 else 1.0
            e = 0.0
            for a in range(A):
                pos[p, a] = tgt[a] * (1.0 + R_t[a]) / den
                e += abs(pos[p, a])
            if eq[p] > peak[p]:
                peak[p] = eq[p]
            if alive[p] and 1.0 - eq[p] / peak[p] >= max_dd:
                alive[p] = False
                for a in range(A):
                    pos[p, a] = 0.0
                e = 0.0
            ret[p] = r
            expo[p] += e
    HAVE_NUMBA = True
except Exception:          # numba missing: the numpy path below is used
    HAVE_NUMBA = False
