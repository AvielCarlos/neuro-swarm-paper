# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -4.38.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +11.3% | 6.88 | 6.0% |
| Buy & hold, all 6 equal weight | -1.2% | -0.20 | 14.6% |
| Buy & hold, BTC | -4.1% | -1.31 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 9.11 | 9.25 | 8.98 | 0.79 | 12.1% | +32.7% | 8.97 | 12.0% | 78% | 0.03 | 176% |
| 2 | past best | neural | 7.95 | 7.57 | 8.34 | 0.62 | 10.8% | +5.5% | 2.06 | 11.7% | 78% | 0.21 | 172% |
| 3 | HF 5m 4 (crossbred) | neural | 9.63 | 9.24 | 10.02 | 0.79 | 12.5% | +16.2% | 5.25 | 12.4% | 81% | 0.24 | 173% |
| 4 | HF 5m styles 7 (formula) | formula | 6.05 | 5.73 | 6.36 | 0.64 | 1.8% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 5 | past best | neural | 8.40 | 8.43 | 8.37 | 0.71 | 11.3% | +17.0% | 5.35 | 11.1% | 75% | 0.15 | 167% |
| 6 | past best | neural | 9.71 | 8.99 | 10.43 | 0.77 | 13.2% | +4.9% | 1.86 | 15.4% | 78% | 0.00 | 177% |
| 7 | past best | formula | 11.34 | 11.05 | 11.64 | 0.97 | 3.5% | +1.9% | 2.04 | 5.5% | 75% | -0.39 | 42% |
| 8 | past best | neural | 9.33 | 8.17 | 10.49 | 0.68 | 12.3% | +7.3% | 2.55 | 15.1% | 78% | 0.17 | 171% |
| 9 | past best | neural | 9.04 | 7.73 | 10.35 | 0.64 | 12.6% | -5.4% | -1.22 | 14.5% | 81% | 0.06 | 176% |
| 10 | past best | neural | 9.20 | 9.10 | 9.29 | 0.78 | 13.2% | +7.8% | 2.71 | 16.4% | 81% | 0.38 | 177% |
| 11 | past best | neural | 9.10 | 7.80 | 10.40 | 0.65 | 12.4% | -1.4% | 0.01 | 17.8% | 81% | 0.37 | 177% |
| 12 | HF 5m styles 7 (formula) | formula | 5.68 | 5.15 | 6.21 | 0.57 | 0.9% | +0.8% | 3.36 | 1.0% | 22% | 0.04 | 5% |
| 13 | past best | neural | 9.65 | 9.26 | 10.04 | 0.79 | 13.3% | +12.0% | 3.94 | 14.3% | 78% | 0.11 | 175% |
| 14 | past best | neural | 8.50 | 7.78 | 9.22 | 0.64 | 12.0% | +15.0% | 4.78 | 14.0% | 75% | 0.11 | 171% |
| 15 | past best | neural | 8.60 | 8.05 | 9.14 | 0.67 | 13.5% | -1.3% | 0.04 | 19.3% | 75% | 0.16 | 185% |

Across all 300 hall-of-fame genomes: median test Sharpe 2.98, 80% positive. Correlation between validation score and test Sharpe: 0.63 (near zero means validation skill did not carry forward).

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

