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
LEN = K * 4 + 4          # per term: a, b, op, weight; then bias, leverage, dead-band, neutrality


def _idx(g, n):
    return (np.floor(np.abs(g) * 10).astype(int)) % n


def decode(G, F):
    P = G.shape[0]
    T = G[:, :K * 4].reshape(P, K, 4)
    i = K * 4
    return dict(kind="formula", ia=_idx(T[..., 0], F), ib=_idx(T[..., 1], F), op=_idx(T[..., 2], len(OPS)),
                w=T[..., 3], bias=G[:, i],
                lev=0.25 + 1.75 / (1 + np.exp(-G[:, i + 1])),
                band=0.02 + 0.30 / (1 + np.exp(-G[:, i + 2])),
                neut=1 / (1 + np.exp(-2 * G[:, i + 3])))


def raw_output(net, X_t):
    """X_t (A, F) -> (P, A) in [-1, 1]."""
    xa = np.transpose(X_t[:, net["ia"]], (1, 2, 0))       # (P, K, A)
    xb = np.transpose(X_t[:, net["ib"]], (1, 2, 0))
    op = net["op"][..., None]
    term = np.select([op == 0, op == 1, op == 2, op == 3, op == 4],
                     [xa, xa * xb, xa - xb, np.maximum(xa, xb), np.minimum(xa, xb)],
                     xa * (xb > 0))
    return np.tanh((net["w"][..., None] * term).sum(1) + net["bias"][:, None])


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
    G[:, K * 4 + 1] = rng.normal(1.0, 0.5, P)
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
    return " ".join(parts) or "(flat)"


def pairs(g, F):
    net = decode(np.asarray(g)[None, :], F)
    return [(int(net["ia"][0, k]), int(net["ib"][0, k]), float(abs(net["w"][0, k])), int(net["op"][0, k]))
            for k in range(K)]
