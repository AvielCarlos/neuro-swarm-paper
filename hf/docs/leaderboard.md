# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.67.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -2.2% | -1.81 | 6.5% |
| Buy & hold, all 6 equal weight | +2.2% | 1.21 | 14.6% |
| Buy & hold, BTC | +0.9% | 0.69 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 10.84 | 10.03 | 11.65 | 0.70 | 13.7% | +23.8% | 5.84 | 12.8% | 84% | -0.03 | 201% |
| 2 | HF 15m formulas 16 (all) | neural | 11.45 | 11.22 | 11.69 | 0.81 | 13.8% | -10.4% | -3.28 | 20.4% | 88% | 0.35 | 121% |
| 3 | HF 15m formulas 16 (all) | neural | 10.23 | 9.61 | 10.85 | 0.65 | 13.8% | -4.7% | -1.34 | 20.3% | 88% | 0.19 | 122% |
| 4 | past best | neural | 10.50 | 10.18 | 10.83 | 0.71 | 13.8% | +14.0% | 3.83 | 18.9% | 81% | -0.13 | 202% |
| 5 | past best | neural | 10.11 | 9.82 | 10.41 | 0.68 | 13.8% | +25.1% | 6.20 | 14.7% | 78% | 0.36 | 200% |
| 6 | past best | neural | 9.51 | 9.41 | 9.60 | 0.63 | 14.0% | +7.6% | 2.31 | 12.1% | 84% | 0.41 | 201% |
| 7 | past best | neural | 9.57 | 9.20 | 9.95 | 0.61 | 13.9% | +19.7% | 4.89 | 14.2% | 88% | 0.56 | 201% |
| 8 | past best | neural | 9.77 | 10.03 | 9.51 | 0.70 | 13.9% | +8.4% | 2.48 | 18.4% | 88% | 0.59 | 201% |
| 9 | past best | neural | 10.39 | 9.96 | 10.82 | 0.69 | 13.7% | +35.7% | 8.32 | 13.8% | 88% | 0.09 | 200% |
| 10 | past best | neural | 10.38 | 9.87 | 10.88 | 0.68 | 13.8% | +0.7% | 0.64 | 20.8% | 78% | 0.08 | 125% |
| 11 | past best | neural | 10.42 | 9.40 | 11.43 | 0.63 | 13.7% | +34.1% | 8.06 | 17.9% | 84% | 0.06 | 200% |
| 12 | past best | neural | 9.68 | 9.73 | 9.63 | 0.67 | 13.9% | +8.2% | 2.47 | 16.0% | 78% | 0.09 | 201% |
| 13 | past best | neural | 10.39 | 9.17 | 11.61 | 0.60 | 13.8% | +15.5% | 4.14 | 10.8% | 84% | -0.33 | 200% |
| 14 | past best | neural | 9.61 | 8.13 | 11.08 | 0.48 | 13.9% | +11.3% | 3.24 | 14.7% | 84% | 0.57 | 200% |
| 15 | past best | neural | 9.69 | 8.77 | 10.60 | 0.56 | 13.8% | -5.9% | -1.63 | 21.0% | 81% | 0.21 | 117% |

