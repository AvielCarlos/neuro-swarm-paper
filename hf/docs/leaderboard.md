# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.32.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 2.67 | 0.0% |
| Buy & hold, all 6 equal weight | +3.6% | 1.83 | 11.3% |
| Buy & hold, BTC | +0.9% | 0.70 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 3 (formula) | formula | 3.18 | 2.14 | 4.23 | 0.09 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 5m 3 (formula) | formula | 3.27 | 4.17 | 2.37 | 0.43 | 0.4% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 3 | HF 5m 3 (formula) | formula | 1.92 | 2.04 | 1.81 | 0.08 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 2.21 | 1.68 | 2.74 | 0.07 | 0.0% | +0.0% | 2.67 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m styles 7 (formula) | formula | 1.87 | 2.10 | 1.65 | 0.08 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 5m 3 (formula) | formula | 2.28 | 3.00 | 1.57 | 0.19 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 5m 3 (formula) | formula | 1.81 | 1.08 | 2.55 | 0.02 | 1.7% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 8 | HF 5m 3 (formula) | formula | 2.61 | 3.97 | 1.25 | 0.40 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 1.85 | 2.57 | 1.13 | 0.13 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 10 | HF 5m 3 (formula) | formula | 2.36 | 4.29 | 0.43 | 0.46 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m 3 (formula) | formula | 2.34 | 3.13 | 1.56 | 0.21 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 12 | HF 5m 3 (formula) | formula | 1.47 | 1.25 | 1.69 | 0.03 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m 3 (formula) | formula | 1.51 | 1.08 | 1.93 | 0.03 | 0.9% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 14 | HF 5m 3 (formula) | formula | 1.45 | 1.96 | 0.94 | 0.07 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 5m styles 7 (formula) | formula | 1.54 | 0.81 | 2.27 | 0.02 | 0.3% | -0.0% | -0.61 | 0.3% | 2% | -0.00 | 1% |

