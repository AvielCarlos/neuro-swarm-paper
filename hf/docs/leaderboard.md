# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.47.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.1% | 3.84 | 10.6% |
| Buy & hold, all 6 equal weight | -3.0% | -1.05 | 14.6% |
| Buy & hold, BTC | -5.3% | -1.90 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 11.02 | 11.09 | 10.94 | 0.97 | 2.3% | +2.5% | 3.23 | 3.7% | 84% | -0.33 | 35% |
| 2 | past best | neural | 10.60 | 10.04 | 11.17 | 0.72 | 11.7% | +10.4% | 3.54 | 15.0% | 66% | 0.04 | 168% |
| 3 | past best | neural | 11.14 | 11.08 | 11.19 | 0.81 | 13.1% | +7.0% | 2.39 | 15.4% | 69% | -0.02 | 178% |
| 4 | past best | neural | 8.52 | 8.91 | 8.14 | 0.60 | 10.9% | +11.1% | 3.67 | 11.7% | 53% | 0.12 | 173% |
| 5 | past best | neural | 9.67 | 9.90 | 9.45 | 0.71 | 12.1% | +14.7% | 4.64 | 12.2% | 59% | 0.16 | 177% |
| 6 | HF 5m styles 9 (crossbred) | neural | 10.42 | 10.54 | 10.30 | 0.77 | 16.3% | +37.4% | 8.66 | 13.5% | 72% | 0.04 | 198% |
| 7 | HF 5m styles 9 (crossbred) | neural | 10.50 | 10.69 | 10.31 | 0.78 | 14.2% | +30.9% | 7.44 | 11.9% | 66% | 0.06 | 199% |
| 8 | past best | neural | 10.68 | 10.44 | 10.93 | 0.76 | 13.6% | +13.5% | 4.18 | 15.3% | 62% | 0.31 | 181% |
| 9 | past best | neural | 9.02 | 9.04 | 9.00 | 0.61 | 11.3% | +22.9% | 6.88 | 11.1% | 66% | 0.17 | 169% |
| 10 | past best | neural | 10.06 | 10.10 | 10.01 | 0.73 | 13.7% | +15.3% | 4.52 | 18.3% | 69% | 0.15 | 185% |
| 11 | HF 5m 2 (chop) | neural | 9.48 | 9.78 | 9.19 | 0.69 | 13.0% | +7.6% | 2.62 | 15.6% | 69% | 0.27 | 179% |
| 12 | past best | neural | 10.29 | 9.39 | 11.20 | 0.65 | 11.9% | +7.1% | 2.50 | 15.0% | 66% | 0.05 | 174% |
| 13 | HF 5m styles 9 (crossbred) | neural | 11.16 | 11.29 | 11.03 | 0.83 | 13.7% | +4.1% | 1.64 | 17.1% | 62% | 0.33 | 179% |
| 14 | past best | formula | 6.83 | 6.80 | 6.85 | 0.74 | 0.1% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 15 | past best | neural | 10.51 | 10.61 | 10.41 | 0.77 | 15.6% | +9.1% | 2.80 | 17.7% | 66% | 0.05 | 200% |

