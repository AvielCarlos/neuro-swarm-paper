# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.43.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +8.5% | 3.85 | 10.6% |
| Buy & hold, BTC | +6.8% | 3.04 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 17 (formula) | formula | 3.26 | 3.43 | 3.09 | 0.27 | 0.5% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 2 | HF 15m formulas 15 (formula) | formula | 3.47 | 4.23 | 2.71 | 0.44 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 3 | HF 15m formulas 15 (formula) | formula | 2.87 | 2.65 | 3.10 | 0.14 | 0.2% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 4 | HF 15m formulas 17 (formula) | formula | 2.56 | 2.46 | 2.65 | 0.12 | 2.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 5 | HF 15m formulas 15 (formula) | formula | 3.05 | 2.94 | 3.17 | 0.17 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 15 (formula) | formula | 2.50 | 1.68 | 3.31 | 0.05 | 1.0% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 7 | HF 15m formulas 15 (formula) | formula | 2.46 | 1.85 | 3.07 | 0.06 | 1.1% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 8 | HF 15m formulas 15 (formula) | formula | 2.85 | 1.54 | 4.17 | 0.05 | 0.3% | -0.0% | -0.29 | 0.8% | 4% | 0.01 | 7% |
| 9 | HF 15m formulas 15 (formula) | formula | 2.32 | 1.49 | 3.16 | 0.04 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 15m formulas 15 (formula) | formula | 2.07 | 2.22 | 1.93 | 0.10 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 15m formulas 15 (formula) | formula | 2.61 | 1.18 | 4.04 | 0.02 | 1.6% | -0.8% | -4.96 | 1.0% | 4% | -0.00 | 5% |
| 12 | HF 15m formulas 17 (formula) | formula | 2.22 | 1.11 | 3.33 | 0.03 | 0.9% | -0.6% | -6.33 | 0.8% | 2% | 0.00 | 6% |
| 13 | HF 15m formulas 15 (formula) | formula | 2.54 | 2.59 | 2.49 | 0.15 | 0.6% | -0.8% | -3.05 | 1.4% | 2% | 0.00 | 7% |
| 14 | HF 15m formulas 15 (formula) | formula | 1.73 | 1.66 | 1.79 | 0.05 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 15m formulas 15 (formula) | formula | 2.12 | 2.80 | 1.45 | 0.16 | 0.2% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |

