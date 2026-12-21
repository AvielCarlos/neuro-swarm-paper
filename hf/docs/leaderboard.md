# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.90.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +17.6% | 5.44 | 17.0% |
| Buy & hold, all 6 equal weight | +1.4% | 0.90 | 14.6% |
| Buy & hold, BTC | -0.2% | 0.26 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 4 (crossbred) | neural | 13.28 | 12.51 | 14.06 | 0.83 | 9.9% | +8.3% | 2.89 | 14.3% | 78% | 0.10 | 174% |
| 2 | past best | neural | 12.84 | 12.36 | 13.32 | 0.82 | 11.9% | -8.8% | -3.09 | 20.1% | 78% | 0.24 | 108% |
| 3 | HF 5m styles 9 (crossbred) | neural | 12.86 | 12.26 | 13.47 | 0.81 | 12.2% | +26.3% | 7.01 | 17.2% | 78% | 0.35 | 184% |
| 4 | past best | neural | 12.95 | 11.62 | 14.28 | 0.75 | 13.8% | +10.0% | 3.00 | 17.7% | 84% | 0.16 | 200% |
| 5 | HF 5m styles 9 (crossbred) | neural | 12.96 | 12.18 | 13.73 | 0.80 | 12.3% | +18.0% | 5.06 | 18.2% | 81% | 0.44 | 185% |
| 6 | past best | neural | 11.65 | 10.01 | 13.29 | 0.58 | 9.5% | +7.1% | 2.48 | 15.1% | 91% | 0.20 | 170% |
| 7 | past best | neural | 12.88 | 12.04 | 13.71 | 0.79 | 14.4% | -12.1% | -4.07 | 20.4% | 84% | 0.30 | 119% |
| 8 | past best | neural | 12.28 | 10.05 | 14.51 | 0.59 | 10.2% | +19.5% | 5.82 | 12.5% | 78% | 0.35 | 174% |
| 9 | HF 5m styles 9 (crossbred) | neural | 12.28 | 11.26 | 13.30 | 0.72 | 10.7% | +22.8% | 6.40 | 10.6% | 78% | 0.43 | 176% |
| 10 | HF 5m 2 (chop) | neural | 11.16 | 10.12 | 12.20 | 0.59 | 8.9% | -1.2% | 0.06 | 13.7% | 88% | 0.27 | 167% |
| 11 | HF 5m styles 9 (crossbred) | neural | 11.83 | 11.47 | 12.19 | 0.74 | 12.8% | +25.9% | 6.77 | 14.6% | 78% | 0.17 | 185% |
| 12 | past best | neural | 11.82 | 10.86 | 12.78 | 0.68 | 13.0% | +20.8% | 5.48 | 17.6% | 84% | 0.54 | 188% |
| 13 | HF 5m styles 9 (crossbred) | neural | 13.51 | 12.79 | 14.22 | 0.85 | 12.0% | +20.9% | 5.93 | 14.7% | 84% | 0.13 | 183% |
| 14 | past best | neural | 12.59 | 11.29 | 13.88 | 0.72 | 14.4% | -5.0% | -1.31 | 20.8% | 81% | 0.02 | 122% |
| 15 | HF 5m styles 9 (crossbred) | neural | 12.98 | 12.04 | 13.91 | 0.79 | 10.7% | +8.8% | 2.97 | 16.4% | 88% | 0.39 | 177% |

