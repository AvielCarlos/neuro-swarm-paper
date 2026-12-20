# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.48.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +11.4% | 4.01 | 9.5% |
| Buy & hold, all 6 equal weight | +2.4% | 1.31 | 14.6% |
| Buy & hold, BTC | +0.5% | 0.54 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 7.25 | 7.23 | 7.27 | 0.96 | 2.0% | +3.9% | 4.60 | 2.9% | 75% | 0.07 | 34% |
| 2 | past best | neural | 7.09 | 6.88 | 7.31 | 0.00 | 13.8% | +16.6% | 4.34 | 15.0% | 78% | -0.35 | 200% |
| 3 | past best | neural | 7.83 | 5.97 | 9.70 | 0.00 | 13.8% | +1.0% | 0.79 | 15.8% | 81% | -0.14 | 201% |
| 4 | past best | neural | 7.50 | 6.60 | 8.39 | 0.00 | 13.7% | +2.8% | 1.21 | 16.5% | 78% | -0.50 | 202% |
| 5 | past best | neural | 7.94 | 7.17 | 8.71 | 0.00 | 13.9% | +31.8% | 7.39 | 15.6% | 72% | 0.62 | 200% |
| 6 | HF 15m formulas 19 (crossbred) | neural | 8.09 | 8.13 | 8.05 | 0.00 | 13.9% | +17.6% | 4.68 | 14.5% | 78% | 0.43 | 201% |
| 7 | past best | neural | 7.74 | 7.05 | 8.43 | 0.00 | 13.9% | -11.2% | -2.51 | 20.5% | 78% | -0.42 | 178% |
| 8 | past best | neural | 6.75 | 5.45 | 8.06 | 0.00 | 13.9% | +11.7% | 3.20 | 13.5% | 75% | -0.22 | 202% |
| 9 | past best | neural | 7.38 | 6.45 | 8.30 | 0.00 | 13.8% | +10.1% | 2.90 | 16.2% | 84% | -0.13 | 200% |
| 10 | past best | neural | 8.38 | 8.75 | 8.01 | 0.00 | 13.9% | +10.5% | 2.94 | 18.4% | 88% | 0.64 | 201% |
| 11 | HF 15m formulas 16 (all) | neural | 7.81 | 7.19 | 8.44 | 0.00 | 14.0% | +28.3% | 6.74 | 14.1% | 81% | 0.36 | 201% |
| 12 | past best | neural | 6.67 | 5.86 | 7.49 | 0.00 | 13.9% | +4.4% | 1.58 | 14.4% | 81% | -0.26 | 201% |
| 13 | past best | neural | 8.61 | 7.54 | 9.69 | 0.00 | 14.0% | +32.6% | 7.15 | 13.9% | 84% | 0.59 | 201% |
| 14 | past best | neural | 6.97 | 5.66 | 8.28 | 0.00 | 13.8% | +8.2% | 2.46 | 13.6% | 78% | -0.19 | 201% |
| 15 | HF 15m formulas 16 (all) | neural | 7.01 | 6.86 | 7.16 | 0.00 | 13.9% | +18.3% | 4.63 | 14.2% | 84% | 0.69 | 201% |

