# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.17.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +16.0% | 4.84 | 12.7% |
| Buy & hold, all 6 equal weight | -2.6% | -0.85 | 14.6% |
| Buy & hold, BTC | -6.0% | -2.20 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 12.39 | 12.22 | 12.55 | 0.75 | 13.9% | +26.4% | 6.82 | 15.8% | 97% | 0.23 | 198% |
| 2 | past best | neural | 12.19 | 12.21 | 12.16 | 0.76 | 10.6% | +10.3% | 3.50 | 15.0% | 84% | 0.03 | 168% |
| 3 | past best | neural | 12.03 | 11.96 | 12.10 | 0.73 | 14.7% | +19.7% | 5.24 | 14.1% | 97% | 0.22 | 200% |
| 4 | past best | neural | 11.61 | 11.15 | 12.08 | 0.64 | 13.7% | +21.1% | 5.50 | 15.0% | 84% | 0.24 | 199% |
| 5 | past best | neural | 12.76 | 13.35 | 12.18 | 0.85 | 10.2% | +15.3% | 4.61 | 12.5% | 88% | 0.12 | 182% |
| 6 | past best | neural | 12.09 | 12.29 | 11.88 | 0.76 | 14.0% | +10.6% | 3.12 | 14.7% | 97% | 0.22 | 199% |
| 7 | past best | neural | 12.42 | 12.95 | 11.89 | 0.82 | 13.8% | +28.6% | 7.03 | 11.9% | 97% | 0.09 | 199% |
| 8 | past best | neural | 12.96 | 13.23 | 12.69 | 0.84 | 10.6% | +7.5% | 2.53 | 15.4% | 88% | -0.01 | 179% |
| 9 | past best | neural | 12.20 | 12.23 | 12.18 | 0.75 | 13.6% | +36.1% | 8.48 | 13.5% | 94% | 0.07 | 198% |
| 10 | past best | neural | 11.23 | 12.59 | 9.86 | 0.78 | 14.8% | +24.0% | 6.07 | 16.4% | 91% | 0.09 | 199% |
| 11 | past best | neural | 12.64 | 13.39 | 11.88 | 0.85 | 13.7% | +21.6% | 5.64 | 14.5% | 91% | 0.30 | 200% |
| 12 | past best | neural | 12.24 | 12.28 | 12.19 | 0.76 | 11.6% | +11.6% | 3.68 | 15.3% | 84% | 0.34 | 181% |
| 13 | past best | neural | 12.78 | 13.24 | 12.33 | 0.84 | 9.8% | +5.6% | 2.09 | 17.1% | 88% | 0.33 | 179% |
| 14 | past best | neural | 11.68 | 11.87 | 11.49 | 0.72 | 13.2% | +23.1% | 6.12 | 11.9% | 94% | 0.37 | 194% |
| 15 | HF 15m 12 (chop) | neural | 11.50 | 11.76 | 11.24 | 0.71 | 14.1% | +14.1% | 3.87 | 13.5% | 88% | 0.17 | 201% |

Across all 299 hall-of-fame genomes: median test Sharpe 5.47, 93% positive. Correlation between validation score and test Sharpe: 0.59 (near zero means validation skill did not carry forward).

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

