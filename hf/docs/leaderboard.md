# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -4.63.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.0% | 2.58 | 3.6% |
| Buy & hold, all 6 equal weight | -1.9% | -0.52 | 14.6% |
| Buy & hold, BTC | -4.6% | -1.55 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m 14 (crossbred) | neural | 10.13 | 9.89 | 10.38 | 0.22 | 12.7% | +3.5% | 1.48 | 14.6% | 78% | 0.11 | 176% |
| 2 | past best | neural | 8.50 | 8.16 | 8.84 | 0.10 | 11.0% | +6.3% | 2.29 | 11.7% | 72% | 0.20 | 172% |
| 3 | past best | neural | 8.89 | 8.93 | 8.85 | 0.14 | 11.0% | +19.4% | 6.00 | 11.1% | 78% | 0.16 | 167% |
| 4 | past best | neural | 10.41 | 9.59 | 11.24 | 0.19 | 13.6% | +5.8% | 2.10 | 15.4% | 78% | -0.00 | 177% |
| 5 | HF 15m 12 (chop) | neural | 9.48 | 8.78 | 10.18 | 0.13 | 12.1% | +6.6% | 2.38 | 12.2% | 75% | 0.29 | 176% |
| 6 | past best | neural | 10.28 | 9.93 | 10.62 | 0.22 | 12.8% | +15.1% | 4.94 | 12.4% | 81% | 0.24 | 173% |
| 7 | HF 15m formulas 17 (formula) | formula | 6.68 | 6.06 | 7.31 | 0.42 | 0.1% | +0.0% | 0.00 | 0.0% | 12% | 0.00 | 0% |
| 8 | past best | formula | 6.36 | 5.44 | 7.27 | 0.35 | 1.8% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 9 | past best | neural | 8.92 | 9.43 | 8.40 | 0.18 | 12.6% | +33.4% | 9.11 | 12.0% | 75% | 0.03 | 176% |
| 10 | past best | neural | 11.05 | 10.49 | 11.61 | 0.27 | 17.1% | +7.2% | 2.33 | 17.7% | 78% | 0.11 | 200% |
| 11 | HF 15m formulas 19 (crossbred) | neural | 10.50 | 9.55 | 11.45 | 0.19 | 15.5% | +8.6% | 2.80 | 12.4% | 75% | 0.41 | 188% |
| 12 | past best | neural | 10.11 | 9.66 | 10.56 | 0.20 | 13.0% | +11.8% | 3.88 | 14.3% | 78% | 0.11 | 175% |
| 13 | HF 15m 12 (chop) | neural | 9.68 | 9.81 | 9.56 | 0.21 | 13.0% | +19.5% | 5.95 | 12.3% | 78% | 0.23 | 176% |
| 14 | HF 15m 12 (chop) | neural | 9.85 | 8.84 | 10.85 | 0.14 | 11.8% | +4.0% | 1.64 | 15.0% | 75% | 0.18 | 166% |
| 15 | past best | neural | 9.51 | 8.86 | 10.15 | 0.14 | 13.5% | -0.2% | 0.38 | 19.3% | 72% | 0.16 | 185% |

