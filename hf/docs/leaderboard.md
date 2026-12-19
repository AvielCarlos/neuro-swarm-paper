# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.96.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -4.3% | -8.08 | 5.1% |
| Buy & hold, all 6 equal weight | +8.7% | 3.42 | 14.6% |
| Buy & hold, BTC | +7.0% | 2.64 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 17 (formula) | formula | 5.74 | 5.46 | 6.03 | 0.49 | 4.6% | -14.4% | -9.69 | 15.9% | 62% | -0.42 | 67% |
| 2 | past best | formula | 5.70 | 5.38 | 6.02 | 0.48 | 2.6% | -3.3% | -4.76 | 4.9% | 56% | -0.20 | 38% |
| 3 | past best | formula | 5.10 | 3.82 | 6.39 | 0.30 | 0.3% | -0.3% | -9.83 | 0.4% | 25% | -0.00 | 0% |
| 4 | past best | formula | 5.21 | 4.91 | 5.51 | 0.42 | 2.6% | -3.3% | -4.76 | 5.2% | 56% | -0.20 | 39% |
| 5 | past best | formula | 4.25 | 4.00 | 4.51 | 0.32 | 0.6% | +0.0% | 0.34 | 0.1% | 9% | 0.00 | 1% |
| 6 | past best | formula | 5.30 | 4.93 | 5.66 | 0.43 | 2.3% | -3.3% | -5.21 | 4.9% | 56% | -0.18 | 35% |
| 7 | past best | formula | 4.62 | 4.75 | 4.50 | 0.40 | 6.0% | -1.9% | -0.88 | 12.6% | 53% | -0.09 | 68% |
| 8 | past best | formula | 5.39 | 5.33 | 5.45 | 0.47 | 2.6% | -3.8% | -5.44 | 5.2% | 53% | -0.20 | 39% |
| 9 | past best | formula | 3.39 | 3.40 | 3.37 | 0.26 | 0.4% | +0.0% | 0.00 | 0.0% | 9% | 0.00 | 0% |
| 10 | past best | formula | 4.80 | 5.08 | 4.52 | 0.44 | 3.3% | -4.0% | -4.94 | 5.9% | 59% | -0.23 | 46% |
| 11 | past best | formula | 5.34 | 4.94 | 5.74 | 0.43 | 2.4% | -2.0% | -3.12 | 4.5% | 59% | -0.18 | 36% |
| 12 | past best | formula | 5.08 | 4.84 | 5.33 | 0.42 | 2.1% | -3.4% | -5.74 | 4.3% | 56% | -0.17 | 33% |
| 13 | past best | formula | 5.09 | 5.19 | 4.99 | 0.46 | 3.0% | -3.1% | -4.09 | 5.4% | 56% | -0.21 | 42% |
| 14 | past best | formula | 5.44 | 5.56 | 5.32 | 0.50 | 2.4% | -3.9% | -6.11 | 4.9% | 59% | -0.18 | 37% |
| 15 | past best | formula | 5.66 | 5.76 | 5.56 | 0.52 | 3.2% | -3.4% | -3.31 | 7.3% | 59% | -0.33 | 35% |

