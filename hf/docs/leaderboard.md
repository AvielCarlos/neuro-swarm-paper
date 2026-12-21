# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -4.12.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.5% | 3.52 | 4.8% |
| Buy & hold, all 6 equal weight | -4.2% | -1.53 | 14.6% |
| Buy & hold, BTC | -6.6% | -2.39 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m styles 6 (all) | neural | 9.03 | 7.42 | 10.65 | 0.19 | 13.4% | +26.8% | 7.65 | 10.8% | 75% | -0.37 | 196% |
| 2 | HF 5m styles 6 (all) | neural | 10.18 | 9.84 | 10.51 | 0.43 | 9.3% | +22.4% | 6.66 | 9.4% | 72% | -0.15 | 196% |
| 3 | past best | formula | 6.82 | 7.17 | 6.46 | 0.66 | 0.1% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 4 | past best | neural | 9.10 | 8.86 | 9.35 | 0.32 | 11.4% | +8.6% | 2.96 | 11.7% | 78% | 0.21 | 172% |
| 5 | past best | neural | 10.04 | 9.85 | 10.23 | 0.43 | 13.1% | +8.1% | 2.82 | 14.6% | 78% | 0.11 | 176% |
| 6 | past best | neural | 10.82 | 10.04 | 11.59 | 0.45 | 14.0% | +10.6% | 3.39 | 15.4% | 81% | 0.01 | 178% |
| 7 | past best | neural | 10.24 | 9.56 | 10.92 | 0.40 | 12.7% | +11.5% | 3.72 | 12.2% | 78% | 0.28 | 176% |
| 8 | past best | neural | 10.12 | 10.13 | 10.11 | 0.46 | 13.4% | +24.6% | 7.23 | 12.3% | 78% | 0.20 | 176% |
| 9 | past best | neural | 9.84 | 10.12 | 9.56 | 0.46 | 12.1% | +22.9% | 6.93 | 11.1% | 81% | 0.16 | 168% |
| 10 | past best | formula | 13.63 | 13.21 | 14.05 | 0.99 | 3.3% | +3.5% | 3.52 | 4.8% | 75% | -0.42 | 44% |
| 11 | past best | neural | 10.45 | 9.27 | 11.64 | 0.37 | 13.3% | -1.4% | 0.01 | 14.9% | 81% | 0.07 | 176% |
| 12 | past best | neural | 10.32 | 9.96 | 10.68 | 0.44 | 13.6% | +14.3% | 4.64 | 9.9% | 78% | 0.31 | 176% |
| 13 | past best | neural | 10.42 | 10.08 | 10.76 | 0.46 | 13.2% | +19.9% | 6.25 | 12.4% | 81% | 0.23 | 174% |
| 14 | past best | formula | 6.38 | 5.00 | 7.76 | 0.40 | 0.3% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 15 | past best | formula | 5.75 | 5.14 | 6.36 | 0.42 | 1.4% | +1.2% | 3.99 | 1.5% | 16% | 0.06 | 6% |