Across all 298 hall-of-fame genomes: median test Sharpe 3.63, 79% positive. Correlation between validation score and test Sharpe: 0.91 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| Donchian position | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Funding 7d avg | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |
| Spot ETF net flows 5d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.2% return, Sharpe 4.19, max drawdown 4.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.09·[Relative strength 7d] -0.19·[Trend 30d (vol-scaled)] -2.40·[Long/short account ratio] +0.21·[max(News tone 24h, Spot ETF net flows 5d)] | 7.25 | 75% | +3.9% | 4.60 |
| 2 | +5.06·[Stablecoin supply 7d change] +0.40·[Open interest 1d change when Weekday sin > 0] -19.11·[Long/short account ratio] +0.89·[DeFi TVL 7d change × Wikipedia attention 7d change] | 7.35 | 81% | +3.9% | 3.58 |
| 3 | -0.82·[Return 3d] +0.46·[min(Autocorrelation 3d, Nasdaq 5d return)] -21.71·[(Long/short account ratio - Fear & Greed 7d change)] +1.34·[Autocorrelation 3d] | 7.04 | 75% | +4.0% | 3.24 |
| 4 | -0.57·[Elliott leg extension] +0.59·[max(Relative strength 1d, Distance from 7d mean)] +2.73·[max(US dollar 5d change, Elliott phase sin)] -18.68·[Long/short account ratio] | 7.01 | 75% | +3.7% | 3.10 |
| 5 | -0.19·[Funding carry vs market when Moon phase sin (placebo) > 0] -2.85·[(Long/short account ratio - Fear & Greed 7d change)] -0.16·[News: Hacks & exploits] -0.24·[max(Implied minus realised vol, News: Fed & macro)] | 7.20 | 72% | +5.5% | 7.35 |
| 6 | -2.10·[Moon phase cos (placebo)] +0.65·[News tone shift (24h vs 7d) × Halving cycle cos] -25.42·[Long/short account ratio] +0.64·[max(Autocorrelation 3d, Elliott phase sin)] | 6.68 | 69% | +2.4% | 3.65 |
| 7 | -1.33·[min(BTC implied vol (DVOL), Distance from 7d mean)] +0.68·[Weekday sin × Coin news tone 7d] -7.65·[Long/short account ratio] +1.17·[(Correlation to BTC 7d - Spot ETF net flows 5d)] | 6.80 | 78% | +3.8% | 3.13 |
| 8 | -0.37·[Open interest 1d change] +0.09·[max(Return 3d, Bollinger %B)] -14.57·[(Long/short account ratio - S&P 500 20d return)] -0.65·[Relative strength 7d × Fibonacci level gap] | 6.28 | 69% | -1.6% | -1.20 |
| 9 | -0.58·[BTC implied vol (DVOL) × Bollinger %B] -25.21·[(Long/short account ratio - Fear & Greed 7d change)] -0.47·[(Hacker News crypto attention - Weekday cos)] +0.27·[Same-hour seasonality 60d × Elliott leg extension] | 6.04 | 69% | +10.7% | 4.79 |
| 10 | +0.18·[min(Kaufman efficiency, Return 1h)] -21.40·[(Long/short account ratio - Fear & Greed 7d change)] +1.09·[BTC implied vol (DVOL) × BTC implied vol (DVOL)] -0.40·[Relative strength 1d × Moon phase sin (placebo)] | 6.40 | 78% | +8.7% | 6.70 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +23.85·DCA (buy the dip) +20.03·Cascade fade -12.82·RSI reversion +12.78·BTC lead-lag +12.37·Funding carry | Past best | 1.49 | 9% | +0.0% | 0.00 |
| 2 | +2.56·Grid +1.37·Hour-of-day seasonality +1.03·Moving-average trend +0.61·RSI reversion -0.47·Funding carry | Past best | 1.28 | 3% | +0.0% | 0.00 |
| 3 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.07 | 3% | +0.0% | 0.00 |
| 4 | +11.23·Trend-following +4.64·Grid +2.68·Moving-average trend +2.64·BTC lead-lag +2.62·Funding carry | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +8.34·Trend-following -3.36·Momentum rotation +3.14·Funding carry -2.97·RSI reversion +2.58·BTC lead-lag | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +8.16·Trend-following +1.78·Grid +1.74·Short-term reversal +1.70·BTC lead-lag -1.40·Momentum rotation | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +9.10·Trend-following +3.91·Cascade fade +3.29·BTC lead-lag +2.54·Short-term reversal +2.23·Funding carry | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +10.59·Trend-following -2.96·Grid -2.60·Momentum rotation +2.59·Funding carry +2.54·Cascade fade | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +7.82·Trend-following +3.09·Funding carry +2.65·BTC lead-lag -2.48·Mean reversion -2.44·Momentum rotation | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +6.23·Trend-following +2.80·Short-term reversal +2.33·BTC lead-lag -2.26·Momentum rotation +2.25·Funding carry | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +3.9% | +5.0% | +3.6% | -0.9% |
| HF 15m formulas (all 15m) | +21.4% | +19.5% | +14.4% | +3.4% |

Species teams on the test window: neural +14.2%; formula +4.2%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.14x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.90x |
| Long/short account ratio | low | 12 | +0.17% | 1.37x |
| Implied minus realised vol | low | 83 | -0.14% | 2.04x |
| News: Regulation | high | 17 | -0.14% | 1.02x |
| Long/short account ratio | high | 17 | -0.13% | 1.05x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.18x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |

## Luck filter (every check a genome must pass before it can go live)

498 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 115 |
| val drawdown | big losses in practice | 24 |
| exposure | barely trading | 80 |
| months won | one lucky month carrying the rest | 116 |
| up and down markets | only winning in one market direction | 116 |
| deflated Sharpe | best-of-many-tries luck | 378 |
| enough trades | too few bets to judge | 76 |
| t-stat | returns not clearly above zero | 303 |
| both coin groups | edge on only a few coins | 120 |
| early and late | edge in only one stretch of time | 118 |
| reality check | luck from trying thousands of genomes (White's reality check) | 481 |
| beats null | scores luck alone reaches on scrambled history | 41 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -6.79 (Sharpe -0.86). **The bar for real genomes: val score above -6.79.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 7.23 |
| formula | - | - | 7.28 |
| style | - | - | 0.70 |

## What works with what (ledger after 20 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+2191.60); Fear & Greed 7d change + Long/short account ratio (+845.78); Long/short account ratio + Stablecoin supply 7d change (+697.50); DeFi TVL 7d change + Long/short account ratio (+327.65); Long/short account ratio + Wikipedia crypto attention (+291.84); Long/short account ratio + S&P 500 5d return (+245.19).

Did not work: Fear & Greed 7d change + Funding rate (-198.83); Stablecoin supply 7d change + US dollar 5d change (-78.48); 10y yield 5d change + News tone 24h (-64.43); Long/short account ratio + Wikipedia attention 7d change (-59.44); VIX level + Wikipedia attention 7d change (-46.44); DeFi TVL 7d change + Funding 7d avg (-45.17).

**Placebo check:** moon-phase inputs rank 39 and 81 of 93 (attention 0.02 / 0.00). A high rank would mean genomes are fitting noise.

Least used: News: Fed & macro, Relative strength 1d, Options skew 25d, Same-hour seasonality 60d, Coin news mentions 7d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 3770 | 47.25 | -0.52 |
| 11 | 4770 | 88.32 | -24.39 |
| 12 | 2400 | 16.51 | 2.39 |
| 13 | 3230 | 4.65 | -3.00 |
| 14 | 3240 | 38.56 | 2.47 |
| 15 | 7300 | 11.23 | 2.01 |
| 16 | 2720 | 37.82 | 2.77 |
| 17 | 7390 | 18.91 | 1.46 |
| 18 | 3960 | 23.05 | -7.86 |
| 19 | 3240 | 45.01 | 3.15 |
