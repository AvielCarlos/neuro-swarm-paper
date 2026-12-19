# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.28.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -1.9% | -1.38 | 5.4% |
| Buy & hold, all 6 equal weight | +9.5% | 3.97 | 14.6% |
| Buy & hold, BTC | +6.8% | 2.74 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 5.64 | 5.48 | 5.80 | 0.69 | 5.4% | +4.3% | 2.33 | 14.2% | 81% | 0.27 | 92% |
| 2 | past best | neural | 5.63 | 5.63 | 5.62 | 0.06 | 4.2% | +0.3% | 0.39 | 8.1% | 62% | -0.41 | 85% |
| 3 | past best | neural | 6.40 | 5.86 | 6.95 | 0.07 | 4.3% | -4.2% | -2.09 | 11.9% | 69% | -0.40 | 91% |
| 4 | past best | neural | 6.07 | 6.05 | 6.10 | 0.07 | 3.9% | -8.0% | -4.33 | 10.9% | 69% | -0.37 | 80% |
| 5 | past best | neural | 5.67 | 5.51 | 5.83 | 0.05 | 3.1% | -2.5% | -1.69 | 6.6% | 75% | -0.36 | 60% |
| 6 | HF 5m 3 (formula) | formula | 6.03 | 5.60 | 6.46 | 0.71 | 2.4% | +6.4% | 6.65 | 3.5% | 62% | 0.04 | 39% |
| 7 | past best | neural | 5.79 | 5.49 | 6.09 | 0.05 | 5.1% | -2.9% | -1.30 | 9.8% | 59% | -0.53 | 86% |
| 8 | past best | formula | 5.67 | 5.48 | 5.87 | 0.69 | 3.4% | +9.6% | 5.46 | 6.6% | 56% | 0.13 | 71% |
| 9 | past best | neural | 6.11 | 6.81 | 5.41 | 0.11 | 3.2% | -7.3% | -5.07 | 8.8% | 69% | -0.39 | 61% |
| 10 | past best | formula | 5.67 | 5.44 | 5.90 | 0.69 | 2.8% | +8.0% | 5.74 | 5.2% | 56% | 0.09 | 57% |
| 11 | past best | formula | 5.63 | 5.41 | 5.85 | 0.69 | 3.4% | +9.5% | 5.32 | 6.9% | 56% | 0.16 | 72% |
| 12 | HF 5m 3 (formula) | formula | 6.77 | 6.98 | 6.56 | 0.83 | 2.9% | +7.3% | 6.86 | 4.7% | 72% | 0.06 | 43% |
| 13 | past best | formula | 5.74 | 6.09 | 5.40 | 0.75 | 2.5% | -6.9% | -7.73 | 7.2% | 66% | -0.25 | 40% |
| 14 | past best | formula | 5.62 | 5.39 | 5.84 | 0.68 | 2.9% | +8.0% | 5.35 | 5.7% | 56% | 0.13 | 60% |
| 15 | past best | formula | 5.60 | 5.37 | 5.83 | 0.68 | 2.7% | +7.2% | 5.33 | 5.2% | 56% | 0.12 | 54% |

