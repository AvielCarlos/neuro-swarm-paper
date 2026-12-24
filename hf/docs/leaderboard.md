# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.69.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +4.7% | 2.31 | 10.6% |
| Buy & hold, BTC | +3.0% | 1.53 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | style | 3.00 | 3.23 | 2.77 | 0.28 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 15m formulas 17 (formula) | formula | 2.69 | 0.91 | 4.46 | 0.02 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 15m formulas 17 (formula) | formula | 2.30 | 1.67 | 2.93 | 0.02 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 15m formulas 17 (formula) | formula | 2.52 | 0.83 | 4.20 | 0.02 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 15m formulas 17 (formula) | formula | 2.65 | 2.14 | 3.17 | 0.08 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 17 (formula) | formula | 2.49 | 4.98 | 0.00 | 0.62 | 1.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 15m formulas 17 (formula) | formula | 1.51 | 1.40 | 1.63 | 0.04 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 15m formulas 17 (formula) | formula | 1.78 | 2.61 | 0.94 | 0.13 | 0.7% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 9 | HF 15m formulas 17 (formula) | formula | 2.18 | 3.45 | 0.92 | 0.27 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 15m formulas 15 (formula) | formula | 1.63 | 1.82 | 1.43 | 0.06 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 15m formulas 17 (formula) | formula | 2.32 | 0.89 | 3.75 | 0.02 | 0.4% | +0.1% | 3.45 | 0.1% | 3% | 0.00 | 1% |
| 12 | past best | formula | 3.64 | 2.60 | 4.69 | 0.13 | 1.4% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 13 | HF 15m formulas 17 (formula) | formula | 2.06 | 0.00 | 4.12 | 0.00 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 15m formulas 15 (formula) | formula | 2.03 | 2.60 | 1.47 | 0.14 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | past best | formula | 2.01 | 0.00 | 4.02 | 0.00 | 2.7% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |

Across all 299 hall-of-fame genomes: median test Sharpe 0.00, 10% positive. Correlation between validation score and test Sharpe: 0.36 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| News tone 24h | 0.00 |
| XS rank 30d return | 0.00 |
| Hour cos | 0.00 |
| Kurtosis 7d | 0.00 |
| Long/short account ratio | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Daily pivot distance | 0.00 |
| Permutation entropy 2d | 0.00 |
| Fear & Greed level | 0.00 |
| XS rank 1d return | 0.00 |
| Return 1d | 0.00 |
| Elliott leg extension | 0.00 |
| Binance volume surprise | 0.00 |
| Market dispersion | 0.00 |
| Volatility regime | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +2.66·[Bollinger %B × BTC implied vol (DVOL)] +1.35·[Return 12h] -0.57·[Binance volume surprise] -1.81·[Open interest 1d change × Return 7d] (every 1d) | 2.69 | 2% | +0.0% | 0.00 |
| 2 | +2.81·[min(Funding rate, Hour sin)] -2.74·[(Funding carry vs market - Coinbase premium shift)] +0.58·[min(Daily pivot distance, XS rank 1d return)] (every 1d) | 2.30 | 2% | +0.0% | 0.00 |
| 3 | +2.39·[RSI] -0.10·[max(News: Regulation, XS rank 1d return)] -1.59·[(Correlation to BTC 7d - Coin news mentions 7d)] -6.09·[DI+ minus DI- × Implied minus realised vol] (every 1d) | 2.52 | 2% | +0.0% | 0.00 |
| 4 | +1.58·[BTC implied vol (DVOL) × Coin news tone 7d] +1.04·[MACD hist × XS rank 30d return] -0.51·[(Same-hour seasonality 60d - Nasdaq 5d return)] +0.38·[min(Trend 30d (vol-scaled), Volatility regime)] (every 1d) | 2.65 | 2% | +0.0% | 0.00 |
| 5 | +1.38·[BTC buying pressure 4h when News tone 24h > 0] -2.76·[Skewness 7d when Variance ratio (Hurst proxy) > 0] -3.95·[Elliott phase sin × Coinbase premium vs market] +1.23·[Skewness 7d when XS rank 1d return > 0] (every 1d) | 2.49 | 2% | +0.0% | 0.00 |
| 6 | +1.75·[10y yield 5d change] +3.12·[min(Funding rate, Nasdaq 5d return)] -1.89·[max(Halving cycle cos, BTC implied vol (DVOL))] -0.97·[Regression projection 3d->1d × Fear & Greed 7d change] (every 1d) | 1.51 | 2% | +0.0% | 0.00 |
| 7 | +2.95·[BTC implied vol (DVOL) when Trade size surprise > 0] -1.93·[Long/short account ratio × US dollar 5d change] -1.21·[min(Relative strength 7d, BTC hash rate 14d change)] +3.78·[Regression projection 14d->3d] (every 1d) | 1.78 | 5% | +0.0% | 0.00 |
| 8 | -1.71·[Halving cycle sin when Hour cos > 0] -1.11·[Trend 30d (vol-scaled) when Ichimoku tenkan-kijun > 0] -2.82·[Return 7d when Hour cos > 0] -0.31·[Same-hour seasonality 60d] (every 1d) | 2.18 | 2% | +0.0% | 0.00 |
| 9 | -0.43·[(Hacker News crypto attention - Buying pressure 4h)] +0.61·[min(Market dispersion, Funding rate)] -0.57·[News: Lawsuits & fraud] +6.93·[max(Return 3d, Implied minus realised vol)] (every 1d) | 1.63 | 2% | +0.0% | 0.00 |
| 10 | +1.56·[News: Lawsuits & fraud] -0.76·[max(Regression slope 3d, Spot ETF net flows 5d)] -5.22·[max(Implied minus realised vol, DI+ minus DI-)] +0.97·[min(Regression slope 14d, Spot ETF net flows 5d)] (every 1d) | 2.32 | 3% | +0.1% | 3.45 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 3.00 | 2% | +0.0% | 0.00 |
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
| News: Lawsuits & fraud | low | 25 | +0.09% | 0.98x |
| Implied minus realised vol | high | 33 | -0.09% | 0.90x |
| Implied minus realised vol | low | 259 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Hacks & exploits | high | 64 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.78x |
| News: Regulation | low | 61 | +0.04% | 0.99x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