Across all 300 hall-of-fame genomes: median test Sharpe 3.95, 82% positive. Correlation between validation score and test Sharpe: 0.65 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| BTC 1d move | 1.00 |
| Elliott leg extension | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| Funding 7d avg | 1.00 |
| News tone 24h | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |
| Coin Wikipedia attention | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.9% return, Sharpe 2.21, max drawdown 7.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 12.63 | 75% | +0.9% | 1.08 |
| 2 | +0.78·[Fear & Greed level] -0.78·[BTC hash rate 14d change × Fear & Greed level] -0.93·[(Long/short account ratio - DeFi TVL 7d change)] | 9.41 | 69% | +0.1% | 0.38 |
| 3 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 8.01 | 12% | +0.0% | 0.00 |
| 4 | -3.40·[Weekday cos] -3.30·[max(Return 1d, Elliott phase cos)] -3.65·[max(ADX trend strength, Return 3d)] -2.35·[BTC 1d move] | 7.61 | 12% | +0.0% | 0.00 |
| 5 | -3.34·[min(Distance from 1d mean, Fibonacci level gap)] -2.16·[min(Donchian position, Relative strength 1d)] -5.36·[(Return 1d - Regression slope 14d)] -3.24·[RSI × Distance from 7d mean] | 7.89 | 12% | +2.2% | 5.31 |
| 6 | -4.39·[Relative strength 1d] -1.32·[min(Hour cos, RSI)] -6.27·[(Return 4h - Elliott phase cos)] -1.97·[Distance from 7d mean × Return 4h] | 7.57 | 9% | +1.8% | 4.85 |
| 7 | -0.18·[max(Weekday cos, Wikipedia crypto attention)] +1.26·[Fear & Greed level when Nasdaq 5d return > 0] +0.64·[Fear & Greed 7d change] +1.83·[(Fear & Greed level - Long/short account ratio)] | 9.01 | 69% | +1.2% | 0.97 |
| 8 | -1.09·[(Relative strength 7d - Elliott leg vs prior same-dir)] -0.06·[RSI when Bollinger %B > 0] -2.77·[Return 1d] -1.76·[Regression slope 3d × Bollinger %B] | 7.77 | 6% | +0.0% | 0.00 |
| 9 | -2.29·[Distance from 7d mean when Volume surprise > 0] -0.82·[(Return 4h - Ichimoku cloud distance)] -3.20·[Return 1d] +0.06·[(Return 3d - Elliott phase sin)] | 7.63 | 9% | +0.0% | 0.00 |
| 10 | +0.21·[Regression slope 14d when Return 4h > 0] -8.86·[min(Return 1d, Return 4h)] -2.02·[min(DI+ minus DI-, Relative strength 1d)] -0.27·[Return 3d when Hour sin > 0] | 7.76 | 9% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.58 | 3% | +0.0% | 0.00 |
| 2 | +3.01·Trend-following -1.74·Grid +1.53·Funding carry +1.34·Mean reversion -1.08·Moving-average trend | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +2.40·Trend-following +1.64·Funding carry -1.33·Moving-average trend -1.24·RSI reversion -1.05·DCA (buy the dip) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +2.96·Trend-following +2.12·Cascade fade +2.12·DCA (buy the dip) -1.55·Grid +0.87·Funding carry | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +2.90·Trend-following -2.32·Grid +2.30·Funding carry +2.13·Cascade fade +1.29·Breakout | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +3.68·Trend-following +1.39·Breakout -1.35·Hour-of-day seasonality +0.87·Grid -0.84·RSI reversion | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +3.13·Trend-following +1.28·Mean reversion -1.07·Grid +0.96·RSI reversion -0.91·Hour-of-day seasonality | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +2.89·Trend-following +1.90·DCA (buy the dip) +1.59·Breakout +1.48·Cascade fade -1.15·Grid | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +3.30·Trend-following +1.83·Funding carry +1.27·DCA (buy the dip) -1.14·Cascade fade +0.92·Mean reversion | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +4.06·Trend-following +2.07·Cascade fade -1.30·BTC lead-lag +1.24·Breakout -1.21·Pairs / relative value | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | -1.2% | +1.7% | +2.3% | +3.7% |
| HF 5m styles (all 5m) | +22.4% | +25.8% | +28.2% | +24.1% |

Species teams on the test window: neural +17.6%; formula +2.9%; style +0.0%.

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

500 genomes scored this batch. 14 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 119 |
| val drawdown | big losses in practice | 3 |
| exposure | barely trading | 171 |
| months won | one lucky month carrying the rest | 210 |
| up and down markets | only winning in one market direction | 120 |
| deflated Sharpe | best-of-many-tries luck | 462 |
| enough trades | too few bets to judge | 169 |
| t-stat | returns not clearly above zero | 219 |
| both coin groups | edge on only a few coins | 113 |
| early and late | edge in only one stretch of time | 204 |
| reality check | luck from trying thousands of genomes (White's reality check) | 254 |
| beats null | scores luck alone reaches on scrambled history | 137 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -2.09 (Sharpe 2.77). **The bar for real genomes: val score above -2.09.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 31.45 | 13.42 | 11.50 |
| formula | 24.58 | 29.44 | 8.48 |
| style | 0.00 | 0.00 | 1.24 |

## What works with what (ledger after 25 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1213.64); Fear & Greed 7d change + Long/short account ratio (+651.01); Long/short account ratio + Stablecoin supply 7d change (+343.97); DeFi TVL 7d change + Long/short account ratio (+235.14); Long/short account ratio + S&P 500 5d return (+165.73); Elliott leg vs prior same-dir + Long/short account ratio (+159.05).

Did not work: Fear & Greed 7d change + Funding rate (-88.32); Hour cos + Return 1d (-50.56); Distance from 1d mean + Hour sin (-47.83); Long/short account ratio + News tone shift (24h vs 7d) (-43.17); Long/short account ratio + VIX 5d change (-42.99); Return 4h + Return 7d (-42.24).

**Placebo check:** moon-phase inputs rank 56 and 75 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Regression slope 3d, Return 12h, Coin news mentions 7d, Relative strength 1d, News: Fed & macro.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 3010 | 50.98 | 0.19 |
| 1 | 3140 | 64.60 | -17.86 |
| 2 | 1890 | 9.83 | 5.94 |
| 3 | 5010 | 7.90 | 2.04 |
| 4 | 2330 | 25.49 | 7.26 |
| 5 | 4300 | 14.79 | -3.00 |
| 6 | 2850 | 7.15 | 4.16 |
| 7 | 8160 | 7.80 | 2.08 |
| 8 | 3000 | 12.49 | -2.09 |
| 9 | 3600 | 28.07 | 6.64 |