Across all 299 hall-of-fame genomes: median test Sharpe -3.77, 13% positive. Correlation between validation score and test Sharpe: 0.55 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Coin Wikipedia attention | 1.00 |
| Skewness 7d | 1.00 |
| Weekday cos | 1.00 |
| Regression slope 14d | 1.00 |
| Halving cycle sin | 1.00 |
| Hour cos | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Donchian position | 1.00 |
| S&P 500 20d return | 1.00 |
| Regression projection 3d->1d | 1.00 |
| Fear & Greed level | 1.00 |
| Elliott leg vs prior same-dir | 1.00 |
| Distance from 7d mean | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.6% return, Sharpe 5.19, max drawdown 5.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.72·[XS rank 30d return × DeFi TVL 7d change] +0.91·[(Stablecoin supply 7d change - Long/short account ratio)] -0.09·[Funding 7d avg when Coin Wikipedia attention > 0] +5.81·[Wikipedia crypto attention × 10y yield 5d change] | 5.64 | 81% | +4.3% | 2.33 |
| 2 | -3.09·[(Long/short account ratio - Wikipedia crypto attention)] +2.33·[News tone shift (24h vs 7d)] +0.16·[(News tone shift (24h vs 7d) - Relative strength 7d)] +0.77·[Elliott phase cos] | 6.03 | 62% | +6.4% | 6.65 |
| 3 | +10.48·[(Stablecoin supply 7d change - Long/short account ratio)] +1.80·[Fear & Greed 7d change when Funding 7d avg > 0] +0.47·[min(Return 1h, Cascade shock (decaying))] | 5.67 | 56% | +9.6% | 5.46 |
| 4 | -0.91·[(Trend 30d (vol-scaled) - Elliott phase cos)] +58.25·[(Stablecoin supply 7d change - Long/short account ratio)] +3.11·[max(Fibonacci level gap, Relative strength 7d)] +2.53·[Regression projection 3d->1d × Volatility of volatility] | 5.67 | 56% | +8.0% | 5.74 |
| 5 | -0.91·[max(Trend 30d (vol-scaled), Skewness 7d)] +54.35·[(Stablecoin supply 7d change - Long/short account ratio)] +3.11·[max(Elliott phase sin, ADX trend strength)] -0.14·[Regression projection 3d->1d × Volatility of volatility] | 5.63 | 56% | +9.5% | 5.32 |
| 6 | -4.56·[(Long/short account ratio - Wikipedia crypto attention)] +1.14·[Funding carry vs market] -1.39·[max(News tone 24h, Open interest 1d change)] +0.17·[VIX 5d change] | 6.77 | 72% | +7.3% | 6.86 |
| 7 | +42.41·[(DeFi TVL 7d change - Funding 7d avg)] +1.15·[Regression slope 14d × Nasdaq 5d return] -2.06·[VIX 5d change when Skewness 7d > 0] +1.17·[min(Lag gap vs BTC 4h, Daily pivot distance)] | 5.74 | 66% | -6.9% | -7.73 |
| 8 | -0.43·[max(Weekday sin, RSI)] +47.24·[(Stablecoin supply 7d change - Long/short account ratio)] -0.88·[min(Wikipedia crypto attention, Return 1d)] -1.45·[min(Nasdaq 5d return, Hour cos)] | 5.62 | 56% | +8.0% | 5.35 |
| 9 | +1.23·[Regression slope 3d when Regression projection 3d->1d > 0] +20.65·[(Stablecoin supply 7d change - Long/short account ratio)] -0.26·[Return 1h when Kaufman efficiency > 0] -0.56·[min(Kaufman efficiency, News: ETF & institutional)] | 5.60 | 56% | +7.2% | 5.33 |
| 10 | +33.48·[(Coin news tone 7d - Long/short account ratio)] +5.31·[Stablecoin supply 7d change] -0.38·[(Coin Wikipedia attention - Elliott phase sin)] +1.53·[US dollar 5d change when Kaufman efficiency > 0] | 5.51 | 69% | +9.2% | 6.10 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.3% return, Sharpe -6.56, max drawdown 3.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +10.98·Funding carry -3.50·Moving-average trend -2.26·DCA (buy the dip) -1.43·Momentum rotation -1.06·RSI reversion | HF 5m styles | 4.74 | 53% | -3.3% | -7.61 |
| 2 | +10.88·Funding carry -2.45·Moving-average trend +1.61·Cascade fade +1.27·Grid -1.18·DCA (buy the dip) | HF 5m styles | 4.70 | 56% | -2.9% | -8.57 |
| 3 | +12.15·Funding carry -3.05·Moving-average trend +2.42·Cascade fade +1.83·Grid -1.57·BTC lead-lag | HF 5m styles | 4.62 | 59% | -2.1% | -6.33 |
| 4 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | HF 5m styles | 4.97 | 50% | -1.7% | -5.05 |
| 5 | +16.11·Funding carry +4.75·Cascade fade -3.31·Trend-following -2.43·Moving-average trend +2.38·Pairs / relative value | HF 5m styles | 3.49 | 59% | -1.5% | -3.91 |
| 6 | +10.32·Funding carry -1.76·Moving-average trend -1.35·DCA (buy the dip) -0.75·Mean reversion -0.71·BTC lead-lag | HF 5m styles | 4.86 | 53% | -1.7% | -6.49 |
| 7 | +8.96·Funding carry -2.55·Moving-average trend +1.57·Cascade fade -1.08·DCA (buy the dip) -1.06·Momentum rotation | HF 5m styles | 4.55 | 53% | -3.6% | -9.68 |
| 8 | +11.89·Funding carry -2.73·Moving-average trend +2.18·Cascade fade -1.66·BTC lead-lag +1.46·Mean reversion | HF 5m styles | 4.15 | 56% | -3.0% | -6.64 |
| 9 | +10.07·Funding carry -2.78·Moving-average trend -2.09·DCA (buy the dip) -1.14·BTC lead-lag +1.10·Cascade fade | HF 5m styles | 4.62 | 56% | -2.6% | -8.09 |
| 10 | +12.10·Funding carry +2.07·Mean reversion -2.04·Moving-average trend -1.47·RSI reversion +1.42·Grid | HF 5m styles | 5.03 | 56% | -1.8% | -5.90 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +6.4% | +5.3% | +6.1% | +4.1% |
| HF 5m styles (all 5m) | +2.3% | +2.2% | +2.2% | +0.5% |

