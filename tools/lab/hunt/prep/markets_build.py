"""Judge-side only: raw lab-data-markets -> msealed/ (everything) and mdata/ (cut at 30 Dec 2016). Usage: python3 prep/markets_build.py RAWDIR"""
import csv, gzip, json, sys, numpy as np
R = sys.argv[1]; z = np.load(f"{R}/yahoo.npz"); D0 = int(z["day0"]); S = [str(s) for s in z["syms"]]; A = z["A"].astype(float); IX = {s: i for i, s in enumerate(S)}
days = np.arange(len(A)) + D0
# Yahoo stamps currency and futures days at local midnight, so in summer time they land on the day before: move them back (else a one-day look into the future)
from datetime import datetime, timedelta, timezone
from zoneinfo import ZoneInfo
def summer(tz): return np.array([bool(datetime.fromtimestamp((int(d) + 1) * 86400 + 43200, timezone.utc).astimezone(ZoneInfo(tz)).dst()) for d in days])
for f, tz in ((lambda s: s.endswith("=X"), "Europe/London"), (lambda s: s.endswith("=F") or s == "DX-Y.NYB", "America/New_York")):
    j = [i for i, s in enumerate(S) if f(s)]; m = summer(tz); X = A[:, j]; Y = np.where(m[:, None, None], np.nan, X); k = np.where(m[:-1])[0]; Y[k + 1] = X[k]; A[:, j] = Y
assert not np.isfinite(A[(days + 3) % 7 >= 5][:, :, 3]).any(), "weekend prices left"
F = {k: np.array(v, float) for k, v in json.load(open(f"{R}/fred.json")).items()}
spy = np.isfinite(A[:, IX["SPY"], 3]); B = {k: np.array(v, float) for k, v in json.load(open(f"{R}/bis.json")).items()}; td = days[spy]; T = len(td); A = A[spy]; CUT = 17165
def asof(d, v, grid, stale=None):
    i = np.searchsorted(d, grid, "right") - 1; o = np.where(i >= 0, v[np.maximum(i, 0)], np.nan)
    return np.where(grid - d[np.maximum(i, 0)] <= stale, o, np.nan) if stale else o
def clean(p, lim):
    """a price that jumps more than lim and comes straight back is a bad print"""
    p = p.copy(); g = np.where(np.isfinite(p) & (p > 0))[0]; p[~np.isfinite(p) | (p <= 0)] = np.nan; q = np.log(p[g]); j = np.diff(q); bad = np.where((np.abs(j[:-1]) > lim) & (np.abs(j[:-1] + j[1:]) < lim / 2))[0] + 1; p[g[bad]] = np.nan; return p, len(bad)
notes = {}
# --- tradable: funds, plus currencies as cash deposits abroad (spot move + that country's 3-month rate, known 60 days late)
fund = [s for s in S if s[0] != "^" and "=" not in s and s != "DX-Y.NYB"]; cols, names = [], []
for s in fund:
    a = A[:, IX[s]].copy(); p, b = clean(a[:, 4], .25); a[~np.isfinite(p)] = np.nan
    if b: notes[s] = b
    if np.isfinite(p).sum() > 250: names.append(s); cols.append(a)
FX = dict(EUR="EZ", GBP="GB", AUD="AU", NZD="NZ", JPY="JP", CHF="CH", CAD="CA", NOK="NO", SEK="SE", MXN="MX", ZAR="ZA", KRW="KR", PLN="PL", HUF="HU", CZK="CZ", ILS="IL")
rates = []
for c, k in FX.items():
    s = c + "USD=X" if c in ("EUR", "GBP", "AUD", "NZD") else c + "=X"; f = F.get(f"IR3TIB01{k}M156N"); b = B.get({"EZ": "XM"}.get(k, k)); rt = asof(b[:, 0] + 1, b[:, 1], td, 60) if b is not None else asof(f[:, 0] + 60, f[:, 1], td, 400) if f is not None else np.full(T, np.nan); rates.append(rt)
    if s not in IX: print("missing", s); continue
    p, b = clean(A[:, IX[s], 3], .05); p = p if c + "USD=X" == s else 1 / p; notes["FX_" + c] = b; g = np.where(np.isfinite(p) & np.isfinite(rt))[0]
    if len(g) < 250: print("short", s, len(g)); continue
    q = np.full(T, np.nan); gap = np.r_[0, np.diff(td[g])]; q[g] = np.exp(np.log(p[g] / p[g[0]]) + np.cumsum(rt[g] / 36500 * gap)); a = np.full((T, 6), np.nan); a[:, 3], a[:, 4] = p, q; names.append("FX_" + c); cols.append(a)
