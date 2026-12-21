# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.31.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +11.8% | 4.50 | 10.2% |
| Buy & hold, all 6 equal weight | -2.4% | -0.75 | 14.6% |
| Buy & hold, BTC | -5.9% | -2.18 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 4 (crossbred) | neural | 12.72 | 12.42 | 13.02 | 0.80 | 13.9% | +25.5% | 6.62 | 15.8% | 94% | 0.25 | 198% |
| 2 | past best | neural | 12.63 | 12.56 | 12.71 | 0.81 | 10.6% | +10.5% | 3.57 | 15.0% | 81% | 0.04 | 169% |
| 3 | past best | neural | 13.60 | 13.47 | 13.72 | 0.88 | 10.6% | +6.7% | 2.32 | 15.4% | 81% | -0.00 | 179% |
| 4 | past best | neural | 12.43 | 12.65 | 12.22 | 0.82 | 14.0% | +10.2% | 3.00 | 14.7% | 91% | 0.23 | 199% |
| 5 | past best | neural | 12.74 | 13.22 | 12.26 | 0.86 | 13.8% | +26.9% | 6.67 | 11.9% | 88% | 0.11 | 199% |
| 6 | HF 5m 4 (crossbred) | neural | 12.20 | 12.02 | 12.38 | 0.76 | 14.7% | +17.3% | 4.70 | 14.1% | 91% | 0.24 | 200% |
| 7 | past best | neural | 12.61 | 12.20 | 13.01 | 0.78 | 11.5% | +12.2% | 3.85 | 15.3% | 84% | 0.35 | 182% |
| 8 | past best | formula | 12.26 | 11.87 | 12.65 | 0.99 | 2.6% | +2.6% | 2.76 | 4.7% | 75% | -0.42 | 43% |
| 9 | past best | neural | 12.65 | 12.86 | 12.44 | 0.83 | 12.4% | +12.6% | 3.85 | 12.4% | 81% | 0.34 | 189% |
| 10 | past best | neural | 12.15 | 12.12 | 12.19 | 0.77 | 13.2% | +22.9% | 6.10 | 11.9% | 88% | 0.38 | 194% |
| 11 | HF 5m 4 (crossbred) | neural | 11.54 | 11.19 | 11.89 | 0.68 | 13.9% | +35.4% | 8.44 | 11.2% | 81% | 0.30 | 201% |
| 12 | past best | neural | 12.36 | 12.78 | 11.95 | 0.83 | 13.7% | +14.9% | 4.43 | 18.3% | 88% | 0.16 | 185% |
| 13 | past best | neural | 13.21 | 13.72 | 12.69 | 0.89 | 9.8% | +2.9% | 1.29 | 17.1% | 75% | 0.37 | 180% |
| 14 | past best | neural | 12.84 | 13.30 | 12.37 | 0.86 | 13.7% | +19.7% | 5.19 | 14.5% | 84% | 0.33 | 200% |
| 15 | past best | neural | 12.44 | 12.75 | 12.13 | 0.83 | 13.8% | +19.3% | 5.37 | 14.1% | 81% | 0.16 | 191% |