Species teams on the test window: neural -3.4%; formula +7.6%; style -2.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.15x |
| BTC implied vol (DVOL) | high | 31 | -0.22% | 1.88x |
| Long/short account ratio | low | 12 | +0.17% | 1.38x |
| Implied minus realised vol | low | 81 | -0.16% | 2.03x |
| News: Regulation | high | 17 | -0.14% | 1.03x |
| Long/short account ratio | high | 17 | -0.13% | 1.06x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.20x |
| News: Regulation | low | 17 | +0.08% | 0.87x |
| Headline volume 24h | low | 17 | -0.08% | 0.79x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.68x |
| News: Hacks & exploits | high | 17 | +0.05% | 1.26x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.82x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.20x |

## Luck filter (every check a genome must pass before it can go live)

499 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 75 |
| val drawdown | big losses in practice | 0 |
| exposure | barely trading | 103 |
| months won | one lucky month carrying the rest | 256 |
| up and down markets | only winning in one market direction | 80 |
| deflated Sharpe | best-of-many-tries luck | 494 |
| enough trades | too few bets to judge | 76 |
| t-stat | returns not clearly above zero | 352 |
| both coin groups | edge on only a few coins | 114 |
| early and late | edge in only one stretch of time | 116 |
| reality check | luck from trying thousands of genomes (White's reality check) | 499 |
| beats null | scores luck alone reaches on scrambled history | 306 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -0.71 (Sharpe 4.74). **The bar for real genomes: val score above -0.71.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 34.17 | 4.14 |
| formula | - | 34.68 | 3.69 |
| style | - | 32.70 | 2.63 |

## What works with what (ledger after 7 batch(es), older votes fade)

Worked best together: 10y yield 5d change + Wikipedia crypto attention (+10.68); News: Adoption & partnerships + Regression projection 14d->3d (+4.06); Fear & Greed level + Weekday cos (+2.55); Halving cycle sin + News tone shift (24h vs 7d) (+2.05); News: ETF & institutional + US dollar 5d change (+0.80); Headline volume 24h + Moon phase cos (placebo) (+0.75).

Did not work: Fear & Greed 7d change + Funding rate (-1420.71); 10y yield 5d change + News tone 24h (-532.87); DeFi TVL 7d change + US dollar 5d change (-511.31); Long/short account ratio + Wikipedia attention 7d change (-493.05); Long/short account ratio + S&P 500 20d return (-491.05); Fear & Greed 7d change + Long/short account ratio (-416.79).

**Placebo check:** moon-phase inputs rank 33 and 73 of 93 (attention 0.12 / 0.00). A high rank would mean genomes are fitting noise.

Least used: MACD hist, Fibonacci level gap, Weekday sin, BTC 1h move, Nasdaq 5d return, Coin news tone 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 6200 | 83.81 | -4.84 |
| 1 | 6210 | 114.36 | -30.58 |
| 2 | 2190 | 23.53 | -0.09 |
| 3 | 7990 | 8.50 | 0.88 |
| 4 | 3720 | 36.83 | -0.10 |
| 5 | 5960 | 9.12 | 0.01 |
| 6 | 3650 | 37.99 | -0.20 |
| 7 | 9700 | 9.54 | 0.60 |
| 8 | 3240 | 27.99 | -0.98 |
| 9 | 4760 | 34.50 | -0.23 |