Top-5 formula team on the test window: +1.9% return, Sharpe 2.04, max drawdown 5.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.10·[Return 1d] -2.05·[max(Hour sin, Return 12h)] -3.16·[(Relative strength 7d - Elliott leg vs prior same-dir)] -5.02·[Return 1d] | 6.05 | 16% | +0.0% | 0.00 |
| 2 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 11.34 | 75% | +1.9% | 2.04 |
| 3 | +0.61·[max(Return 1h, DI+ minus DI-)] -3.08·[Volatility regime] -5.73·[Donchian position] -6.43·[(Hour cos - Elliott leg extension)] | 5.68 | 22% | +0.8% | 3.36 |
| 4 | +0.49·[(DI+ minus DI- - Ichimoku tenkan-kijun)] -7.91·[Return 1d when Relative strength 7d > 0] -1.01·[(Relative strength 7d - Elliott phase cos)] -3.52·[OBV trend] | 5.71 | 12% | +0.0% | 0.00 |
| 5 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 5.61 | 12% | +0.0% | 0.00 |
| 6 | +0.25·[min(BTC 1d move, Hour cos)] -9.74·[Return 1d when Daily pivot distance > 0] +0.31·[(Distance from 7d mean - BTC 1d move)] +1.96·[Elliott phase cos × Return 1d] | 5.91 | 16% | +0.0% | 0.00 |
| 7 | +1.53·[min(Elliott phase cos, Relative strength 7d)] -8.26·[Return 1d] -1.40·[Volume surprise] -2.87·[min(Fibonacci level gap, Relative strength 7d)] | 5.59 | 16% | +0.0% | 0.00 |
| 8 | -0.43·[MACD hist when MACD hist > 0] -7.25·[Return 1d when Kaufman efficiency > 0] -1.63·[Return 12h when RSI > 0] -2.07·[(OBV trend - RSI)] | 5.53 | 12% | +0.0% | 0.00 |
| 9 | +0.24·[Elliott phase cos] -0.65·[ADX trend strength when Ichimoku cloud distance > 0] -0.08·[Ichimoku cloud distance] +1.50·[(Elliott leg extension - Return 3d)] | 5.81 | 9% | +0.0% | 0.00 |
| 10 | -2.62·[(RSI - Elliott phase cos)] -5.16·[ADX trend strength] -5.10·[max(Distance from 1d mean, Donchian position)] -0.97·[Distance from 7d mean] | 5.49 | 12% | +1.3% | 4.44 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.0% return, Sharpe -0.03, max drawdown 1.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.94·Pairs / relative value +2.95·Momentum rotation -2.92·BTC lead-lag -2.69·Trend-following +2.68·DCA (buy the dip) | Past best | 4.84 | 9% | -0.9% | -3.44 |
| 2 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 3.03 | 6% | -0.4% | -0.62 |
| 3 | -8.19·Funding carry -7.59·BTC lead-lag -6.29·Cascade fade +5.00·DCA (buy the dip) +3.61·Momentum rotation | Past best | 2.23 | 6% | +0.0% | 0.00 |
| 4 | +4.04·DCA (buy the dip) -3.56·Breakout -2.58·Trend-following +2.33·Grid -1.85·Short-term reversal | Past best | 2.32 | 6% | +1.1% | 3.40 |
| 5 | -5.16·Pairs / relative value +3.80·DCA (buy the dip) -3.64·Trend-following -3.51·BTC lead-lag -2.49·Breakout | Past best | 3.84 | 12% | +0.1% | 0.22 |
| 6 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.88 | 3% | +0.0% | 0.00 |
| 7 | +19.95·Funding carry +5.57·Cascade fade +3.09·DCA (buy the dip) -2.01·Momentum rotation -1.73·Grid | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +20.69·Funding carry -5.27·Pairs / relative value +4.61·Cascade fade +2.73·DCA (buy the dip) +1.50·Grid | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +20.37·Funding carry +4.80·Cascade fade +4.38·DCA (buy the dip) -1.74·Moving-average trend +1.31·Grid | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +18.46·Funding carry +6.14·Cascade fade +5.46·DCA (buy the dip) -1.50·Moving-average trend +1.26·Grid | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +7.7% | +10.3% | +8.2% | +7.3% |
| HF 5m styles (all 5m) | +0.1% | +0.1% | +0.0% | -0.0% |

Species teams on the test window: neural +20.2%; formula +1.9%; style -0.0%.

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

500 genomes scored this batch. 2 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 114 |
| val drawdown | big losses in practice | 216 |
| exposure | barely trading | 197 |
| months won | one lucky month carrying the rest | 238 |
| up and down markets | only winning in one market direction | 119 |
| deflated Sharpe | best-of-many-tries luck | 491 |
| enough trades | too few bets to judge | 193 |
| t-stat | returns not clearly above zero | 263 |
| both coin groups | edge on only a few coins | 172 |
| early and late | edge in only one stretch of time | 217 |
| reality check | luck from trying thousands of genomes (White's reality check) | 488 |
| beats null | scores luck alone reaches on scrambled history | 102 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -5.44 (Sharpe 3.62). **The bar for real genomes: val score above -5.44.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 36.09 | 6.95 | 7.79 |
| formula | 25.12 | 22.98 | 8.78 |
| style | 15.12 | 0.00 | -1.54 |

## What works with what (ledger after 29 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+644.47); Fear & Greed 7d change + Long/short account ratio (+337.20); Long/short account ratio + Stablecoin supply 7d change (+172.14); DeFi TVL 7d change + Long/short account ratio (+123.73); Long/short account ratio + S&P 500 5d return (+86.51); Elliott leg vs prior same-dir + Long/short account ratio (+83.02).

Did not work: Distance from 1d mean + Ichimoku cloud distance (-71.48); Relative strength 7d + Return 1d (-52.91); MACD hist + Return 1d (-47.98); Fear & Greed 7d change + Funding rate (-46.10); Relative strength 1d + Return 1d (-43.33); Elliott phase sin + Return 1d (-38.96).

**Placebo check:** moon-phase inputs rank 55 and 77 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Options skew 25d, Coin news mentions 7d, Relative strength 1d, News: Fed & macro, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 6230 | 86.29 | -8.91 |
| 1 | 6180 | 70.68 | -18.71 |
| 2 | 2100 | 9.21 | 0.18 |
| 3 | 7160 | 11.03 | 0.55 |
| 4 | 4060 | 27.31 | 1.17 |
| 5 | 2680 | 22.74 | -3.00 |
| 6 | 1990 | 29.01 | -1.42 |
| 7 | 8810 | 12.22 | 1.09 |
| 8 | 2020 | 2.30 | -5.66 |
| 9 | 1870 | 11.44 | -2.53 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 161 genomes, 8.4 luck checks failed on average, 121 beat the null, 0 passed all, best val score 1.09; all signals: 199 genomes, 3.31 luck checks failed on average, 137 beat the null, 1 passed all, best val score 1.17.