Across all 300 hall-of-fame genomes: median test Sharpe -4.20, 9% positive. Correlation between validation score and test Sharpe: 0.85 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Open interest 1d change | 1.00 |
| Kurtosis 7d | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| S&P 500 20d return | 1.00 |
| Funding carry vs market | 1.00 |
| Fear & Greed level | 1.00 |
| Regression projection 3d->1d | 1.00 |
| Weekday cos | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Hacker News crypto attention | 1.00 |
| Long/short account ratio | 1.00 |
| Donchian position | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -4.3% return, Sharpe -8.08, max drawdown 5.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +37.75·[(DeFi TVL 7d change - Funding 7d avg)] +1.20·[Regression projection 14d->3d] -0.37·[DI+ minus DI-] +0.21·[Elliott leg vs prior same-dir] | 5.74 | 62% | -14.4% | -9.69 |
| 2 | -0.97·[VIX level × Halving cycle sin] +31.26·[(Fear & Greed 7d change - Funding rate)] -0.16·[Ichimoku tenkan-kijun] +0.32·[min(Headline volume 24h, DeFi TVL 7d change)] | 5.70 | 56% | -3.3% | -4.76 |
| 3 | +4.85·[(Fear & Greed level - Elliott leg extension)] +2.48·[(Fear & Greed level - OBV trend)] -7.36·[(BTC 1d move - Skewness 7d)] -14.59·[RSI when Ichimoku cloud distance > 0] | 5.10 | 25% | -0.3% | -9.83 |
| 4 | -0.54·[max(Fear & Greed level, Variance ratio (Hurst proxy))] +31.05·[(Fear & Greed 7d change - Funding rate)] +0.07·[min(Regression slope 14d, MACD hist)] +0.29·[News tone shift (24h vs 7d)] | 5.21 | 56% | -3.3% | -4.76 |
| 5 | -2.28·[Elliott phase cos × Hour cos] -1.39·[S&P 500 5d return × VIX level] -3.02·[Return 7d when News: Fed & macro > 0] -4.60·[(Ichimoku tenkan-kijun - Variance ratio (Hurst proxy))] | 4.25 | 9% | +0.0% | 0.34 |
| 6 | -0.58·[max(Fear & Greed level, Variance ratio (Hurst proxy))] +31.24·[(Fear & Greed 7d change - Funding rate)] +0.15·[Regression slope 3d × Hour cos] +0.29·[Stablecoin supply 7d change] | 5.30 | 56% | -3.3% | -5.21 |
| 7 | -0.68·[Fear & Greed 7d change when MACD hist > 0] +0.50·[min(Return 3d, VIX 5d change)] +0.15·[MACD hist] -53.61·[Wikipedia attention 7d change × VIX level] | 4.62 | 53% | -1.9% | -0.88 |
| 8 | +0.11·[(Nasdaq 5d return - Fear & Greed 7d change)] +31.59·[(Fear & Greed 7d change - Funding rate)] +0.06·[Kaufman efficiency × Hour cos] +0.44·[(News tone 24h - BTC hash rate 14d change)] | 5.39 | 53% | -3.8% | -5.44 |
| 9 | +2.69·[min(OBV trend, Variance ratio (Hurst proxy))] +1.15·[News: Regulation] +1.67·[Correlation to BTC 7d when Regression projection 14d->3d > 0] -50.79·[Long/short account ratio] | 3.39 | 9% | +0.0% | 0.00 |
| 10 | -0.16·[Nasdaq 5d return × Fear & Greed level] +31.34·[(Fear & Greed 7d change - Funding rate)] +0.70·[Elliott phase sin × Distance from 1d mean] +0.56·[(Cascade shock (decaying) - Correlation to BTC 7d)] | 4.80 | 59% | -4.0% | -4.94 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.5% return, Sharpe -5.18, max drawdown 2.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.11·Funding carry +1.47·Grid +1.32·Pairs / relative value -1.01·Momentum rotation +0.58·Cascade fade | Past best | 6.84 | 59% | -1.3% | -4.52 |
| 2 | +3.57·Funding carry +0.92·Grid -0.86·Momentum rotation +0.75·Cascade fade +0.50·Pairs / relative value | Past best | 5.53 | 66% | -2.3% | -7.88 |
| 3 | +4.65·Funding carry -0.96·Trend-following +0.88·Cascade fade -0.63·Momentum rotation -0.62·RSI reversion | Past best | 4.83 | 62% | -1.2% | -3.65 |
| 4 | +4.24·Funding carry -1.00·Moving-average trend -0.67·Trend-following -0.62·RSI reversion +0.53·Pairs / relative value | Past best | 5.65 | 75% | -1.2% | -3.58 |
| 5 | +4.43·Funding carry +1.27·Cascade fade -1.17·Momentum rotation +0.96·Mean reversion +0.87·Grid | Past best | 4.50 | 69% | -1.4% | -5.49 |
| 6 | +4.12·Funding carry -1.21·Momentum rotation +0.96·Grid +0.82·Cascade fade +0.54·Mean reversion | Past best | 4.60 | 66% | -1.7% | -5.21 |
| 7 | +4.13·Trend-following +3.32·Funding carry -1.85·Momentum rotation -1.49·Mean reversion -1.46·DCA (buy the dip) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +3.87·Trend-following +1.25·Funding carry +1.13·Pairs / relative value +0.89·Breakout +0.68·Cascade fade | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +3.72·Trend-following +1.91·Cascade fade +1.58·Funding carry +1.31·DCA (buy the dip) -0.90·Hour-of-day seasonality | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +5.47·Trend-following +1.72·Funding carry +1.29·Pairs / relative value +0.94·Grid +0.74·Cascade fade | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | -2.5% | -1.4% | -2.8% | -3.7% |
| HF 15m formulas (all 15m) | -7.2% | -6.6% | -6.5% | -6.8% |

