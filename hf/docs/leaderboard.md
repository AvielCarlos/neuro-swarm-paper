# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.70.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -6.0% | -7.63 | 6.8% |
| Buy & hold, all 6 equal weight | +7.4% | 2.87 | 14.6% |
| Buy & hold, BTC | +5.4% | 2.03 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 4.32 | 3.47 | 5.17 | 0.29 | 0.3% | -0.4% | -10.80 | 0.4% | 25% | -0.00 | 0% |
| 2 | past best | formula | 3.98 | 3.67 | 4.30 | 0.32 | 4.2% | -9.4% | -10.43 | 10.6% | 62% | -0.13 | 46% |
| 3 | past best | formula | 4.49 | 4.32 | 4.65 | 0.38 | 2.8% | -3.2% | -4.60 | 4.9% | 66% | -0.19 | 38% |
| 4 | HF 15m formulas 15 (formula) | formula | 6.11 | 6.44 | 5.78 | 0.62 | 3.3% | -3.7% | -3.73 | 7.1% | 59% | -0.29 | 35% |
| 5 | HF 15m 12 (chop) | neural | 6.28 | 6.07 | 6.48 | 0.17 | 8.3% | -13.5% | -5.66 | 15.1% | 59% | -0.57 | 107% |
| 6 | HF 15m formulas 17 (formula) | formula | 3.51 | 3.89 | 3.12 | 0.32 | 0.1% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 7 | HF 15m formulas 17 (formula) | formula | 3.38 | 3.56 | 3.19 | 0.29 | 0.6% | +0.0% | 0.26 | 0.1% | 9% | 0.00 | 1% |
| 8 | HF 15m 12 (chop) | neural | 6.15 | 4.72 | 7.58 | 0.09 | 6.3% | -12.2% | -6.67 | 13.2% | 62% | -0.27 | 75% |
| 9 | HF 15m formulas 15 (formula) | formula | 2.86 | 2.92 | 2.79 | 0.23 | 0.8% | -0.7% | -1.51 | 3.5% | 9% | -0.11 | 16% |
| 10 | HF 15m 12 (chop) | neural | 6.17 | 4.55 | 7.79 | 0.08 | 7.9% | -14.7% | -6.60 | 16.3% | 62% | -0.13 | 95% |
| 11 | HF 15m 12 (chop) | neural | 5.79 | 6.06 | 5.52 | 0.17 | 5.6% | -7.9% | -4.78 | 13.7% | 59% | -0.29 | 72% |
| 12 | HF 15m 12 (chop) | neural | 6.57 | 4.77 | 8.37 | 0.10 | 5.8% | -7.3% | -4.19 | 9.1% | 62% | -0.26 | 75% |
| 13 | past best | formula | 4.30 | 3.67 | 4.93 | 0.31 | 2.8% | -3.6% | -5.11 | 5.2% | 66% | -0.19 | 39% |
| 14 | past best | formula | 4.00 | 3.93 | 4.07 | 0.34 | 3.5% | -4.5% | -5.59 | 5.9% | 56% | -0.22 | 45% |
| 15 | HF 15m formulas 15 (formula) | formula | 3.06 | 4.07 | 2.05 | 0.35 | 0.9% | -0.9% | -1.42 | 4.4% | 9% | -0.14 | 22% |