Across all 300 hall-of-fame genomes: median test Sharpe 4.85, 93% positive. Correlation between validation score and test Sharpe: 0.49 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| BTC 1d move | 1.00 |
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
| Stablecoin supply 7d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.6% return, Sharpe 2.76, max drawdown 4.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 12.26 | 75% | +2.6% | 2.76 |
| 2 | +0.87·[max(Fear & Greed level, Weekday cos)] -0.36·[Open interest 1d change] -0.54·[Spot ETF net flows 5d × Elliott leg vs prior same-dir] -0.22·[Wikipedia attention 7d change] | 6.28 | 6% | -1.4% | -3.09 |
| 3 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 6.15 | 16% | +0.0% | 0.00 |
| 4 | -3.16·[(Regression slope 3d - Elliott phase cos)] -1.68·[max(Return 3d, Return 1d)] -11.59·[(Return 1d - Elliott phase cos)] -6.58·[min(Hour cos, Kaufman efficiency)] | 6.32 | 38% | +2.3% | 5.37 |
| 5 | -1.55·[DeFi TVL 7d change × Wikipedia attention 7d change] -1.04·[min(Spot ETF net flows 5d, Daily pivot distance)] -1.89·[(Long/short account ratio - Fear & Greed level)] | 8.66 | 75% | +7.2% | 4.13 |
| 6 | +0.45·[(Weekday sin - ADX trend strength)] +0.55·[Donchian position when Kaufman efficiency > 0] +0.30·[Regression slope 14d] -2.29·[(Elliott leg vs prior same-dir - Fibonacci level gap)] | 5.66 | 6% | -0.1% | -2.72 |
| 7 | -9.76·[RSI × Hour cos] -7.68·[Volume surprise when Weekday cos > 0] -1.75·[max(Distance from 7d mean, MACD hist)] +2.29·[Return 4h × Hour cos] | 5.01 | 12% | +0.0% | 0.00 |
| 8 | +0.47·[min(Regression slope 3d, Bollinger %B)] -0.26·[max(RSI, BTC 1d move)] +2.09·[min(Ichimoku cloud distance, Elliott leg vs prior same-dir)] +0.69·[Volatility regime when Relative strength 1d > 0] | 5.37 | 6% | +0.0% | 0.00 |
| 9 | -0.13·[Hour sin] -5.54·[(Kaufman efficiency - Elliott leg vs prior same-dir)] -6.27·[Return 1d] -5.44·[(BTC 1d move - Donchian position)] | 5.16 | 16% | +0.4% | 4.94 |
| 10 | +1.69·[Donchian position] -1.48·[Distance from 7d mean when Volatility regime > 0] -1.87·[(Fibonacci level gap - ADX trend strength)] -2.44·[Return 1d when Weekday cos > 0] | 4.60 | 9% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.2% return, Sharpe -1.79, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 2.14 | 6% | -1.1% | -1.76 |
| 2 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout | Past best | 0.88 | 3% | +0.0% | 0.00 |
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
| HF 5m (all 5m) | +26.1% | +28.2% | +26.0% | +22.1% |
| HF 5m styles (all 5m) | +21.7% | +31.1% | +31.9% | +25.8% |

Species teams on the test window: neural +13.8%; formula +2.6%; style -0.2%.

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
| Implied minus realised vol | low | 84 | -0.12% | 2.02x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.85x |
| News: ETF & institutional | high | 23 | -0.05% | 0.87x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.91x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.60x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 57 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 118 |
| val drawdown | big losses in practice | 12 |
| exposure | barely trading | 170 |
| months won | one lucky month carrying the rest | 238 |
| up and down markets | only winning in one market direction | 126 |
| deflated Sharpe | best-of-many-tries luck | 428 |
| enough trades | too few bets to judge | 152 |
| t-stat | returns not clearly above zero | 234 |
| both coin groups | edge on only a few coins | 158 |
| early and late | edge in only one stretch of time | 191 |
| reality check | luck from trying thousands of genomes (White's reality check) | 239 |
| beats null | scores luck alone reaches on scrambled history | 228 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -1.18 (Sharpe 3.91). **The bar for real genomes: val score above -1.18.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 28.72 | 18.75 | 12.16 |
| formula | 20.91 | 25.80 | 10.22 |
| style | 10.28 | 0.00 | 0.00 |

## What works with what (ledger after 37 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+217.20); Fear & Greed 7d change + Long/short account ratio (+91.88); Long/short account ratio + Stablecoin supply 7d change (+46.91); Long/short account ratio + News: Adoption & partnerships (+36.21); DeFi TVL 7d change + Long/short account ratio (+33.72); Long/short account ratio + S&P 500 5d return (+22.87).

Did not work: Hour sin + Ichimoku tenkan-kijun (-167.62); BTC 1d move + Return 1d (-144.87); Hour cos + Return 3d (-121.13); Donchian position + Hour sin (-114.59); Hour sin + Return 3d (-109.85); BTC 1d move + Elliott leg vs prior same-dir (-109.71).

**Placebo check:** moon-phase inputs rank 58 and 78 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Options skew 25d, Coin news mentions 7d, News: Fed & macro, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 4160 | 55.20 | -4.22 |
| 1 | 4170 | 39.23 | -14.71 |
| 2 | 2730 | 4.48 | 5.79 |
| 3 | 7060 | 0.80 | 0.50 |
| 4 | 4360 | 25.88 | 7.30 |
| 5 | 5340 | 1.19 | -9.78 |
| 6 | 3360 | 24.46 | 4.17 |
| 7 | 9200 | 4.52 | -0.17 |
| 8 | 4710 | 24.36 | -1.18 |
| 9 | 4410 | 26.27 | 5.73 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 142 genomes, 8.2 luck checks failed on average, 19 beat the null, 0 passed all, best val score -0.17; all signals: 218 genomes, 1.67 luck checks failed on average, 161 beat the null, 31 passed all, best val score 7.3.
