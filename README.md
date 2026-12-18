# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-18 13:21 UTC. Kill switch off.

## Live paper results (0.0 days since first deploy, Dec 18 10:00 UTC)

![equity](docs/equity.svg)

Blue = swarm consensus (average of live agents), grey = individual agents.

| Strategy | Equity | Return | Sharpe (ann.) | Max drawdown |
|---|---:|---:|---:|---:|
| **Swarm consensus** | $10,000 | +0.0% | 0.00 | 0.0% |
| Buy & hold BTC/ETH/SOL | $10,000 | +0.0% | 0.00 | 0.0% |
| Buy & hold BTC | $10,000 | +0.0% | 0.00 | 0.0% |

Sharpe on under ~2 weeks of hourly data is mostly noise; read it at the 30-day mark.

## Agents

| Agent | Status | Born (UTC) | Equity | Return | Sharpe | Max DD | Val Sharpe at deploy |
|---|---|---|---:|---:|---:|---:|---:|
| A001 | live | Dec 18 10:00 | $10,000 | +0.0% | 0.00 | 0.0% | 3.90 |
| A002 | live | Dec 18 10:00 | $10,000 | +0.0% | 0.00 | 0.0% | 3.15 |
| A003 | live | Dec 18 10:00 | $10,000 | +0.0% | 0.00 | 0.0% | 2.88 |
| A004 | live | Dec 18 10:00 | $10,000 | +0.0% | 0.00 | 0.0% | 2.82 |
| A005 | live | Dec 18 10:00 | $10,000 | +0.0% | 0.00 | 0.0% | 2.76 |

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

- Dec 18 10:00 UTC: A005 deployed from island 2 (val Sharpe 2.76, test Sharpe 3.26)
- Dec 18 10:00 UTC: A004 deployed from island 1 (val Sharpe 2.82, test Sharpe 1.45)
- Dec 18 10:00 UTC: A003 deployed from island 1 (val Sharpe 2.88, test Sharpe 3.24)
- Dec 18 10:00 UTC: A002 deployed from island 1 (val Sharpe 3.15, test Sharpe 2.98)
- Dec 18 10:00 UTC: A001 deployed from island 2 (val Sharpe 3.91, test Sharpe 1.07)

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)
