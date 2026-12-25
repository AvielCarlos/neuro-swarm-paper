# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.80.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.0% | -0.13 | 0.2% |
| Buy & hold, all 6 equal weight | +7.1% | 3.31 | 10.6% |
| Buy & hold, BTC | +5.6% | 2.58 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 2.34 | 2.73 | 1.96 | 0.15 | 0.3% | -0.0% | -0.11 | 0.8% | 3% | 0.00 | 4% |
| 2 | HF 15m formulas 17 (formula) | formula | 2.30 | 1.71 | 2.89 | 0.05 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 15m formulas 17 (formula) | formula | 2.43 | 3.61 | 1.26 | 0.31 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 2.31 | 1.40 | 3.21 | 0.04 | 0.3% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 5 | HF 15m formulas 15 (formula) | formula | 1.66 | 1.64 | 1.68 | 0.05 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 6 | HF 15m formulas 15 (formula) | formula | 2.65 | 2.79 | 2.50 | 0.16 | 0.8% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 15m formulas 17 (formula) | formula | 3.49 | 4.80 | 2.17 | 0.58 | 0.2% | -0.2% | -2.81 | 0.6% | 2% | 0.01 | 3% |
| 8 | HF 15m formulas 17 (formula) | formula | 1.96 | 2.28 | 1.64 | 0.11 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 15m formulas 15 (formula) | formula | 1.23 | 1.21 | 1.25 | 0.03 | 0.4% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 10 | HF 15m formulas 17 (formula) | formula | 1.85 | 1.39 | 2.31 | 0.04 | 0.4% | -0.0% | -0.47 | 0.3% | 6% | -0.00 | 1% |
| 11 | HF 15m formulas 15 (formula) | formula | 1.30 | 1.39 | 1.22 | 0.04 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 15m formulas 15 (formula) | formula | 1.20 | 0.91 | 1.49 | 0.02 | 2.1% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 13 | HF 15m formulas 17 (formula) | formula | 2.03 | 4.07 | 0.00 | 0.41 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 14 | HF 15m formulas 17 (formula) | formula | 1.50 | 0.70 | 2.30 | 0.01 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 15m formulas 15 (formula) | formula | 1.03 | 0.99 | 1.08 | 0.02 | 1.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 276 hall-of-fame genomes: median test Sharpe 0.00, 16% positive. Correlation between validation score and test Sharpe: -0.06 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Return 7d | 0.00 |
| Return 4h | 0.00 |
| Return 1d | 0.00 |
| S&P 500 5d return | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Funding rate | 0.00 |
| DI+ minus DI- | 0.00 |
| BTC buying pressure 4h | 0.00 |
| Donchian position | 0.00 |
| Market dispersion | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Open interest 1d change | 0.00 |
| Bollinger %B | 0.00 |
| Hour cos | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.0% return, Sharpe -0.13, max drawdown 0.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -5.97·[min(Regression projection 14d->3d, Moon phase sin (placebo))] -4.14·[Bollinger %B] +0.55·[Daily pivot distance × Ichimoku tenkan-kijun] -3.79·[(Relative strength 1d - Regression projection 3d->1d)] (every 1d) | 2.34 | 3% | -0.0% | -0.11 |
| 2 | +0.09·[min(BTC implied vol (DVOL), Return 12h)] +0.38·[Skewness 7d × Funding carry vs market] +6.10·[News tone 24h × News tone 24h] +4.16·[max(Halving cycle sin, Bollinger %B)] (every 1d) | 2.30 | 2% | +0.0% | 0.00 |
| 3 | -9.20·[(Weekday cos - US dollar 5d change)] +2.30·[Ichimoku cloud distance] -0.16·[max(Buying pressure vs market 24h, VIX 5d change)] -0.79·[(Regression slope 14d - ADX trend strength)] (every 1h) | 2.43 | 2% | +0.0% | 0.00 |
| 4 | -1.84·[Trend 30d (vol-scaled)] +0.09·[(News tone 24h - Kurtosis 7d)] +5.44·[BTC on-chain transactions 7d change when News tone shift (24h vs 7d) > 0] -1.97·[US dollar 5d change] (every bar) | 2.31 | 5% | +0.0% | 0.00 |
| 5 | +2.38·[min(MACD hist, Regression slope 14d)] -1.16·[min(BTC 1h move, Variance ratio (Hurst proxy))] +4.28·[(Last 15 min push - News tone shift (24h vs 7d))] -0.21·[(VIX 5d change - BTC implied vol (DVOL))] (every 1d) | 1.66 | 3% | +0.0% | 0.00 |
| 6 | -3.11·[min(Buying pressure 1h, Ichimoku cloud distance)] -5.08·[min(Moon phase sin (placebo), Return 12h)] -0.41·[(Volatility regime - Return 12h)] -5.38·[Open interest 1d change] (every 1d) | 2.65 | 2% | +0.0% | 0.00 |
| 7 | +0.44·[Quarter-hour buying pressure 4h when Options skew 25d > 0] -3.99·[(Return 4h - Fibonacci level gap)] +1.80·[min(Hour cos, News tone shift (24h vs 7d))] +0.49·[Coin news mentions 7d] (every 1d) | 3.49 | 2% | -0.2% | -2.81 |
| 8 | +0.99·[min(Elliott phase sin, VIX level)] +0.74·[max(Bollinger %B, Cascade shock (decaying))] -2.68·[max(Trend 30d (vol-scaled), Trend 30d (vol-scaled))] +0.30·[Distance from 7d mean × Weekday cos] (every 1d) | 1.96 | 2% | +0.0% | 0.00 |
| 9 | +2.38·[Regression slope 3d when Buying pressure 4h > 0] +3.61·[min(News: Fed & macro, BTC 1d move)] -4.34·[(Hacker News crypto attention - Fear & Greed level)] -0.08·[max(Halving cycle sin, DI+ minus DI-)] (every 1d) | 1.23 | 5% | +0.0% | 0.00 |
| 10 | +2.16·[max(Elliott phase cos, RSI)] +0.41·[Elliott leg vs prior same-dir when Relative strength 7d > 0] -0.74·[(DI+ minus DI- - Lag gap vs BTC 4h)] +0.35·[max(Coin news mentions 7d, Volatility regime)] (every 1d) | 1.85 | 6% | -0.0% | -0.47 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +10.19·Breakout -4.37·Cascade fade +3.94·Moving-average trend -2.83·Short-term reversal +2.08·Pairs / relative value (every 1h) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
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
| HF 15m formulas (all 15m) | -0.0% | -0.0% | -0.0% | -0.0% |

