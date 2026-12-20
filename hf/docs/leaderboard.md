# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.62.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.7% | 3.22 | 3.4% |
| Buy & hold, all 6 equal weight | +5.8% | 2.64 | 14.6% |
| Buy & hold, BTC | +4.2% | 1.90 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 6.42 | 6.20 | 6.63 | 0.92 | 2.7% | +5.2% | 4.54 | 5.0% | 75% | 0.08 | 49% |
| 2 | HF 5m styles 7 (formula) | formula | 6.70 | 6.67 | 6.72 | 0.94 | 2.3% | +6.3% | 7.64 | 2.1% | 72% | 0.02 | 33% |
| 3 | past best | formula | 5.80 | 5.73 | 5.87 | 0.90 | 2.6% | -0.6% | -0.62 | 3.7% | 72% | -0.31 | 34% |
| 4 | HF 5m 3 (formula) | formula | 6.62 | 6.69 | 6.55 | 0.94 | 3.2% | +5.7% | 4.51 | 5.5% | 78% | 0.10 | 53% |
| 5 | HF 5m styles 7 (formula) | formula | 6.47 | 6.72 | 6.21 | 0.94 | 4.6% | -2.3% | -1.31 | 8.0% | 69% | -0.58 | 63% |
| 6 | HF 5m 3 (formula) | formula | 6.13 | 6.16 | 6.10 | 0.92 | 4.8% | -1.9% | -1.12 | 7.5% | 69% | -0.56 | 59% |
| 7 | HF 5m 3 (formula) | formula | 6.68 | 6.39 | 6.97 | 0.93 | 3.2% | +6.1% | 4.85 | 5.2% | 75% | 0.11 | 52% |
| 8 | HF 5m 3 (formula) | formula | 6.97 | 6.99 | 6.94 | 0.95 | 3.0% | +0.1% | 0.25 | 5.2% | 81% | -0.42 | 46% |
| 9 | HF 5m styles 7 (formula) | formula | 6.32 | 6.24 | 6.41 | 0.93 | 4.2% | -2.4% | -1.30 | 7.6% | 75% | -0.59 | 67% |
| 10 | HF 5m 3 (formula) | formula | 6.41 | 6.29 | 6.52 | 0.93 | 3.6% | -1.5% | -0.98 | 6.4% | 75% | -0.46 | 54% |
| 11 | past best | formula | 6.36 | 6.81 | 5.91 | 0.95 | 2.0% | +3.0% | 4.42 | 3.2% | 72% | 0.06 | 29% |
| 12 | past best | formula | 6.30 | 6.20 | 6.41 | 0.92 | 4.0% | -1.4% | -0.74 | 6.6% | 72% | -0.56 | 64% |
| 13 | HF 5m styles 7 (formula) | formula | 6.23 | 6.34 | 6.13 | 0.93 | 4.1% | -0.1% | 0.14 | 6.9% | 75% | -0.56 | 64% |
| 14 | HF 5m 3 (formula) | formula | 5.38 | 5.42 | 5.34 | 0.88 | 2.7% | +4.4% | 4.43 | 4.1% | 69% | 0.08 | 42% |
| 15 | past best | formula | 6.30 | 6.28 | 6.31 | 0.93 | 4.2% | -0.5% | -0.15 | 6.4% | 75% | -0.50 | 59% |

