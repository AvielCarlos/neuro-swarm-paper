# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-30 05:01 UTC. Kill switch off.

## Live paper results (11.4 days since first deploy, Dec 18 17:00 UTC)

![equity](docs/equity.svg)

Blue = swarm consensus (average of live agents), grey = individual agents.

| Strategy | Equity | Return | Sharpe (ann.) | Max drawdown |
|---|---:|---:|---:|---:|
| **Swarm consensus** | $9,826 | -1.7% | -2.12 | 4.9% |
| Buy & hold, all 20 coins | $9,706 | -2.9% | -1.63 | 8.2% |
| Buy & hold BTC | $10,489 | +4.9% | 3.17 | 5.6% |

**Learner** (trades every bench candidate, weighted only by live results; live): -0.8% vs market -1.0% over 8.1 days. Current weight: neural 26%, formula 44%, style 30%.

**All-coins team** (4 fixed rules, every Binance coin; live): -0.2% after 5 live days. [Details](docs/allcoins.md), [everything tried so far](docs/experiments.md).

Sharpe on under ~2 weeks of hourly data is mostly noise; read it at the 30-day mark.

## Agents

| Agent | Status | Born (UTC) | Equity | Return | Sharpe | Max DD | Val Sharpe at deploy |
|---|---|---|---:|---:|---:|---:|---:|
| A001 | live | Dec 18 17:00 | $10,166 | +1.7% | 1.72 | 6.3% | 1.25 |
| A002 | live | Dec 18 17:00 | $10,166 | +1.7% | 1.97 | 5.6% | 1.44 |
| A003 | live | Dec 18 22:00 | $10,279 | +2.8% | 2.98 | 6.0% | 1.93 |
| A004 | live | Dec 18 22:00 | $10,254 | +2.5% | 2.98 | 5.4% | 1.55 |
| A005 | live | Dec 19 00:00 | $10,064 | +0.6% | 0.69 | 6.3% | 2.23 |
| A006 | live | Dec 19 00:00 | $10,055 | +0.5% | 0.68 | 5.3% | 2.77 |
| A007 | retired (weakest live Sharpe, replaced by a new champion) | Dec 22 11:00 | $9,771 | -2.3% | -7.10 | 3.6% | 2.38 |
| A008 | live | Dec 22 14:00 | $9,987 | -0.1% | -0.53 | 1.9% | 2.60 |
| A009 | live | Dec 30 00:00 | $9,958 | -0.4% | -192.66 | 0.4% | 2.46 |

## Evolution

720 generations so far, population 128. Fitness = Sharpe minus a drawdown penalty, blended across 30-day folds with the worst fold weighted half, so a genome has to work in every regime.

| Run (UTC) | Generations | Best fitness | Median | Best val Sharpe | Passed gate | Deployed |
|---|---:|---:|---:|---:|---:|---|
| Dec 30 00:00 | 720 | 0.69 | -0.09 | 3.16 | 40 | A009 |
| Dec 23 17:00 | 290 | -0.14 | -1.13 | 2.42 | 28 | - |

## Hard limits

- Gross leverage capped at 2.0x (simulated).
- Any agent that falls 20% from its peak is flattened and frozen for good.
- If the swarm consensus falls 25% from its peak, the kill switch trips and everything goes flat.
- Manual kill switch: add a file named `KILL_SWITCH` to the repo root (see KILL_SWITCH.md).
- Deploy gate: validation Sharpe at least 0.5 and validation drawdown at most 15% on 45 days evolution never trained on; at most 8 live agents.

## Recent events

- Dec 30 00:00 UTC: A009 deployed (val Sharpe 2.46, val DD 11.9%)
- Dec 30 00:00 UTC: A007 retired (weakest live Sharpe)
- Dec 29 00:00 UTC: research run finished: no new genome passed validation + test
- Dec 28 21:00 UTC: research run finished: no new genome passed validation + test
- Dec 28 18:00 UTC: research run finished: no new genome passed validation + test
- Dec 28 15:00 UTC: research run finished: no new genome passed validation + test
- Dec 28 12:00 UTC: research run finished: no new genome passed validation + test
- Dec 28 09:00 UTC: research run finished: no new genome passed validation + test
- Dec 28 06:00 UTC: research run finished: no new genome passed validation + test
- Dec 28 03:00 UTC: research run finished: no new genome passed validation + test
- Dec 28 00:00 UTC: research run finished: no new genome passed validation + test
- Dec 27 21:00 UTC: research run finished: no new genome passed validation + test

Past-year walk-forward replay (12 months, no look-ahead): [docs/replay.md](docs/replay.md)

![replay](docs/replay.svg)

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)

High-frequency lab (5 and 15-minute bars, backtest only): [hf/docs/leaderboard.md](hf/docs/leaderboard.md)