Across all 300 hall-of-fame genomes: median test Sharpe -3.77, 9% positive. Correlation between validation score and test Sharpe: 0.48 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 1.00 |
| Coin Wikipedia attention | 1.00 |
| S&P 500 20d return | 1.00 |
| Elliott leg vs prior same-dir | 1.00 |
| Long/short account ratio | 1.00 |
| Weekday cos | 1.00 |
| DI+ minus DI- | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Kurtosis 7d | 1.00 |
| Hacker News crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| Open interest 1d change | 1.00 |
| Halving cycle sin | 1.00 |
| Correlation to BTC 7d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -3.3% return, Sharpe -7.60, max drawdown 3.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +4.85·[(Fear & Greed level - Elliott leg extension)] +2.48·[(Fear & Greed level - OBV trend)] -7.36·[(BTC 1d move - Skewness 7d)] -14.59·[RSI when Ichimoku cloud distance > 0] | 4.32 | 25% | -0.4% | -10.80 |
| 2 | +0.23·[min(News: Fed & macro, Coin news tone 7d)] +0.71·[News tone 24h] +0.23·[Regression slope 3d] +19.88·[(Stablecoin supply 7d change - Funding 7d avg)] | 3.98 | 62% | -9.4% | -10.43 |
| 3 | -0.97·[VIX level × Halving cycle sin] +31.26·[(Fear & Greed 7d change - Funding rate)] -0.16·[Ichimoku tenkan-kijun] +0.32·[min(Headline volume 24h, DeFi TVL 7d change)] | 4.49 | 66% | -3.2% | -4.60 |
| 4 | +1.60·[Stablecoin supply 7d change] -0.12·[Variance ratio (Hurst proxy) × Fear & Greed level] +4.09·[(News tone 24h - Skewness 7d)] +0.19·[OBV trend × Donchian position] | 6.11 | 59% | -3.7% | -3.73 |
| 5 | -10.06·[max(Return 1d, Volatility of volatility)] -4.93·[max(Regression slope 3d, Variance ratio (Hurst proxy))] -4.62·[Skewness 7d when Daily pivot distance > 0] -0.70·[News: ETF & institutional when News tone 24h > 0] | 3.51 | 16% | +0.0% | 0.00 |
| 6 | -2.28·[Elliott phase cos × Hour cos] -1.39·[S&P 500 5d return × VIX level] -3.02·[Return 7d when News: Fed & macro > 0] -4.60·[(Ichimoku tenkan-kijun - Variance ratio (Hurst proxy))] | 3.38 | 9% | +0.0% | 0.26 |
| 7 | -2.09·[max(DI+ minus DI-, Lag gap vs BTC 4h)] -4.27·[Volatility regime when Nasdaq 5d return > 0] -2.10·[min(BTC implied vol (DVOL), Relative strength 7d)] -12.10·[BTC 1d move × Elliott phase cos] | 2.86 | 9% | -0.7% | -1.51 |
| 8 | -0.54·[max(Fear & Greed level, Variance ratio (Hurst proxy))] +31.05·[(Fear & Greed 7d change - Funding rate)] +0.07·[min(Regression slope 14d, MACD hist)] +0.29·[News tone shift (24h vs 7d)] | 4.30 | 66% | -3.6% | -5.11 |
| 9 | -0.16·[Nasdaq 5d return × Fear & Greed level] +31.34·[(Fear & Greed 7d change - Funding rate)] +0.70·[Elliott phase sin × Distance from 1d mean] +0.56·[(Cascade shock (decaying) - Correlation to BTC 7d)] | 4.00 | 56% | -4.5% | -5.59 |
| 10 | -4.06·[Regression slope 14d] -4.37·[Funding rate when News: Regulation > 0] -3.66·[max(ADX trend strength, Weekday sin)] -16.48·[(Return 1d - VIX level)] | 3.06 | 9% | -0.9% | -1.42 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.4% return, Sharpe -5.23, max drawdown 2.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +6.59·Funding carry +2.16·Trend-following +1.52·Moving-average trend +0.87·Mean reversion -0.67·Pairs / relative value | Past best | 5.11 | 62% | -0.8% | -4.57 |
| 2 | +6.44·Funding carry -1.96·Momentum rotation +0.95·DCA (buy the dip) +0.49·Hour-of-day seasonality +0.48·RSI reversion | Past best | 7.24 | 72% | -1.2% | -9.94 |
| 3 | +8.73·Funding carry +2.26·Trend-following +1.71·Cascade fade -1.46·Momentum rotation +1.42·Mean reversion | Past best | 3.65 | 62% | -1.9% | -4.22 |
| 4 | +6.46·Funding carry +1.61·Trend-following +1.24·Moving-average trend +1.14·Grid +0.95·Mean reversion | Past best | 4.43 | 66% | -1.4% | -3.81 |
| 5 | +7.80·Funding carry +2.26·Trend-following +1.50·Moving-average trend +1.40·Mean reversion +0.81·Grid | Past best | 4.51 | 62% | -1.6% | -4.02 |
| 6 | +7.52·Funding carry +2.53·Trend-following +1.50·Moving-average trend +1.21·Pairs / relative value +0.88·Mean reversion | Past best | 3.55 | 59% | -1.2% | -3.06 |
| 7 | +8.10·Funding carry +1.66·Trend-following +1.49·Grid -1.22·Momentum rotation +1.19·Cascade fade | Past best | 3.94 | 72% | -1.3% | -3.96 |
| 8 | +8.37·Funding carry +1.66·Trend-following +1.49·Grid +1.42·Cascade fade -1.22·Momentum rotation | Past best | 3.88 | 69% | -0.8% | -2.55 |
| 9 | +7.20·Funding carry +1.53·Grid +1.21·Trend-following +0.58·Mean reversion +0.49·Moving-average trend | Past best | 3.53 | 66% | -1.9% | -5.46 |
| 10 | +7.55·Funding carry +1.04·Mean reversion +1.00·Grid +0.97·Trend-following +0.72·Pairs / relative value | Past best | 3.74 | 69% | -2.1% | -4.58 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | -13.5% | -13.5% | -13.2% | -13.2% |
| HF 15m formulas (all 15m) | -1.4% | -1.6% | -1.4% | -1.1% |

