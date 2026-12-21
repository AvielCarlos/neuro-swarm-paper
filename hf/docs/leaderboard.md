# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.41.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.4% | 2.63 | 4.3% |
| Buy & hold, all 6 equal weight | -2.4% | -0.73 | 14.6% |
| Buy & hold, BTC | -4.8% | -1.63 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 6.57 | 5.39 | 7.76 | 0.54 | 1.7% | +0.8% | 2.15 | 1.6% | 25% | 0.09 | 9% |
| 2 | past best | formula | 6.51 | 6.46 | 6.57 | 0.67 | 0.1% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 3 | HF 5m 3 (formula) | formula | 5.96 | 6.59 | 5.32 | 0.68 | 1.8% | -0.4% | -0.79 | 2.8% | 22% | 0.15 | 15% |
| 4 | past best | formula | 6.49 | 5.25 | 7.72 | 0.52 | 0.3% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 5 | past best | formula | 6.30 | 5.10 | 7.51 | 0.51 | 0.7% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 6 | past best | formula | 6.11 | 4.96 | 7.27 | 0.49 | 1.5% | +1.1% | 3.80 | 1.5% | 16% | 0.07 | 7% |
| 7 | past best | formula | 5.81 | 3.92 | 7.70 | 0.37 | 2.6% | +2.8% | 5.34 | 2.2% | 31% | 0.13 | 13% |
| 8 | past best | formula | 6.36 | 4.89 | 7.84 | 0.48 | 1.2% | +0.0% | 0.00 | 0.0% | 12% | 0.00 | 0% |
| 9 | past best | formula | 6.01 | 4.55 | 7.48 | 0.44 | 2.5% | +0.0% | 0.00 | 0.0% | 12% | 0.00 | 0% |
| 10 | past best | formula | 6.09 | 4.66 | 7.53 | 0.45 | 2.4% | +0.0% | 0.00 | 0.0% | 12% | 0.00 | 0% |
| 11 | past best | neural | 10.60 | 9.31 | 11.88 | 0.41 | 11.9% | +7.8% | 2.72 | 15.0% | 78% | 0.16 | 167% |
| 12 | past best | formula | 5.19 | 5.18 | 5.19 | 0.52 | 2.3% | +2.2% | 3.59 | 2.7% | 9% | 0.15 | 15% |
| 13 | past best | formula | 6.27 | 4.12 | 8.42 | 0.39 | 2.1% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 14 | past best | formula | 5.67 | 4.45 | 6.89 | 0.43 | 3.0% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 15 | past best | formula | 5.93 | 4.08 | 7.78 | 0.39 | 2.3% | +0.0% | 0.00 | 0.0% | 19% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe 3.69, 86% positive. Correlation between validation score and test Sharpe: 0.67 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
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
| S&P 500 20d return | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.4% return, Sharpe 2.63, max drawdown 4.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -10.38·[Return 1d when Elliott phase sin > 0] -6.77·[Fibonacci level gap] -6.84·[Hour sin] -10.79·[Distance from 7d mean] | 6.57 | 25% | +0.8% | 2.15 |
| 2 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 6.51 | 16% | +0.0% | 0.00 |
| 3 | +1.49·[max(Elliott phase cos, Distance from 1d mean)] -3.00·[RSI when Ichimoku tenkan-kijun > 0] -5.26·[max(Elliott leg vs prior same-dir, Kaufman efficiency)] -5.64·[(Return 3d - Elliott leg vs prior same-dir)] | 5.96 | 22% | -0.4% | -0.79 |
| 4 | +0.42·[(MACD hist - ADX trend strength)] -0.20·[max(Regression slope 3d, Kaufman efficiency)] +0.12·[min(Hour sin, Distance from 7d mean)] -1.53·[Elliott leg vs prior same-dir] | 6.49 | 6% | +0.0% | 0.00 |
| 5 | +1.53·[min(Elliott phase cos, Relative strength 7d)] -8.26·[Return 1d] -1.40·[Volume surprise] -2.87·[min(Fibonacci level gap, Relative strength 7d)] | 6.30 | 16% | +0.0% | 0.00 |
| 6 | -2.62·[(RSI - Elliott phase cos)] -5.16·[ADX trend strength] -5.10·[max(Distance from 1d mean, Donchian position)] -0.97·[Distance from 7d mean] | 6.11 | 16% | +1.1% | 3.80 |
| 7 | -4.46·[Return 1d × MACD hist] -7.56·[Hour cos] -5.16·[Return 1d] -5.64·[max(Distance from 7d mean, Return 1d)] | 5.81 | 31% | +2.8% | 5.34 |
| 8 | +0.49·[(DI+ minus DI- - Ichimoku tenkan-kijun)] -7.91·[Return 1d when Relative strength 7d > 0] -1.01·[(Relative strength 7d - Elliott phase cos)] -3.52·[OBV trend] | 6.36 | 12% | +0.0% | 0.00 |
| 9 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 6.01 | 12% | +0.0% | 0.00 |
| 10 | -0.43·[MACD hist when MACD hist > 0] -7.25·[Return 1d when Kaufman efficiency > 0] -1.63·[Return 12h when RSI > 0] -2.07·[(OBV trend - RSI)] | 6.09 | 12% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.4% return, Sharpe -2.99, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 2.85 | 6% | -0.8% | -1.29 |
| 2 | -8.19·Funding carry -7.59·BTC lead-lag -6.29·Cascade fade +5.00·DCA (buy the dip) +3.61·Momentum rotation | Past best | 1.58 | 6% | +0.0% | 0.00 |
| 3 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.94 | 3% | +0.0% | 0.00 |
| 4 | -3.94·Pairs / relative value +2.95·Momentum rotation -2.92·BTC lead-lag -2.69·Trend-following +2.68·DCA (buy the dip) | Past best | 4.09 | 9% | -1.4% | -4.99 |
| 5 | +5.20·Funding carry -1.95·Moving-average trend +1.63·Cascade fade -1.58·DCA (buy the dip) -1.43·Momentum rotation | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +5.91·Funding carry +2.52·Cascade fade -2.51·Moving-average trend -1.58·DCA (buy the dip) +1.53·Trend-following | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +5.14·Funding carry -1.95·Moving-average trend -1.58·DCA (buy the dip) -1.30·Momentum rotation +1.29·Mean reversion | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +5.01·Funding carry -2.22·Momentum rotation -1.80·Moving-average trend +1.63·Cascade fade +1.21·Trend-following | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +6.05·Funding carry +2.69·Cascade fade -1.85·Moving-average trend -1.30·Short-term reversal -1.29·RSI reversion | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +5.67·Funding carry +1.63·Cascade fade +1.61·Trend-following -1.22·Moving-average trend -1.19·Momentum rotation | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +13.3% | +12.7% | +15.8% | +12.1% |
| HF 5m styles (all 5m) | +0.9% | +1.3% | +1.3% | +0.2% |

