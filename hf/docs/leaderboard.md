# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.68.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +1.9% | 2.04 | 4.5% |
| Buy & hold, all 6 equal weight | +0.3% | 0.44 | 14.6% |
| Buy & hold, BTC | -0.9% | -0.03 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 4 (crossbred) | neural | 10.04 | 9.39 | 10.70 | 0.00 | 13.7% | +28.6% | 6.78 | 12.8% | 78% | -0.05 | 201% |
| 2 | past best | neural | 8.67 | 8.73 | 8.60 | 0.00 | 13.9% | +16.5% | 4.46 | 14.5% | 81% | 0.39 | 201% |
| 3 | HF 5m styles 6 (all) | neural | 9.47 | 9.14 | 9.80 | 0.00 | 13.9% | +27.7% | 6.84 | 16.9% | 78% | 0.13 | 196% |
| 4 | HF 5m 4 (crossbred) | neural | 9.51 | 8.57 | 10.44 | 0.00 | 13.8% | +9.9% | 2.92 | 18.4% | 78% | -0.05 | 202% |
| 5 | past best | neural | 8.58 | 8.41 | 8.75 | 0.00 | 14.0% | +10.0% | 2.85 | 12.1% | 81% | 0.41 | 201% |
| 6 | past best | neural | 8.51 | 8.19 | 8.83 | 0.00 | 13.9% | +22.5% | 5.43 | 14.2% | 81% | 0.56 | 201% |
| 7 | HF 5m styles 9 (crossbred) | neural | 9.73 | 9.33 | 10.13 | 0.00 | 13.9% | -1.3% | -0.02 | 20.0% | 81% | 0.14 | 127% |
| 8 | HF 5m styles 6 (all) | neural | 9.76 | 8.46 | 11.06 | 0.00 | 13.8% | +7.8% | 2.48 | 18.1% | 78% | 0.20 | 201% |
| 9 | HF 5m styles 6 (all) | neural | 9.50 | 9.79 | 9.21 | 0.00 | 13.9% | +11.6% | 3.30 | 19.1% | 78% | 0.50 | 200% |
| 10 | past best | neural | 8.90 | 9.18 | 8.62 | 0.00 | 13.9% | +10.0% | 2.84 | 18.4% | 81% | 0.59 | 201% |
| 11 | past best | neural | 8.68 | 7.37 | 9.99 | 0.00 | 13.9% | +13.9% | 3.79 | 14.7% | 78% | 0.58 | 200% |
| 12 | HF 5m styles 6 (all) | neural | 9.23 | 8.09 | 10.37 | 0.00 | 13.6% | +37.0% | 8.60 | 17.9% | 78% | 0.04 | 200% |
| 13 | HF 5m 4 (crossbred) | neural | 9.59 | 9.30 | 9.87 | 0.00 | 13.8% | +14.1% | 3.86 | 18.9% | 75% | -0.12 | 202% |
| 14 | HF 5m styles 9 (crossbred) | neural | 9.79 | 8.65 | 10.93 | 0.00 | 13.8% | +28.8% | 6.68 | 16.1% | 78% | -0.07 | 197% |
| 15 | HF 5m 4 (crossbred) | neural | 8.57 | 8.24 | 8.90 | 0.00 | 13.8% | +22.6% | 5.76 | 15.6% | 69% | 0.10 | 201% |

