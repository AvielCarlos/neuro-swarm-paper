# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.45.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +11.7% | 3.83 | 16.6% |
| Buy & hold, all 6 equal weight | +1.1% | 0.77 | 14.6% |
| Buy & hold, BTC | -0.7% | 0.06 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 12.83 | 12.39 | 13.26 | 0.87 | 9.9% | +8.1% | 2.81 | 14.3% | 81% | 0.08 | 174% |
| 2 | past best | neural | 12.46 | 11.84 | 13.09 | 0.83 | 10.2% | +4.8% | 1.86 | 16.4% | 84% | 0.34 | 176% |
| 3 | past best | neural | 12.73 | 12.06 | 13.41 | 0.85 | 12.0% | +15.9% | 4.73 | 14.7% | 75% | 0.07 | 182% |
| 4 | past best | neural | 11.77 | 10.46 | 13.09 | 0.71 | 9.4% | +6.4% | 2.30 | 15.1% | 81% | 0.16 | 170% |
| 5 | past best | neural | 11.04 | 9.91 | 12.16 | 0.65 | 8.9% | -3.8% | -0.79 | 13.7% | 84% | 0.23 | 166% |
| 6 | HF 15m formulas 16 (all) | neural | 11.92 | 10.89 | 12.96 | 0.75 | 11.5% | +14.6% | 4.43 | 13.3% | 78% | 0.11 | 179% |
| 7 | HF 15m formulas 16 (all) | neural | 11.30 | 10.93 | 11.66 | 0.76 | 10.9% | +12.9% | 3.93 | 17.3% | 84% | 0.38 | 178% |
| 8 | past best | neural | 12.36 | 11.87 | 12.86 | 0.84 | 12.2% | +22.0% | 6.08 | 17.2% | 72% | 0.28 | 184% |
| 9 | past best | neural | 11.84 | 9.54 | 14.14 | 0.61 | 10.0% | +15.7% | 4.82 | 12.5% | 78% | 0.30 | 174% |
| 10 | HF 15m formulas 16 (all) | neural | 11.07 | 9.43 | 12.71 | 0.60 | 10.4% | +1.3% | 0.82 | 14.4% | 91% | 0.18 | 176% |
| 11 | past best | neural | 10.86 | 9.72 | 12.00 | 0.63 | 11.9% | +15.3% | 4.73 | 12.1% | 91% | 0.07 | 183% |
| 12 | past best | neural | 11.56 | 10.99 | 12.13 | 0.76 | 12.6% | +21.4% | 5.77 | 14.6% | 75% | 0.11 | 184% |
| 13 | past best | neural | 11.68 | 10.52 | 12.85 | 0.72 | 10.2% | +18.4% | 5.37 | 10.6% | 78% | 0.34 | 176% |
| 14 | past best | neural | 12.27 | 11.13 | 13.42 | 0.78 | 14.0% | +7.7% | 2.45 | 17.7% | 81% | 0.07 | 201% |
| 15 | past best | neural | 11.77 | 10.93 | 12.61 | 0.76 | 12.9% | +15.2% | 4.27 | 17.6% | 78% | 0.48 | 189% |

