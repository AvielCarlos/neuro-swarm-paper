# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.95.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +16.9% | 5.00 | 13.1% |
| Buy & hold, all 6 equal weight | -2.0% | -0.60 | 14.6% |
| Buy & hold, BTC | -5.0% | -1.76 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 11.02 | 11.42 | 10.63 | 1.00 | 14.0% | +9.7% | 2.88 | 14.7% | 81% | 0.26 | 200% |
| 2 | past best | neural | 12.11 | 12.25 | 11.96 | 1.00 | 11.5% | +6.0% | 2.15 | 15.4% | 78% | -0.01 | 178% |
| 3 | past best | neural | 11.42 | 11.98 | 10.86 | 1.00 | 13.8% | +26.7% | 6.66 | 11.9% | 75% | 0.12 | 199% |
| 4 | past best | neural | 11.66 | 11.40 | 11.91 | 1.00 | 10.8% | +8.8% | 3.03 | 15.0% | 81% | 0.08 | 168% |
| 5 | past best | neural | 11.23 | 11.38 | 11.08 | 1.00 | 13.6% | +32.3% | 7.75 | 13.5% | 81% | 0.11 | 199% |
| 6 | past best | neural | 11.49 | 11.04 | 11.93 | 1.00 | 11.6% | +10.6% | 3.43 | 15.3% | 78% | 0.36 | 181% |
| 7 | past best | neural | 10.67 | 10.98 | 10.35 | 1.00 | 13.6% | +20.6% | 5.35 | 14.9% | 78% | 0.11 | 199% |
| 8 | past best | neural | 10.98 | 11.28 | 10.67 | 1.00 | 13.7% | +13.0% | 3.96 | 18.3% | 81% | 0.16 | 185% |
| 9 | past best | neural | 12.00 | 12.44 | 11.56 | 1.00 | 11.8% | +3.3% | 1.42 | 17.1% | 78% | 0.38 | 178% |
| 10 | past best | neural | 11.50 | 12.11 | 10.90 | 1.00 | 11.9% | +20.6% | 5.57 | 16.2% | 78% | 0.31 | 188% |
| 11 | past best | neural | 10.75 | 10.04 | 11.46 | 0.99 | 13.5% | +15.3% | 4.18 | 15.0% | 72% | 0.10 | 199% |
| 12 | past best | neural | 11.22 | 11.55 | 10.88 | 1.00 | 12.4% | +12.0% | 3.67 | 12.4% | 78% | 0.37 | 189% |
| 13 | past best | neural | 10.81 | 10.48 | 11.14 | 0.99 | 13.7% | +16.0% | 4.38 | 12.8% | 81% | 0.18 | 200% |
| 14 | past best | neural | 10.10 | 9.74 | 10.45 | 0.99 | 12.8% | -1.2% | 0.17 | 19.1% | 81% | 0.10 | 194% |
| 15 | past best | neural | 11.38 | 11.64 | 11.12 | 1.00 | 11.3% | +14.7% | 4.34 | 15.1% | 78% | 0.16 | 188% |

