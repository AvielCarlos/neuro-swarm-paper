# Idea hunt: rules for every team (paper research only)

Goal: simple crypto trading rules with a clear reason to earn, that make money in ways the running rules do not.
Running rules (do not re-test or lightly rename): momentum, low beta, trend, funding rank, token supply growth, betting against small-trader crowds.
Closed ideas: read /home/user/neuro-swarm-paper/docs/experiments.md first. A closed idea is never run again unless you have really new data for it.

## Bench
`cd /home/user/hunt; OMP_NUM_THREADS=1 timeout 170 python3 -W ignore yourfile.py`, with `import sys; sys.path.insert(0,'/home/user/hunt'); import h`. Read h.py first (short).
You see 2020 to 2023 only. **Never open anything in sealed/, /tmp/bn, /mnt/project-files/swarm-research, or data after 2023 in the repo.** If you download newer rows, do not look at any number, chart or statistic after 2023: save through `h.save_extra`, which hides them, and check only coverage up to 2023.
The folder sealed/raw is closed to all teams. Work in /home/user/hunt/teams/<team>/ and only there (plus ideas/ and save_extra).
4 CPU cores and 15 GB are shared by 5 teams: one process at a time each, never more than 3 GB, no busy loops. Downloads of up to 24 threads are fine. Bash calls stop at 120 s unless you set a longer timeout; use background runs for long downloads and keep them resumable.

## What counts
- `h.score(name, settings, team)` is the only scorer. It judges the plain average of all settings (4 to 8 sensible ones, fixed before you see results), logs each call, and **every call raises the pass mark for all teams**. So think first, look at the data's quality first, and spend at most 6 score calls. No parameter fishing, no dropping losing settings, no flipping the sign afterwards.
- Hold for days to weeks (use h.every); anything faster loses to the 0.1% per side fee.
- Send in an idea only if, on 2020-23: t >= 2 (or >= 1.6 if the data starts after 2021), late_double_fees > 0.3, leftover_t >= 1.5, both halves positive. Zero ideas sent in is a fine, honest result.

## Sending in an idea
Write ideas/<team>_<short>.py:
```python
import h, numpy as np
NAME = "Plain-English name"; TEAM = "<team>"
WHY = "Who loses the money this earns, and why they keep doing it. One or two sentences."
MARKET = "rising | falling | sideways | crashing | any"
LIVE = "Where a daily job gets this data, how late it appears, free and keyless or not"
def settings():
    return {"setting name": W, ...}   # T x N weights, exactly what you scored
```
It must work unchanged when the bench later holds data to 2026, use nothing after day t for row t, never use hard-coded coin picks or dates chosen with hindsight, and finish within 60 s. The judge reruns it with the future cut off at several dates: any weight that changes fails it.

## Fetching data
From this machine only these work: Binance's public archive (https://s3-ap-northeast-1.amazonaws.com/data.binance.vision, listing via ?prefix=...&delimiter=/; daily AND monthly files; spot, futures/um, futures/cm, option), and tables already in this bench (h.py, data/x_*.npz). Other sites are blocked. Do not try to get around that, do not push anything to GitHub, and do not start workflows. If a promising idea needs a blocked source, name the source in your report.
Never spend money, never sign up for anything. It is point-in-time data that matters: note if a source rewrites its history, includes only coins that survived, or was published later than its date stamp, and lag it accordingly.
No orders, no exchange keys, no messages to anyone. Web search is allowed for ideas and evidence.

## Report back (under 350 words)
Every idea scored with its numbers (including failures and why), ideas skipped and why, data built and its flaws, files sent in.

## Tables ready to use (h.extra(name)), already lagged one day
Per coin: wiki_coins (Wikipedia page views of ~50 big coins, chosen in 2026, so it favours survivors).
Whole market (T,): wiki_bitcoin, wiki_crypto, wiki_ethereum, defi_tvl, hn_stories (Hacker News), sp500, vix, us10y, dollar, nasdaq (from late 2021).
data/x_markets_raw.npz: closes of ETFs and Deribit's implied volatility index, own symbols, gaps on days without trading (open it with np.load).
Added for team earnings: `fund` (T,N,5) = fees, revenue kept by the protocol, revenue paid to coin holders, DEX trading volume, value locked on the chain; dollars per day, one-day lag, nan = no data. `released` (T,N) = tokens out so far from the published schedules (about 150 coins, schedules as published today). Which project feeds which coin: data/fund_sources.json.
Tables built by earlier teams, all per coin (h.extra(name)): flow_perp (dollar volume, trades, taker-buy dollars, hours seen), flow_shape (15 hourly-shape columns, order in teams/flow/dl.py K[4:]), flow_spot (dollar volume, trades, taker-buy dollars), prem (premium index), premcm, dated, x_sessions as `sessions`, ev_quotevol. How each was built is in teams/<team>/build.py. Folders named raw/ stay closed.
All 28 ideas scored so far, with numbers: ledger.jsonl and the idea log. None may be re-run.
