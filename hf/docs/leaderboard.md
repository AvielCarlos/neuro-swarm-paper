# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.67.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +6.3% | 2.96 | 10.6% |
| Buy & hold, BTC | +4.8% | 2.25 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 2.85 | 2.82 | 2.87 | 0.19 | 1.8% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 15m formulas 15 (formula) | formula | 2.74 | 3.91 | 1.57 | 0.38 | 1.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | past best | style | 2.48 | 2.98 | 1.98 | 0.24 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 15m formulas 17 (formula) | formula | 2.84 | 2.80 | 2.87 | 0.17 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 15m formulas 15 (formula) | formula | 2.01 | 2.07 | 1.95 | 0.06 | 0.8% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 6 | HF 15m formulas 17 (formula) | formula | 2.27 | 1.19 | 3.35 | 0.03 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 15m formulas 15 (formula) | formula | 1.52 | 1.64 | 1.41 | 0.05 | 1.7% | +0.0% | 0.21 | 0.5% | 3% | 0.01 | 2% |
| 8 | past best | formula | 1.70 | 3.41 | 0.00 | 0.27 | 1.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 15m formulas 17 (formula) | formula | 1.87 | 2.49 | 1.25 | 0.12 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 10 | past best | formula | 1.64 | 2.58 | 0.69 | 0.13 | 1.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 15m formulas 17 (formula) | formula | 1.57 | 3.13 | 0.00 | 0.21 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | past best | formula | 1.14 | 2.29 | 0.00 | 0.10 | 2.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 13 | HF 15m formulas 15 (formula) | formula | 1.48 | 2.53 | 0.42 | 0.13 | 1.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 15m formulas 15 (formula) | formula | 0.87 | 1.75 | 0.00 | 0.06 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 15m formulas 15 (formula) | formula | 1.13 | 2.26 | 0.00 | 0.10 | 1.8% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |

