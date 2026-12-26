# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.69.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +7.9% | 3.65 | 10.6% |
| Buy & hold, BTC | +6.7% | 3.03 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 1.70 | 1.67 | 1.73 | 0.05 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 1.43 | 2.00 | 0.86 | 0.06 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | past best | formula | 2.04 | 4.08 | 0.00 | 0.41 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 15m formulas 17 (formula) | formula | 2.63 | 2.69 | 2.57 | 0.15 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 15m formulas 17 (formula) | formula | 1.89 | 1.51 | 2.27 | 0.04 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | past best | formula | 0.84 | 0.89 | 0.79 | 0.02 | 5.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 15m formulas 17 (formula) | formula | 1.70 | 3.41 | 0.00 | 0.27 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 8 | HF 15m formulas 17 (formula) | formula | 1.47 | 0.00 | 2.94 | 0.00 | 0.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 9 | past best | formula | 1.38 | 2.76 | 0.00 | 0.16 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | past best | formula | 1.58 | 3.15 | 0.00 | 0.22 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 15m formulas 17 (formula) | formula | 0.89 | 1.43 | 0.35 | 0.04 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 15m formulas 17 (formula) | formula | 2.52 | 2.62 | 2.43 | 0.14 | 1.1% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 13 | HF 15m formulas 17 (formula) | formula | 1.46 | 2.90 | 0.01 | 0.18 | 0.2% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 14 | HF 15m formulas 15 (formula) | formula | 0.81 | 0.00 | 1.62 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 15 | HF 15m formulas 17 (formula) | formula | 0.67 | 0.00 | 1.34 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |

