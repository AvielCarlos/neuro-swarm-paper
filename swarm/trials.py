"""Paper trials next to the all-coins team: new rules that have not earned a place in it. PAPER ONLY.

supply   bet against coins whose published release schedule adds the most new supply in the next 7 to 60 days,
         and hold the ones that add least (dollar neutral, equal parts of six settings, 8% volatility target)
crowd    bet against coins where the most small accounts are betting on a rise (or have piled in over 30 days),
         and hold the ones they bet against (dollar neutral, equal parts of eight settings, 8% volatility target)
joint    the four frozen rules, supply and crowd together, a third each, scaled back to 8% volatility
brake    the four frozen rules, at half size while the average big coin is down more than 15% over 10 days
coins    the four frozen rules on real coins only. Since 2026 Binance lists hundreds of stock, oil and metal contracts
         and they fill about half of the team's book. Those trade little at weekends, coins trade all week
fib      Fibonacci steps, sizes and day counts (swarm/fib.py), asked for by Avi. fibplain is its twin with plain numbers

The four frozen rules themselves are untouched by this file. Schedules: DefiLlama's free dataset files.
Long/short account ratios: Binance's public archive.
"""
import io
import json
import os
import time
import urllib.request
import zipfile
from concurrent.futures import ThreadPoolExecutor

import numpy as np

from . import allcoins as A

SRC = "https://defillama-datasets.llama.fi/emissions/"
# schedule name -> Binance ticker
TICKERS = dict(x.split(":") for x in """
sei:SEI aave:AAVE sky:SKY sonic:S woofi:WOO solv-protocol:SOLV navi-protocol:NAVX xai-bridge:XAI meteora:MET
layerzero:ZRO ronin-bridge:RONIN goldfinch:GFI solayer:LAYER zora-protocol:ZORA ethena:ENA celestia:TIA
uniswap:UNI ether.fi:ETHFI sosovalue:SOSO metis:METIS curve-finance:CRV drift:DRIFT gmx:GMX
basic-attention:BAT thorchain-dex:RUNE carv:CARV api3:API3 balancer:BAL bittensor:TAO big-time:BIGTIME
compound-finance:COMP pudgy-penguins:PENGU flowswap:FLOW berachain:BERA ondo-finance:ONDO golem-network:GLM
maverick-protocol:MAV safe:SAFE worldcoin:WLD justlend:JST sui-foundation:SUI movement:MOVE yearn:YFI
rarible:RARE avalanche:AVAX lido:LDO dydx:DYDX babylon-protocol:BABY near-protocol:NEAR blur:BLUR across:ACX
centrifuge:CFG maple-finance:SYRUP abracadabra:SPELL initia:INIT hashflow:HFT morpho:MORPHO sushi:SUSHI
hyperliquid:HYPE data-network:IP the-graph:GRT cowswap:COW venice:VVV immutablex:IMX pendle:PENDLE forta:FORT
polygon-bridge:POL memecoin:MEME apecoin:APE redstone-finance:RED renzo:REZ orderly:ORDER grass:GRASS
chainlink:LINK jito:JTO kamino:KMNO ens:ENS starknet-bridge:STRK official-trump:TRUMP monad:MON
mantle-bridge:MNT internet-computer:ICP swell:SWELL lighter:LIT moca-network:MOCA virtuals-protocol:VIRTUAL
altlayer:ALT tezos:XTZ cyberconnect:CYBER stepn:GMT ankr:ANKR melania-meme:MELANIA zetachain:ZETA
mantra-dao:OM aethir:ATH bouncebit:BB pump:PUMP magic-eden:ME osmosis-dex:OSMO frax-finance:FXS dymension:DYM
celo:CELO portal:W injective-orderbook:INJ moonbeam:GLMR axelar-network:AXL dodo:DODOX venus:XVS sign:SIGN
sanctum:CLOUD perpetual-protocol:PERP layer3:L3 eigencloud:EIGEN mode-bridge:MODE filecoin:FIL uxlink:UXLINK
pyth:PYTH walrus-protocol:WAL cetus:CETUS stakestone:STO flare:FLR hedera:HBAR lista-dao:LISTA
arbitrum-foundation:ARB spark:SPK raydium:RAYSOL aptos:APT aster:ASTER plasma:XPL sun:SUN zksync-era:ZK
jupiter:JUP arkham:ARKM axie-infinity:AXS kaito:KAITO stargate-finance:STG saga:SAGA beam:BEAMX
superfarm:SUPER resolv:RESOLV manta-pacific:MANTA polyhedra-network:ZKJ vana:VANA tensor:TNSR usual:USUAL
ton:TON humanity:H synthetix:SNX optimism-foundation:OP blast-l2:BLAST merit-circle:BEAMX echelon-prime:PRIME
stella:ALPHA liquity:LQTY
""".split())
HORIZONS, HOLDS, AHEAD = (7, 30, 60), (7, 21), 60