Across all 300 hall-of-fame genomes: median test Sharpe 3.24, 82% positive. Correlation between validation score and test Sharpe: 0.72 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| BTC 1d move | 1.00 |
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
| Donchian position | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.0% return, Sharpe 2.58, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 6.68 | 12% | +0.0% | 0.00 |
| 2 | -0.10·[Return 1d] -2.05·[max(Hour sin, Return 12h)] -3.16·[(Relative strength 7d - Elliott leg vs prior same-dir)] -5.02·[Return 1d] | 6.36 | 16% | +0.0% | 0.00 |
| 3 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 11.83 | 75% | +2.0% | 2.58 |
| 4 | +0.49·[(DI+ minus DI- - Ichimoku tenkan-kijun)] -7.91·[Return 1d when Relative strength 7d > 0] -1.01·[(Relative strength 7d - Elliott phase cos)] -3.52·[OBV trend] | 6.09 | 12% | +0.0% | 0.00 |
| 5 | +0.25·[min(BTC 1d move, Hour cos)] -9.74·[Return 1d when Daily pivot distance > 0] +0.31·[(Distance from 7d mean - BTC 1d move)] +1.96·[Elliott phase cos × Return 1d] | 6.47 | 16% | +0.0% | 0.00 |
| 6 | +1.53·[min(Elliott phase cos, Relative strength 7d)] -8.26·[Return 1d] -1.40·[Volume surprise] -2.87·[min(Fibonacci level gap, Relative strength 7d)] | 5.91 | 16% | +0.0% | 0.00 |
| 7 | -2.62·[(RSI - Elliott phase cos)] -5.16·[ADX trend strength] -5.10·[max(Distance from 1d mean, Donchian position)] -0.97·[Distance from 7d mean] | 5.79 | 16% | +1.4% | 4.67 |
| 8 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 5.87 | 12% | +0.0% | 0.00 |
| 9 | +0.61·[max(Return 1h, DI+ minus DI-)] -3.08·[Volatility regime] -5.73·[Donchian position] -6.43·[(Hour cos - Elliott leg extension)] | 5.23 | 22% | +0.9% | 3.55 |
| 10 | -0.43·[MACD hist when MACD hist > 0] -7.25·[Return 1d when Kaufman efficiency > 0] -1.63·[Return 12h when RSI > 0] -2.07·[(OBV trend - RSI)] | 5.69 | 12% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.11, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.94·Pairs / relative value +2.95·Momentum rotation -2.92·BTC lead-lag -2.69·Trend-following +2.68·DCA (buy the dip) | Past best | 5.51 | 12% | -0.8% | -3.04 |
| 2 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 2.96 | 6% | -0.3% | -0.47 |
| 3 | -8.19·Funding carry -7.59·BTC lead-lag -6.29·Cascade fade +5.00·DCA (buy the dip) +3.61·Momentum rotation | Past best | 2.19 | 6% | +0.0% | 0.00 |
| 4 | +4.04·DCA (buy the dip) -3.56·Breakout -2.58·Trend-following +2.33·Grid -1.85·Short-term reversal | Past best | 2.91 | 6% | +1.2% | 3.65 |
| 5 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.94 | 3% | +0.0% | 0.00 |
| 6 | +7.43·Funding carry -3.97·Moving-average trend +1.55·Grid -1.33·Momentum rotation -1.26·RSI reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +6.87·Funding carry -3.21·Moving-average trend -1.87·Pairs / relative value +1.73·Trend-following +1.59·Cascade fade | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +7.27·Funding carry -2.81·Moving-average trend -1.66·Momentum rotation +1.58·Trend-following +1.56·DCA (buy the dip) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +8.43·Funding carry -2.59·Moving-average trend +1.80·Trend-following +1.76·Cascade fade -0.91·BTC lead-lag | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +7.51·Funding carry -2.54·Moving-average trend +2.46·Trend-following +1.91·DCA (buy the dip) +1.78·Cascade fade | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +9.9% | +10.9% | +6.8% | +4.3% |
| HF 15m formulas (all 15m) | +9.9% | +12.4% | +10.0% | +5.5% |

Species teams on the test window: neural +9.0%; formula +2.0%; style +0.0%.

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
| val Sharpe | weak practice score | 154 |
| val drawdown | big losses in practice | 130 |
| exposure | barely trading | 198 |
| months won | one lucky month carrying the rest | 239 |
| up and down markets | only winning in one market direction | 164 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 196 |
| t-stat | returns not clearly above zero | 248 |
| both coin groups | edge on only a few coins | 215 |
| early and late | edge in only one stretch of time | 217 |
| reality check | luck from trying thousands of genomes (White's reality check) | 466 |
| beats null | scores luck alone reaches on scrambled history | 51 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -9.25 (Sharpe -2.63). **The bar for real genomes: val score above -9.25.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 35.40 | 12.17 | 6.97 |
| formula | 22.61 | 21.32 | 8.15 |
| style | 13.16 | 0.00 | 2.08 |

## What works with what (ledger after 30 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+551.21); Fear & Greed 7d change + Long/short account ratio (+286.62); Long/short account ratio + Stablecoin supply 7d change (+146.32); DeFi TVL 7d change + Long/short account ratio (+105.17); Long/short account ratio + S&P 500 5d return (+71.33); Elliott leg vs prior same-dir + Long/short account ratio (+70.57).

Did not work: Distance from 1d mean + Ichimoku cloud distance (-60.76); MACD hist + Return 1d (-39.70); Fear & Greed 7d change + Funding rate (-39.19); Relative strength 1d + Return 1d (-36.83); Fibonacci level gap + Return 1d (-36.52); Relative strength 7d + Return 1d (-34.29).

**Placebo check:** moon-phase inputs rank 62 and 78 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 12h, Regression slope 3d, Coin news mentions 7d, Options skew 25d, News: Fed & macro, Relative strength 1d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 7250 | 75.06 | -5.50 |
| 11 | 7610 | 89.69 | -22.19 |
| 12 | 2610 | 19.89 | 1.64 |
| 13 | 5970 | 14.08 | -3.00 |
| 14 | 5250 | 5.46 | 2.09 |
| 15 | 10370 | 12.76 | -0.36 |
| 16 | 3860 | 30.40 | 0.86 |
| 17 | 9760 | 7.59 | 0.79 |
| 18 | 3290 | 16.04 | -8.72 |
| 19 | 4740 | 21.55 | 0.91 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 159 genomes, 9.22 luck checks failed on average, 109 beat the null, 0 passed all, best val score 1.18; all signals: 201 genomes, 2.52 luck checks failed on average, 201 beat the null, 0 passed all, best val score 1.49.