499 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 408 |
| val drawdown | big losses in practice | 76 |
| exposure | barely trading | 378 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 367 |
| months won | one lucky month carrying the rest | 499 |
| up and down markets | only winning in one market direction | 434 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 375 |
| t-stat | returns not clearly above zero | 499 |
| both coin groups | edge on only a few coins | 460 |
| early and late | edge in only one stretch of time | 477 |
| reality check | luck from trying thousands of genomes (White's reality check) | 499 |
| beats null | scores luck alone reaches on scrambled history | 431 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 36.61 | 0.00 | 3.09 |
| style | 0.00 | 0.00 | 3.31 |

## What works with what (ledger after 52 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+13.85); Long/short account ratio + Stablecoin supply 7d change (+4.10); Long/short account ratio + News: Adoption & partnerships (+2.86); BTC implied vol (DVOL) + Stablecoin supply 7d change (+1.95); Long/short account ratio + News: Hacks & exploits (+1.38); Long/short account ratio + S&P 500 5d return (+0.83).

Did not work: MACD hist + Return 1d (-264.74); Ichimoku tenkan-kijun + Return 3d (-214.79); DI+ minus DI- + Volatility regime (-214.12); Elliott phase cos + MACD hist (-175.14); Return 1h + Return 3d (-172.52); DI+ minus DI- + RSI (-169.96).

**Placebo check:** moon-phase inputs rank 21 and 78 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, News: Adoption & partnerships, Volatility of volatility, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 530 | 38.01 | -11.58 |
| 11 | 560 | 43.82 | -12.16 |
| 12 | 410 | -2.90 | -3.00 |
| 13 | 800 | 14.40 | -9.27 |
| 14 | 530 | -2.90 | -3.00 |
| 15 | 2050 | 7.82 | -2.12 |
| 16 | 440 | 9.58 | -3.00 |
| 17 | 2120 | 1.52 | -1.78 |
| 18 | 450 | 2.24 | -3.00 |
| 19 | 430 | -2.90 | -3.00 |
