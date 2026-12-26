# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-26 09:32 UTC. Kill switch off.

## Live paper results (7.6 days since first deploy, Dec 18 17:00 UTC)

![equity](docs/equity.svg)

Blue = swarm consensus (average of live agents), grey = individual agents.

| Strategy | Equity | Return | Sharpe (ann.) | Max drawdown |
|---|---:|---:|---:|---:|
| **Swarm consensus** | $9,708 | -2.9% | -4.74 | 4.5% |
| Buy & hold, all 20 coins | $10,092 | +0.9% | 1.07 | 8.2% |
| Buy & hold BTC | $10,763 | +7.6% | 6.22 | 5.6% |

**Learner** (trades every bench candidate, weighted only by live results; live): -1.0% vs market +2.9% over 4.3 days. Current weight: neural 31%, formula 38%, style 31%.

**All-coins team** (4 fixed rules, every Binance coin; live): -0.0% after 1 live days. [Details](docs/allcoins.md), [everything tried so far](docs/experiments.md).

Sharpe on under ~2 weeks of hourly data is mostly noise; read it at the 30-day mark.

## Agents

| Agent | Status | Born (UTC) | Equity | Return | Sharpe | Max DD | Val Sharpe at deploy |
|---|---|---|---:|---:|---:|---:|---:|
| A001 | live | Dec 18 17:00 | $9,862 | -1.4% | -1.70 | 6.3% | 1.25 |
| A002 | live | Dec 18 17:00 | $9,878 | -1.2% | -1.71 | 5.6% | 1.44 |
| A003 | live | Dec 18 22:00 | $9,986 | -0.1% | -0.07 | 6.0% | 1.93 |
| A004 | live | Dec 18 22:00 | $9,988 | -0.1% | -0.08 | 5.4% | 1.55 |
| A005 | live | Dec 19 00:00 | $9,760 | -2.4% | -2.67 | 6.3% | 2.23 |
| A006 | live | Dec 19 00:00 | $9,802 | -2.0% | -2.68 | 5.3% | 2.77 |
| A007 | live | Dec 22 11:00 | $9,980 | -0.2% | -1.14 | 1.3% | 2.38 |
| A008 | live | Dec 22 14:00 | $10,118 | +1.2% | 10.10 | 0.6% | 2.60 |

## Evolution

290 generations so far, population 128. Fitness = Sharpe minus a drawdown penalty, blended across 30-day folds with the worst fold weighted half, so a genome has to work in every regime.

| Run (UTC) | Generations | Best fitness | Median | Best val Sharpe | Passed gate | Deployed |
|---|---:|---:|---:|---:|---:|---|
| Dec 23 17:00 | 290 | -0.14 | -1.13 | 2.42 | 28 | - |

## Hard limits

- Gross leverage capped at 2.0x (simulated).
- Any agent that falls 20% from its peak is flattened and frozen for good.
- If the swarm consensus falls 25% from its peak, the kill switch trips and everything goes flat.
- Manual kill switch: add a file named `KILL_SWITCH` to the repo root (see KILL_SWITCH.md).
- Deploy gate: validation Sharpe at least 0.5 and validation drawdown at most 15% on 45 days evolution never trained on; at most 8 live agents.

## Recent events

- Dec 26 03:00 UTC: research run finished: no new genome passed validation + test
- Dec 26 01:00 UTC: research run finished: no new genome passed validation + test
- Dec 25 22:00 UTC: research run finished: no new genome passed validation + test
- Dec 25 19:00 UTC: research run finished: no new genome passed validation + test
- Dec 25 15:00 UTC: research run finished: no new genome passed validation + test
- Dec 25 13:00 UTC: research run finished: no new genome passed validation + test
- Dec 25 10:00 UTC: research run finished: no new genome passed validation + test
- Dec 25 06:00 UTC: research run finished: no new genome passed validation + test
- Dec 25 04:00 UTC: research run finished: no new genome passed validation + test
- Dec 25 01:00 UTC: research run finished: no new genome passed validation + test
- Dec 24 22:00 UTC: research run finished: no new genome passed validation + test
- Dec 24 19:00 UTC: research run finished: no new genome passed validation + test

Past-year walk-forward replay (12 months, no look-ahead): [docs/replay.md](docs/replay.md)

![replay](docs/replay.svg)

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)

High-frequency lab (5 and 15-minute bars, backtest only): [hf/docs/leaderboard.md](hf/docs/leaderboard.md)
