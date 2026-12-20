# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.03.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.3% | 3.24 | 16.0% |
| Buy & hold, all 6 equal weight | +2.4% | 1.33 | 14.6% |
| Buy & hold, BTC | +1.0% | 0.71 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 4 (crossbred) | neural | 10.15 | 8.83 | 11.46 | 0.87 | 8.9% | +3.4% | 1.46 | 16.0% | 81% | 0.14 | 166% |
| 2 | HF 5m 2 (chop) | neural | 11.65 | 10.39 | 12.90 | 0.94 | 13.7% | +10.1% | 3.01 | 17.7% | 84% | 0.16 | 200% |
| 3 | HF 5m 4 (crossbred) | neural | 10.81 | 9.29 | 12.34 | 0.90 | 9.5% | +9.4% | 3.12 | 15.1% | 88% | 0.19 | 169% |
| 4 | HF 5m 4 (crossbred) | neural | 11.50 | 11.18 | 11.82 | 0.97 | 11.6% | -7.6% | -2.57 | 20.1% | 78% | 0.24 | 110% |
| 5 | HF 5m 2 (chop) | neural | 10.70 | 8.40 | 12.99 | 0.84 | 11.8% | +16.9% | 4.88 | 14.5% | 81% | 0.47 | 183% |
| 6 | past best | neural | 11.42 | 11.34 | 11.50 | 0.97 | 13.8% | -10.6% | -3.38 | 20.4% | 84% | 0.32 | 120% |
| 7 | HF 5m 4 (crossbred) | neural | 9.38 | 8.71 | 10.05 | 0.86 | 8.8% | +1.7% | 0.95 | 17.1% | 75% | 0.18 | 164% |
| 8 | HF 5m 2 (chop) | neural | 9.53 | 6.85 | 12.21 | 0.71 | 9.8% | +8.6% | 2.81 | 17.0% | 75% | 0.48 | 176% |
| 9 | HF 5m 2 (chop) | neural | 10.76 | 11.14 | 10.38 | 0.97 | 13.9% | +22.6% | 5.53 | 14.7% | 84% | 0.51 | 199% |
| 10 | HF 5m styles 6 (all) | neural | 11.62 | 11.35 | 11.89 | 0.97 | 13.8% | +36.2% | 8.41 | 11.1% | 88% | 0.39 | 200% |
| 11 | HF 5m 2 (chop) | neural | 10.70 | 8.32 | 13.08 | 0.84 | 9.3% | +11.0% | 3.64 | 16.1% | 81% | 0.32 | 171% |
| 12 | HF 5m 2 (chop) | neural | 9.36 | 7.38 | 11.34 | 0.76 | 10.5% | -13.1% | -4.59 | 20.2% | 81% | 0.41 | 109% |
| 13 | HF 5m 4 (crossbred) | neural | 8.62 | 7.94 | 9.29 | 0.81 | 8.8% | -2.6% | -0.43 | 16.0% | 75% | 0.18 | 163% |
| 14 | HF 5m 2 (chop) | neural | 10.52 | 10.05 | 10.98 | 0.93 | 13.8% | +17.0% | 4.47 | 12.3% | 84% | 0.43 | 199% |
| 15 | past best | neural | 10.96 | 9.82 | 12.10 | 0.92 | 13.8% | +23.8% | 5.84 | 12.8% | 81% | -0.06 | 201% |