Across all 270 hall-of-fame genomes: median test Sharpe 0.00, 10% positive. Correlation between validation score and test Sharpe: 0.31 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Return 7d | 0.00 |
| Bollinger %B | 0.00 |
| Regression projection 3d->1d | 0.00 |
| Return 1d | 0.00 |
| Halving cycle sin | 0.00 |
| XS rank 30d return | 0.00 |
| Hour cos | 0.00 |
| Donchian position | 0.00 |
| Open interest 1d change | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Funding rate | 0.00 |
| DI+ minus DI- | 0.00 |
| Ichimoku cloud distance | 0.00 |
| S&P 500 5d return | 0.00 |
| Return 4h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.21·[VIX level × Margin longs vs shorts 7d change] -0.72·[max(ADX trend strength, MACD hist)] -0.78·[Daily pivot distance × Correlation to BTC 7d] +0.28·[(US dollar 5d change - Relative strength 1d)] (every 1d) | 1.70 | 2% | +0.0% | 0.00 |
| 2 | +4.99·[Coin news tone 7d × Wikipedia attention 7d change] +8.78·[Volume surprise when S&P 500 5d return > 0] +0.23·[Coin news mentions 7d] +3.56·[(Correlation to BTC 7d - 10y yield 5d change)] (every 1d) | 1.43 | 2% | +0.0% | 0.00 |
| 3 | -5.67·[XS rank 30d return] +8.30·[(Elliott leg vs prior same-dir - Funding 7d avg)] -0.62·[max(News tone 24h, Margin longs vs shorts 7d change)] +3.68·[Open interest 1d change] (every 1d) | 2.04 | 2% | +0.0% | 0.00 |
| 4 | +11.93·[Implied minus realised vol × Open interest 1d change] -0.05·[max(News: Hacks & exploits, Skewness 7d)] +4.67·[(Return 3d - DI+ minus DI-)] +6.70·[Hour cos] (every 1d) | 2.63 | 2% | +0.0% | 0.00 |
| 5 | +2.53·[max(Implied minus realised vol, Relative strength 7d)] -0.18·[Return 4h] -2.91·[Trend 30d (vol-scaled) when Market dispersion > 0] +0.06·[Volatility regime × News: Regulation] (every 1d) | 1.89 | 2% | +0.0% | 0.00 |
| 6 | +2.95·[BTC implied vol (DVOL)] -0.37·[BTC buying pressure 4h] -3.20·[Elliott leg extension when BTC on-chain transactions 7d change > 0] +3.35·[Relative strength 7d] (every 1d) | 0.84 | 2% | +0.0% | 0.00 |
| 7 | +2.83·[(Cascade shock (decaying) - Regression slope 14d)] +1.96·[Skewness 7d × News: Fed & macro] -1.02·[(Open interest 1d change - Return 1h)] +13.08·[min(Open interest 1d change, News: Lawsuits & fraud)] (every 1d) | 1.70 | 1% | +0.0% | 0.00 |
| 8 | +13.76·[Funding 7d avg] -9.83·[min(Headline volume 24h, Fear & Greed level)] +1.23·[Relative strength 1d] +6.00·[Stablecoin supply 7d change × Bollinger %B] (every 1d) | 1.47 | 1% | +0.0% | 0.00 |
| 9 | +1.77·[max(Weekday cos, RSI)] -1.97·[min(Kurtosis 7d, Funding 7d avg)] +2.25·[Fear & Greed level] +2.47·[max(News tone shift (24h vs 7d), Fibonacci level gap)] (every 4h) | 1.38 | 2% | +0.0% | 0.00 |
| 10 | +2.54·[Cascade shock (decaying) × Return 1d] -1.54·[(Correlation to BTC 7d - News tone 24h)] -0.81·[Weekday cos × News: Regulation] +3.56·[(Bollinger %B - Relative strength 7d)] (every 1d) | 1.58 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +10.19·Breakout -4.37·Cascade fade +3.94·Moving-average trend -2.83·Short-term reversal +2.08·Pairs / relative value (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +7.88·Moving-average trend +7.26·Breakout +4.72·Pairs / relative value -3.66·Funding carry -2.79·Grid (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +18.84·Breakout -8.90·Momentum rotation +6.41·Moving-average trend +5.59·Mean reversion -4.69·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +13.38·Breakout +8.90·Mean reversion +5.80·Moving-average trend +4.51·BTC lead-lag -2.43·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +17.05·Breakout -10.70·Grid +9.06·Mean reversion +7.70·Moving-average trend -4.50·DCA (buy the dip) (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +13.79·Breakout +6.01·Moving-average trend -5.18·Grid +5.02·BTC lead-lag +4.64·Mean reversion (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +13.41·Breakout -10.87·Grid +7.78·Moving-average trend +5.49·Mean reversion +3.97·BTC lead-lag (every 1d) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +13.43·Breakout +7.33·Moving-average trend +6.05·Mean reversion -5.12·Grid +3.61·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +13.34·Breakout +7.89·Moving-average trend +5.92·Mean reversion -5.07·Cascade fade -3.82·DCA (buy the dip) (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +11.77·Breakout -6.69·Grid +6.04·Moving-average trend +5.52·Mean reversion +4.01·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |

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
| Implied minus realised vol | low | 256 | -0.08% | 2.00x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.21x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Fed & macro | high | 72 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

470 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 411 |
| val drawdown | big losses in practice | 46 |
| exposure | barely trading | 365 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 360 |
| months won | one lucky month carrying the rest | 470 |
| up and down markets | only winning in one market direction | 424 |
| deflated Sharpe | best-of-many-tries luck | 470 |
| enough trades | too few bets to judge | 363 |
| t-stat | returns not clearly above zero | 470 |
| both coin groups | edge on only a few coins | 437 |
| early and late | edge in only one stretch of time | 437 |
| reality check | luck from trying thousands of genomes (White's reality check) | 470 |
| beats null | scores luck alone reaches on scrambled history | 449 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 14.16 | 0.00 | 4.54 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 66 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1.42); Long/short account ratio + Stablecoin supply 7d change (+0.42); Long/short account ratio + News: Adoption & partnerships (+0.29); Long/short account ratio + S&P 500 5d return (+0.09); Funding carry vs market + Long/short account ratio (+0.08); Coin news tone 7d + Long/short account ratio (+0.04).

Did not work: Elliott leg vs prior same-dir + Same-hour seasonality 60d (-114.68); Distance from 7d mean + Volatility of volatility (-110.59); Hour cos + Return 3d (-94.46); Elliott phase cos + Hour sin (-87.64); Moon phase cos (placebo) + Regression slope 3d (-76.07); Bollinger %B + MACD hist (-75.46).

**Placebo check:** moon-phase inputs rank 10 and 22 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 730 | 40.63 | -3.00 |
| 11 | 780 | 43.71 | -14.98 |
| 12 | 750 | -2.90 | -3.00 |
| 13 | 1700 | 15.27 | -4.26 |
| 14 | 1340 | 10.45 | -3.00 |
| 15 | 2890 | 9.41 | -2.72 |
| 16 | 810 | -2.90 | -3.00 |
| 17 | 2900 | 7.04 | -2.15 |
| 18 | 810 | 0.77 | -3.00 |
| 19 | 1030 | 3.81 | -3.00 |