Across all 140 hall-of-fame genomes: median test Sharpe 5.41, 99% positive. Correlation between validation score and test Sharpe: -0.40 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| BTC 1d move | 1.00 |
| MACD hist | 1.00 |
| Donchian position | 1.00 |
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

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.1% return, Sharpe 2.22, max drawdown 5.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 11.27 | 88% | +2.1% | 2.22 |
| 2 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 6.58 | 16% | +0.0% | 0.00 |
| 3 | +0.45·[(Weekday sin - ADX trend strength)] +0.55·[Donchian position when Kaufman efficiency > 0] +0.30·[Regression slope 14d] -2.29·[(Elliott leg vs prior same-dir - Fibonacci level gap)] | 5.64 | 6% | -0.1% | -2.27 |
| 4 | -10.23·[Regression projection 14d->3d × RSI] -10.75·[Relative strength 1d × Bollinger %B] -7.29·[Elliott leg vs prior same-dir] -8.51·[(BTC 1d move - Volatility regime)] | 4.99 | 9% | -1.7% | -6.60 |
| 5 | +0.47·[min(Regression slope 3d, Bollinger %B)] -0.26·[max(RSI, BTC 1d move)] +2.09·[min(Ichimoku cloud distance, Elliott leg vs prior same-dir)] +0.69·[Volatility regime when Relative strength 1d > 0] | 5.39 | 6% | +0.0% | 0.00 |
| 6 | -9.76·[RSI × Hour cos] -7.68·[Volume surprise when Weekday cos > 0] -1.75·[max(Distance from 7d mean, MACD hist)] +2.29·[Return 4h × Hour cos] | 4.76 | 12% | +0.0% | 0.00 |
| 7 | +0.87·[max(Fear & Greed level, Weekday cos)] -0.36·[Open interest 1d change] -0.54·[Spot ETF net flows 5d × Elliott leg vs prior same-dir] -0.22·[Wikipedia attention 7d change] | 4.99 | 6% | -1.7% | -3.97 |
| 8 | -0.17·[Return 1d when Donchian position > 0] +0.56·[DI+ minus DI-] +0.87·[Return 7d × Elliott leg vs prior same-dir] -1.84·[max(Relative strength 7d, Relative strength 7d)] | 4.83 | 9% | +0.0% | 0.00 |
| 9 | +0.52·[Nasdaq 5d return × Elliott phase sin] +0.19·[(Return 3d - ADX trend strength)] -1.06·[max(Wikipedia attention 7d change, US dollar 5d change)] | 4.51 | 16% | -0.0% | -0.45 |
| 10 | +5.63·[(Relative strength 7d - RSI)] -7.86·[DI+ minus DI-] -9.22·[max(Elliott leg vs prior same-dir, Fibonacci level gap)] -0.98·[Distance from 1d mean × BTC 1d move] | 5.15 | 9% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.2% return, Sharpe -1.65, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 2.46 | 6% | -1.0% | -1.62 |
| 2 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout | Past best | 0.73 | 3% | +0.0% | 0.00 |
| 3 | +40.92·Funding carry -24.18·Moving-average trend +11.99·Trend-following -11.73·Pairs / relative value -8.34·Cascade fade | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +40.69·Funding carry -23.90·Moving-average trend +12.75·Trend-following -12.51·Pairs / relative value -6.73·Cascade fade | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +40.99·Funding carry -23.83·Moving-average trend -13.56·Pairs / relative value +12.75·Trend-following -6.72·Cascade fade | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +2.96·Cascade fade +2.52·Funding carry -2.12·Momentum rotation -1.56·Trend-following +1.43·Pairs / relative value | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +3.20·Cascade fade +2.84·Funding carry -1.88·Momentum rotation -1.81·Trend-following +1.03·Pairs / relative value | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +3.06·Cascade fade +2.78·Funding carry -1.79·Momentum rotation -1.40·Trend-following +0.88·Pairs / relative value | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +2.85·Cascade fade +2.42·Funding carry -2.12·Momentum rotation -1.54·Trend-following +1.32·Pairs / relative value | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +2.96·Cascade fade +2.52·Funding carry -2.25·Momentum rotation +1.64·Pairs / relative value -1.62·Trend-following | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m formulas (all 15m) | +18.8% | +14.6% | +12.0% | +12.8% |

Species teams on the test window: neural +16.9%; formula +2.1%; style -0.2%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 23 | +0.20% | 1.15x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.89x |
| Long/short account ratio | low | 12 | +0.17% | 1.36x |
| News: Regulation | high | 18 | -0.16% | 1.05x |
| Long/short account ratio | high | 17 | -0.13% | 1.04x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.18x |
| Implied minus realised vol | low | 84 | -0.12% | 2.03x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.85x |
| News: ETF & institutional | high | 23 | -0.05% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.91x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.60x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |

## Luck filter (every check a genome must pass before it can go live)

300 genomes scored this batch. 131 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 50 |
| val drawdown | big losses in practice | 3 |
| exposure | barely trading | 159 |
| months won | one lucky month carrying the rest | 159 |
| up and down markets | only winning in one market direction | 75 |
| deflated Sharpe | best-of-many-tries luck | 159 |
| enough trades | too few bets to judge | 142 |
| t-stat | returns not clearly above zero | 155 |
| both coin groups | edge on only a few coins | 130 |
| early and late | edge in only one stretch of time | 148 |
| reality check | luck from trying thousands of genomes (White's reality check) | 167 |
| beats null | scores luck alone reaches on scrambled history | 43 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -4.25 (Sharpe 2.08). **The bar for real genomes: val score above -4.25.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 26.75 | - | 11.47 |
| formula | 20.22 | - | 9.86 |
| style | 8.75 | - | 0.00 |

## What works with what (ledger after 36 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+240.80); Fear & Greed 7d change + Long/short account ratio (+108.10); Long/short account ratio + Stablecoin supply 7d change (+55.18); DeFi TVL 7d change + Long/short account ratio (+39.66); Long/short account ratio + News: Adoption & partnerships (+33.94); Long/short account ratio + S&P 500 5d return (+26.90).

Did not work: BTC 1d move + Return 1d (-151.05); Donchian position + Hour sin (-134.82); Hour cos + Return 3d (-122.69); Return 1d + Return 3d (-116.40); Hour sin + Return 1d (-115.41); Hour cos + Return 1d (-108.87).

**Placebo check:** moon-phase inputs rank 55 and 77 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Options skew 25d, Coin news mentions 7d, Relative strength 1d, News: Fed & macro, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 15 | 9550 | 7.71 | -0.14 |
| 16 | 3180 | 28.82 | 3.22 |
| 17 | 9640 | 6.07 | 0.38 |
| 18 | 2780 | 19.67 | -4.18 |
| 19 | 3990 | 39.52 | 2.03 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 81 genomes, 8.58 luck checks failed on average, 39 beat the null, 0 passed all, best val score 0.28; all signals: 79 genomes, 0.09 luck checks failed on average, 79 beat the null, 72 passed all, best val score 2.87.