Top-5 formula team on the test window: +2.4% return, Sharpe 2.93, max drawdown 4.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 10.89 | 81% | +2.4% | 2.93 |
| 2 | +1.41·[Donchian position × BTC 1d move] -0.20·[Return 7d × Volatility of volatility] -0.61·[min(MACD hist, Return 3d)] +1.92·[min(Regression slope 3d, Regression projection 3d->1d)] | 6.77 | 16% | +0.1% | 2.08 |
| 3 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 5.07 | 9% | +0.0% | 0.00 |
| 4 | +0.87·[max(Fear & Greed level, Weekday cos)] -0.36·[Open interest 1d change] -0.54·[Spot ETF net flows 5d × Elliott leg vs prior same-dir] -0.22·[Wikipedia attention 7d change] | 4.88 | 6% | -1.7% | -3.90 |
| 5 | -0.13·[Hour sin] -5.54·[(Kaufman efficiency - Elliott leg vs prior same-dir)] -6.27·[Return 1d] -5.44·[(BTC 1d move - Donchian position)] | 4.59 | 16% | +0.4% | 4.84 |
| 6 | -9.76·[RSI × Hour cos] -7.68·[Volume surprise when Weekday cos > 0] -1.75·[max(Distance from 7d mean, MACD hist)] +2.29·[Return 4h × Hour cos] | 4.55 | 12% | +0.0% | 0.00 |
| 7 | -13.84·[(BTC 1d move - Regression slope 14d)] +0.12·[(Distance from 7d mean - Return 4h)] -3.53·[Donchian position] -2.71·[(Return 1h - Relative strength 7d)] | 4.06 | 9% | +0.0% | 0.00 |
| 8 | +2.43·[max(Hour cos, Return 4h)] -6.46·[(Return 4h - Relative strength 1d)] -5.30·[min(Elliott leg extension, Elliott leg vs prior same-dir)] -8.50·[Volatility regime × Return 1h] | 3.97 | 9% | +0.0% | 0.00 |
| 9 | -3.34·[min(Distance from 1d mean, Fibonacci level gap)] -2.16·[min(Donchian position, Relative strength 1d)] -5.36·[(Return 1d - Regression slope 14d)] -3.24·[RSI × Distance from 7d mean] | 3.97 | 19% | +1.2% | 2.74 |
| 10 | +0.19·[max(MACD hist, RSI)] -2.13·[min(Regression projection 3d->1d, MACD hist)] -1.31·[MACD hist × Distance from 1d mean] -10.94·[Ichimoku tenkan-kijun when Hour sin > 0] | 4.06 | 19% | -1.2% | -5.49 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.2% return, Sharpe -1.76, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 1.66 | 6% | -1.0% | -1.73 |
| 2 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout | Past best | 1.06 | 3% | +0.0% | 0.00 |
| 3 | +9.53·Moving-average trend +4.15·Mean reversion +3.60·RSI reversion +2.75·Breakout -1.90·Funding carry | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +5.62·Moving-average trend +3.46·Mean reversion +2.72·RSI reversion -2.57·Funding carry -2.42·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +5.37·Moving-average trend +4.41·RSI reversion -4.37·Trend-following +3.41·Breakout +3.23·Mean reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +7.75·Moving-average trend +6.40·Mean reversion -2.91·Grid +2.76·Pairs / relative value -2.48·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +15.68·Moving-average trend +12.20·Mean reversion -7.13·DCA (buy the dip) -7.10·Grid -4.24·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +15.85·Moving-average trend +12.65·Mean reversion -6.95·Grid -4.31·DCA (buy the dip) -3.90·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +15.85·Moving-average trend +11.69·Mean reversion -7.43·Grid -6.82·DCA (buy the dip) -4.25·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +15.85·Moving-average trend +11.69·Mean reversion -7.22·Grid -4.45·DCA (buy the dip) -3.69·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +21.9% | +21.5% | +24.5% | +23.8% |
| HF 15m formulas (all 15m) | +11.6% | +9.2% | +13.2% | +11.3% |

Species teams on the test window: neural +16.0%; formula +2.4%; style -0.2%.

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

499 genomes scored this batch. 22 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 125 |
| val drawdown | big losses in practice | 12 |
| exposure | barely trading | 181 |
| months won | one lucky month carrying the rest | 238 |
| up and down markets | only winning in one market direction | 139 |
| deflated Sharpe | best-of-many-tries luck | 476 |
| enough trades | too few bets to judge | 152 |
| t-stat | returns not clearly above zero | 237 |
| both coin groups | edge on only a few coins | 146 |
| early and late | edge in only one stretch of time | 174 |
| reality check | luck from trying thousands of genomes (White's reality check) | 239 |
| beats null | scores luck alone reaches on scrambled history | 128 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -5.04 (Sharpe 2.31). **The bar for real genomes: val score above -5.04.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 27.77 | 16.61 | 12.65 |
| formula | 20.17 | 20.89 | 9.06 |
| style | 8.11 | 0.00 | 0.00 |

## What works with what (ledger after 38 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+194.04); Fear & Greed 7d change + Long/short account ratio (+78.10); Long/short account ratio + Stablecoin supply 7d change (+39.87); Long/short account ratio + News: Adoption & partnerships (+38.14); DeFi TVL 7d change + Long/short account ratio (+28.66); BTC implied vol (DVOL) + Stablecoin supply 7d change (+19.88).

Did not work: Hour sin + Ichimoku tenkan-kijun (-484.35); BTC 1d move + Return 1d (-126.29); Hour sin + Return 1d (-112.32); Hour cos + Return 3d (-105.98); Hour cos + Return 1d (-103.77); Hour sin + Ichimoku cloud distance (-103.05).

**Placebo check:** moon-phase inputs rank 53 and 76 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Options skew 25d, Coin news mentions 7d, News: Fed & macro, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 3790 | 54.65 | -3.44 |
| 11 | 5230 | 49.17 | -15.75 |
| 12 | 2310 | 7.50 | 5.37 |
| 13 | 3530 | 16.25 | -1.89 |
| 14 | 3610 | 31.00 | 4.77 |
| 15 | 9330 | 7.28 | 0.64 |
| 16 | 3460 | 28.80 | 4.16 |
| 17 | 9720 | 7.47 | 0.02 |
| 18 | 3540 | 13.87 | -3.68 |
| 19 | 4750 | 24.00 | 4.57 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 160 genomes, 8.09 luck checks failed on average, 58 beat the null, 0 passed all, best val score 0.38; all signals: 200 genomes, 1.15 luck checks failed on average, 174 beat the null, 9 passed all, best val score 5.41.
