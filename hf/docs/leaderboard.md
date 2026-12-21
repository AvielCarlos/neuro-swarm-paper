# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -4.05.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.0% | 3.08 | 5.5% |
| Buy & hold, all 6 equal weight | -3.4% | -1.16 | 14.6% |
| Buy & hold, BTC | -5.1% | -1.77 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 6.51 | 6.44 | 6.58 | 0.56 | 0.1% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 2 | HF 15m formulas 15 (formula) | formula | 6.46 | 5.30 | 7.63 | 0.42 | 1.7% | +0.8% | 2.25 | 1.5% | 25% | 0.09 | 9% |
| 3 | HF 15m formulas 15 (formula) | formula | 6.29 | 4.45 | 8.12 | 0.32 | 2.6% | +2.8% | 5.43 | 2.1% | 31% | 0.13 | 13% |
| 4 | past best | neural | 9.80 | 9.34 | 10.27 | 0.16 | 11.4% | +6.2% | 2.27 | 11.7% | 81% | 0.22 | 172% |
| 5 | past best | formula | 6.52 | 5.29 | 7.76 | 0.42 | 0.3% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 6 | past best | neural | 10.64 | 10.44 | 10.84 | 0.25 | 13.1% | +1.8% | 0.96 | 14.6% | 78% | 0.15 | 176% |
| 7 | past best | neural | 11.39 | 11.02 | 11.76 | 0.31 | 13.6% | +9.4% | 3.19 | 12.4% | 78% | 0.09 | 173% |
| 8 | past best | formula | 5.96 | 4.85 | 7.07 | 0.37 | 1.5% | +1.1% | 3.83 | 1.5% | 16% | 0.07 | 6% |
| 9 | past best | formula | 6.24 | 4.73 | 7.74 | 0.35 | 1.2% | +0.0% | 0.00 | 0.0% | 12% | 0.00 | 0% |
| 10 | past best | neural | 11.02 | 10.00 | 12.03 | 0.21 | 13.3% | -4.0% | -0.78 | 14.5% | 81% | 0.09 | 176% |
| 11 | past best | formula | 13.32 | 12.77 | 13.88 | 0.98 | 3.8% | +3.0% | 3.08 | 5.5% | 78% | -0.39 | 42% |
| 12 | past best | formula | 6.08 | 4.95 | 7.21 | 0.38 | 0.7% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 13 | past best | neural | 10.76 | 10.21 | 11.32 | 0.23 | 13.1% | +8.7% | 2.95 | 12.2% | 81% | 0.28 | 176% |
| 14 | past best | neural | 11.05 | 10.73 | 11.36 | 0.28 | 13.2% | +11.2% | 3.79 | 12.4% | 81% | 0.27 | 174% |
| 15 | past best | formula | 6.42 | 4.02 | 8.81 | 0.28 | 2.1% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe 2.24, 77% positive. Correlation between validation score and test Sharpe: 0.58 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| BTC 1d move | 1.00 |
| Donchian position | 1.00 |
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
| Coin Wikipedia attention | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +3.0% return, Sharpe 3.08, max drawdown 5.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 6.51 | 16% | +0.0% | 0.00 |
| 2 | -10.38·[Return 1d when Elliott phase sin > 0] -6.77·[Fibonacci level gap] -6.84·[Hour sin] -10.79·[Distance from 7d mean] | 6.46 | 25% | +0.8% | 2.25 |
| 3 | -4.46·[Return 1d × MACD hist] -7.56·[Hour cos] -5.16·[Return 1d] -5.64·[max(Distance from 7d mean, Return 1d)] | 6.29 | 31% | +2.8% | 5.43 |
| 4 | +0.42·[(MACD hist - ADX trend strength)] -0.20·[max(Regression slope 3d, Kaufman efficiency)] +0.12·[min(Hour sin, Distance from 7d mean)] -1.53·[Elliott leg vs prior same-dir] | 6.52 | 6% | +0.0% | 0.00 |
| 5 | -2.62·[(RSI - Elliott phase cos)] -5.16·[ADX trend strength] -5.10·[max(Distance from 1d mean, Donchian position)] -0.97·[Distance from 7d mean] | 5.96 | 16% | +1.1% | 3.83 |
| 6 | +0.49·[(DI+ minus DI- - Ichimoku tenkan-kijun)] -7.91·[Return 1d when Relative strength 7d > 0] -1.01·[(Relative strength 7d - Elliott phase cos)] -3.52·[OBV trend] | 6.24 | 12% | +0.0% | 0.00 |
| 7 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 13.32 | 78% | +3.0% | 3.08 |
| 8 | +1.53·[min(Elliott phase cos, Relative strength 7d)] -8.26·[Return 1d] -1.40·[Volume surprise] -2.87·[min(Fibonacci level gap, Relative strength 7d)] | 6.08 | 16% | +0.0% | 0.00 |
| 9 | +0.25·[min(BTC 1d move, Hour cos)] -9.74·[Return 1d when Daily pivot distance > 0] +0.31·[(Distance from 7d mean - BTC 1d move)] +1.96·[Elliott phase cos × Return 1d] | 6.42 | 16% | +0.0% | 0.00 |
| 10 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 5.91 | 12% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.4% return, Sharpe -2.93, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.94·Pairs / relative value +2.95·Momentum rotation -2.92·BTC lead-lag -2.69·Trend-following +2.68·DCA (buy the dip) | Past best | 4.43 | 12% | -1.4% | -4.98 |
| 2 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 2.82 | 6% | -0.7% | -1.22 |
| 3 | -8.19·Funding carry -7.59·BTC lead-lag -6.29·Cascade fade +5.00·DCA (buy the dip) +3.61·Momentum rotation | Past best | 1.61 | 6% | +0.0% | 0.00 |
| 4 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 1.51 | 3% | +0.0% | 0.00 |
| 5 | +5.20·Funding carry -1.95·Moving-average trend +1.63·Cascade fade -1.58·DCA (buy the dip) -1.43·Momentum rotation | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +5.91·Funding carry +2.52·Cascade fade -2.51·Moving-average trend -1.58·DCA (buy the dip) +1.53·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +5.14·Funding carry -1.95·Moving-average trend -1.58·DCA (buy the dip) -1.30·Momentum rotation +1.29·Mean reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +5.01·Funding carry -2.22·Momentum rotation -1.80·Moving-average trend +1.63·Cascade fade +1.21·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +6.05·Funding carry +2.69·Cascade fade -1.85·Moving-average trend -1.30·Short-term reversal -1.29·RSI reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +5.67·Funding carry +1.63·Cascade fade +1.61·Trend-following -1.22·Moving-average trend -1.19·Momentum rotation | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +11.6% | +11.5% | +9.7% | +6.1% |
| HF 15m formulas (all 15m) | +1.7% | +1.8% | +1.0% | +0.7% |