Across all 300 hall-of-fame genomes: median test Sharpe 3.00, 70% positive. Correlation between validation score and test Sharpe: 0.03 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| Funding 7d avg | 1.00 |
| News tone 24h | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Volatility regime | 1.00 |
| Donchian position | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +1.7% return, Sharpe 1.87, max drawdown 5.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 10.62 | 84% | +0.4% | 0.49 |
| 2 | -0.18·[max(Weekday cos, Wikipedia crypto attention)] +1.26·[Fear & Greed level when Nasdaq 5d return > 0] +0.64·[Fear & Greed 7d change] +1.83·[(Fear & Greed level - Long/short account ratio)] | 8.66 | 69% | +0.9% | 0.77 |
| 3 | -0.37·[Open interest 1d change] +0.09·[max(Return 3d, Bollinger %B)] -14.57·[(Long/short account ratio - S&P 500 20d return)] -0.65·[Relative strength 7d × Fibonacci level gap] | 8.38 | 75% | -1.6% | -1.21 |
| 4 | +1.00·[Coin news tone 7d] -3.54·[(Long/short account ratio - Fear & Greed level)] +0.12·[Stablecoin supply 7d change when Long/short account ratio > 0] -0.89·[Options skew 25d × Coin Wikipedia attention] | 8.37 | 72% | +2.3% | 1.69 |
| 5 | -1.94·[min(News: Adoption & partnerships, 10y yield 5d change)] -22.18·[Long/short account ratio] -1.33·[VIX level × VIX level] -0.06·[Moon phase sin (placebo) when 10y yield 5d change > 0] | 8.66 | 78% | +6.0% | 3.98 |
| 6 | -0.58·[BTC implied vol (DVOL) × Bollinger %B] -25.21·[(Long/short account ratio - Fear & Greed 7d change)] -0.47·[(Hacker News crypto attention - Weekday cos)] +0.27·[Same-hour seasonality 60d × Elliott leg extension] | 8.61 | 75% | +9.5% | 4.32 |
| 7 | +0.91·[(XS rank 30d return - BTC on-chain transactions 7d change)] -16.99·[(Long/short account ratio - DeFi TVL 7d change)] +0.57·[max(News: Fed & macro, Long/short account ratio)] | 8.66 | 78% | +8.7% | 9.88 |
| 8 | +3.22·[min(S&P 500 20d return, 10y yield 5d change)] -2.34·[Regression slope 3d] -20.28·[(Long/short account ratio - Fear & Greed level)] +0.12·[min(Regression projection 14d->3d, Ichimoku tenkan-kijun)] | 7.92 | 72% | +2.2% | 1.77 |
| 9 | +0.93·[max(Weekday sin, Elliott leg vs prior same-dir)] +0.30·[max(US dollar 5d change, Skewness 7d)] -0.05·[Donchian position when News: Lawsuits & fraud > 0] -17.63·[(Long/short account ratio - Fear & Greed level)] | 7.88 | 75% | +1.4% | 1.41 |
| 10 | -0.11·[XS rank 30d return when BTC on-chain transactions 7d change > 0] -3.13·[(Long/short account ratio - Fear & Greed level)] +0.68·[Fibonacci level gap when Return 12h > 0] +0.55·[Long/short account ratio when Elliott leg vs prior same-dir > 0] | 7.98 | 72% | +3.4% | 2.79 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 1.06, max drawdown 0.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +5.68·Mean reversion +4.44·Cascade fade +4.09·Funding carry +2.66·DCA (buy the dip) -1.93·BTC lead-lag | Past best | 2.53 | 16% | +0.1% | 1.07 |
| 2 | +2.56·Grid +1.37·Hour-of-day seasonality +1.03·Moving-average trend +0.61·RSI reversion -0.47·Funding carry | Past best | 1.20 | 3% | +0.0% | 0.00 |
| 3 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.36 | 3% | +0.0% | 0.00 |
| 4 | +7.49·Funding carry -5.21·Trend-following +3.05·Grid +2.00·Pairs / relative value +1.82·DCA (buy the dip) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +6.31·Funding carry -4.68·Trend-following -2.68·Moving-average trend +1.73·Pairs / relative value -1.27·Mean reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +6.45·Funding carry -5.14·Trend-following +1.77·Cascade fade -1.66·RSI reversion +1.63·DCA (buy the dip) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +6.45·Funding carry -5.16·Trend-following +1.90·DCA (buy the dip) -1.68·Mean reversion +1.63·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +7.05·Funding carry -4.73·Trend-following +2.01·Pairs / relative value +1.84·Grid +1.82·DCA (buy the dip) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +7.30·Funding carry -5.65·Trend-following +2.76·Grid -1.78·Moving-average trend +1.73·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +6.83·Funding carry -4.68·Trend-following +3.03·DCA (buy the dip) -2.75·Moving-average trend +1.99·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +12.2% | +7.0% | +10.7% | +4.3% |
| HF 15m formulas (all 15m) | -8.4% | -7.2% | -9.0% | -2.7% |

Species teams on the test window: neural -9.8%; formula +1.7%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.14x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.90x |
| Long/short account ratio | low | 12 | +0.17% | 1.36x |
| News: Regulation | high | 17 | -0.14% | 1.01x |
| Long/short account ratio | high | 17 | -0.13% | 1.05x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.18x |
| Implied minus realised vol | low | 83 | -0.11% | 2.04x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |
| News: ETF & institutional | low | 15 | +0.03% | 1.18x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 61 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 95 |
| val drawdown | big losses in practice | 18 |
| exposure | barely trading | 98 |
| months won | one lucky month carrying the rest | 129 |
| up and down markets | only winning in one market direction | 102 |
| deflated Sharpe | best-of-many-tries luck | 422 |
| enough trades | too few bets to judge | 93 |
| t-stat | returns not clearly above zero | 165 |
| both coin groups | edge on only a few coins | 103 |
| early and late | edge in only one stretch of time | 125 |
| reality check | luck from trying thousands of genomes (White's reality check) | 175 |
| beats null | scores luck alone reaches on scrambled history | 73 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.95 (Sharpe 0.58). **The bar for real genomes: val score above -3.95.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 8.41 | 11.48 |
| formula | - | 4.28 | 10.12 |
| style | - | 0.00 | 4.79 |

## What works with what (ledger after 22 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+2040.39); Fear & Greed 7d change + Long/short account ratio (+913.43); Long/short account ratio + Stablecoin supply 7d change (+575.46); DeFi TVL 7d change + Long/short account ratio (+378.30); Long/short account ratio + S&P 500 5d return (+245.74); Elliott leg vs prior same-dir + Long/short account ratio (+222.70).

Did not work: Fear & Greed 7d change + Funding rate (-143.81); Long/short account ratio + VIX 5d change (-71.60); Long/short account ratio + Regression projection 3d->1d (-61.68); Stablecoin supply 7d change + US dollar 5d change (-56.70); 10y yield 5d change + News tone 24h (-46.55); Autocorrelation 3d + Long/short account ratio (-37.51).

**Placebo check:** moon-phase inputs rank 57 and 73 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Return 7d, Return 12h, Coin news mentions 7d, Relative strength 1d, News: Fed & macro.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 4640 | 69.26 | -5.18 |
| 11 | 2190 | 25.88 | -3.00 |
| 12 | 2220 | 26.86 | 3.55 |
| 13 | 5830 | 19.68 | -3.00 |
| 14 | 4370 | 33.93 | 3.87 |
| 15 | 13490 | 12.83 | 1.12 |
| 16 | 3380 | 31.28 | 5.19 |
| 17 | 13640 | 7.84 | 2.13 |
| 18 | 4390 | 21.49 | -4.97 |
| 19 | 4010 | 46.52 | 3.24 |
