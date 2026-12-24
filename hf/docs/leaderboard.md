# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.20.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.7% | -8.78 | 0.8% |
| Buy & hold, all 6 equal weight | +2.2% | 1.26 | 11.3% |
| Buy & hold, BTC | -0.5% | 0.09 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 6.26 | 7.00 | 5.52 | 0.94 | 0.4% | -1.1% | -5.79 | 1.6% | 3% | -0.07 | 9% |
| 2 | past best | formula | 3.55 | 3.04 | 4.06 | 0.20 | 3.9% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 3 | HF 15m formulas 15 (formula) | formula | 3.55 | 1.48 | 5.61 | 0.04 | 0.2% | -0.4% | -8.07 | 0.5% | 6% | 0.01 | 1% |
| 4 | HF 15m formulas 15 (formula) | formula | 2.66 | 2.67 | 2.65 | 0.15 | 0.4% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 5 | past best | formula | 2.24 | 2.09 | 2.39 | 0.08 | 0.9% | -2.2% | -5.82 | 3.0% | 2% | 0.03 | 25% |
| 6 | HF 15m formulas 15 (formula) | formula | 3.16 | 3.07 | 3.26 | 0.20 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 15m formulas 15 (formula) | formula | 2.19 | 2.30 | 2.09 | 0.11 | 0.2% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 8 | HF 15m formulas 17 (formula) | formula | 1.95 | 2.34 | 1.57 | 0.11 | 0.4% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 9 | HF 15m formulas 15 (formula) | formula | 3.17 | 2.36 | 3.98 | 0.11 | 0.8% | +0.6% | 5.61 | 0.5% | 4% | 0.01 | 1% |
| 10 | HF 15m formulas 15 (formula) | formula | 2.17 | 3.39 | 0.94 | 0.27 | 1.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 11 | HF 15m formulas 15 (formula) | formula | 1.96 | 1.73 | 2.18 | 0.05 | 0.5% | +0.0% | 1.32 | 0.2% | 2% | 0.00 | 1% |
| 12 | HF 15m formulas 15 (formula) | formula | 2.25 | 0.74 | 3.75 | 0.02 | 0.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 13 | past best | formula | 1.76 | 1.35 | 2.17 | 0.04 | 0.0% | +0.0% | 2.60 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 15m formulas 15 (formula) | formula | 2.85 | 5.69 | 0.00 | 0.79 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 15 | past best | formula | 3.35 | 3.97 | 2.74 | 0.38 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 299 hall-of-fame genomes: median test Sharpe 0.00, 16% positive. Correlation between validation score and test Sharpe: -0.11 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| News: Fed & macro | 0.00 |
| Wikipedia attention 7d change | 0.00 |
| Buying pressure 4h | 0.00 |
| News tone 24h | 0.00 |
| Same-hour seasonality 60d | 0.00 |
| OBV trend | 0.00 |
| Nasdaq 5d return | 0.00 |
| Regression projection 3d->1d | 0.00 |
| Weekday sin | 0.00 |
| BTC on-chain transactions 7d change | 0.00 |
| S&P 500 5d return | 0.00 |
| Return 4h | 0.00 |
| Elliott leg extension | 0.00 |
| Fear & Greed 7d change | 0.00 |
| Donchian position | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.7% return, Sharpe -8.78, max drawdown 0.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.43·[(Volume surprise - Nasdaq 5d return)] -3.70·[BTC implied vol (DVOL) × News: Hacks & exploits] -5.63·[Volatility regime × BTC 1d move] -1.65·[Hour cos when Moon phase sin (placebo) > 0] (every 1d) | 6.26 | 3% | -1.1% | -5.79 |
| 2 | -8.68·[Elliott leg extension × Coinbase premium vs market] -1.39·[max(Ichimoku tenkan-kijun, Funding rate)] +4.06·[min(DI+ minus DI-, Buying pressure 4h)] +0.35·[(S&P 500 5d return - Up vs down volatility 24h)] (every 1d) | 3.55 | 3% | +0.0% | 0.00 |
| 3 | +2.34·[Donchian position when Wikipedia attention 7d change > 0] -0.26·[(Hacker News crypto attention - Volatility of volatility)] -6.37·[Bollinger %B] -1.50·[min(DeFi TVL 7d change, Daily pivot distance)] (every 1d) | 3.55 | 6% | -0.4% | -8.07 |
| 4 | -1.22·[Coin Wikipedia attention when Buying pressure 4h > 0] +0.42·[min(Up vs down volatility 24h, Halving cycle cos)] -0.11·[(Long/short account ratio - Elliott phase cos)] -6.70·[min(Regression projection 14d->3d, S&P 500 5d return)] (every 1d) | 2.66 | 4% | +0.0% | 0.00 |
| 5 | +0.87·[max(Fear & Greed level, Weekday cos)] -0.36·[Open interest 1d change] -0.54·[Spot ETF net flows 5d × Elliott leg vs prior same-dir] -0.22·[Wikipedia attention 7d change] (every bar) | 2.24 | 2% | -2.2% | -5.82 |
| 6 | -4.16·[Implied minus realised vol] +1.41·[Coin Wikipedia attention × Elliott leg extension] -0.27·[Regression slope 14d × MACD hist] -0.39·[DI+ minus DI- when Coinbase premium shift > 0] (every 1d) | 3.16 | 2% | +0.0% | 0.00 |
| 7 | +2.21·[(Open interest 1d change - Fear & Greed level)] +2.97·[BTC on-chain transactions 7d change when Long/short account ratio > 0] -4.97·[(Return 12h - Relative strength 1d)] +2.56·[Ichimoku tenkan-kijun] (every 1d) | 2.19 | 6% | +0.0% | 0.00 |
| 8 | +3.67·[Lag gap vs BTC 4h] +1.85·[(Distance from 7d mean - Skewness 7d)] +4.81·[(S&P 500 20d return - Kurtosis 7d)] +20.18·[(S&P 500 20d return - Regression slope 14d)] (every 1d) | 1.95 | 4% | +0.0% | 0.00 |
| 9 | +5.49·[min(Cascade shock (decaying), BTC buying pressure 4h)] +6.53·[(Elliott leg extension - Return 3d)] -2.29·[DI+ minus DI-] -3.71·[Fibonacci level gap] (every 1d) | 3.17 | 4% | +0.6% | 5.61 |
| 10 | +2.13·[Elliott phase cos × Ichimoku tenkan-kijun] -4.75·[min(Weekday sin, Weekday sin)] -4.51·[Return 1h × Elliott leg vs prior same-dir] -2.80·[Daily pivot distance when Volume surprise > 0] (every 1d) | 2.17 | 3% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +6.91·Trend-following -3.64·Moving-average trend -2.87·Grid +1.42·DCA (buy the dip) -1.34·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +6.91·Trend-following -4.25·Moving-average trend -2.84·Grid +1.61·DCA (buy the dip) -1.23·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +21.04·Trend-following -11.73·Moving-average trend +4.72·Grid +4.59·Mean reversion +2.47·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +22.81·Trend-following -11.90·Moving-average trend +8.50·Grid +5.57·Funding carry +3.35·Mean reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +23.80·Trend-following -12.30·Moving-average trend +7.60·Grid +6.43·Funding carry +4.98·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +23.05·Trend-following -10.96·Moving-average trend +8.41·Grid +6.43·Funding carry +3.86·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +23.05·Trend-following -11.12·Moving-average trend +6.78·Grid +6.43·Funding carry +4.46·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +42.63·Trend-following -13.04·Moving-average trend +7.28·Funding carry +5.45·Cascade fade +2.62·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +39.86·Trend-following -13.17·Moving-average trend -9.53·Breakout +8.91·Mean reversion +7.16·Funding carry (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +40.88·Trend-following -13.10·Moving-average trend +6.03·Cascade fade +2.62·RSI reversion -2.54·DCA (buy the dip) (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 15m formulas (all 15m) | -0.5% | -0.5% | -0.5% | -0.5% |

Species teams on the test window: neural +0.0%; formula -0.7%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.21x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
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

499 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 389 |
| val drawdown | big losses in practice | 31 |
| exposure | barely trading | 395 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 363 |
| months won | one lucky month carrying the rest | 499 |
| up and down markets | only winning in one market direction | 421 |
| deflated Sharpe | best-of-many-tries luck | 497 |
| enough trades | too few bets to judge | 372 |
| t-stat | returns not clearly above zero | 498 |
| both coin groups | edge on only a few coins | 448 |
| early and late | edge in only one stretch of time | 481 |
| reality check | luck from trying thousands of genomes (White's reality check) | 499 |
| beats null | scores luck alone reaches on scrambled history | 448 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 24.72 | 0.00 | 6.53 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 44 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+50.84); Fear & Greed 7d change + Long/short account ratio (+29.46); Long/short account ratio + Stablecoin supply 7d change (+15.04); Long/short account ratio + News: Adoption & partnerships (+10.50); BTC implied vol (DVOL) + Stablecoin supply 7d change (+7.16); Long/short account ratio + S&P 500 5d return (+5.67).

Did not work: Hour sin + Ichimoku tenkan-kijun (-276.45); Spot ETF net flows 5d + VIX level (-109.09); Open interest 1d change + Same-hour seasonality 60d (-106.67); Funding carry vs market + Spot ETF net flows 5d (-96.57); BTC implied vol (DVOL) + Moon phase cos (placebo) (-85.17); BTC implied vol (DVOL) + Fear & Greed 7d change (-74.52).

**Placebo check:** moon-phase inputs rank 42 and 82 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Weekday cos, Volatility of volatility, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 690 | 33.93 | -13.03 |
| 11 | 710 | 36.60 | -9.53 |
| 12 | 670 | -2.90 | -3.00 |
| 13 | 1470 | 16.17 | -6.46 |
| 14 | 1100 | -0.81 | -3.00 |
| 15 | 3570 | 2.29 | -0.20 |
| 16 | 1010 | -2.90 | -3.00 |
| 17 | 3470 | 11.78 | -1.79 |
| 18 | 1070 | 13.90 | -3.00 |
| 19 | 1410 | -2.90 | -3.00 |