Across all 300 hall-of-fame genomes: median test Sharpe 3.82, 80% positive. Correlation between validation score and test Sharpe: 0.82 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| DI+ minus DI- | 1.00 |
| Elliott leg extension | 1.00 |
| MACD hist | 1.00 |
| Distance from 7d mean | 1.00 |
| Donchian position | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Bollinger %B | 1.00 |
| Regression projection 3d->1d | 1.00 |
| Regression slope 14d | 0.80 |
| News tone shift (24h vs 7d) | 0.80 |
| Skewness 7d | 0.80 |
| Kurtosis 7d | 0.80 |
| Market dispersion | 0.80 |
| Fear & Greed level | 0.80 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +3.5% return, Sharpe 3.52, max drawdown 4.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 6.82 | 16% | +0.0% | 0.00 |
| 2 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 13.63 | 75% | +3.5% | 3.52 |
| 3 | +0.42·[(MACD hist - ADX trend strength)] -0.20·[max(Regression slope 3d, Kaufman efficiency)] +0.12·[min(Hour sin, Distance from 7d mean)] -1.53·[Elliott leg vs prior same-dir] | 6.38 | 6% | +0.0% | 0.00 |
| 4 | -2.62·[(RSI - Elliott phase cos)] -5.16·[ADX trend strength] -5.10·[max(Distance from 1d mean, Donchian position)] -0.97·[Distance from 7d mean] | 5.75 | 16% | +1.2% | 3.99 |
| 5 | +0.49·[(DI+ minus DI- - Ichimoku tenkan-kijun)] -7.91·[Return 1d when Relative strength 7d > 0] -1.01·[(Relative strength 7d - Elliott phase cos)] -3.52·[OBV trend] | 5.85 | 12% | +0.0% | 0.00 |
| 6 | +1.53·[min(Elliott phase cos, Relative strength 7d)] -8.26·[Return 1d] -1.40·[Volume surprise] -2.87·[min(Fibonacci level gap, Relative strength 7d)] | 5.77 | 16% | +0.0% | 0.00 |
| 7 | +0.25·[min(BTC 1d move, Hour cos)] -9.74·[Return 1d when Daily pivot distance > 0] +0.31·[(Distance from 7d mean - BTC 1d move)] +1.96·[Elliott phase cos × Return 1d] | 5.93 | 16% | +0.0% | 0.00 |
| 8 | -0.43·[MACD hist when MACD hist > 0] -7.25·[Return 1d when Kaufman efficiency > 0] -1.63·[Return 12h when RSI > 0] -2.07·[(OBV trend - RSI)] | 5.68 | 12% | +0.0% | 0.00 |
| 9 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 5.53 | 12% | +0.0% | 0.00 |
| 10 | +0.45·[(Weekday sin - ADX trend strength)] +0.55·[Donchian position when Kaufman efficiency > 0] +0.30·[Regression slope 14d] -2.29·[(Elliott leg vs prior same-dir - Fibonacci level gap)] | 5.52 | 6% | -0.1% | -2.27 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.4% return, Sharpe -2.78, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.94·Pairs / relative value +2.95·Momentum rotation -2.92·BTC lead-lag -2.69·Trend-following +2.68·DCA (buy the dip) | Past best | 4.30 | 12% | -1.3% | -4.79 |
| 2 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 2.93 | 6% | -0.7% | -1.14 |
| 3 | -8.19·Funding carry -7.59·BTC lead-lag -6.29·Cascade fade +5.00·DCA (buy the dip) +3.61·Momentum rotation | Past best | 1.71 | 6% | +0.0% | 0.00 |
| 4 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 1.30 | 3% | +0.0% | 0.00 |
| 5 | +5.19·Funding carry -1.51·Moving-average trend +1.10·Cascade fade +0.80·DCA (buy the dip) -0.80·RSI reversion | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +5.10·Funding carry +1.11·Grid +1.05·DCA (buy the dip) -1.02·Momentum rotation +0.76·Cascade fade | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +5.49·Funding carry -1.99·Momentum rotation -1.26·Moving-average trend +1.09·DCA (buy the dip) +0.92·Cascade fade | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +4.59·Funding carry +1.35·Cascade fade +1.20·Grid -1.12·Momentum rotation +0.91·DCA (buy the dip) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +5.37·Funding carry +1.74·Cascade fade -1.49·Moving-average trend +1.21·Trend-following -1.04·Momentum rotation | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +5.51·Funding carry +0.88·Cascade fade -0.86·Momentum rotation -0.76·Moving-average trend +0.47·Trend-following | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +8.9% | +6.5% | +6.6% | +5.8% |
| HF 5m styles (all 5m) | +22.5% | +25.5% | +22.4% | +24.1% |

Species teams on the test window: neural +16.4%; formula +3.5%; style -0.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.13x |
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

500 genomes scored this batch. 1 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 97 |
| val drawdown | big losses in practice | 159 |
| exposure | barely trading | 211 |
| months won | one lucky month carrying the rest | 218 |
| up and down markets | only winning in one market direction | 129 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 169 |
| t-stat | returns not clearly above zero | 276 |
| both coin groups | edge on only a few coins | 198 |
| early and late | edge in only one stretch of time | 208 |
| reality check | luck from trying thousands of genomes (White's reality check) | 478 |
| beats null | scores luck alone reaches on scrambled history | 483 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score 0.71 (Sharpe 6.83). **The bar for real genomes: val score above 0.71.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 43.36 | 19.85 | 11.49 |
| formula | 23.25 | 25.15 | 9.82 |
| style | 13.15 | 0.00 | 2.77 |

## What works with what (ledger after 31 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+472.05); Fear & Greed 7d change + Long/short account ratio (+243.62); Long/short account ratio + Stablecoin supply 7d change (+124.37); DeFi TVL 7d change + Long/short account ratio (+89.39); Long/short account ratio + S&P 500 5d return (+60.63); Elliott leg vs prior same-dir + Long/short account ratio (+59.98).

Did not work: Distance from 1d mean + Ichimoku cloud distance (-52.17); Elliott leg extension + Regression projection 14d->3d (-49.92); MACD hist + Return 1d (-35.08); Fear & Greed 7d change + Funding rate (-33.31); Relative strength 1d + Return 1d (-32.27); Fibonacci level gap + Return 1d (-31.04).

**Placebo check:** moon-phase inputs rank 62 and 70 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Volume surprise, Elliott phase sin, Elliott leg vs prior same-dir, Fibonacci level gap, Regression slope 3d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 6540 | 89.12 | -8.79 |
| 1 | 6540 | 79.26 | -18.83 |
| 2 | 2240 | -1.68 | 0.23 |
| 3 | 7460 | 12.15 | 0.07 |
| 4 | 4450 | 21.40 | 0.04 |
| 5 | 6460 | 28.00 | -3.00 |
| 6 | 3830 | 23.90 | 2.10 |
| 7 | 11350 | 13.26 | -0.12 |
| 8 | 2860 | 8.07 | 0.64 |
| 9 | 4790 | 20.19 | 0.27 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 235 genomes, 7.13 luck checks failed on average, 3 beat the null, 0 passed all, best val score 2.1; all signals: 125 genomes, 4.06 luck checks failed on average, 0 beat the null, 0 passed all, best val score 0.23.
