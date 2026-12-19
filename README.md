# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-19 12:15 UTC. Kill switch off.

## Live paper results (0.8 days since first deploy, Dec 18 17:00 UTC)

![equity](docs/equity.svg)

Blue = swarm consensus (average of live agents), grey = individual agents.

| Strategy | Equity | Return | Sharpe (ann.) | Max drawdown |
|---|---:|---:|---:|---:|
| **Swarm consensus** | $9,721 | -2.8% | -40.40 | 3.0% |
| Buy & hold, all 20 coins | $10,437 | +4.4% | 43.44 | 0.6% |
| Buy & hold BTC | $10,346 | +3.5% | 32.36 | 0.7% |

Sharpe on under ~2 weeks of hourly data is mostly noise; read it at the 30-day mark.

## Agents

| Agent | Status | Born (UTC) | Equity | Return | Sharpe | Max DD | Val Sharpe at deploy |
|---|---|---|---:|---:|---:|---:|---:|
| A001 | live | Dec 18 17:00 | $9,759 | -2.4% | -44.27 | 2.7% | 1.25 |
| A002 | live | Dec 18 17:00 | $9,786 | -2.1% | -44.27 | 2.4% | 1.44 |
| A003 | live | Dec 18 22:00 | $9,887 | -1.1% | -30.09 | 1.4% | 1.93 |
| A004 | live | Dec 18 22:00 | $9,898 | -1.0% | -30.01 | 1.3% | 1.55 |
| A005 | live | Dec 19 00:00 | $9,657 | -3.4% | -32.73 | 3.7% | 2.23 |
| A006 | live | Dec 19 00:00 | $9,716 | -2.8% | -32.72 | 3.0% | 2.77 |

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

- Dec 19 08:00 UTC: research run finished: no new genome passed validation + test
- Dec 19 06:00 UTC: research run finished: no new genome passed validation + test
- Dec 19 04:00 UTC: research run finished: no new genome passed validation + test
- Dec 19 02:00 UTC: research run finished: no new genome passed validation + test
- Dec 19 02:00 UTC: Genome layout upgraded (new signals and risk genes); live agents carried over unchanged
- Dec 19 00:00 UTC: A006 deployed: formula genome from swarm No mirror 4h, island 78 (val Sharpe 2.77, test Sharpe 2.09)
- Dec 19 00:00 UTC: A005 deployed: formula genome from swarm Bot styles, island 18 (val Sharpe 2.23, test Sharpe 2.04)
- Dec 18 22:00 UTC: A004 deployed: formula genome from swarm Core 1h triplet, island 11 (val Sharpe 1.55, test Sharpe 2.09)
- Dec 18 22:00 UTC: A003 deployed: formula genome from swarm Core 1h triplet, island 11 (val Sharpe 1.93, test Sharpe 1.90)
- Dec 18 21:00 UTC: Genome layout upgraded (new signals and risk genes); live agents carried over unchanged
- Dec 18 17:00 UTC: A002 deployed from research island 6 (val Sharpe 1.44, test Sharpe 4.48)
- Dec 18 17:00 UTC: A001 deployed from research island 11 (val Sharpe 1.25, test Sharpe 4.81)

Past-year walk-forward replay (12 months, no look-ahead): [docs/replay.md](docs/replay.md)

![replay](docs/replay.svg)

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)

High-frequency lab (5 and 15-minute bars, backtest only): [hf/docs/leaderboard.md](hf/docs/leaderboard.md)
