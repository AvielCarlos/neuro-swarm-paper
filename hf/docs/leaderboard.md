# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.45.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +12.6% | 4.15 | 12.2% |
| Buy & hold, all 6 equal weight | -1.1% | -0.14 | 14.6% |
| Buy & hold, BTC | -3.5% | -1.06 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 8.94 | 9.01 | 8.87 | 0.51 | 11.5% | +33.5% | 9.12 | 12.0% | 72% | 0.02 | 176% |
| 2 | HF 15m 14 (crossbred) | neural | 7.67 | 7.09 | 8.25 | 0.30 | 9.8% | +6.0% | 2.20 | 11.7% | 72% | 0.20 | 172% |
| 3 | past best | neural | 9.49 | 9.09 | 9.88 | 0.52 | 12.3% | +10.5% | 3.49 | 14.3% | 75% | 0.10 | 175% |
| 4 | past best | neural | 9.10 | 8.33 | 9.86 | 0.43 | 12.6% | +4.6% | 1.76 | 15.4% | 72% | -0.01 | 177% |
| 5 | past best | neural | 10.05 | 9.08 | 11.01 | 0.52 | 16.1% | +6.8% | 2.25 | 17.7% | 78% | 0.08 | 201% |
| 6 | past best | neural | 8.54 | 7.28 | 9.79 | 0.32 | 11.2% | +8.5% | 2.89 | 15.1% | 75% | 0.16 | 170% |
| 7 | past best | neural | 8.69 | 8.42 | 8.96 | 0.44 | 12.8% | +8.5% | 2.90 | 16.4% | 75% | 0.37 | 177% |
| 8 | past best | neural | 9.10 | 8.72 | 9.48 | 0.48 | 14.3% | +19.6% | 5.62 | 14.7% | 72% | 0.08 | 183% |
| 9 | past best | formula | 10.38 | 9.95 | 10.81 | 0.63 | 3.2% | +1.7% | 2.16 | 3.7% | 75% | -0.33 | 35% |
| 10 | HF 15m formulas 19 (crossbred) | neural | 8.34 | 7.19 | 9.48 | 0.31 | 12.3% | +6.0% | 2.21 | 14.6% | 72% | 0.33 | 177% |
| 11 | HF 15m 14 (crossbred) | neural | 7.84 | 6.96 | 8.72 | 0.28 | 12.2% | +18.0% | 5.35 | 13.3% | 72% | 0.23 | 177% |
| 12 | past best | neural | 8.20 | 6.98 | 9.42 | 0.29 | 12.2% | +0.7% | 0.65 | 13.8% | 72% | 0.23 | 177% |
| 13 | HF 15m 14 (crossbred) | neural | 8.49 | 7.31 | 9.67 | 0.32 | 11.8% | -1.2% | 0.07 | 17.8% | 75% | 0.36 | 177% |
| 14 | HF 15m formulas 19 (crossbred) | neural | 7.54 | 7.02 | 8.06 | 0.29 | 11.9% | -3.3% | -0.55 | 19.8% | 72% | 0.14 | 175% |
| 15 | past best | neural | 8.75 | 8.65 | 8.85 | 0.47 | 14.6% | +23.4% | 6.41 | 17.2% | 72% | 0.29 | 185% |