Across all 300 hall-of-fame genomes: median test Sharpe 0.00, 7% positive. Correlation between validation score and test Sharpe: 0.46 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Regression projection 3d->1d | 0.00 |
| Funding 7d avg | 0.00 |
| Up vs down volatility 24h | 0.00 |
| News tone 24h | 0.00 |
| Return 4h | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Nasdaq 5d return | 0.00 |
| BTC buying pressure 4h | 0.00 |
| Fear & Greed level | 0.00 |
| News: Fed & macro | 0.00 |
| Return 7d | 0.00 |
| Spot ETF net flows 5d | 0.00 |
| Return 1d | 0.00 |
| Hour cos | 0.00 |
| Wikipedia attention 7d change | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 2.67, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.30·[min(Autocorrelation 3d, Bollinger %B)] +4.44·[min(Kurtosis 7d, News: Fed & macro)] +5.25·[Wikipedia crypto attention when S&P 500 5d return > 0] +4.20·[BTC implied vol (DVOL) when Trade size surprise > 0] (every 1d) | 3.18 | 2% | +0.0% | 0.00 |
| 2 | +7.00·[Cascade shock (decaying)] -1.17·[(Funding carry vs market - BTC 1h move)] +1.70·[min(RSI, VIX 5d change)] +5.16·[(Open interest 1d change - News: ETF & institutional)] (every 1d) | 3.27 | 4% | +0.0% | 0.00 |
| 3 | -2.14·[News: Adoption & partnerships when Kaufman efficiency > 0] +2.11·[Quarter-hour buying pressure 4h] +2.60·[Regression slope 3d when News tone 24h > 0] -5.13·[(Distance from 7d mean - Weekday sin)] (every 1d) | 1.92 | 2% | +0.0% | 0.00 |
| 4 | -0.62·[10y yield 5d change] +10.76·[BTC implied vol (DVOL) when Moon phase cos (placebo) > 0] -0.54·[News: Hacks & exploits] -1.63·[Halving cycle sin when Regression slope 14d > 0] (every bar) | 2.21 | 2% | +0.0% | 2.67 |
| 5 | -2.46·[min(Nasdaq 5d return, Hour cos)] +2.34·[(ADX trend strength - Open interest 1d change)] +2.15·[Relative strength 7d when Up vs down volatility 24h > 0] -0.41·[MACD hist × Return 12h] (every 1d) | 1.87 | 2% | +0.0% | 0.00 |
| 6 | +2.66·[(Variance ratio (Hurst proxy) - Volatility of volatility)] -3.41·[max(News: Regulation, Spot ETF net flows 5d)] -3.48·[Elliott leg extension × Lag gap vs BTC 4h] +4.50·[(Binance volume surprise - Weekday cos)] (every 4h) | 2.28 | 2% | +0.0% | 0.00 |
| 7 | -3.35·[(Fear & Greed 7d change - Binance volume surprise)] +2.54·[min(Trade size surprise, Fibonacci level gap)] -2.77·[BTC 1d move] -4.57·[Return 3d when Volatility of volatility > 0] (every 1d) | 1.81 | 5% | +0.0% | 0.00 |
| 8 | +4.35·[Variance ratio (Hurst proxy) when DI+ minus DI- > 0] +1.19·[Elliott phase sin] +1.35·[Buying pressure 4h when Funding rate > 0] +2.20·[max(Hacker News crypto attention, Return 3d)] (every 1d) | 2.61 | 2% | +0.0% | 0.00 |
| 9 | -1.20·[(Autocorrelation 3d - Ichimoku tenkan-kijun)] -0.29·[max(Volume surprise, Funding rate)] +1.40·[max(OBV trend, BTC on-chain transactions 7d change)] +1.70·[(Wikipedia attention 7d change - Moon phase sin (placebo))] (every 1d) | 1.85 | 3% | +0.0% | 0.00 |
| 10 | +3.30·[Trade size surprise × DI+ minus DI-] +2.86·[DeFi TVL 7d change × Hour cos] +3.09·[Hacker News crypto attention when US dollar 5d change > 0] +1.55·[XS rank 1d return × Funding rate] (every 1d) | 2.36 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 0.96 | 2% | +0.0% | 0.00 |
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
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | -0.0% | -0.0% | -0.0% | -0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.21x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.90x |
| News: Lawsuits & fraud | low | 25 | +0.09% | 0.97x |
| Implied minus realised vol | high | 33 | -0.09% | 0.90x |
| Implied minus realised vol | low | 259 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Hacks & exploits | high | 64 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.77x |
| News: Regulation | low | 61 | +0.04% | 0.98x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 386 |
| val drawdown | big losses in practice | 50 |
| exposure | barely trading | 381 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 344 |
| months won | one lucky month carrying the rest | 498 |
| up and down markets | only winning in one market direction | 408 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 379 |
| t-stat | returns not clearly above zero | 500 |
| both coin groups | edge on only a few coins | 428 |
| early and late | edge in only one stretch of time | 446 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 437 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 12.72 | 0.00 | 4.80 |
| style | 0.00 | 0.00 | 1.87 |

## What works with what (ledger after 45 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+43.22); Fear & Greed 7d change + Long/short account ratio (+18.82); Long/short account ratio + Stablecoin supply 7d change (+12.78); Long/short account ratio + News: Adoption & partnerships (+8.92); BTC implied vol (DVOL) + Stablecoin supply 7d change (+6.09); Long/short account ratio + S&P 500 5d return (+4.82).

Did not work: Hour sin + Ichimoku tenkan-kijun (-234.98); Distance from 1d mean + Relative strength 7d (-122.82); Distance from 1d mean + Return 12h (-95.37); Elliott leg extension + Hour sin (-94.25); Distance from 1d mean + Return 3d (-94.15); Bollinger %B + Return 1h (-93.55).

**Placebo check:** moon-phase inputs rank 70 and 83 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, News: Adoption & partnerships, Volatility of volatility, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 640 | 34.68 | -15.14 |
| 1 | 680 | 40.25 | -14.78 |
| 2 | 640 | -2.90 | -3.00 |
| 3 | 2160 | 1.58 | -1.25 |
| 4 | 1010 | 4.79 | -3.00 |
| 5 | 1080 | 10.86 | -7.28 |
| 6 | 550 | -0.41 | -3.00 |
| 7 | 1830 | 1.91 | -1.84 |
| 8 | 570 | -2.90 | -3.00 |
| 9 | 580 | -2.90 | -3.00 |
