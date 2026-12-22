# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-22 09:33 UTC. Kill switch off.

## Live paper results (3.6 days since first deploy, Dec 18 17:00 UTC)

![equity](docs/equity.svg)

Blue = swarm consensus (average of live agents), grey = individual agents.

| Strategy | Equity | Return | Sharpe (ann.) | Max drawdown |
|---|---:|---:|---:|---:|
| **Swarm consensus** | $10,086 | +0.9% | 2.55 | 3.0% |
| Buy & hold, all 20 coins | $9,792 | -2.1% | -3.82 | 7.7% |
| Buy & hold BTC | $9,972 | -0.3% | -0.25 | 5.6% |

**Learner** (trades every bench candidate, weighted only by live results; live): -0.2% vs market -0.2% over 0.3 days. Current weight: neural 30%, formula 40%, style 30%.

Sharpe on under ~2 weeks of hourly data is mostly noise; read it at the 30-day mark.

## Agents

| Agent | Status | Born (UTC) | Equity | Return | Sharpe | Max DD | Val Sharpe at deploy |
|---|---|---|---:|---:|---:|---:|---:|
| A001 | live | Dec 18 17:00 | $10,158 | +1.6% | 4.50 | 2.7% | 1.25 |
| A002 | live | Dec 18 17:00 | $10,141 | +1.4% | 4.50 | 2.4% | 1.44 |
| A003 | live | Dec 18 22:00 | $10,271 | +2.7% | 8.45 | 1.7% | 1.93 |
| A004 | live | Dec 18 22:00 | $10,247 | +2.5% | 8.46 | 1.6% | 1.55 |
| A005 | live | Dec 19 00:00 | $10,055 | +0.6% | 1.37 | 3.7% | 2.23 |
| A006 | live | Dec 19 00:00 | $10,048 | +0.5% | 1.39 | 3.0% | 2.77 |

## Evolution

0 generations so far, population 128. Fitness = Sharpe minus a drawdown penalty, blended across 30-day folds with the worst fold weighted half, so a genome has to work in every regime.

| Run (UTC) | Generations | Best fitness | Median | Best val Sharpe | Passed gate | Deployed |
|---|---:|---:|---:|---:|---:|---|

## Hard limits

- Gross leverage capped at 2.0x (simulated).
- Any agent that falls 20% from its peak is flattened and frozen for good.
- If the swarm consensus falls 25% from its peak, the kill switch trips and everything goes flat.
- Manual kill switch: add a file named `KILL_SWITCH` to the repo root (see KILL_SWITCH.md).
- Deploy gate: validation Sharpe at least 0.5 and validation drawdown at most 15% on 45 days evolution never trained on; at most 8 live agents.

## Recent events

- Dec 22 03:00 UTC: research run finished: no new genome passed validation + test
- Dec 22 00:00 UTC: research run finished: no new genome passed validation + test
- Dec 22 00:00 UTC: Genome layout upgraded (new signals and risk genes); live agents carried over unchanged
- Dec 21 21:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 19:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 17:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 15:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 13:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 11:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 09:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 07:00 UTC: research run finished: no new genome passed validation + test
- Dec 21 05:00 UTC: research run finished: no new genome passed validation + test

Past-year walk-forward replay (12 months, no look-ahead): [docs/replay.md](docs/replay.md)

![replay](docs/replay.svg)

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)

High-frequency lab (5 and 15-minute bars, backtest only): [hf/docs/leaderboard.md](hf/docs/leaderboard.md)