Across all 300 hall-of-fame genomes: median test Sharpe 2.72, 81% positive. Correlation between validation score and test Sharpe: 0.71 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| BTC 1d move | 1.00 |
| Elliott leg extension | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Funding 7d avg | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.9% return, Sharpe 5.94, max drawdown 0.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 10.38 | 75% | +1.7% | 2.16 |
| 2 | -3.40·[Weekday cos] -3.30·[max(Return 1d, Elliott phase cos)] -3.65·[max(ADX trend strength, Return 3d)] -2.35·[BTC 1d move] | 5.35 | 12% | +0.0% | 0.00 |
| 3 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 5.29 | 12% | +0.0% | 0.00 |
| 4 | -1.78·[Volume surprise when Return 1h > 0] -0.65·[(ADX trend strength - Return 12h)] -6.90·[Return 1d] -4.82·[Distance from 7d mean] | 5.14 | 16% | +0.0% | 0.00 |
| 5 | -0.65·[Return 12h × Return 1h] -10.51·[Return 1d when Variance ratio (Hurst proxy) > 0] -1.26·[Return 4h when Return 1d > 0] -1.36·[min(Distance from 7d mean, Ichimoku cloud distance)] | 5.21 | 6% | +2.7% | 4.40 |
| 6 | +0.42·[(MACD hist - ADX trend strength)] -0.20·[max(Regression slope 3d, Kaufman efficiency)] +0.12·[min(Hour sin, Distance from 7d mean)] -1.53·[Elliott leg vs prior same-dir] | 6.01 | 6% | +0.0% | 0.00 |
| 7 | +0.45·[(Weekday sin - ADX trend strength)] +0.55·[Donchian position when Kaufman efficiency > 0] +0.30·[Regression slope 14d] -2.29·[(Elliott leg vs prior same-dir - Fibonacci level gap)] | 5.56 | 6% | -0.1% | -2.27 |
| 8 | -3.90·[(Return 1d - Regression projection 14d->3d)] -1.84·[min(Return 12h, Donchian position)] -2.50·[min(Return 12h, Return 7d)] +1.91·[Return 1h × DI+ minus DI-] | 5.24 | 16% | +0.8% | 3.23 |
| 9 | -2.18·[min(Relative strength 7d, US dollar 5d change)] -7.72·[max(Return 1d, ADX trend strength)] -1.98·[Return 3d] -1.09·[BTC 1d move × Relative strength 7d] | 5.16 | 9% | +0.0% | 0.00 |
| 10 | -2.29·[Distance from 7d mean when Volume surprise > 0] -0.82·[(Return 4h - Ichimoku cloud distance)] -3.20·[Return 1d] +0.06·[(Return 3d - Elliott phase sin)] | 5.32 | 9% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.1% return, Sharpe -0.36, max drawdown 1.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.94·Pairs / relative value +2.95·Momentum rotation -2.92·BTC lead-lag -2.69·Trend-following +2.68·DCA (buy the dip) | Past best | 5.18 | 9% | -1.1% | -4.10 |
| 2 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 3.45 | 6% | -0.5% | -0.82 |
| 3 | -8.19·Funding carry -7.59·BTC lead-lag -6.29·Cascade fade +5.00·DCA (buy the dip) +3.61·Momentum rotation | Past best | 2.75 | 6% | +0.0% | 0.00 |
| 4 | -5.16·Pairs / relative value +3.80·DCA (buy the dip) -3.64·Trend-following -3.51·BTC lead-lag -2.49·Breakout | Past best | 4.08 | 12% | -0.0% | 0.01 |
| 5 | +4.04·DCA (buy the dip) -3.56·Breakout -2.58·Trend-following +2.33·Grid -1.85·Short-term reversal | Past best | 2.12 | 6% | +1.0% | 3.11 |
| 6 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.98 | 3% | +0.0% | 0.00 |
| 7 | +58.51·Funding carry +13.12·Cascade fade -9.61·Moving-average trend -6.99·Grid -6.70·RSI reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +56.82·Funding carry +13.58·Cascade fade -8.15·Moving-average trend -5.60·Pairs / relative value -5.19·RSI reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +58.45·Funding carry +13.76·Cascade fade -9.74·Moving-average trend -9.22·Grid -6.32·RSI reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +59.06·Funding carry +13.12·Cascade fade -9.81·Moving-average trend -6.36·Grid -6.26·RSI reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +7.6% | +13.5% | +14.4% | +10.5% |
| HF 15m formulas (all 15m) | +6.2% | +8.0% | +10.2% | +6.0% |

Species teams on the test window: neural +12.6%; formula +0.9%; style -0.1%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.14x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.90x |
| Long/short account ratio | low | 12 | +0.17% | 1.36x |
| News: Regulation | high | 17 | -0.14% | 1.01x |
| Long/short account ratio | high | 17 | -0.13% | 1.05x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.18x |
| Implied minus realised vol | low | 83 | -0.11% | 2.04x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.85x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.60x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |
| News: ETF & institutional | low | 15 | +0.03% | 1.18x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 120 |
| val drawdown | big losses in practice | 167 |
| exposure | barely trading | 193 |
| months won | one lucky month carrying the rest | 235 |
| up and down markets | only winning in one market direction | 145 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 162 |
| t-stat | returns not clearly above zero | 276 |
| both coin groups | edge on only a few coins | 182 |
| early and late | edge in only one stretch of time | 234 |
| reality check | luck from trying thousands of genomes (White's reality check) | 429 |
| beats null | scores luck alone reaches on scrambled history | 311 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -1.66 (Sharpe 3.97). **The bar for real genomes: val score above -1.66.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 38.89 | 4.41 | 7.29 |
| formula | 23.84 | 24.76 | 7.36 |
| style | 19.31 | 0.00 | -1.00 |

## What works with what (ledger after 28 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+760.66); Fear & Greed 7d change + Long/short account ratio (+396.70); Long/short account ratio + Stablecoin supply 7d change (+202.51); DeFi TVL 7d change + Long/short account ratio (+145.56); Long/short account ratio + S&P 500 5d return (+101.78); Elliott leg vs prior same-dir + Long/short account ratio (+97.67).

Did not work: Distance from 1d mean + Ichimoku cloud distance (-81.06); Relative strength 7d + Return 1d (-71.26); MACD hist + Return 1d (-57.96); Fear & Greed 7d change + Funding rate (-54.24); Relative strength 1d + Return 1d (-50.98); Kaufman efficiency + Return 1d (-43.17).

**Placebo check:** moon-phase inputs rank 55 and 77 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Return 12h, Options skew 25d, Coin news mentions 7d, Relative strength 1d, News: Fed & macro.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 7550 | 112.00 | -6.90 |
| 11 | 7620 | 90.81 | -19.85 |
| 12 | 2670 | 11.80 | 1.24 |
| 13 | 5950 | 12.82 | -3.00 |
| 14 | 5540 | 28.16 | 1.87 |
| 15 | 13230 | 10.45 | -0.23 |
| 16 | 4770 | 34.34 | 0.60 |
| 17 | 13210 | 11.29 | 1.36 |
| 18 | 4800 | 20.60 | -2.17 |
| 19 | 6760 | 25.77 | 0.92 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 155 genomes, 9.49 luck checks failed on average, 9 beat the null, 0 passed all, best val score -0.21; all signals: 205 genomes, 3.28 luck checks failed on average, 79 beat the null, 0 passed all, best val score 2.13.