Across all 300 hall-of-fame genomes: median test Sharpe 5.03, 92% positive. Correlation between validation score and test Sharpe: -0.15 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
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
| Donchian position | 1.00 |
| Spot ETF net flows 5d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +5.3% return, Sharpe 4.67, max drawdown 4.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 10.03 | 69% | +0.3% | 0.43 |
| 2 | -0.58·[BTC implied vol (DVOL) × Bollinger %B] -25.21·[(Long/short account ratio - Fear & Greed 7d change)] -0.47·[(Hacker News crypto attention - Weekday cos)] +0.27·[Same-hour seasonality 60d × Elliott leg extension] | 8.74 | 75% | +10.4% | 4.71 |
| 3 | +3.06·[Coin news mentions 7d] +1.05·[BTC on-chain transactions 7d change × Halving cycle cos] -0.86·[Open interest 1d change when News tone shift (24h vs 7d) > 0] +12.97·[(News tone shift (24h vs 7d) - BTC on-chain transactions 7d change)] | 8.80 | 72% | +1.0% | 0.72 |
| 4 | -0.82·[Return 3d] +0.46·[min(Autocorrelation 3d, Nasdaq 5d return)] -21.71·[(Long/short account ratio - Fear & Greed 7d change)] +1.34·[Autocorrelation 3d] | 9.14 | 81% | +3.9% | 3.25 |
| 5 | -0.40·[Fear & Greed level when Implied minus realised vol > 0] -1.99·[(Long/short account ratio - News tone 24h)] +0.08·[Ichimoku tenkan-kijun × Fear & Greed level] +2.12·[Fear & Greed 7d change when Headline volume 24h > 0] | 8.55 | 72% | +9.7% | 6.12 |
| 6 | -0.57·[Elliott leg extension] +0.59·[max(Relative strength 1d, Distance from 7d mean)] +2.73·[max(US dollar 5d change, Elliott phase sin)] -18.68·[Long/short account ratio] | 8.71 | 81% | +3.7% | 3.12 |
| 7 | -0.19·[Funding carry vs market when Moon phase sin (placebo) > 0] -2.85·[(Long/short account ratio - Fear & Greed 7d change)] -0.16·[News: Hacks & exploits] -0.24·[max(Implied minus realised vol, News: Fed & macro)] | 9.33 | 81% | +5.0% | 6.58 |
| 8 | -25.84·[Long/short account ratio] -0.58·[max(Wikipedia attention 7d change, BTC 1d move)] -2.23·[Cascade shock (decaying)] -0.78·[max(Ichimoku cloud distance, Headline volume 24h)] | 7.98 | 72% | +6.4% | 3.67 |
| 9 | +0.18·[min(Kaufman efficiency, Return 1h)] -21.40·[(Long/short account ratio - Fear & Greed 7d change)] +1.09·[BTC implied vol (DVOL) × BTC implied vol (DVOL)] -0.40·[Relative strength 1d × Moon phase sin (placebo)] | 8.64 | 84% | +8.7% | 6.74 |
| 10 | -0.18·[max(Weekday cos, Wikipedia crypto attention)] +1.26·[Fear & Greed level when Nasdaq 5d return > 0] +0.64·[Fear & Greed 7d change] +1.83·[(Fear & Greed level - Long/short account ratio)] | 8.24 | 66% | +0.8% | 0.69 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.0% return, Sharpe -0.08, max drawdown 0.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +5.68·Mean reversion +4.44·Cascade fade +4.09·Funding carry +2.66·DCA (buy the dip) -1.93·BTC lead-lag | Past best | 2.96 | 12% | +0.1% | 1.23 |
| 2 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.55 | 3% | +0.0% | 0.00 |
| 3 | +6.45·DCA (buy the dip) -2.62·Moving-average trend -2.29·RSI reversion +2.28·BTC lead-lag -1.37·Breakout | HF 5m styles | 0.00 | 0% | -0.1% | -0.57 |
| 4 | +7.06·DCA (buy the dip) -2.48·Moving-average trend -2.05·RSI reversion +1.99·Cascade fade -1.40·Trend-following | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +6.95·DCA (buy the dip) -2.62·Moving-average trend +2.07·Cascade fade -2.04·Trend-following -1.55·RSI reversion | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +4.82·BTC lead-lag -3.62·Breakout +1.88·DCA (buy the dip) +1.40·Pairs / relative value +0.40·Momentum rotation | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +12.19·DCA (buy the dip) -9.74·RSI reversion +9.23·Cascade fade +4.12·BTC lead-lag +2.35·Hour-of-day seasonality | HF 5m styles | 0.00 | 0% | -0.1% | -1.10 |
| 8 | +11.87·DCA (buy the dip) -10.46·RSI reversion +9.51·Cascade fade +2.98·Hour-of-day seasonality -2.20·Breakout | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +16.95·DCA (buy the dip) +7.92·BTC lead-lag +6.97·Grid +6.76·Cascade fade +5.24·Hour-of-day seasonality | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +18.28·DCA (buy the dip) +7.33·Cascade fade -6.39·Moving-average trend +5.17·BTC lead-lag -4.96·Breakout | HF 5m styles | 0.00 | 0% | -0.2% | -0.82 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +7.6% | +8.8% | +8.6% | +8.6% |
| HF 5m styles (all 5m) | +21.2% | +22.7% | +19.7% | +7.8% |

Species teams on the test window: neural +9.3%; formula +5.3%; style -0.0%.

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

500 genomes scored this batch. 236 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 77 |
| val drawdown | big losses in practice | 20 |
| exposure | barely trading | 85 |
| months won | one lucky month carrying the rest | 112 |
| up and down markets | only winning in one market direction | 81 |
| deflated Sharpe | best-of-many-tries luck | 214 |
| enough trades | too few bets to judge | 80 |
| t-stat | returns not clearly above zero | 147 |
| both coin groups | edge on only a few coins | 82 |
| early and late | edge in only one stretch of time | 111 |
| reality check | luck from trying thousands of genomes (White's reality check) | 199 |
| beats null | scores luck alone reaches on scrambled history | 23 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -9.71 (Sharpe -1.29). **The bar for real genomes: val score above -9.71.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 1.87 | 10.76 |
| formula | - | 15.49 | 10.42 |
| style | - | 0.00 | 4.76 |

## What works with what (ledger after 23 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1766.03); Fear & Greed 7d change + Long/short account ratio (+943.80); Long/short account ratio + Stablecoin supply 7d change (+513.79); DeFi TVL 7d change + Long/short account ratio (+317.26); Long/short account ratio + S&P 500 5d return (+237.26); Elliott leg vs prior same-dir + Long/short account ratio (+207.02).

Did not work: Fear & Greed 7d change + Funding rate (-122.24); Long/short account ratio + VIX 5d change (-60.64); Long/short account ratio + News tone shift (24h vs 7d) (-54.64); Long/short account ratio + Regression projection 3d->1d (-52.43); Stablecoin supply 7d change + US dollar 5d change (-48.20); 10y yield 5d change + News tone 24h (-39.57).

**Placebo check:** moon-phase inputs rank 53 and 74 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Weekday cos, Return 12h, Coin news mentions 7d, News: Fed & macro, Relative strength 1d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 4160 | 82.65 | -9.07 |
| 1 | 1070 | 21.71 | -2.85 |
| 2 | 1210 | 9.35 | 4.85 |
| 3 | 9630 | 24.18 | 0.74 |
| 4 | 2340 | 26.80 | 5.38 |
| 5 | 5830 | 7.95 | -3.00 |
| 6 | 3160 | 16.37 | 4.05 |
| 7 | 11500 | 13.66 | 2.08 |
| 8 | 1920 | 14.34 | -9.71 |
| 9 | 3650 | 39.39 | 3.35 |
