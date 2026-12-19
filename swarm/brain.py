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

from .features import N_FEATURES

MEM = 4                    # recurrent memory cells per agent per asset
IN = N_FEATURES + 1 + MEM


NB = 7                     # behaviour genes: leverage, dead-band, neutrality, vol-target strength,
                           # vol target, drawdown brake, stop distance
RISK_NAMES = ["Leverage", "Dead-band", "Market neutrality", "Vol targeting", "Vol target",
              "Drawdown brake", "Stop distance"]


def genome_len(H):
    return IN * H + H + H + 1 + H * MEM + MEM + NB + N_FEATURES


def behaviour(B):
    """B (P, NB) raw genes -> behaviour + risk-management parameters (shared by every species)."""
    sg = lambda x: 1 / (1 + np.exp(-x))
    return dict(lev=0.25 + 1.75 * sg(B[:, 0]),            # 0.25x .. 2.0x
                band=0.02 + 0.30 * sg(B[:, 1]),           # rebalance dead-band
                neut=sg(2 * B[:, 2]),                     # 1 = market-neutral long/short book
                vt=sg(2 * B[:, 3]),                       # 0 = ignore vol, 1 = full volatility targeting
                vtgt=(0.10 + 0.90 * sg(B[:, 4])) / np.sqrt(24 * 365),   # target vol 10%..100%/yr, hourly
                brake=4.0 * sg(B[:, 5]),                  # exposure x (1 - brake x drawdown)
                stop=1.5 + 6.5 * sg(B[:, 6]))             # flatten a coin that moved > stop sigma against us in 24h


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


def decide(net, X_t, pos, max_gross, mem=None, risk=None):
    """X_t (A, F), pos (P, A) -> target weights (P, A) within hard limits.
    `mem` (P, A, MEM) is the agent's recurrent memory; it is read and then overwritten in place."""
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
    out = out - net["neut"][:, None] * out.mean(1, keepdims=True)   # evolved market neutrality
    target = out * net["lev"][:, None] / A
    if risk is not None:
        target = risk_overlay(net, target, *risk)
    gross = np.abs(target).sum(1, keepdims=True)
    target = target * np.minimum(1.0, max_gross / np.maximum(gross, 1e-12))
    move = target - pos
    small = np.abs(move) < (net["band"][:, None] / A)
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
    expo = np.zeros(G.shape[0])
    SIG, R24 = risk_arrays(R)
    if net.get("kind") in ("formula", "style"):
        for t in range(T):
            if t in resets:
                book = Book(G.shape[0], A)
            if every > 1 and t % every:
                tgt = book.pos                     # slower timeframe: hold between decisions
            else:
                tgt = decide(net, X[t], book.pos, max_gross, book.mem, (1 - book.eq / book.peak, SIG[t], R24[t]))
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
                    book = Book(P, A)
                pos = book.pos
                h = np.tanh(Z[k] + pos.astype(np.float32)[..., None] * wpos
                            + np.matmul(book.mem.astype(np.float32), Wmem) + b1)
                y = np.tanh(np.matmul(h, Wout) + bout)
                book.mem = y[..., :nm]
                o = y[..., nm].astype(np.float64)
                o = o - neut * o.mean(1, keepdims=True)
                tgt = risk_overlay(net, o * lev, 1 - book.eq / book.peak, SIG[t], R24[t])
                gross = np.abs(tgt).sum(1, keepdims=True)
                tgt = tgt * np.minimum(1.0, max_gross / np.maximum(gross, 1e-12))
                tgt = np.where(np.abs(tgt - pos) < band, pos, tgt)
                if every > 1 and t % every:
                    tgt = pos
                out[t], _ = apply(book, tgt, R[t], cost, fin, max_dd)
                expo += np.abs(book.pos).sum(1)
    simulate.last_expo = expo / max(T, 1)   # mean gross exposure per genome
    return out


def metrics(rets):
    """rets (T,) or (T, P) hourly returns -> sharpe, max drawdown, total return."""
    r = rets if rets.ndim == 2 else rets[:, None]
    mu = r.mean(0)
    sd = r.std(0)
    sharpe = np.where(sd > 1e-12, mu / np.maximum(sd, 1e-12) * np.sqrt(24 * 365), 0.0)
    eq = np.cumprod(1 + r, 0)
    peak = np.maximum.accumulate(np.vstack([np.ones((1, r.shape[1])), eq]), 0)[1:]
    mdd = (1 - eq / peak).max(0)
    total = eq[-1] - 1
    if rets.ndim == 1:
        return float(sharpe[0]), float(mdd[0]), float(total[0])
    return sharpe, mdd, total


RISK_OFF = [-1.5, 0.0, -3.0, 3.0]      # new risk genes for carried-over genomes: start (almost) off


def migrate(G, H, old_F=60, old_NB=3):
    """Carry genomes from the previous layout (60 signals, 3 behaviour genes) to the current one:
    new signals get zero weights and nearly closed gates, new risk genes start almost off,
    so a carried-over genome trades as before and evolution can switch the new parts on."""
    from . import formula, styles
    G = np.asarray(G, float)
    if G.ndim != 2 or not len(G):
        return G
    L = G.shape[1]
    if L in (genome_len(H), formula.LEN, styles.LEN):
        return G
    P = len(G)
    if L == formula.K * 4 + 1 + old_NB:                     # old formula genome
        return np.hstack([G, np.tile(RISK_OFF, (P, 1))])
    old_IN = old_F + 1 + MEM
    if L != old_IN * H + H + H + 1 + H * MEM + MEM + old_NB + old_F:
        return None
    nf = N_FEATURES - old_F
    W1 = G[:, :old_IN * H].reshape(P, old_IN, H)
    W1 = np.concatenate([W1[:, :old_F], np.zeros((P, nf, H)), W1[:, old_F:]], 1).reshape(P, -1)
    i = old_IN * H
    rest = G[:, i:i + H + H + 1 + H * MEM + MEM]; i += rest.shape[1]
    beh = np.hstack([G[:, i:i + old_NB], np.tile(RISK_OFF, (P, 1))]); i += old_NB
    gates = np.hstack([G[:, i:i + old_F], np.full((P, nf), -1.0)])
    out = np.hstack([W1, rest, beh, gates])
    assert out.shape[1] == genome_len(H)
    return out