Species teams on the test window: neural +3.7%; formula -4.3%; style -1.5%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.16x |
| BTC implied vol (DVOL) | high | 31 | -0.18% | 1.82x |
| Long/short account ratio | low | 12 | +0.17% | 1.39x |
| News: Regulation | high | 17 | -0.14% | 1.03x |
| Long/short account ratio | high | 17 | -0.13% | 1.07x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.21x |
| News: Hacks & exploits | high | 17 | +0.11% | 1.15x |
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
| val Sharpe | weak practice score | 186 |
| val drawdown | big losses in practice | 27 |
| exposure | barely trading | 193 |
| months won | one lucky month carrying the rest | 372 |
| up and down markets | only winning in one market direction | 197 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 170 |
| t-stat | returns not clearly above zero | 496 |
| both coin groups | edge on only a few coins | 209 |
| early and late | edge in only one stretch of time | 223 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 476 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -1.63 (Sharpe 2.01). **The bar for real genomes: val score above -1.63.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 5.13 |
| formula | - | - | 5.79 |
| style | - | - | 5.22 |

## What works with what (ledger after 4 batch(es), older votes fade)

Worked best together: Regression projection 14d->3d + US dollar 5d change (+0.75); DI+ minus DI- + DeFi TVL 7d change (+0.23); DI+ minus DI- + Elliott leg vs prior same-dir (+0.13); BTC on-chain transactions 7d change + Regression slope 14d (-0.01); Hour cos + News: Lawsuits & fraud (-0.01); Daily pivot distance + Volume surprise (-0.03).

Did not work: Fear & Greed 7d change + Funding rate (-1534.37); Long/short account ratio + S&P 500 20d return (-785.95); Fear & Greed 7d change + US dollar 5d change (-408.06); Halving cycle cos + Long/short account ratio (-319.69); DeFi TVL 7d change + US dollar 5d change (-315.54); Long/short account ratio + Wikipedia attention 7d change (-309.64).

**Placebo check:** moon-phase inputs rank 34 and 39 of 93 (attention 0.20 / 0.09). A high rank would mean genomes are fitting noise.

Least used: Weekday sin, Permutation entropy 2d, Coin news tone 7d, Fear & Greed 7d change, RSI, Nasdaq 5d return.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 5960 | 51.05 | -8.72 |
| 11 | 5880 | 60.45 | -21.95 |
| 12 | 3110 | 12.81 | -2.49 |
| 13 | 4720 | 10.68 | -2.64 |
| 14 | 4550 | 36.96 | -3.15 |
| 15 | 7290 | 21.88 | -1.88 |
| 16 | 2820 | 34.00 | -5.01 |
| 17 | 7510 | 20.38 | 0.72 |
| 18 | 3040 | 19.93 | -2.01 |
| 19 | 3320 | 37.71 | -4.35 |