Across all 279 hall-of-fame genomes: median test Sharpe 0.00, 14% positive. Correlation between validation score and test Sharpe: -0.17 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Daily pivot distance | 0.00 |
| Return 3d | 0.00 |
| BTC buying pressure 4h | 0.00 |
| DI+ minus DI- | 0.00 |
| S&P 500 5d return | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Return 4h | 0.00 |
| XS rank 30d return | 0.00 |
| News: Hacks & exploits | 0.00 |
| Funding 7d avg | 0.00 |
| XS rank 1d return | 0.00 |
| Up vs down volatility 24h | 0.00 |
| Regression slope 14d | 0.00 |
| BTC on-chain transactions 7d change | 0.00 |
| Coin Wikipedia attention | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -2.87·[Trend 30d (vol-scaled) when Daily pivot distance > 0] +1.50·[(Return 1d - Coinbase premium shift)] +3.20·[Regression projection 3d->1d when DI+ minus DI- > 0] +0.87·[(S&P 500 5d return - Stablecoin supply 7d change)] (every 1d) | 3.26 | 3% | +0.0% | 0.00 |
| 2 | -1.59·[max(Same-hour seasonality 60d, Regression projection 14d->3d)] +3.27·[Autocorrelation 3d] +8.33·[Hour sin × Cascade shock (decaying)] +1.87·[(Elliott leg extension - XS rank 30d return)] (every 1d) | 3.47 | 3% | +0.0% | 0.00 |
| 3 | -6.88·[Return 1h × BTC on-chain transactions 7d change] +5.19·[Return 4h × Weekday cos] +4.18·[max(Distance from 7d mean, Margin longs vs shorts 7d change)] +4.72·[Distance from 7d mean when Skewness 7d > 0] (every 1d) | 2.87 | 6% | +0.0% | 0.00 |
| 4 | -2.45·[min(Skewness 7d, News: Fed & macro)] +9.88·[(Ichimoku tenkan-kijun - Implied minus realised vol)] -3.23·[min(MACD hist, News: Adoption & partnerships)] -2.86·[(Stablecoin supply 7d change - Volatility regime)] (every 1d) | 2.56 | 3% | +0.0% | 0.00 |
| 5 | -4.35·[Coin news tone 7d × Funding rate] -2.19·[min(Market dispersion, Trend 30d (vol-scaled))] +1.36·[(News: Lawsuits & fraud - Implied minus realised vol)] -1.81·[Regression projection 14d->3d when News: ETF & institutional > 0] (every 1d) | 3.05 | 2% | +0.0% | 0.00 |
| 6 | +3.49·[min(News: Regulation, VIX 5d change)] +18.63·[max(Donchian position, Hacker News crypto attention)] -1.92·[DeFi TVL 7d change] -11.27·[max(News: Fed & macro, Ichimoku tenkan-kijun)] (every 1d) | 2.50 | 5% | +0.0% | 0.00 |
| 7 | -1.42·[ADX trend strength] +14.11·[max(News tone 24h, Headline volume 24h)] +0.45·[Regression projection 14d->3d when Moon phase sin (placebo) > 0] +3.97·[min(Regression slope 3d, Kurtosis 7d)] (every 1d) | 2.46 | 3% | +0.0% | 0.00 |
| 8 | -2.09·[min(Elliott leg extension, DeFi TVL 7d change)] +13.98·[News: Hacks & exploits] +4.91·[Donchian position] +1.86·[Distance from 1d mean when Fibonacci level gap > 0] (every 1d) | 2.85 | 4% | -0.0% | -0.29 |
| 9 | -1.32·[DI+ minus DI-] +11.57·[(Wikipedia attention 7d change - Funding rate)] +3.06·[min(Volume surprise, Kaufman efficiency)] +4.89·[Return 7d] (every 1d) | 2.32 | 2% | +0.0% | 0.00 |
| 10 | +7.19·[(Volatility regime - Implied minus realised vol)] +1.81·[News: Adoption & partnerships] -3.88·[Distance from 7d mean] -0.96·[min(Implied minus realised vol, Ichimoku tenkan-kijun)] (every 1d) | 2.07 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 2.32 | 2% | +0.0% | 0.00 |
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
| Implied minus realised vol | high | 34 | -0.09% | 0.90x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.98x |
| Implied minus realised vol | low | 258 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: Hacks & exploits | high | 65 | +0.06% | 1.21x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 74 | +0.04% | 0.77x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.98x |

## Luck filter (every check a genome must pass before it can go live)

479 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 374 |
| val drawdown | big losses in practice | 62 |
| exposure | barely trading | 358 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 272 |
| months won | one lucky month carrying the rest | 479 |
| up and down markets | only winning in one market direction | 410 |
| deflated Sharpe | best-of-many-tries luck | 479 |
| enough trades | too few bets to judge | 357 |
| t-stat | returns not clearly above zero | 478 |
| both coin groups | edge on only a few coins | 411 |
| early and late | edge in only one stretch of time | 426 |
| reality check | luck from trying thousands of genomes (White's reality check) | 479 |
| beats null | scores luck alone reaches on scrambled history | 391 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 22.45 | 0.00 | 5.21 |
| style | 0.00 | 0.00 | 2.96 |

## What works with what (ledger after 58 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+5.23); Long/short account ratio + Stablecoin supply 7d change (+1.55); Long/short account ratio + News: Adoption & partnerships (+1.08); BTC implied vol (DVOL) + Stablecoin supply 7d change (+0.74); Long/short account ratio + News: Hacks & exploits (+0.52); Long/short account ratio + S&P 500 5d return (+0.31).

Did not work: Long/short account ratio + XS rank 30d return (-172.32); News: Fed & macro + Spot ETF net flows 5d (-114.98); Return 3d + Return 4h (-109.23); Elliott phase cos + Return 4h (-108.69); Elliott leg vs prior same-dir + Return 3d (-102.63); MACD hist + Return 1d (-99.85).

**Placebo check:** moon-phase inputs rank 21 and 44 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 370 | 23.81 | -11.88 |
| 11 | 370 | 26.49 | -13.91 |
| 12 | 380 | 3.63 | -3.00 |
| 13 | 580 | 16.57 | -9.30 |
| 14 | 430 | -2.90 | -3.00 |
| 15 | 3400 | 4.64 | -1.10 |
| 16 | 760 | 2.28 | -3.00 |
| 17 | 3340 | 0.82 | -0.84 |
| 18 | 780 | -2.90 | -3.00 |
| 19 | 930 | -1.22 | -3.00 |
