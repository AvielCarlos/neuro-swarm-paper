# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-18 19:10 UTC. Kill switch off.

## Live paper results (0.1 days since first deploy, Dec 18 14:00 UTC)

![equity](docs/equity.svg)

Blue = swarm consensus (average of live agents), grey = individual agents.

| Strategy | Equity | Return | Sharpe (ann.) | Max drawdown |
|---|---:|---:|---:|---:|
| **Swarm consensus** | $10,000 | +0.0% | 2.25 | 0.0% |
| Buy & hold, all 20 coins | $10,166 | +1.7% | 117.81 | 0.0% |
| Buy & hold BTC | $10,203 | +2.0% | 127.84 | 0.0% |

Sharpe on under ~2 weeks of hourly data is mostly noise; read it at the 30-day mark.

## Agents

| Agent | Status | Born (UTC) | Equity | Return | Sharpe | Max DD | Val Sharpe at deploy |
|---|---|---|---:|---:|---:|---:|---:|
| A001 | live | Dec 18 14:00 | $9,953 | -0.5% | -59.30 | 0.5% | 3.11 |
| A002 | live | Dec 18 14:00 | $10,003 | +0.0% | 3.01 | 0.3% | 2.94 |
| A003 | live | Dec 18 17:00 | $10,000 | +0.0% | 0.00 | 0.0% | 2.50 |

## Evolution

60 generations so far, population 128. Fitness = Sharpe minus a drawdown penalty, blended across 30-day folds with the worst fold weighted half, so a genome has to work in every regime.

| Run (UTC) | Generations | Best fitness | Median | Best val Sharpe | Passed gate | Deployed |
|---|---:|---:|---:|---:|---:|---|
| Dec 18 17:00 | 60 | 1.27 | 0.82 | 2.50 | 6 | A003 |

## Hard limits

- Gross leverage capped at 2.0x (simulated).
- Any agent that falls 20% from its peak is flattened and frozen for good.
- If the swarm consensus falls 25% from its peak, the kill switch trips and everything goes flat.
- Manual kill switch: add a file named `KILL_SWITCH` to the repo root (see KILL_SWITCH.md).
- Deploy gate: validation Sharpe at least 0.5 and validation drawdown at most 15% on 45 days evolution never trained on; at most 8 live agents.

## Recent events

- Dec 18 17:00 UTC: A003 deployed (val Sharpe 2.50, val DD 12.9%)
- Dec 18 14:00 UTC: A002 deployed from research island 7 (val Sharpe 2.94, test Sharpe 3.31)
- Dec 18 14:00 UTC: A001 deployed from research island 3 (val Sharpe 3.11, test Sharpe 0.21)

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)
