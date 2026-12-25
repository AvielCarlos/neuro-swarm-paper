# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.97.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.0% | -1.89 | 0.1% |
| Buy & hold, all 6 equal weight | +9.1% | 4.11 | 10.6% |
| Buy & hold, BTC | +7.3% | 3.24 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 4.41 | 3.97 | 4.84 | 0.39 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 15m formulas 15 (formula) | formula | 3.41 | 3.26 | 3.57 | 0.24 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 15m formulas 17 (formula) | formula | 2.67 | 2.72 | 2.61 | 0.16 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 15m formulas 17 (formula) | formula | 2.88 | 1.83 | 3.94 | 0.06 | 1.3% | -0.2% | -1.89 | 0.5% | 3% | 0.01 | 1% |
| 5 | HF 15m formulas 17 (formula) | formula | 3.23 | 3.66 | 2.80 | 0.31 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 17 (formula) | formula | 2.22 | 1.77 | 2.66 | 0.06 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | past best | style | 2.88 | 3.57 | 2.18 | 0.36 | 0.1% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 8 | HF 15m formulas 17 (formula) | formula | 2.08 | 1.61 | 2.55 | 0.05 | 1.1% | -0.2% | -5.56 | 0.3% | 4% | 0.00 | 1% |
| 9 | HF 15m formulas 15 (formula) | formula | 2.21 | 1.52 | 2.89 | 0.04 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 15m formulas 17 (formula) | formula | 2.17 | 1.52 | 2.82 | 0.04 | 0.3% | -0.2% | -1.84 | 0.5% | 2% | 0.00 | 5% |
| 11 | HF 15m formulas 15 (formula) | formula | 2.42 | 1.91 | 2.93 | 0.07 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 15m formulas 17 (formula) | formula | 1.95 | 1.44 | 2.46 | 0.04 | 0.4% | +0.0% | 0.00 | 0.0% | 7% | 0.00 | 0% |
| 13 | HF 15m formulas 17 (formula) | formula | 1.71 | 1.47 | 1.96 | 0.04 | 0.5% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 14 | HF 15m formulas 15 (formula) | formula | 1.66 | 1.77 | 1.56 | 0.06 | 1.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 15m formulas 15 (formula) | formula | 1.95 | 0.71 | 3.19 | 0.01 | 1.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 285 hall-of-fame genomes: median test Sharpe 0.00, 13% positive. Correlation between validation score and test Sharpe: 0.32 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Variance ratio (Hurst proxy) | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Return 4h | 0.00 |
| News: Fed & macro | 0.00 |
| Return 3d | 0.00 |
| Distance from 7d mean | 0.00 |
| Return 7d | 0.00 |
| Funding 7d avg | 0.00 |
| Regression projection 14d->3d | 0.00 |
| DI+ minus DI- | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Fear & Greed 7d change | 0.00 |
| Hour cos | 0.00 |
| Up vs down volatility 24h | 0.00 |
| Binance volume surprise | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.0% return, Sharpe -1.89, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.14·[min(Halving cycle sin, Kurtosis 7d)] +2.00·[(News: Fed & macro - Spot ETF net flows 5d)] -2.69·[News tone 24h when Funding carry vs market > 0] (every 0.5h) | 4.41 | 2% | +0.0% | 0.00 |
| 2 | -3.19·[Volume surprise × Variance ratio (Hurst proxy)] -3.06·[max(News: Hacks & exploits, Funding rate)] -2.03·[News: Adoption & partnerships] +2.90·[DeFi TVL 7d change] (every 1d) | 3.41 | 2% | +0.0% | 0.00 |
| 3 | -1.66·[Moon phase sin (placebo)] -1.17·[Regression slope 14d] +4.53·[News: Lawsuits & fraud × Weekday cos] +2.94·[max(News: Lawsuits & fraud, MACD hist)] (every 1d) | 2.67 | 2% | +0.0% | 0.00 |
| 4 | +1.06·[Relative strength 7d when Relative strength 7d > 0] -5.18·[min(Regression projection 14d->3d, Funding 7d avg)] +1.23·[max(Headline volume 24h, Return 12h)] +2.47·[Market dispersion when Fear & Greed level > 0] (every 1d) | 2.88 | 3% | -0.2% | -1.89 |
| 5 | -5.41·[Volatility regime when Fear & Greed 7d change > 0] -6.33·[Margin longs vs shorts 7d change] +3.73·[min(Cascade shock (decaying), Up vs down volatility 24h)] -3.36·[(News: Fed & macro - Elliott phase cos)] (every 1d) | 3.23 | 2% | +0.0% | 0.00 |
| 6 | +6.82·[max(Hacker News crypto attention, Halving cycle sin)] +5.20·[(Autocorrelation 3d - Ichimoku tenkan-kijun)] -3.00·[MACD hist when Moon phase sin (placebo) > 0] +5.15·[OBV trend × Open interest 1d change] (every 1d) | 2.22 | 2% | +0.0% | 0.00 |
| 7 | -0.54·[Permutation entropy 2d × Elliott leg vs prior same-dir] -6.10·[min(News tone shift (24h vs 7d), Hacker News crypto attention)] +1.61·[Bollinger %B] +3.70·[Funding rate] (every 1d) | 2.08 | 4% | -0.2% | -5.56 |
| 8 | -2.67·[(News: Fed & macro - Volatility of volatility)] +1.44·[VIX level × BTC implied vol (DVOL)] -2.10·[Regression slope 14d × Skewness 7d] +1.22·[max(Buying pressure 1h, Funding 7d avg)] (every 1d) | 2.21 | 2% | +0.0% | 0.00 |
| 9 | +3.72·[(Weekday cos - Distance from 1d mean)] -4.07·[(Regression projection 14d->3d - Margin longs vs shorts 7d change)] +0.24·[max(Lag gap vs BTC 4h, Volatility of volatility)] +5.38·[max(DI+ minus DI-, Bollinger %B)] (every 1d) | 2.17 | 2% | -0.2% | -1.84 |
| 10 | +0.55·[min(Regression projection 3d->1d, S&P 500 20d return)] -0.82·[(News: ETF & institutional - Market dispersion)] +0.09·[(XS rank 30d return - Trend 30d (vol-scaled))] -6.37·[Distance from 7d mean] (every 1d) | 2.42 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 2.88 | 4% | +0.0% | 0.00 |
| 2 | -8.13·Cascade fade +7.45·Hour-of-day seasonality +4.63·BTC lead-lag -4.24·Short-term reversal +4.19·Breakout (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | -8.31·Cascade fade +7.36·Hour-of-day seasonality +5.87·Breakout -5.72·Short-term reversal +4.78·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +8.66·Hour-of-day seasonality -8.48·Cascade fade -5.12·Funding carry +4.94·BTC lead-lag +4.53·Breakout (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +8.88·Hour-of-day seasonality -7.52·Cascade fade +5.54·Breakout -5.46·Funding carry +5.24·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +8.80·Hour-of-day seasonality -7.88·Cascade fade +6.52·Breakout +5.79·BTC lead-lag -5.46·Funding carry (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | -8.08·Cascade fade +6.52·Hour-of-day seasonality +6.34·Breakout -5.49·Short-term reversal -3.60·Momentum rotation (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +7.45·Hour-of-day seasonality -7.23·Cascade fade +4.93·Breakout -4.49·Short-term reversal -4.04·Funding carry (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +8.48·Hour-of-day seasonality -8.25·Cascade fade -5.24·Short-term reversal +4.83·Breakout +4.41·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | -8.26·Cascade fade +8.17·Hour-of-day seasonality +7.07·Breakout +6.47·BTC lead-lag -5.82·Short-term reversal (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 15m formulas (all 15m) | -0.1% | -0.1% | -0.1% | -0.1% |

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
| Implied minus realised vol | low | 258 | -0.08% | 2.00x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Hacks & exploits | high | 65 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 74 | +0.04% | 0.77x |
| News: Fed & macro | high | 72 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.98x |

## Luck filter (every check a genome must pass before it can go live)

485 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 385 |
| val drawdown | big losses in practice | 26 |
| exposure | barely trading | 365 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 321 |
| months won | one lucky month carrying the rest | 485 |
| up and down markets | only winning in one market direction | 427 |
| deflated Sharpe | best-of-many-tries luck | 485 |
| enough trades | too few bets to judge | 364 |
| t-stat | returns not clearly above zero | 485 |
| both coin groups | edge on only a few coins | 451 |
| early and late | edge in only one stretch of time | 463 |
| reality check | luck from trying thousands of genomes (White's reality check) | 485 |
| beats null | scores luck alone reaches on scrambled history | 392 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 14.83 | 3.60 |
| style | 0.00 | 0.00 | 3.69 |

## What works with what (ledger after 60 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+3.78); Long/short account ratio + Stablecoin supply 7d change (+1.12); Long/short account ratio + News: Adoption & partnerships (+0.78); BTC implied vol (DVOL) + Stablecoin supply 7d change (+0.53); Long/short account ratio + S&P 500 5d return (+0.23); Funding carry vs market + Long/short account ratio (+0.21).

Did not work: ADX trend strength + DeFi TVL 7d change (-146.06); Last 15 min push + XS rank 30d return (-126.59); Buying pressure 1h + Daily pivot distance (-124.63); Long/short account ratio + XS rank 30d return (-124.50); News: Fed & macro + Spot ETF net flows 5d (-86.88); Return 3d + Return 4h (-78.92).

**Placebo check:** moon-phase inputs rank 2 and 11 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 630 | 29.27 | -15.14 |
| 11 | 620 | 41.87 | -12.56 |
| 12 | 640 | -2.90 | -3.00 |
| 13 | 1220 | 4.45 | -7.87 |
| 14 | 990 | 0.54 | -3.00 |
| 15 | 2140 | 2.99 | -0.86 |
| 16 | 440 | -2.90 | -3.00 |
| 17 | 2220 | 6.15 | -1.25 |
| 18 | 450 | -0.65 | -3.00 |
| 19 | 430 | 10.98 | -3.00 |
