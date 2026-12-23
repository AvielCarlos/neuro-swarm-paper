"""Second species: readable formula genomes ("linguistic-mathematical" rules).

A formula genome is K terms, each combining two named signals with an operator:
    signal = tanh( w1*op1(a1, b1) + ... + wK*opK(aK, bK) + bias )
so a winner can be printed as a sentence such as
    "+0.9 x (Permutation entropy 2d - US dollar 5d change) - 0.4 x RSI".
It shares the hard limits, costs, leverage / dead-band / neutrality genes and the whole
evolution + validation pipeline with the neural species; only the brain differs.
"""
import numpy as np

K = 4
OPS = ["{a}", "{a} × {b}", "({a} - {b})", "max({a}, {b})", "min({a}, {b})", "{a} when {b} > 0"]
NB = 8
LEN = K * 4 + 1 + NB     # per term: a, b, op, weight; then bias and the shared behaviour/risk genes


WRAP = 93       # large genes wrap at the list length they evolved under, so adding signals doesn't rewire old rules


def _idx(g, n):
    i = np.floor(np.abs(g) * 10).astype(int)
    return np.where(i < n, i, i % min(n, WRAP))


def rewire(g, old_F):
    """Pin the signal genes of a rule that evolved when the list had old_F signals, so it keeps
    reading the same signals after new ones are appended."""
    g = [float(x) for x in g]
    for k in range(K):
        for j in (k * 4, k * 4 + 1):
            i = int(abs(g[j]) * 10)
            if i >= old_F:
                g[j] = round((i % old_F + 0.5) / 10, 5)
    return g


def decode(G, F):
    from .brain import behaviour
    P = G.shape[0]
    T = G[:, :K * 4].reshape(P, K, 4)
    i = K * 4
    return dict(kind="formula", ia=_idx(T[..., 0], F), ib=_idx(T[..., 1], F), op=_idx(T[..., 2], len(OPS)),
                w=T[..., 3], bias=G[:, i], **behaviour(G[:, i + 1:i + 1 + NB]))


def raw_output(net, X_t):
    """X_t (A, F) -> (P, A) in [-1, 1]."""
    xa = np.transpose(X_t[:, net["ia"]], (1, 2, 0))       # (P, K, A)
    xb = np.transpose(X_t[:, net["ib"]], (1, 2, 0))
    op = net["op"][..., None]
    term = np.select([op == 0, op == 1, op == 2, op == 3, op == 4],
                     [xa, xa * xb, xa - xb, np.maximum(xa, xb), np.minimum(xa, xb)],
                     xa * (xb > 0))
    return np.tanh((net["w"][..., None] * term).sum(1) + net["bias"][:, None])


try:
    import numba as _nb

    @_nb.njit(cache=True)
    def _raw_nb(Xc, ia, ib, op, w, bias):
        n, A, _ = Xc.shape
        P, K = ia.shape
        out = np.empty((n, P, A))
        for t in range(n):
            for p in range(P):
                for a in range(A):
                    s = bias[p]
                    for k in range(K):
                        x = Xc[t, a, ia[p, k]]
                        y = Xc[t, a, ib[p, k]]
                        o = op[p, k]
                        if o == 0:
                            v = x
                        elif o == 1:
                            v = x * y
                        elif o == 2:
                            v = x - y
                        elif o == 3:
                            v = max(x, y)
                        elif o == 4:
                            v = min(x, y)
                        else:
                            v = x if y > 0 else 0.0
                        s += w[p, k] * v
                    out[t, p, a] = np.tanh(s)
        return out
except Exception:
    _raw_nb = None


def raw_output_T(net, Xc):
    """Xc (n, A, F) -> (n, P, A): raw_output for a chunk of hours at once."""
    if _raw_nb is not None:
        return _raw_nb(np.ascontiguousarray(Xc, dtype=np.float64), net["ia"].astype(np.int64), net["ib"].astype(np.int64),
                       net["op"].astype(np.int64), np.ascontiguousarray(net["w"], dtype=np.float64),
                       np.ascontiguousarray(net["bias"], dtype=np.float64))
    xa = np.transpose(Xc[:, :, net["ia"]], (0, 2, 3, 1))       # (n, P, K, A)
    xb = np.transpose(Xc[:, :, net["ib"]], (0, 2, 3, 1))
    op = net["op"][None, ..., None]
    term = np.select([op == 0, op == 1, op == 2, op == 3, op == 4],
                     [xa, xa * xb, xa - xb, np.maximum(xa, xb), np.minimum(xa, xb)],
                     xa * (xb > 0))
    return np.tanh((net["w"][None, ..., None] * term).sum(2) + net["bias"][None, :, None])


def random(rng, P, F, ledger=None):
    """New formulas. With a ledger, signals that worked before are drawn more often."""
    G = rng.normal(0, 1.0, (P, LEN))
    p = None
    if ledger is not None and len(ledger) == F:
        w = np.exp(np.clip(np.asarray(ledger, float), -3, 3))
        p = w / w.sum()
    for k in range(K):
        a = rng.choice(F, P, p=p)
        b = rng.choice(F, P, p=p)
        G[:, k * 4] = (a + 0.5) / 10
        G[:, k * 4 + 1] = (b + 0.5) / 10
        G[:, k * 4 + 2] = (rng.integers(0, len(OPS), P) + 0.5) / 10
    from .brain import random_behaviour
    G[:, K * 4 + 1:] = random_behaviour(rng, P)
    return G


def describe(g, names):
    net = decode(np.asarray(g)[None, :], len(names))
    parts = []
    for k in range(K):
        w = net["w"][0, k]
        if abs(w) < 0.05:
            continue
        expr = OPS[net["op"][0, k]].format(a=names[net["ia"][0, k]], b=names[net["ib"][0, k]])
        parts.append(f"{w:+.2f}·[{expr}]")
    from .brain import clock_text
    return (" ".join(parts) or "(flat)") + clock_text(net["every"][0])


def pairs(g, F):
    net = decode(np.asarray(g)[None, :], F)
    return [(int(net["ia"][0, k]), int(net["ib"][0, k]), float(abs(net["w"][0, k])), int(net["op"][0, k]))
            for k in range(K)]