Across all 298 hall-of-fame genomes: median test Sharpe -1.52, 24% positive. Correlation between validation score and test Sharpe: 0.52 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Kurtosis 7d | 1.00 |
| Fear & Greed level | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Skewness 7d | 1.00 |
| BTC 1d move | 1.00 |
| S&P 500 20d return | 1.00 |
| News tone 24h | 1.00 |
| Regression slope 14d | 1.00 |
| Donchian position | 1.00 |
| Open interest 1d change | 1.00 |
| Funding 7d avg | 1.00 |
| Regression projection 3d->1d | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| DI+ minus DI- | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.7% return, Sharpe 3.22, max drawdown 3.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.08·[VIX level × Regression projection 14d->3d] +4.73·[Cascade shock (decaying) × BTC hash rate 14d change] -23.36·[Long/short account ratio] +0.85·[(Autocorrelation 3d - Elliott leg vs prior same-dir)] | 6.42 | 75% | +5.2% | 4.54 |
| 2 | -0.19·[Funding carry vs market when Moon phase sin (placebo) > 0] -2.85·[(Long/short account ratio - Fear & Greed 7d change)] -0.16·[News: Hacks & exploits] -0.24·[max(Implied minus realised vol, News: Fed & macro)] | 6.70 | 72% | +6.3% | 7.64 |
| 3 | +3.24·[(Fear & Greed level - Long/short account ratio)] -0.14·[News: Hacks & exploits] -1.16·[Stablecoin supply 7d change when Fear & Greed level > 0] +1.46·[Fear & Greed level when Weekday sin > 0] | 5.80 | 72% | -0.6% | -0.62 |
| 4 | -0.57·[Elliott leg extension] +0.59·[max(Relative strength 1d, Distance from 7d mean)] +2.73·[max(US dollar 5d change, Elliott phase sin)] -18.68·[Long/short account ratio] | 6.62 | 78% | +5.7% | 4.51 |
| 5 | +1.93·[Fear & Greed level] -15.56·[(Long/short account ratio - Fear & Greed level)] +3.85·[max(Cascade shock (decaying), ADX trend strength)] -1.01·[min(Return 3d, Skewness 7d)] | 6.47 | 69% | -2.3% | -1.31 |
| 6 | +0.16·[DI+ minus DI-] -3.93·[(Funding 7d avg - Fear & Greed level)] +1.45·[min(S&P 500 5d return, News: Regulation)] -18.64·[(Long/short account ratio - Fear & Greed level)] | 6.13 | 69% | -1.9% | -1.12 |
| 7 | -0.57·[max(Elliott phase sin, Wikipedia attention 7d change)] +0.66·[max(US dollar 5d change, Return 1d)] +3.18·[VIX level × BTC implied vol (DVOL)] -24.34·[Long/short account ratio] | 6.68 | 75% | +6.1% | 4.85 |
| 8 | +0.93·[max(Weekday sin, Elliott leg vs prior same-dir)] +0.30·[max(US dollar 5d change, Skewness 7d)] -0.05·[Donchian position when News: Lawsuits & fraud > 0] -17.63·[(Long/short account ratio - Fear & Greed level)] | 6.97 | 81% | +0.1% | 0.25 |
| 9 | -0.33·[max(Return 4h, Return 12h)] -18.77·[(Long/short account ratio - Fear & Greed level)] -0.41·[Elliott leg vs prior same-dir × Elliott phase sin] -0.61·[Variance ratio (Hurst proxy) when ADX trend strength > 0] | 6.32 | 75% | -2.4% | -1.30 |
| 10 | -1.16·[Trend 30d (vol-scaled) when Long/short account ratio > 0] +0.23·[(Distance from 7d mean - VIX 5d change)] +0.37·[(News: ETF & institutional - S&P 500 20d return)] -21.49·[(Long/short account ratio - Fear & Greed level)] | 6.41 | 75% | -1.5% | -0.98 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.9% return, Sharpe -6.34, max drawdown 2.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +16.07·Funding carry -4.02·Moving-average trend +2.63·Cascade fade -2.62·Momentum rotation -2.54·Trend-following | Past best | 4.78 | 84% | -2.0% | -6.61 |
| 2 | +17.28·Funding carry -7.25·Moving-average trend +4.20·Grid +2.64·Cascade fade -2.06·BTC lead-lag | Past best | 3.79 | 78% | -1.9% | -5.18 |
| 3 | +8.64·Funding carry +2.18·Cascade fade -2.05·Moving-average trend +1.43·Pairs / relative value +1.35·Mean reversion | Past best | 3.80 | 91% | -0.7% | -3.27 |
| 4 | +7.84·Funding carry -2.12·Moving-average trend +1.39·Cascade fade -1.20·BTC lead-lag +0.97·Mean reversion | Past best | 3.88 | 72% | -1.6% | -5.48 |
| 5 | +4.41·Funding carry +0.71·Breakout +0.67·Cascade fade -0.46·Pairs / relative value +0.43·DCA (buy the dip) | Past best | 3.36 | 69% | -3.1% | -7.86 |
| 6 | +13.87·Funding carry +3.45·Cascade fade -2.87·Moving-average trend -1.41·BTC lead-lag +1.29·DCA (buy the dip) | Past best | 3.18 | 78% | -1.7% | -4.97 |
| 7 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 4.24 | 72% | -1.2% | -3.43 |
| 8 | +6.07·Funding carry -1.30·Moving-average trend +1.08·Cascade fade +1.01·Breakout +0.76·DCA (buy the dip) | Past best | 4.37 | 81% | -1.2% | -4.25 |
| 9 | +20.82·Funding carry +5.60·Cascade fade -4.81·Moving-average trend -3.33·Mean reversion -2.07·Pairs / relative value | Past best | 3.97 | 72% | -1.9% | -5.08 |
| 10 | +13.15·Funding carry -4.77·Moving-average trend +2.11·Cascade fade -1.97·BTC lead-lag +1.26·Momentum rotation | Past best | 4.30 | 81% | -1.6% | -5.12 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +3.3% | +3.3% | +3.0% | +2.3% |
| HF 5m styles (all 5m) | +0.5% | +0.5% | +0.6% | -1.3% |