Across all 298 hall-of-fame genomes: median test Sharpe 0.00, 22% positive. Correlation between validation score and test Sharpe: 0.10 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Elliott phase cos | 0.00 |
| Return 1d | 0.00 |
| Spot ETF net flows 5d | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Hour cos | 0.00 |
| BTC 1d move | 0.00 |
| RSI | 0.00 |
| Return 3d | 0.00 |
| Weekday sin | 0.00 |
| XS rank 30d return | 0.00 |
| Ichimoku cloud distance | 0.00 |
| S&P 500 5d return | 0.00 |
| XS rank 1d return | 0.00 |
| S&P 500 20d return | 0.00 |
| Buying pressure 1h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -10.63·[Return 12h × Funding rate] +0.51·[min(Skewness 7d, Coinbase premium vs market)] -1.58·[(Bollinger %B - Weekday cos)] +0.63·[max(Fear & Greed level, Weekday cos)] (every 1d) | 2.85 | 2% | +0.0% | 0.00 |
| 2 | -13.79·[Elliott leg extension when Distance from 1d mean > 0] -0.45·[min(Regression projection 3d->1d, Volatility of volatility)] -0.46·[Return 7d] +1.42·[Moon phase cos (placebo) × Funding 7d avg] (every 1d) | 2.74 | 2% | +0.0% | 0.00 |
| 3 | +1.18·[min(Funding 7d avg, Stablecoin supply 7d change)] +0.19·[min(Fibonacci level gap, Coin Wikipedia attention)] +1.90·[Nasdaq 5d return × Fear & Greed level] +1.57·[BTC implied vol (DVOL) when Funding carry vs market > 0] (every 1d) | 2.84 | 2% | +0.0% | 0.00 |
| 4 | -3.42·[Permutation entropy 2d × Same-hour seasonality 60d] -0.39·[max(News tone 24h, Nasdaq 5d return)] -1.13·[Skewness 7d] -1.35·[min(Wikipedia attention 7d change, BTC implied vol (DVOL))] (every 1d) | 2.01 | 4% | +0.0% | 0.00 |
| 5 | +1.92·[min(BTC on-chain transactions 7d change, VIX 5d change)] -2.37·[US dollar 5d change when Permutation entropy 2d > 0] +2.22·[min(BTC on-chain transactions 7d change, Bollinger %B)] -1.87·[Spot ETF net flows 5d when Stablecoin supply 7d change > 0] (every 1d) | 2.27 | 2% | +0.0% | 0.00 |
| 6 | -12.98·[max(MACD hist, Fibonacci level gap)] -3.05·[Kurtosis 7d × Correlation to BTC 7d] -2.29·[Return 1d] -3.93·[Funding carry vs market when Trade size surprise > 0] (every 1d) | 1.52 | 3% | +0.0% | 0.21 |
| 7 | +1.04·[(Moon phase sin (placebo) - Nasdaq 5d return)] +0.93·[(ADX trend strength - VIX 5d change)] -1.98·[max(Ichimoku cloud distance, News tone 24h)] -5.81·[Elliott leg extension when Ichimoku tenkan-kijun > 0] (every 1d) | 1.70 | 2% | +0.0% | 0.00 |
| 8 | +0.78·[max(Nasdaq 5d return, BTC on-chain transactions 7d change)] -4.58·[Weekday cos when Funding 7d avg > 0] -0.67·[min(Bollinger %B, Volatility of volatility)] -1.93·[ADX trend strength × News: ETF & institutional] (every 1d) | 1.87 | 3% | +0.0% | 0.00 |
| 9 | +1.38·[BTC buying pressure 4h when News tone 24h > 0] -2.76·[Skewness 7d when Variance ratio (Hurst proxy) > 0] -3.95·[Elliott phase sin × Coinbase premium vs market] +1.23·[Skewness 7d when XS rank 1d return > 0] (every 1d) | 1.64 | 2% | +0.0% | 0.00 |
| 10 | -2.12·[Spot ETF net flows 5d when Trend 30d (vol-scaled) > 0] -2.02·[Nasdaq 5d return when Kaufman efficiency > 0] -0.81·[(Buying pressure vs market 24h - VIX level)] +1.57·[min(Skewness 7d, Headline volume 24h)] (every 1d) | 1.57 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 2.48 | 2% | +0.0% | 0.00 |
| 2 | +6.91·Trend-following -3.64·Moving-average trend -2.87·Grid +1.42·DCA (buy the dip) -1.34·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +6.91·Trend-following -4.25·Moving-average trend -2.84·Grid +1.61·DCA (buy the dip) -1.23·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +21.04·Trend-following -11.73·Moving-average trend +4.72·Grid +4.59·Mean reversion +2.47·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +22.81·Trend-following -11.90·Moving-average trend +8.50·Grid +5.57·Funding carry +3.35·Mean reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +23.80·Trend-following -12.30·Moving-average trend +7.60·Grid +6.43·Funding carry +4.98·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +23.05·Trend-following -10.96·Moving-average trend +8.41·Grid +6.43·Funding carry +3.86·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +23.05·Trend-following -11.12·Moving-average trend +6.78·Grid +6.43·Funding carry +4.46·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +42.63·Trend-following -13.04·Moving-average trend +7.28·Funding carry +5.45·Cascade fade +2.62·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +39.86·Trend-following -13.17·Moving-average trend -9.53·Breakout +8.91·Mean reversion +7.16·Funding carry (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 15m formulas (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| News: Lawsuits & fraud | low | 25 | +0.09% | 0.97x |
| Implied minus realised vol | high | 33 | -0.09% | 0.90x |
| Implied minus realised vol | low | 259 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Hacks & exploits | high | 64 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.77x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| News: Regulation | low | 61 | +0.04% | 0.99x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

498 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 297 |
| val drawdown | big losses in practice | 64 |
| exposure | barely trading | 262 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 209 |
| months won | one lucky month carrying the rest | 498 |
| up and down markets | only winning in one market direction | 339 |
| deflated Sharpe | best-of-many-tries luck | 498 |
| enough trades | too few bets to judge | 256 |
| t-stat | returns not clearly above zero | 470 |
| both coin groups | edge on only a few coins | 358 |
| early and late | edge in only one stretch of time | 383 |
| reality check | luck from trying thousands of genomes (White's reality check) | 498 |
| beats null | scores luck alone reaches on scrambled history | 437 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 23.68 | 0.00 | 3.37 |
| style | 0.00 | 0.00 | 3.03 |

## What works with what (ledger after 54 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+10.01); Long/short account ratio + Stablecoin supply 7d change (+2.96); Long/short account ratio + News: Adoption & partnerships (+2.07); BTC implied vol (DVOL) + Stablecoin supply 7d change (+1.41); Long/short account ratio + News: Hacks & exploits (+0.99); Long/short account ratio + S&P 500 5d return (+0.60).

Did not work: Return 3d + Return 4h (-194.45); MACD hist + Return 1d (-191.27); Elliott leg extension + Return 7d (-169.12); Ichimoku tenkan-kijun + Return 3d (-155.19); DI+ minus DI- + Volatility regime (-154.70); Elliott leg vs prior same-dir + Return 3d (-138.67).

**Placebo check:** moon-phase inputs rank 4 and 40 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 940 | 95.00 | -16.34 |
| 11 | 1040 | 43.69 | -13.40 |
| 12 | 670 | -2.90 | -3.00 |
| 13 | 1650 | 12.00 | -8.29 |
| 14 | 1290 | 20.88 | -6.58 |
| 15 | 2880 | 10.03 | -1.26 |
| 16 | 860 | 21.55 | -3.00 |
| 17 | 2850 | 12.39 | -1.67 |
| 18 | 810 | -2.90 | -3.00 |
| 19 | 1070 | 9.14 | -5.31 |