Across all 300 hall-of-fame genomes: median test Sharpe 3.88, 92% positive. Correlation between validation score and test Sharpe: 0.40 (near zero means validation skill did not carry forward).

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
| Funding 7d avg | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |
| Spot ETF net flows 5d | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Elliott leg extension | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.5% return, Sharpe 3.23, max drawdown 3.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 11.02 | 84% | +2.5% | 3.23 |
| 2 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 6.83 | 16% | +0.0% | 0.00 |
| 3 | +1.49·[max(Elliott phase cos, Distance from 1d mean)] -3.00·[RSI when Ichimoku tenkan-kijun > 0] -5.26·[max(Elliott leg vs prior same-dir, Kaufman efficiency)] -5.64·[(Return 3d - Elliott leg vs prior same-dir)] | 5.58 | 25% | -0.5% | -0.96 |
| 4 | +0.49·[(DI+ minus DI- - Ichimoku tenkan-kijun)] -7.91·[Return 1d when Relative strength 7d > 0] -1.01·[(Relative strength 7d - Elliott phase cos)] -3.52·[OBV trend] | 5.65 | 12% | +0.0% | 0.00 |
| 5 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 5.38 | 12% | +0.0% | 0.00 |
| 6 | -1.78·[Volume surprise when Return 1h > 0] -0.65·[(ADX trend strength - Return 12h)] -6.90·[Return 1d] -4.82·[Distance from 7d mean] | 5.73 | 19% | +0.0% | 0.00 |
| 7 | -1.81·[max(Distance from 7d mean, Return 1h)] -0.90·[(Return 7d - Elliott leg vs prior same-dir)] -2.07·[Return 3d × Donchian position] -6.67·[max(Return 1d, ADX trend strength)] | 5.34 | 16% | +0.0% | 0.00 |
| 8 | +0.25·[min(BTC 1d move, Hour cos)] -9.74·[Return 1d when Daily pivot distance > 0] +0.31·[(Distance from 7d mean - BTC 1d move)] +1.96·[Elliott phase cos × Return 1d] | 5.37 | 16% | +0.0% | 0.00 |
| 9 | -0.43·[MACD hist when MACD hist > 0] -7.25·[Return 1d when Kaufman efficiency > 0] -1.63·[Return 12h when RSI > 0] -2.07·[(OBV trend - RSI)] | 5.23 | 12% | +0.0% | 0.00 |
| 10 | +0.45·[(Weekday sin - ADX trend strength)] +0.55·[Donchian position when Kaufman efficiency > 0] +0.30·[Regression slope 14d] -2.29·[(Elliott leg vs prior same-dir - Fibonacci level gap)] | 5.65 | 6% | -0.1% | -2.27 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.2% return, Sharpe -1.49, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 3.42 | 6% | -0.9% | -1.46 |
| 2 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout | Past best | 0.84 | 3% | +0.0% | 0.00 |
| 3 | +40.92·Funding carry -24.18·Moving-average trend +11.99·Trend-following -11.73·Pairs / relative value -8.34·Cascade fade | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +40.69·Funding carry -23.90·Moving-average trend +12.75·Trend-following -12.51·Pairs / relative value -6.73·Cascade fade | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +40.99·Funding carry -23.83·Moving-average trend -13.56·Pairs / relative value +12.75·Trend-following -6.72·Cascade fade | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +2.96·Cascade fade +2.52·Funding carry -2.12·Momentum rotation -1.56·Trend-following +1.43·Pairs / relative value | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +3.20·Cascade fade +2.84·Funding carry -1.88·Momentum rotation -1.81·Trend-following +1.03·Pairs / relative value | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +3.06·Cascade fade +2.78·Funding carry -1.79·Momentum rotation -1.40·Trend-following +0.88·Pairs / relative value | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +2.85·Cascade fade +2.42·Funding carry -2.12·Momentum rotation -1.54·Trend-following +1.32·Pairs / relative value | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +2.96·Cascade fade +2.52·Funding carry -2.25·Momentum rotation +1.64·Pairs / relative value -1.62·Trend-following | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +14.1% | +17.4% | +12.1% | +9.1% |
| HF 5m styles (all 5m) | +24.1% | +28.7% | +26.2% | +16.5% |

Species teams on the test window: neural +10.6%; formula +2.5%; style -0.2%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 23 | +0.20% | 1.15x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.89x |
| Long/short account ratio | low | 12 | +0.17% | 1.36x |
| News: Regulation | high | 18 | -0.17% | 1.04x |
| Long/short account ratio | high | 17 | -0.13% | 1.04x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.18x |
| Implied minus realised vol | low | 83 | -0.11% | 2.03x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.85x |
| News: ETF & institutional | high | 23 | -0.06% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.91x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.60x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 5 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 81 |
| val drawdown | big losses in practice | 116 |
| exposure | barely trading | 198 |
| months won | one lucky month carrying the rest | 281 |
| up and down markets | only winning in one market direction | 104 |
| deflated Sharpe | best-of-many-tries luck | 490 |
| enough trades | too few bets to judge | 151 |
| t-stat | returns not clearly above zero | 263 |
| both coin groups | edge on only a few coins | 149 |
| early and late | edge in only one stretch of time | 202 |
| reality check | luck from trying thousands of genomes (White's reality check) | 439 |
| beats null | scores luck alone reaches on scrambled history | 396 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -0.75 (Sharpe 4.79). **The bar for real genomes: val score above -0.75.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 34.67 | - | 10.14 |
| formula | 22.31 | - | 9.84 |
| style | 17.25 | - | 0.00 |

## What works with what (ledger after 35 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+269.84); Fear & Greed 7d change + Long/short account ratio (+127.17); Long/short account ratio + Stablecoin supply 7d change (+64.92); DeFi TVL 7d change + Long/short account ratio (+46.66); Long/short account ratio + S&P 500 5d return (+31.65); Long/short account ratio + News: Adoption & partnerships (+31.36).

Did not work: Return 1d + Return 3d (-135.94); Hour sin + Return 1d (-134.49); Donchian position + Hour sin (-132.08); Hour cos + Return 3d (-109.09); MACD hist + Return 1d (-95.02); Hour cos + Return 12h (-87.18).

**Placebo check:** moon-phase inputs rank 55 and 65 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Weekday cos, Coin news mentions 7d, Options skew 25d, News: Fed & macro, Relative strength 1d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 2060 | 50.78 | -4.88 |
| 1 | 2660 | 31.45 | -15.22 |
| 2 | 1280 | 5.10 | 1.72 |
| 3 | 5130 | 4.74 | -0.40 |
| 4 | 1230 | 33.65 | 0.71 |
| 5 | 5430 | 17.72 | -3.00 |
| 6 | 3320 | 16.18 | 0.70 |
| 7 | 9150 | -2.90 | -0.22 |
| 8 | 4700 | 24.08 | -0.78 |
| 9 | 4280 | 22.86 | 1.99 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 157 genomes, 8.05 luck checks failed on average, 9 beat the null, 0 passed all, best val score -0.4; all signals: 203 genomes, 3.13 luck checks failed on average, 45 beat the null, 1 passed all, best val score 1.99.