Species teams on the test window: neural +0.4%; formula +2.7%; style -1.9%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.14x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.91x |
| Long/short account ratio | low | 12 | +0.17% | 1.37x |
| News: Regulation | high | 17 | -0.14% | 1.02x |
| Implied minus realised vol | low | 82 | -0.14% | 2.05x |
| Long/short account ratio | high | 17 | -0.13% | 1.05x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.19x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.31x |
| News: Regulation | low | 17 | +0.08% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.68x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.82x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |

## Luck filter (every check a genome must pass before it can go live)

498 genomes scored this batch. 67 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 79 |
| val drawdown | big losses in practice | 0 |
| exposure | barely trading | 69 |
| months won | one lucky month carrying the rest | 94 |
| up and down markets | only winning in one market direction | 80 |
| deflated Sharpe | best-of-many-tries luck | 378 |
| enough trades | too few bets to judge | 42 |
| t-stat | returns not clearly above zero | 370 |
| both coin groups | edge on only a few coins | 89 |
| early and late | edge in only one stretch of time | 97 |
| reality check | luck from trying thousands of genomes (White's reality check) | 404 |
| beats null | scores luck alone reaches on scrambled history | 277 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -1.85 (Sharpe 4.66). **The bar for real genomes: val score above -1.85.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 5.46 |
| formula | - | - | 6.70 |
| style | - | - | 3.59 |

## What works with what (ledger after 17 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1114.77); Long/short account ratio + Stablecoin supply 7d change (+510.94); Fear & Greed 7d change + Long/short account ratio (+480.32); Long/short account ratio + Options skew 25d (+190.99); DeFi TVL 7d change + Long/short account ratio (+147.65); Long/short account ratio + Wikipedia crypto attention (+126.74).

Did not work: Fear & Greed 7d change + Funding rate (-323.76); Stablecoin supply 7d change + US dollar 5d change (-127.79); 10y yield 5d change + News tone 24h (-104.91); Long/short account ratio + Wikipedia attention 7d change (-103.14); VIX level + Wikipedia attention 7d change (-75.92); DeFi TVL 7d change + Funding 7d avg (-75.06).

**Placebo check:** moon-phase inputs rank 47 and 80 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 1d, Kaufman efficiency, Autocorrelation 3d, Headline volume 24h, Nasdaq 5d return, US dollar 5d change.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 2250 | 45.07 | -4.14 |
| 1 | 3200 | 70.36 | -27.98 |
| 2 | 1620 | 26.19 | -1.86 |
| 3 | 4750 | 11.70 | 1.95 |
| 4 | 2160 | 21.41 | 1.12 |
| 5 | 3200 | 16.22 | -2.67 |
| 6 | 1710 | 36.89 | 0.69 |
| 7 | 5650 | 13.76 | 2.00 |
| 8 | 2160 | 25.42 | -2.01 |
| 9 | 1870 | 32.71 | -0.52 |