A2 = np.stack(cols, 1).astype(np.float32); irx = A[:, IX["^IRX"], 3]; g = np.isfinite(irx); cash = asof(td[g], irx[g], td)
out = {"funds": dict(days=td, syms=names, A=A2), "cash": dict(days=td, v=np.nan_to_num(cash, nan=4.))}
out["t_rates"] = dict(days=td, v=np.stack(rates + [asof(F["IR3TIB01USM156N"][:, 0] + 60, F["IR3TIB01USM156N"][:, 1], td, 200)], 1), cols=list(FX) + ["USD"])
if any(k.startswith('IRLT') for k in F):
    lr = [k for k in F if k.startswith("IRLTLT01")]; out["t_longrates"] = dict(days=td, v=np.stack([asof(F[k][:, 0] + 60, F[k][:, 1], td, 200) for k in lr], 1), cols=[k[8:10] for k in lr])
LAG = dict(NFCI=6, ANFCI=6, STLFSI4=7, ICSA=5, WALCL=2, WTREGEN=2, M2SL=60, CPIAUCSL=47, UNRATE=40, UMCSENT=31)
if F:
    fk = [k for k in F if not k.startswith("IR")]; out["t_macro"] = dict(days=td, v=np.stack([asof(F[k][:, 0] + LAG.get(k, 1), F[k][:, 1], td, 75 if LAG.get(k, 1) > 20 else 25) for k in fk], 1), cols=fk)
ind = [s for s in S if s[0] == "^" or s == "DX-Y.NYB"]; out["t_index"] = dict(days=td, v=A[:, [IX[s] for s in ind], 3], cols=ind)
fut = [s for s in S if s.endswith("=F")]; out["t_futures"] = dict(days=td, v=A[:, [IX[s] for s in fut], 3], cols=fut)
fx = [s for s in S if s.endswith("=X")]; out["t_fxspot"] = dict(days=td, v=np.stack([clean(A[:, IX[s], 3], .05)[0] for s in fx], 1), cols=fx)
# --- CFTC: Tuesday positions, published Friday afternoon, used from the following Monday
C = json.loads(gzip.open(f"{R}/cot.json.gz", "rt").read()); by = {}
for x in C: by.setdefault(x[1], {})[x[0]] = x
keep = [k for k in by if len(by[k]) > 400]; last = {k: by[k][max(by[k])][2] for k in keep}; keep = [k for k in keep if not any(w in last[k] for w in ('ICE FUTURES ENERGY', 'NODAL', 'BASIS', 'BELV', 'ARGUS', 'PENULT', 'LAST DAY', 'PLATTS'))]; V = []
for k in keep:
    q = np.array([[d] + by[k][d][3:] for d in sorted(by[k])], float); oi = q[:, 1]; v = np.c_[(q[:, 2] - q[:, 3]) / oi, (q[:, 4] - q[:, 5]) / oi, (q[:, 6] - q[:, 7]) / oi, oi]
    V.append(np.stack([asof(q[:, 0] + 6, v[:, i], td, 15) for i in range(4)], 1))
out["t_cot"] = dict(days=td, v=np.stack(V, 1), cols=[f"{k}|{last[k]}" for k in keep], fields=["speculators net / open interest", "commercials net / open interest", "small traders net / open interest", "open interest"])
# --- VIX futures: settle and days left of the first four monthly contracts
vx = json.load(open(f"{R}/vx.json")); ex = sorted(vx); ed = np.array([int((np.datetime64(e) - np.datetime64("1970-01-01")).astype(int)) for e in ex]); P = np.full((T, len(ex)), np.nan)
for j, e in enumerate(ex):
    q = np.array([[d, s if s > 0 else c] for d, c, s in vx[e]], float)
    if len(q): i = np.searchsorted(td, q[:, 0]); ok = (i < T) & (q[:, 1] > 0); ok[ok] &= td[i[ok]] == q[ok, 0]; P[i[ok], j] = q[ok, 1]
v = np.full((T, 4, 2), np.nan)
for t in range(T):
    j = np.where((ed > td[t]) & np.isfinite(P[t]))[0][:4]; v[t, :len(j), 0] = P[t, j]; v[t, :len(j), 1] = ed[j] - td[t]
out["t_vixfutures"] = dict(days=td, v=v, cols=["1st", "2nd", "3rd", "4th"], fields=["settle", "days left"])
seen = np.isfinite(A2[td <= CUT][:, :, 4]).sum(0) > 60                  # teams do not see funds that started later
for k, o in out.items():
    np.savez_compressed(f"msealed/{k}.npz", **o); m = td <= CUT; np.savez_compressed(f"mdata/{k}.npz", **{a: (b[m] if a in ("days", "v", "A") else b) for a, b in (dict(o, A=o['A'][:, seen], syms=[n for n, q in zip(names, seen) if q]) if k == 'funds' else o).items()})
    print(k, out[k].get("v", out[k].get("A")).shape)
print("bad prints removed", {k: v for k, v in notes.items() if v}); print("COT", [last[k] for k in keep])