Species teams on the test window: neural +9.0%; formula +2.4%; style -0.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 22 | +0.22% | 1.13x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.89x |
| Long/short account ratio | low | 12 | +0.17% | 1.36x |
| News: Regulation | high | 18 | -0.15% | 1.02x |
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
| News: ETF & institutional | high | 23 | -0.04% | 0.84x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 1 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 115 |
| val drawdown | big losses in practice | 209 |
| exposure | barely trading | 198 |
| months won | one lucky month carrying the rest | 245 |
| up and down markets | only winning in one market direction | 143 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 148 |
| t-stat | returns not clearly above zero | 250 |
| both coin groups | edge on only a few coins | 188 |
| early and late | edge in only one stretch of time | 210 |
| reality check | luck from trying thousands of genomes (White's reality check) | 493 |
| beats null | scores luck alone reaches on scrambled history | 393 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -0.93 (Sharpe 5.61). **The bar for real genomes: val score above -0.93.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 35.80 | 19.50 | 7.22 |
| formula | 25.54 | 26.69 | 10.18 |
| style | 13.13 | 0.00 | 2.01 |

## What works with what (ledger after 33 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+344.60); Fear & Greed 7d change + Long/short account ratio (+176.02); Long/short account ratio + Stablecoin supply 7d change (+89.86); DeFi TVL 7d change + Long/short account ratio (+64.59); Long/short account ratio + S&P 500 5d return (+43.81); Elliott leg vs prior same-dir + Long/short account ratio (+43.34).

Did not work: Return 1d + Return 3d (-154.37); Donchian position + Hour sin (-151.30); Hour sin + Return 1d (-127.42); BTC 1d move + Return 1d (-96.49); Elliott phase sin + Hour sin (-80.76); BTC 1d move + Regression slope 3d (-72.60).

**Placebo check:** moon-phase inputs rank 61 and 79 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Coin news mentions 7d, Options skew 25d, News: Fed & macro, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 2630 | 76.05 | -10.28 |
| 1 | 2610 | 56.75 | -18.63 |
| 2 | 1270 | 9.12 | 0.21 |
| 3 | 5260 | 6.22 | 1.10 |
| 4 | 1220 | 29.74 | -2.71 |
| 5 | 2910 | 21.13 | -7.66 |
| 6 | 1990 | 28.33 | -1.01 |
| 7 | 5210 | 11.71 | 0.44 |
| 8 | 2250 | 23.26 | -1.35 |
| 9 | 1840 | 33.17 | -0.30 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 167 genomes, 8.78 luck checks failed on average, 13 beat the null, 0 passed all, best val score 1.1; all signals: 193 genomes, 3.89 luck checks failed on average, 12 beat the null, 0 passed all, best val score 0.21.