Across all 300 hall-of-fame genomes: median test Sharpe 2.28, 77% positive. Correlation between validation score and test Sharpe: 0.41 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| BTC 1d move | 1.00 |
| Donchian position | 1.00 |
| Elliott leg extension | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| S&P 500 20d return | 1.00 |
| Funding 7d avg | 1.00 |
| News tone 24h | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +1.6% return, Sharpe 1.19, max drawdown 8.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.18·[max(Weekday cos, Wikipedia crypto attention)] +1.26·[Fear & Greed level when Nasdaq 5d return > 0] +0.64·[Fear & Greed 7d change] +1.83·[(Fear & Greed level - Long/short account ratio)] | 9.19 | 69% | +1.8% | 1.33 |
| 2 | +0.78·[Fear & Greed level] -0.78·[BTC hash rate 14d change × Fear & Greed level] -0.93·[(Long/short account ratio - DeFi TVL 7d change)] | 9.76 | 72% | +0.7% | 0.62 |
| 3 | +0.22·[VIX 5d change when Long/short account ratio > 0] -0.81·[Volatility of volatility when Long/short account ratio > 0] +1.75·[(Fear & Greed level - Long/short account ratio)] +1.04·[max(Fear & Greed level, Weekday sin)] | 9.23 | 72% | +3.1% | 2.46 |
| 4 | +0.42·[(MACD hist - ADX trend strength)] -0.20·[max(Regression slope 3d, Kaufman efficiency)] +0.12·[min(Hour sin, Distance from 7d mean)] -1.53·[Elliott leg vs prior same-dir] | 7.65 | 6% | +0.0% | 0.00 |
| 5 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 11.37 | 75% | +1.1% | 1.31 |
| 6 | -0.33·[(DI+ minus DI- - Relative strength 7d)] +3.16·[Fibonacci level gap × Elliott leg vs prior same-dir] -0.84·[Donchian position when RSI > 0] -0.59·[max(RSI, Regression projection 14d->3d)] | 7.36 | 12% | +0.0% | 0.00 |
| 7 | -3.40·[Weekday cos] -3.30·[max(Return 1d, Elliott phase cos)] -3.65·[max(ADX trend strength, Return 3d)] -2.35·[BTC 1d move] | 6.71 | 12% | +0.0% | 0.00 |
| 8 | +0.45·[(Weekday sin - ADX trend strength)] +0.55·[Donchian position when Kaufman efficiency > 0] +0.30·[Regression slope 14d] -2.29·[(Elliott leg vs prior same-dir - Fibonacci level gap)] | 7.11 | 6% | -0.1% | -2.27 |
| 9 | +0.47·[min(Regression slope 3d, Bollinger %B)] -0.26·[max(RSI, BTC 1d move)] +2.09·[min(Ichimoku cloud distance, Elliott leg vs prior same-dir)] +0.69·[Volatility regime when Relative strength 1d > 0] | 7.09 | 6% | +0.2% | 4.05 |
| 10 | -3.34·[min(Distance from 1d mean, Fibonacci level gap)] -2.16·[min(Donchian position, Relative strength 1d)] -5.36·[(Return 1d - Regression slope 14d)] -3.24·[RSI × Distance from 7d mean] | 6.75 | 12% | +2.2% | 5.22 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.56 | 3% | +0.0% | 0.00 |
| 2 | +8.61·Trend-following -7.32·Cascade fade +4.57·Funding carry -2.58·Mean reversion +2.17·Grid | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +8.75·Trend-following -7.08·Cascade fade +5.00·Funding carry -3.38·Moving-average trend +3.25·DCA (buy the dip) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +9.47·Trend-following -6.20·Cascade fade +4.87·Funding carry -2.98·Moving-average trend +2.19·Grid | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +9.95·Trend-following -6.56·Cascade fade +5.34·Funding carry -4.05·Moving-average trend +2.29·Grid | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +9.61·Trend-following -7.19·Cascade fade +4.69·Funding carry -4.60·Moving-average trend -2.01·Breakout | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +9.63·Trend-following -7.76·Cascade fade +4.61·Funding carry -1.87·Momentum rotation -1.83·BTC lead-lag | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +9.38·Trend-following +7.28·Funding carry -5.70·Cascade fade -2.95·Mean reversion -2.59·Moving-average trend | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +8.75·Trend-following -7.08·Cascade fade +4.23·Funding carry -2.51·Mean reversion -2.00·Moving-average trend | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +8.75·Trend-following -7.09·Cascade fade +4.30·Funding carry -2.90·Moving-average trend -2.19·BTC lead-lag | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +0.5% | +0.5% | +4.8% | +4.4% |
| HF 15m formulas (all 15m) | +9.6% | +11.5% | +14.2% | +8.9% |

Species teams on the test window: neural +11.7%; formula +1.6%; style +0.0%.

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

500 genomes scored this batch. 16 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 122 |
| val drawdown | big losses in practice | 1 |
| exposure | barely trading | 184 |
| months won | one lucky month carrying the rest | 235 |
| up and down markets | only winning in one market direction | 131 |
| deflated Sharpe | best-of-many-tries luck | 483 |
| enough trades | too few bets to judge | 170 |
| t-stat | returns not clearly above zero | 235 |
| both coin groups | edge on only a few coins | 150 |
| early and late | edge in only one stretch of time | 205 |
| reality check | luck from trying thousands of genomes (White's reality check) | 247 |
| beats null | scores luck alone reaches on scrambled history | 180 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -2.66 (Sharpe 3.25). **The bar for real genomes: val score above -2.66.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 9.17 | 12.88 |
| formula | - | 21.76 | 10.06 |
| style | - | 0.00 | 1.17 |

## What works with what (ledger after 26 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1049.22); Fear & Greed 7d change + Long/short account ratio (+554.78); Long/short account ratio + Stablecoin supply 7d change (+292.38); DeFi TVL 7d change + Long/short account ratio (+202.00); Long/short account ratio + S&P 500 5d return (+140.87); Elliott leg vs prior same-dir + Long/short account ratio (+135.19).

Did not work: Fear & Greed 7d change + Funding rate (-75.07); Hour cos + Return 1d (-49.31); Distance from 1d mean + Hour sin (-40.65); Long/short account ratio + News tone shift (24h vs 7d) (-36.70); Fibonacci level gap + Return 1d (-36.52); BTC 1d move + Return 1d (-36.41).

**Placebo check:** moon-phase inputs rank 53 and 79 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Regression slope 3d, Coin news mentions 7d, Relative strength 1d, News: Fed & macro, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 5400 | 63.03 | -1.00 |
| 11 | 5690 | 64.24 | -15.77 |
| 12 | 2650 | 9.94 | 4.88 |
| 13 | 4170 | 15.40 | -3.00 |
| 14 | 4000 | 27.48 | 3.92 |
| 15 | 7650 | 7.87 | 1.71 |
| 16 | 2910 | 28.32 | 5.22 |
| 17 | 7040 | 6.06 | 1.88 |
| 18 | 4660 | 21.98 | -2.83 |
| 19 | 3440 | 30.38 | 2.76 |
