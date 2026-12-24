# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-24 04:54 UTC. Kill switch off.

## Live paper results (5.4 days since first deploy, Dec 18 17:00 UTC)

![equity](docs/equity.svg)

Blue = swarm consensus (average of live agents), grey = individual agents.

| Strategy | Equity | Return | Sharpe (ann.) | Max drawdown |
|---|---:|---:|---:|---:|
| **Swarm consensus** | $9,922 | -0.8% | -1.45 | 3.0% |
| Buy & hold, all 20 coins | $10,022 | +0.2% | 0.55 | 8.2% |
| Buy & hold BTC | $10,327 | +3.3% | 3.77 | 5.6% |

**Learner** (trades every bench candidate, weighted only by live results; live): -0.7% vs market +2.2% over 2.1 days. Current weight: neural 31%, formula 38%, style 31%.

**All-coins team** (4 fixed rules, every Binance coin; live): +0.0% after 0 live days. [Details](docs/allcoins.md), [everything tried so far](docs/experiments.md).

Sharpe on under ~2 weeks of hourly data is mostly noise; read it at the 30-day mark.

## Agents

| Agent | Status | Born (UTC) | Equity | Return | Sharpe | Max DD | Val Sharpe at deploy |
|---|---|---|---:|---:|---:|---:|---:|
| A001 | live | Dec 18 17:00 | $9,988 | -0.1% | -0.08 | 3.8% | 1.25 |
| A002 | live | Dec 18 17:00 | $9,990 | -0.1% | -0.10 | 3.4% | 1.44 |
| A003 | live | Dec 18 22:00 | $10,108 | +1.1% | 2.25 | 3.6% | 1.93 |
| A004 | live | Dec 18 22:00 | $10,099 | +1.0% | 2.25 | 3.3% | 1.55 |
| A005 | live | Dec 19 00:00 | $9,886 | -1.1% | -1.62 | 3.8% | 2.23 |
| A006 | live | Dec 19 00:00 | $9,907 | -0.9% | -1.62 | 3.2% | 2.77 |
| A007 | live | Dec 22 11:00 | $9,908 | -0.9% | -17.47 | 1.3% | 2.38 |
| A008 | live | Dec 22 14:00 | $10,088 | +0.9% | 15.01 | 0.6% | 2.60 |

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

- Dec 22 23:00 UTC: Genome layout upgraded (new signals and risk genes); live agents carried over unchanged
- Dec 22 17:00 UTC: research run finished: no new genome passed validation + test
- Dec 22 14:00 UTC: A008 deployed: neural genome from swarm Past best, island -1 (val Sharpe 2.60, test Sharpe 3.46)
- Dec 22 11:00 UTC: A007 deployed: neural genome from swarm Bot styles, island 19 (val Sharpe 2.38, test Sharpe 3.41)
- Dec 22 09:00 UTC: research run finished: no new genome passed validation + test
- Dec 22 07:00 UTC: research run finished: no new genome passed validation + test
- Dec 22 03:00 UTC: research run finished: no new genome passed validation + test
- Dec 22 00:00 UTC: research run finished: no new genome passed validation + test
- Dec 22 00:00 UTC: Genome layout upgraded (new signals and risk genes); live agents carried over unchanged
- Dec 21 21:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 19:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 17:00 UTC: research run finished: no new genome passed validation + test

Past-year walk-forward replay (12 months, no look-ahead): [docs/replay.md](docs/replay.md)

![replay](docs/replay.svg)

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)

High-frequency lab (5 and 15-minute bars, backtest only): [hf/docs/leaderboard.md](hf/docs/leaderboard.md)
