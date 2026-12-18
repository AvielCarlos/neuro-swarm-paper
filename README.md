# Neuro-swarm paper trader

**Paper trading only.** No exchange account, no API keys, no orders. Simulated $10,000 per agent on free Coinbase public hourly candles (BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT), with 0.2% cost per trade side and financing on leverage and shorts.

Updated 2026-12-18 10:25 UTC. Kill switch off.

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

- Dec 18 06:00 UTC: research finished: no genome passed both validation and test, nothing deployed yet

Overnight research results and top performers: [docs/leaderboard.md](docs/leaderboard.md)
