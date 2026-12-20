# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-20 18:30 UTC. Kill switch off.

## Live paper results (2.0 days since first deploy, Dec 18 17:00 UTC)

![equity](docs/equity.svg)

Blue = swarm consensus (average of live agents), grey = individual agents.

| Strategy | Equity | Return | Sharpe (ann.) | Max drawdown |
|---|---:|---:|---:|---:|
| **Swarm consensus** | $9,796 | -2.0% | -10.45 | 3.0% |
| Buy & hold, all 20 coins | $10,320 | +3.2% | 11.58 | 2.1% |
| Buy & hold BTC | $10,233 | +2.3% | 8.57 | 2.4% |

Sharpe on under ~2 weeks of hourly data is mostly noise; read it at the 30-day mark.

## Agents

| Agent | Status | Born (UTC) | Equity | Return | Sharpe | Max DD | Val Sharpe at deploy |
|---|---|---|---:|---:|---:|---:|---:|
| A001 | live | Dec 18 17:00 | $9,840 | -1.6% | -8.50 | 2.7% | 1.25 |
| A002 | live | Dec 18 17:00 | $9,858 | -1.4% | -8.52 | 2.4% | 1.44 |
| A003 | live | Dec 18 22:00 | $9,965 | -0.3% | -2.07 | 1.7% | 1.93 |
| A004 | live | Dec 18 22:00 | $9,969 | -0.3% | -2.06 | 1.6% | 1.55 |
| A005 | live | Dec 19 00:00 | $9,737 | -2.6% | -9.54 | 3.7% | 2.23 |
| A006 | live | Dec 19 00:00 | $9,783 | -2.2% | -9.54 | 3.0% | 2.77 |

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

- Dec 20 14:00 UTC: research run finished: no new genome passed validation + test
- Dec 20 12:00 UTC: research run finished: no new genome passed validation + test
- Dec 20 10:00 UTC: research run finished: no new genome passed validation + test
- Dec 20 08:00 UTC: research run finished: no new genome passed validation + test
- Dec 20 06:00 UTC: research run finished: no new genome passed validation + test
- Dec 20 04:00 UTC: research run finished: no new genome passed validation + test
- Dec 20 02:00 UTC: research run finished: no new genome passed validation + test
- Dec 20 01:00 UTC: research run finished: no new genome passed validation + test
- Dec 19 23:00 UTC: research run finished: no new genome passed validation + test
- Dec 19 21:00 UTC: research run finished: no new genome passed validation + test
- Dec 19 19:00 UTC: research run finished: no new genome passed validation + test
- Dec 19 15:00 UTC: research run finished: no new genome passed validation + test

Past-year walk-forward replay (12 months, no look-ahead): [docs/replay.md](docs/replay.md)

![replay](docs/replay.svg)

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)

High-frequency lab (5 and 15-minute bars, backtest only): [hf/docs/leaderboard.md](hf/docs/leaderboard.md)