Species teams on the test window: neural +0.0%; formula -0.0%; style +0.0%.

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

476 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 374 |
| val drawdown | big losses in practice | 29 |
| exposure | barely trading | 357 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 303 |
| months won | one lucky month carrying the rest | 476 |
| up and down markets | only winning in one market direction | 422 |
| deflated Sharpe | best-of-many-tries luck | 476 |
| enough trades | too few bets to judge | 356 |
| t-stat | returns not clearly above zero | 471 |
| both coin groups | edge on only a few coins | 430 |
| early and late | edge in only one stretch of time | 434 |
| reality check | luck from trying thousands of genomes (White's reality check) | 476 |
| beats null | scores luck alone reaches on scrambled history | 393 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 16.42 | 3.99 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 64 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1.97); Long/short account ratio + Stablecoin supply 7d change (+0.58); Long/short account ratio + News: Adoption & partnerships (+0.41); BTC implied vol (DVOL) + Stablecoin supply 7d change (+0.28); Long/short account ratio + S&P 500 5d return (+0.12); Funding carry vs market + Long/short account ratio (+0.11).

Did not work: Elliott leg vs prior same-dir + Same-hour seasonality 60d (-158.72); BTC 1h move + News: Hacks & exploits (-82.29); ADX trend strength + DeFi TVL 7d change (-76.25); 10y yield 5d change + Same-hour seasonality 60d (-74.58); Buying pressure 1h + Daily pivot distance (-71.98); Distance from 7d mean + Volatility of volatility (-71.56).

**Placebo check:** moon-phase inputs rank 5 and 16 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 650 | 39.19 | -14.71 |
| 11 | 710 | 35.51 | -10.85 |
| 12 | 660 | -2.64 | -3.00 |
| 13 | 1490 | 5.28 | -3.00 |
| 14 | 1020 | 11.23 | -3.00 |
| 15 | 3350 | 2.42 | -1.53 |
| 16 | 930 | -2.90 | -3.00 |
| 17 | 3240 | -1.05 | -1.67 |
| 18 | 940 | -2.90 | -3.00 |
| 19 | 1340 | -2.90 | -3.00 |