def _one(name):
    for i in range(4):
        try:
            q = urllib.request.Request(SRC + name, headers={"User-Agent": "Mozilla/5.0"})
            j = json.loads(urllib.request.urlopen(q, timeout=40).read())
            return name, (j.get("documentedData") or j).get("data") or []
        except Exception:
            time.sleep(1 + i)
    return name, None


def fetch_supply(syms, days):
    """Tokens released so far, per coin and day, running AHEAD days past the last one. nan = no schedule known."""
    ix, n = {s: i for i, s in enumerate(syms)}, len(days) + AHEAD + 1
    out = np.full((n, len(syms)), np.nan)
    with ThreadPoolExecutor(8) as ex:
        got = dict(ex.map(_one, TICKERS))
    for k, t in TICKERS.items():
        j = ix.get(t + "USDT")
        if j is None or not got[k]:
            continue
        tot = np.zeros(n)
        for s in got[k]:
            d = np.array([[p["timestamp"], p.get("unlocked") or 0] for p in s.get("data", [])], float)
            if len(d) > 1:
                tot += np.interp(np.arange(n), (d[:, 0] // 86400).astype(int) - int(days[0]), d[:, 1], left=0)
        if tot.max() > 0:
            out[:, j] = np.where(tot > 0, tot, np.nan)
    return out


def fetch_crowd(syms, days, V, back=150):
    """Accounts betting on a rise per account betting on a fall, at the end of each day. nan = unknown."""
    T, X = len(days), np.full(V.shape, np.nan)
    v30 = np.nan_to_num(A.roll(V, 30))
    first = max(0, T - back)
    big = np.unique(np.argsort(-v30[first:], 1)[:, :170])      # every coin that was in the top 150 lately
    names = {int(d): str(np.datetime64(int(d), "D")) for d in days[first:]}
    P = f"{A.UM}/daily/metrics/"
    jobs = [(t, j, f"{A.BASE}/{P}{syms[j]}/{syms[j]}-metrics-{names[int(days[t])]}.zip")
            for j in big for t in range(first, T) if V[t, j] > 0]

    def one(q):
        b = A._get(q[2])
        if b:
            z = zipfile.ZipFile(io.BytesIO(b))
            c = z.read(z.namelist()[0]).decode().strip().split("\n")[-1].split(",")
            x = float(c[6].strip('"') or 0) if len(c) > 6 else 0
            if x > 0:
                X[q[0], q[1]] = x

    with ThreadPoolExecutor(40) as ex:
        list(ex.map(one, jobs))
    return X


def _basics(C, V):
    """-> trading today, days listed, 30-day volatility, size rank (0 = most traded)"""
    T, N = C.shape
    on = C > 0
    r = np.zeros((T, N))
    both = on[1:] & on[:-1]
    r[1:][both] = C[1:][both] / C[:-1][both] - 1
    l = np.log1p(np.clip(np.where((r > 9) | (r < -0.9999), 0, r), -0.95, None))
    vol = np.maximum(np.sqrt(A.roll(l * l, 30)), 0.005)
    v30 = A.roll(V, 30)
    v30[:30] = A.roll(V, 7)[:30]
    rank = np.full((T, N), 9999)
    for t in range(T):
        i = np.where(on[t] & (V[t] > 0))[0]
        rank[t, i[np.argsort(-np.nan_to_num(v30[t, i]))]] = np.arange(len(i))
    return on, np.cumsum(on, 0), vol, rank


def supply_book(C, V, supply):
    """Target weights at every close, before volatility scaling."""
    on, age, vol, rank = _basics(C, V)
    now = supply[:len(C)]
    ok = (rank < 300) & (age >= 62) & np.isfinite(now)
    grow = [np.where(now > 0, np.log(supply[n:n + len(C)] / now), np.nan) for n in HORIZONS]
    return np.mean([A._stagger(A._long_short(-g, ok, vol), h) for g in grow for h in HOLDS], 0) * on


def crowd_book(C, V, ratio):
    on, age, vol, rank = _basics(C, V)
    x = np.log(ratio)
    rise = x - np.vstack([np.full((30, C.shape[1]), np.nan), x[:-30]])
    return np.mean([A._stagger(A._long_short(-s, (rank < k) & (age >= 62), vol), h)
                    for s in (x, rise) for k in (50, 150) for h in HOLDS], 0) * on


def scaled(W, C, F, r):
    """Same volatility targeting as the team: only results through yesterday are used."""
    on = C > 0
    fwd, paid = np.vstack([r[1:], np.zeros((1, C.shape[1]))]), np.vstack([F[1:], np.zeros((1, C.shape[1]))])
    prev = np.vstack([np.zeros((1, C.shape[1])), (W * (1 + fwd))[:-1]])
    x = (W * (fwd - paid)).sum(1) - A.COST * np.abs(W - prev).sum(1)
    past = np.sqrt(np.nan_to_num(A.roll(np.r_[0, x[:-1]] ** 2, 90), nan=1) + 1e-8)
    W = W * np.clip(A.TARGET_VOL / 365 ** 0.5 / past, 0, 20)[:, None]
    return np.nan_to_num(W / np.maximum(np.abs(W).sum(1, keepdims=True) / A.MAX_GROSS, 1)) * on


def brake(W, C, V, r):
    on = C > 0
    v = np.nan_to_num(A.roll(V, 30))
    big = np.where(on, v, 0)
    cut = np.sort(big, 1)[:, -100][:, None]
    u = on & (big >= cut) & (np.cumsum(on, 0) >= 30)
    m = (np.log1p(np.clip(r, -0.95, None)) * u).sum(1) / np.maximum(u.sum(1), 1)
    fell = np.nan_to_num(A.roll(m, 10)) * 10 < -0.15
    return W * np.where(fell, 0.5, 1.0)[:, None], bool(fell[-1])


def real_coins(C, V, days):
    """True where a contract trades like a coin: over 90 days its typical weekend day has at least 0.4 of the volume of
    its typical weekday. Needs 8 weekend days of history; unknown counts as not a coin. Uses nothing after day t."""
    live = (C > 0) & (V > 0)
    end = ((days + 3) % 7 >= 5)[:, None]
    x = np.where(live, np.log(np.where(live, V, 1)), 0)

    def mean(g):
        a, n = np.cumsum(x * g, 0), np.cumsum(g * 1.0, 0)
        a[90:], n[90:] = a[90:] - a[:-90].copy(), n[90:] - n[:-90].copy()
        return a / np.maximum(n, 1), n

    (a, na), (b, _) = mean(live & end), mean(live & ~end)
    return (na >= 8) & (a - b > np.log(0.4))


def coins_only(C, V, F, days):
    """The team's own code, with every contract that does not trade like a coin taken off the list."""
    return A.targets(C, np.where(real_coins(C, V, days), V, 0), F)[0]


def run(root, syms, days, C, V, F, W, r, kill=False):
    p = os.path.join(root, "state", "trials.json")
    st = json.load(open(p)) if os.path.exists(p) else {}
    supply = fetch_supply(syms, days)
    n = int(np.isfinite(supply[len(days) - 1]).sum())
    books = {}
    B, on = brake(W, C, V, r)
    books["brake"] = B
    books["coins"] = coins_only(C, V, F, np.asarray(days))
    try:
        from . import fib
        books["fib"], books["fibplain"] = (fib.book(C, V, F, r, k) for k in (fib.FIB, fib.PLAIN))
    except Exception as ex:                        # never let a new trial stop the others
        print("fib skipped:", type(ex).__name__, ex)
    if n >= 80:                                    # source down: keep yesterday's targets rather than trade on half the coins
        books["supply"] = scaled(supply_book(C, V, supply), C, F, r)
    ratio = fetch_crowd(syms, days, V)
    m = int(np.isfinite(ratio[-1]).sum())
    if m >= 100:
        books["crowd"] = scaled(crowd_book(C, V, ratio), C, F, r)
    if "supply" in books and "crowd" in books:
        books["joint"] = scaled((W + books["supply"] + books["crowd"]) / 3, C, F, r)
    for k, w in books.items():
        s = st.setdefault(k, A.new_state())
        if s["last_day"] is None or days[-1] > s["last_day"]:
            A.step(s, syms, days, C, F, w, r, time.time(), kill)
    st["info"] = dict(schedules=n, crowd=m, brake_on=on)
    json.dump(st, open(p, "w"), separators=(",", ":"))
    print("trials:", {k: (round(s["eq"], 2), len(s["hist"])) for k, s in st.items() if k != "info"}, st["info"])