Species teams on the test window: neural +5.1%; formula +3.0%; style -0.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 22 | +0.22% | 1.13x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.89x |
| Long/short account ratio | low | 12 | +0.17% | 1.36x |
| News: Regulation | high | 18 | -0.14% | 1.01x |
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
| val Sharpe | weak practice score | 115 |
| val drawdown | big losses in practice | 184 |
| exposure | barely trading | 199 |
| months won | one lucky month carrying the rest | 249 |
| up and down markets | only winning in one market direction | 133 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 153 |
| t-stat | returns not clearly above zero | 260 |
| both coin groups | edge on only a few coins | 178 |
| early and late | edge in only one stretch of time | 198 |
| reality check | luck from trying thousands of genomes (White's reality check) | 494 |
| beats null | scores luck alone reaches on scrambled history | 264 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -2.79 (Sharpe 5.77). **The bar for real genomes: val score above -2.79.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 28.93 | 18.30 | 5.90 |
| formula | 24.06 | 25.19 | 7.52 |
| style | 8.89 | 0.00 | 3.49 |

## What works with what (ledger after 32 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+404.05); Fear & Greed 7d change + Long/short account ratio (+207.08); Long/short account ratio + Stablecoin supply 7d change (+105.71); DeFi TVL 7d change + Long/short account ratio (+75.99); Long/short account ratio + S&P 500 5d return (+51.54); Elliott leg vs prior same-dir + Long/short account ratio (+50.99).

Did not work: Return 1d + Return 3d (-151.97); Hour sin + Return 1d (-147.59); Donchian position + Hour sin (-114.70); BTC 1d move + Return 1d (-80.50); Hour sin + MACD hist (-78.86); MACD hist + Return 1d (-78.66).

**Placebo check:** moon-phase inputs rank 61 and 78 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Coin news mentions 7d, Options skew 25d, News: Fed & macro, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 4670 | 80.41 | -8.85 |
| 11 | 6930 | 79.56 | -21.35 |
| 12 | 2440 | 1.66 | -0.41 |
| 13 | 3950 | 15.85 | -2.80 |
| 14 | 3820 | 29.32 | 0.03 |
| 15 | 10360 | 7.70 | 1.94 |
| 16 | 2870 | 33.41 | 0.58 |
| 17 | 10540 | 8.20 | 1.92 |
| 18 | 3180 | 26.19 | -4.81 |
| 19 | 4360 | 32.08 | -1.18 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 197 genomes, 7.58 luck checks failed on average, 58 beat the null, 0 passed all, best val score 1.19; all signals: 163 genomes, 3.48 luck checks failed on average, 77 beat the null, 0 passed all, best val score 0.37.