Species teams on the test window: neural -11.0%; formula -3.3%; style -1.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.16x |
| BTC implied vol (DVOL) | high | 31 | -0.17% | 1.83x |
| Long/short account ratio | low | 12 | +0.17% | 1.39x |
| News: Regulation | high | 17 | -0.14% | 1.03x |
| Long/short account ratio | high | 17 | -0.13% | 1.07x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.21x |
| News: Hacks & exploits | high | 16 | +0.13% | 1.14x |
| Implied minus realised vol | low | 80 | -0.11% | 1.95x |
| News: Regulation | low | 17 | +0.08% | 0.87x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.69x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.83x |
| News: Fed & macro | low | 11 | -0.04% | 0.62x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.98x |
| News: ETF & institutional | low | 15 | +0.03% | 1.21x |
| News: Hacks & exploits | low | 16 | +0.03% | 0.86x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 148 |
| val drawdown | big losses in practice | 4 |
| exposure | barely trading | 197 |
| months won | one lucky month carrying the rest | 443 |
| up and down markets | only winning in one market direction | 168 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 159 |
| t-stat | returns not clearly above zero | 499 |
| both coin groups | edge on only a few coins | 206 |
| early and late | edge in only one stretch of time | 246 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 372 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 5.51 |
| formula | - | - | 6.08 |
| style | - | - | 4.56 |

## What works with what (ledger after 2 batch(es), older votes fade)

Worked best together: Correlation to BTC 7d + Volume surprise (-0.01); Fear & Greed level + S&P 500 20d return (-0.03); Daily pivot distance + Volume surprise (-0.04); Coin Wikipedia attention + Permutation entropy 2d (-0.06); Coin news mentions 7d + OBV trend (-0.06); DI+ minus DI- + Same-hour seasonality 60d (-0.07).

Did not work: Fear & Greed 7d change + Funding rate (-1320.44); Halving cycle cos + News tone 24h (-313.11); News tone shift (24h vs 7d) + Stablecoin supply 7d change (-198.21); News tone 24h + Stablecoin supply 7d change (-181.40); Funding 7d avg + Halving cycle cos (-180.16); News tone 24h + Wikipedia crypto attention (-150.38).

**Placebo check:** moon-phase inputs rank 28 and 38 of 93 (attention 0.62 / 0.12). A high rank would mean genomes are fitting noise.

Least used: Volume surprise, Relative strength 7d, Permutation entropy 2d, Ichimoku tenkan-kijun, Coin news tone 7d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 1820 | 51.16 | -8.64 |
| 11 | 2250 | 77.00 | -17.58 |
| 12 | 1370 | 23.57 | -0.85 |
| 13 | 1730 | 8.17 | -3.00 |
| 14 | 1320 | 32.97 | -3.80 |
| 15 | 6700 | 3.70 | -0.44 |
| 16 | 1360 | 4.54 | -3.01 |
| 17 | 6920 | 6.49 | 0.37 |
| 18 | 1660 | -2.90 | -1.99 |
| 19 | 1320 | 25.67 | -2.57 |
