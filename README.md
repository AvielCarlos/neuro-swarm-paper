# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-18 13:54 UTC. Kill switch off.

## Live paper results

No agent has passed the deploy gate yet.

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

- Dec 18 10:00 UTC: A001-A005 retired before trading: they held almost no position; exposure floor added to evolution
- Dec 18 10:00 UTC: A005 deployed from island 2 (val Sharpe 2.76, test Sharpe 3.26)
- Dec 18 10:00 UTC: A004 deployed from island 1 (val Sharpe 2.82, test Sharpe 1.45)
- Dec 18 10:00 UTC: A003 deployed from island 1 (val Sharpe 2.88, test Sharpe 3.24)
- Dec 18 10:00 UTC: A002 deployed from island 1 (val Sharpe 3.15, test Sharpe 2.98)
- Dec 18 10:00 UTC: A001 deployed from island 2 (val Sharpe 3.91, test Sharpe 1.07)

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)