Across all 300 hall-of-fame genomes: median test Sharpe 3.25, 76% positive. Correlation between validation score and test Sharpe: 0.90 (near zero means validation skill did not carry forward).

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
| Funding 7d avg | 1.00 |
| News tone 24h | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +1.9% return, Sharpe 2.04, max drawdown 4.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 9.81 | 72% | +0.1% | 0.19 |
| 2 | +0.93·[max(Weekday sin, Elliott leg vs prior same-dir)] +0.30·[max(US dollar 5d change, Skewness 7d)] -0.05·[Donchian position when News: Lawsuits & fraud > 0] -17.63·[(Long/short account ratio - Fear & Greed level)] | 8.14 | 81% | +2.5% | 2.44 |
| 3 | +0.91·[(XS rank 30d return - BTC on-chain transactions 7d change)] -16.99·[(Long/short account ratio - DeFi TVL 7d change)] +0.57·[max(News: Fed & macro, Long/short account ratio)] | 7.86 | 75% | +7.7% | 8.77 |
| 4 | -0.37·[Open interest 1d change] +0.09·[max(Return 3d, Bollinger %B)] -14.57·[(Long/short account ratio - S&P 500 20d return)] -0.65·[Relative strength 7d × Fibonacci level gap] | 7.52 | 72% | -2.4% | -1.97 |
| 5 | +0.85·[(Stablecoin supply 7d change - BTC hash rate 14d change)] -1.93·[(Spot ETF net flows 5d - Spot ETF net flows 5d)] +0.12·[Fear & Greed 7d change when Regression slope 3d > 0] -3.74·[(Long/short account ratio - Fear & Greed level)] | 7.06 | 72% | +3.5% | 5.10 |
| 6 | -0.19·[Funding carry vs market when Moon phase sin (placebo) > 0] -2.85·[(Long/short account ratio - Fear & Greed 7d change)] -0.16·[News: Hacks & exploits] -0.24·[max(Implied minus realised vol, News: Fed & macro)] | 8.12 | 78% | +4.3% | 5.34 |
| 7 | -0.82·[Return 3d] +0.46·[min(Autocorrelation 3d, Nasdaq 5d return)] -21.71·[(Long/short account ratio - Fear & Greed 7d change)] +1.34·[Autocorrelation 3d] | 7.67 | 78% | +3.4% | 2.90 |
| 8 | +5.06·[Stablecoin supply 7d change] +0.40·[Open interest 1d change when Weekday sin > 0] -19.11·[Long/short account ratio] +0.89·[DeFi TVL 7d change × Wikipedia attention 7d change] | 7.77 | 78% | +2.9% | 2.71 |
| 9 | -0.57·[Elliott leg extension] +0.59·[max(Relative strength 1d, Distance from 7d mean)] +2.73·[max(US dollar 5d change, Elliott phase sin)] -18.68·[Long/short account ratio] | 7.50 | 72% | +2.8% | 2.40 |
| 10 | -0.09·[Relative strength 7d] -0.19·[Trend 30d (vol-scaled)] -2.40·[Long/short account ratio] +0.21·[max(News tone 24h, Spot ETF net flows 5d)] | 7.51 | 75% | +3.2% | 3.86 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.68, max drawdown 0.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +5.68·Mean reversion +4.44·Cascade fade +4.09·Funding carry +2.66·DCA (buy the dip) -1.93·BTC lead-lag | HF 5m styles | 2.49 | 16% | +0.0% | 0.68 |
| 2 | +23.85·DCA (buy the dip) +20.03·Cascade fade -12.82·RSI reversion +12.78·BTC lead-lag +12.37·Funding carry | Past best | 1.25 | 12% | +0.0% | 0.00 |
| 3 | +2.56·Grid +1.37·Hour-of-day seasonality +1.03·Moving-average trend +0.61·RSI reversion -0.47·Funding carry | Past best | 1.35 | 3% | +0.0% | 0.00 |
| 4 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.57 | 3% | +0.0% | 0.00 |
| 5 | +1.31·DCA (buy the dip) -0.96·Mean reversion -0.93·Momentum rotation -0.75·Breakout +0.60·Hour-of-day seasonality | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +1.51·DCA (buy the dip) -0.72·Short-term reversal -0.67·Mean reversion -0.60·Grid +0.59·Moving-average trend | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 7 | -1.14·Momentum rotation -0.99·Funding carry -0.76·RSI reversion -0.49·Grid +0.45·DCA (buy the dip) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +2.23·DCA (buy the dip) -1.71·Pairs / relative value +1.07·Short-term reversal -1.05·Grid +1.03·Funding carry | HF 5m styles | 0.00 | 0% | +0.0% | 1.56 |
| 9 | +2.21·DCA (buy the dip) +0.72·Cascade fade -0.71·Trend-following +0.70·BTC lead-lag -0.55·Hour-of-day seasonality | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +5.97·Cascade fade +4.23·Mean reversion +3.33·DCA (buy the dip) +3.07·Pairs / relative value -2.15·Grid | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +17.5% | +19.9% | +27.6% | +5.1% |
| HF 5m styles (all 5m) | +11.4% | +13.8% | +19.0% | +2.7% |

Species teams on the test window: neural +19.0%; formula +1.9%; style +0.0%.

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
| Implied minus realised vol | low | 83 | -0.12% | 2.04x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 2 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 103 |
| val drawdown | big losses in practice | 1 |
| exposure | barely trading | 98 |
| months won | one lucky month carrying the rest | 139 |
| up and down markets | only winning in one market direction | 109 |
| deflated Sharpe | best-of-many-tries luck | 459 |
| enough trades | too few bets to judge | 77 |
| t-stat | returns not clearly above zero | 242 |
| both coin groups | edge on only a few coins | 121 |
| early and late | edge in only one stretch of time | 139 |
| reality check | luck from trying thousands of genomes (White's reality check) | 485 |
| beats null | scores luck alone reaches on scrambled history | 40 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -9.33 (Sharpe -0.31). **The bar for real genomes: val score above -9.33.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | -0.20 | 10.04 |
| formula | - | 8.47 | 8.68 |
| style | - | 0.00 | 4.43 |

## What works with what (ledger after 21 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+2007.34); Fear & Greed 7d change + Long/short account ratio (+849.67); Long/short account ratio + Stablecoin supply 7d change (+605.32); DeFi TVL 7d change + Long/short account ratio (+354.42); Long/short account ratio + Wikipedia crypto attention (+259.15); Long/short account ratio + S&P 500 5d return (+244.20).

Did not work: Fear & Greed 7d change + Funding rate (-169.19); Stablecoin supply 7d change + US dollar 5d change (-66.71); 10y yield 5d change + News tone 24h (-54.76); Long/short account ratio + Wikipedia attention 7d change (-53.43); VIX level + Wikipedia attention 7d change (-39.47); DeFi TVL 7d change + Funding 7d avg (-38.40).

**Placebo check:** moon-phase inputs rank 60 and 74 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 7d, Weekday cos, Return 12h, Coin news mentions 7d, Relative strength 1d, News: Fed & macro.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 2310 | 45.19 | 0.10 |
| 1 | 5710 | 142.33 | -54.44 |
| 2 | 1570 | 11.42 | 2.90 |
| 3 | 5760 | 9.44 | 2.98 |
| 4 | 2610 | 16.05 | 4.90 |
| 5 | 5610 | 12.38 | -1.93 |
| 6 | 2910 | 22.79 | 4.31 |
| 7 | 9190 | 6.79 | 0.91 |
| 8 | 2390 | 14.02 | -9.33 |
| 9 | 3310 | 35.84 | 3.97 |
