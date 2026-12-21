# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.31.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.8% | 2.18 | 7.2% |
| Buy & hold, all 6 equal weight | -0.3% | 0.17 | 14.6% |
| Buy & hold, BTC | -1.8% | -0.38 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 11.38 | 10.49 | 12.27 | 0.56 | 11.5% | +9.3% | 3.13 | 14.3% | 75% | 0.07 | 175% |
| 2 | past best | neural | 10.88 | 10.25 | 11.51 | 0.53 | 11.9% | +5.4% | 2.01 | 16.4% | 75% | 0.36 | 177% |
| 3 | past best | neural | 11.18 | 10.68 | 11.68 | 0.58 | 13.4% | +17.4% | 5.08 | 14.7% | 72% | 0.07 | 182% |
| 4 | past best | neural | 10.02 | 6.84 | 13.20 | 0.18 | 11.6% | +2.8% | 1.26 | 11.1% | 72% | 0.34 | 179% |
| 5 | past best | neural | 10.08 | 8.63 | 11.54 | 0.34 | 11.6% | +0.7% | 0.65 | 13.8% | 75% | 0.20 | 176% |
| 6 | HF 5m 4 (crossbred) | neural | 10.99 | 9.75 | 12.23 | 0.47 | 11.7% | +2.5% | 1.17 | 15.4% | 81% | -0.01 | 177% |
| 7 | HF 5m styles 9 (crossbred) | neural | 9.51 | 9.07 | 9.95 | 0.39 | 14.9% | +3.5% | 1.37 | 15.0% | 75% | 0.44 | 201% |
| 8 | past best | neural | 10.59 | 8.23 | 12.94 | 0.30 | 11.2% | +15.6% | 4.82 | 12.5% | 69% | 0.32 | 174% |
| 9 | past best | neural | 11.55 | 10.52 | 12.59 | 0.56 | 15.0% | +5.2% | 1.84 | 17.7% | 78% | 0.06 | 201% |
| 10 | HF 5m 4 (crossbred) | neural | 10.43 | 10.47 | 10.39 | 0.56 | 10.6% | +29.6% | 8.17 | 12.0% | 75% | 0.00 | 176% |
| 11 | past best | neural | 10.61 | 9.77 | 11.45 | 0.47 | 13.4% | -12.3% | -4.56 | 20.1% | 72% | 0.19 | 106% |
| 12 | past best | neural | 10.58 | 10.25 | 10.91 | 0.53 | 13.6% | +21.0% | 5.81 | 17.2% | 72% | 0.28 | 185% |
| 13 | past best | neural | 10.28 | 9.68 | 10.88 | 0.47 | 12.4% | +14.3% | 4.34 | 13.3% | 72% | 0.11 | 179% |
| 14 | past best | neural | 9.30 | 7.85 | 10.74 | 0.26 | 9.1% | -4.6% | -1.05 | 13.7% | 72% | 0.24 | 167% |
| 15 | past best | neural | 10.18 | 8.58 | 11.78 | 0.34 | 13.6% | +0.7% | 0.66 | 16.7% | 78% | 0.07 | 187% |

Across all 300 hall-of-fame genomes: median test Sharpe 2.31, 76% positive. Correlation between validation score and test Sharpe: 0.52 (near zero means validation skill did not carry forward).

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
| Funding 7d avg | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Donchian position | 1.00 |
| Regression slope 14d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.8% return, Sharpe 2.18, max drawdown 7.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.42·[(MACD hist - ADX trend strength)] -0.20·[max(Regression slope 3d, Kaufman efficiency)] +0.12·[min(Hour sin, Distance from 7d mean)] -1.53·[Elliott leg vs prior same-dir] | 7.06 | 6% | +0.0% | 0.00 |
| 2 | -3.40·[Weekday cos] -3.30·[max(Return 1d, Elliott phase cos)] -3.65·[max(ADX trend strength, Return 3d)] -2.35·[BTC 1d move] | 5.52 | 12% | +0.0% | 0.00 |
| 3 | +0.45·[(Weekday sin - ADX trend strength)] +0.55·[Donchian position when Kaufman efficiency > 0] +0.30·[Regression slope 14d] -2.29·[(Elliott leg vs prior same-dir - Fibonacci level gap)] | 5.92 | 6% | -0.1% | -2.27 |
| 4 | -0.33·[(DI+ minus DI- - Relative strength 7d)] +3.16·[Fibonacci level gap × Elliott leg vs prior same-dir] -0.84·[Donchian position when RSI > 0] -0.59·[max(RSI, Regression projection 14d->3d)] | 5.82 | 12% | +0.0% | 0.00 |
| 5 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 5.60 | 12% | +0.0% | 0.00 |
| 6 | -3.90·[(Return 1d - Regression projection 14d->3d)] -1.84·[min(Return 12h, Donchian position)] -2.50·[min(Return 12h, Return 7d)] +1.91·[Return 1h × DI+ minus DI-] | 5.72 | 16% | +0.9% | 3.75 |
| 7 | +0.47·[min(Regression slope 3d, Bollinger %B)] -0.26·[max(RSI, BTC 1d move)] +2.09·[min(Ichimoku cloud distance, Elliott leg vs prior same-dir)] +0.69·[Volatility regime when Relative strength 1d > 0] | 5.80 | 6% | +0.2% | 4.05 |
| 8 | -3.34·[min(Distance from 1d mean, Fibonacci level gap)] -2.16·[min(Donchian position, Relative strength 1d)] -5.36·[(Return 1d - Regression slope 14d)] -3.24·[RSI × Distance from 7d mean] | 5.35 | 12% | +2.1% | 4.94 |
| 9 | -4.39·[Relative strength 1d] -1.32·[min(Hour cos, RSI)] -6.27·[(Return 4h - Elliott phase cos)] -1.97·[Distance from 7d mean × Return 4h] | 5.46 | 9% | +1.6% | 4.46 |
| 10 | -0.38·[Return 1d] -1.71·[Ichimoku tenkan-kijun] -7.69·[Return 1d when Regression projection 3d->1d > 0] -1.92·[(Donchian position - Elliott leg vs prior same-dir)] | 5.60 | 9% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.4% return, Sharpe -1.02, max drawdown 2.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.94·Pairs / relative value +2.95·Momentum rotation -2.92·BTC lead-lag -2.69·Trend-following +2.68·DCA (buy the dip) | HF 5m styles | 5.03 | 9% | -0.9% | -3.28 |
| 2 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | HF 5m styles | 3.82 | 9% | -0.3% | -0.47 |
| 3 | -6.70·BTC lead-lag -6.51·Funding carry +5.10·DCA (buy the dip) +4.58·Momentum rotation -3.62·Cascade fade | HF 5m styles | 3.69 | 6% | -1.1% | -1.31 |
| 4 | -5.16·Pairs / relative value +3.80·DCA (buy the dip) -3.64·Trend-following -3.51·BTC lead-lag -2.49·Breakout | HF 5m styles | 4.27 | 12% | +0.1% | 0.27 |
| 5 | -8.19·Funding carry -7.59·BTC lead-lag -6.29·Cascade fade +5.00·DCA (buy the dip) +3.61·Momentum rotation | HF 5m styles | 3.17 | 6% | +0.0% | 0.00 |
| 6 | -4.87·BTC lead-lag +3.07·Momentum rotation -2.85·Trend-following +2.85·DCA (buy the dip) -2.82·Pairs / relative value | HF 5m styles | 3.61 | 22% | +0.0% | 0.12 |
| 7 | -7.94·BTC lead-lag -5.87·Funding carry +5.75·DCA (buy the dip) +3.91·Momentum rotation -2.86·Cascade fade | HF 5m styles | 3.01 | 6% | +0.0% | 0.00 |
| 8 | +4.04·DCA (buy the dip) -3.56·Breakout -2.58·Trend-following +2.33·Grid -1.85·Short-term reversal | HF 5m styles | 1.99 | 6% | +1.2% | 3.68 |
| 9 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.82 | 3% | +0.0% | 0.00 |
| 10 | +4.39·DCA (buy the dip) -3.00·Funding carry -1.99·Mean reversion -0.97·Momentum rotation +0.96·Trend-following | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +14.0% | +13.9% | +6.5% | +5.2% |
| HF 5m styles (all 5m) | +6.7% | +6.4% | +1.1% | -2.6% |

Species teams on the test window: neural +7.6%; formula +2.8%; style -0.4%.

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
| News: Regulation | low | 17 | +0.08% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.60x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |
| News: ETF & institutional | low | 15 | +0.03% | 1.18x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 5 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 102 |
| val drawdown | big losses in practice | 211 |
| exposure | barely trading | 193 |
| months won | one lucky month carrying the rest | 234 |
| up and down markets | only winning in one market direction | 108 |
| deflated Sharpe | best-of-many-tries luck | 494 |
| enough trades | too few bets to judge | 187 |
| t-stat | returns not clearly above zero | 256 |
| both coin groups | edge on only a few coins | 155 |
| early and late | edge in only one stretch of time | 218 |
| reality check | luck from trying thousands of genomes (White's reality check) | 354 |
| beats null | scores luck alone reaches on scrambled history | 95 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.37 (Sharpe 1.75). **The bar for real genomes: val score above -3.37.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 5.61 | 10.49 |
| formula | - | 25.05 | 9.17 |
| style | - | 0.00 | 3.91 |

## What works with what (ledger after 27 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+893.13); Fear & Greed 7d change + Long/short account ratio (+466.71); Long/short account ratio + Stablecoin supply 7d change (+246.85); DeFi TVL 7d change + Long/short account ratio (+171.25); Long/short account ratio + S&P 500 5d return (+119.74); Elliott leg vs prior same-dir + Long/short account ratio (+114.91).

Did not work: Fear & Greed 7d change + Funding rate (-63.81); MACD hist + Return 1d (-62.68); Kaufman efficiency + Return 1d (-52.83); Relative strength 1d + Return 1d (-51.62); Hour cos + Return 1d (-45.90); Fibonacci level gap + Return 1d (-41.38).

**Placebo check:** moon-phase inputs rank 56 and 78 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Regression slope 3d, Return 12h, Coin news mentions 7d, Relative strength 1d, News: Fed & macro.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 5710 | 45.31 | -5.19 |
| 1 | 7740 | 82.12 | -23.12 |
| 2 | 2800 | -12.07 | 1.46 |
| 3 | 9010 | 11.62 | 0.44 |
| 4 | 5130 | 10.60 | 2.18 |
| 5 | 2290 | 10.20 | 0.10 |
| 6 | 1740 | 10.65 | -0.43 |
| 7 | 7350 | 10.16 | 0.59 |
| 8 | 1720 | 18.44 | -3.37 |
| 9 | 1550 | 22.47 | 2.16 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 157 genomes, 8.22 luck checks failed on average, 110 beat the null, 0 passed all, best val score 0.59; all signals: 203 genomes, 2.8 luck checks failed on average, 155 beat the null, 1 passed all, best val score 2.18.
