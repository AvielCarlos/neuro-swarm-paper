# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.45.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +5.8% | 4.99 | 4.2% |
| Buy & hold, all 6 equal weight | +4.1% | 1.99 | 14.6% |
| Buy & hold, BTC | +1.5% | 0.90 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 7.00 | 6.89 | 7.12 | 0.94 | 2.9% | +5.5% | 4.50 | 4.6% | 81% | 0.08 | 51% |
| 2 | past best | formula | 6.59 | 6.72 | 6.46 | 0.93 | 2.8% | +9.2% | 7.25 | 3.8% | 84% | 0.01 | 52% |
| 3 | past best | formula | 6.51 | 6.38 | 6.65 | 0.92 | 2.9% | +5.3% | 4.42 | 4.6% | 78% | 0.08 | 51% |
| 4 | past best | formula | 6.91 | 7.11 | 6.72 | 0.95 | 2.6% | +5.8% | 4.99 | 4.2% | 81% | 0.07 | 49% |
| 5 | past best | neural | 6.91 | 6.61 | 7.21 | 0.00 | 13.9% | +13.1% | 3.53 | 15.1% | 81% | -0.33 | 201% |
| 6 | HF 5m styles 6 (all) | neural | 7.56 | 5.72 | 9.41 | 0.00 | 13.8% | -4.4% | -0.49 | 15.8% | 84% | -0.20 | 201% |
| 7 | past best | formula | 6.45 | 6.61 | 6.29 | 0.93 | 3.0% | +5.6% | 4.54 | 4.7% | 81% | 0.08 | 52% |
| 8 | past best | formula | 6.09 | 5.84 | 6.33 | 0.89 | 2.5% | +5.1% | 4.54 | 4.3% | 75% | 0.07 | 47% |
| 9 | past best | formula | 6.50 | 6.41 | 6.60 | 0.92 | 3.1% | +5.4% | 4.55 | 4.5% | 81% | 0.08 | 50% |
| 10 | past best | formula | 6.36 | 6.11 | 6.61 | 0.90 | 3.6% | -0.2% | 0.01 | 6.4% | 75% | -0.52 | 58% |
| 11 | HF 5m styles 6 (all) | neural | 6.79 | 6.10 | 7.47 | 0.00 | 13.8% | +11.9% | 3.30 | 15.0% | 84% | -0.39 | 200% |
| 12 | past best | neural | 7.77 | 6.27 | 9.27 | 0.00 | 13.8% | +6.8% | 2.12 | 12.6% | 84% | -0.41 | 201% |
| 13 | HF 5m styles 6 (all) | neural | 6.74 | 5.27 | 8.21 | 0.00 | 13.8% | +5.7% | 1.88 | 13.5% | 78% | -0.31 | 199% |
| 14 | past best | formula | 6.29 | 6.18 | 6.39 | 0.91 | 2.8% | +5.3% | 4.81 | 4.1% | 78% | 0.08 | 46% |
| 15 | past best | formula | 6.07 | 6.06 | 6.08 | 0.90 | 4.2% | -0.6% | -0.16 | 7.6% | 75% | -0.60 | 68% |

Across all 299 hall-of-fame genomes: median test Sharpe 1.25, 69% positive. Correlation between validation score and test Sharpe: 0.90 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Donchian position | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| Funding carry vs market | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |
| Spot ETF net flows 5d | 1.00 |
| Coin Wikipedia attention | 1.00 |
| BTC 1d move | 1.00 |
| Regression projection 3d->1d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +5.8% return, Sharpe 4.99, max drawdown 4.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.82·[Return 3d] +0.46·[min(Autocorrelation 3d, Nasdaq 5d return)] -21.71·[(Long/short account ratio - Fear & Greed 7d change)] +1.34·[Autocorrelation 3d] | 7.00 | 81% | +5.5% | 4.50 |
| 2 | +0.18·[min(Kaufman efficiency, Return 1h)] -21.40·[(Long/short account ratio - Fear & Greed 7d change)] +1.09·[BTC implied vol (DVOL) × BTC implied vol (DVOL)] -0.40·[Relative strength 1d × Moon phase sin (placebo)] | 6.59 | 84% | +9.2% | 7.25 |
| 3 | -0.57·[Elliott leg extension] +0.59·[max(Relative strength 1d, Distance from 7d mean)] +2.73·[max(US dollar 5d change, Elliott phase sin)] -18.68·[Long/short account ratio] | 6.51 | 78% | +5.3% | 4.42 |
| 4 | +2.21·[min(Regression projection 14d->3d, DeFi TVL 7d change)] +2.33·[News tone 24h when Long/short account ratio > 0] -15.39·[Long/short account ratio] -2.60·[Variance ratio (Hurst proxy) when Fear & Greed 7d change > 0] | 6.91 | 81% | +5.8% | 4.99 |
| 5 | -1.33·[min(BTC implied vol (DVOL), Distance from 7d mean)] +0.68·[Weekday sin × Coin news tone 7d] -7.65·[Long/short account ratio] +1.17·[(Correlation to BTC 7d - Spot ETF net flows 5d)] | 6.45 | 81% | +5.6% | 4.54 |
| 6 | +1.08·[VIX level × Regression projection 14d->3d] +4.73·[Cascade shock (decaying) × BTC hash rate 14d change] -23.36·[Long/short account ratio] +0.85·[(Autocorrelation 3d - Elliott leg vs prior same-dir)] | 6.09 | 75% | +5.1% | 4.54 |
| 7 | -0.57·[max(Elliott phase sin, Wikipedia attention 7d change)] +0.66·[max(US dollar 5d change, Return 1d)] +3.18·[VIX level × BTC implied vol (DVOL)] -24.34·[Long/short account ratio] | 6.50 | 81% | +5.4% | 4.55 |
| 8 | -1.16·[Trend 30d (vol-scaled) when Long/short account ratio > 0] +0.23·[(Distance from 7d mean - VIX 5d change)] +0.37·[(News: ETF & institutional - S&P 500 20d return)] -21.49·[(Long/short account ratio - Fear & Greed level)] | 6.36 | 75% | -0.2% | 0.01 |
| 9 | -0.56·[max(Elliott phase sin, Permutation entropy 2d)] -24.15·[Long/short account ratio] -5.16·[Elliott phase cos] -1.17·[Distance from 1d mean × Bollinger %B] | 6.29 | 78% | +5.3% | 4.81 |
| 10 | -0.33·[max(Return 4h, Return 12h)] -18.77·[(Long/short account ratio - Fear & Greed level)] -0.41·[Elliott leg vs prior same-dir × Elliott phase sin] -0.61·[Variance ratio (Hurst proxy) when ADX trend strength > 0] | 6.07 | 75% | -0.6% | -0.16 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.3% return, Sharpe -6.61, max drawdown 1.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +17.28·Funding carry -7.25·Moving-average trend +4.20·Grid +2.64·Cascade fade -2.06·BTC lead-lag | Past best | 2.87 | 78% | -2.0% | -5.50 |
| 2 | +4.41·Funding carry +0.71·Breakout +0.67·Cascade fade -0.46·Pairs / relative value +0.43·DCA (buy the dip) | Past best | 2.44 | 62% | -2.9% | -7.55 |
| 3 | +7.84·Funding carry -2.12·Moving-average trend +1.39·Cascade fade -1.20·BTC lead-lag +0.97·Mean reversion | Past best | 3.12 | 72% | -1.7% | -5.79 |
| 4 | +2.56·Grid +1.37·Hour-of-day seasonality +1.03·Moving-average trend +0.61·RSI reversion -0.47·Funding carry | Past best | 0.93 | 3% | +0.0% | 0.00 |
| 5 | +23.85·DCA (buy the dip) +20.03·Cascade fade -12.82·RSI reversion +12.78·BTC lead-lag +12.37·Funding carry | HF 5m styles | 1.33 | 9% | +0.0% | 0.00 |
| 6 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | HF 5m styles | 0.21 | 3% | +0.0% | 0.00 |
| 7 | +13.87·Funding carry +3.45·Cascade fade -2.87·Moving-average trend -1.41·BTC lead-lag +1.29·DCA (buy the dip) | Past best | 2.39 | 81% | -1.6% | -4.82 |
| 8 | +3.50·Moving-average trend +1.85·Mean reversion -1.83·Cascade fade +1.59·DCA (buy the dip) -0.81·Grid | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +3.50·Moving-average trend +2.25·Mean reversion -1.50·Grid +0.81·DCA (buy the dip) +0.73·Funding carry | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +4.22·Moving-average trend +1.93·Mean reversion +1.22·Breakout -1.09·BTC lead-lag -0.79·Grid | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +10.1% | +10.3% | +11.1% | +11.3% |
| HF 5m styles (all 5m) | +4.4% | +3.9% | +4.7% | +5.5% |

Species teams on the test window: neural +6.9%; formula +5.8%; style -1.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.14x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.90x |
| Long/short account ratio | low | 12 | +0.17% | 1.37x |
| News: Regulation | high | 17 | -0.14% | 1.02x |
| Implied minus realised vol | low | 82 | -0.14% | 2.04x |
| Long/short account ratio | high | 17 | -0.13% | 1.05x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.19x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |

## Luck filter (every check a genome must pass before it can go live)

499 genomes scored this batch. 1 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 109 |
| val drawdown | big losses in practice | 22 |
| exposure | barely trading | 77 |
| months won | one lucky month carrying the rest | 111 |
| up and down markets | only winning in one market direction | 110 |
| deflated Sharpe | best-of-many-tries luck | 388 |
| enough trades | too few bets to judge | 71 |
| t-stat | returns not clearly above zero | 408 |
| both coin groups | edge on only a few coins | 114 |
| early and late | edge in only one stretch of time | 161 |
| reality check | luck from trying thousands of genomes (White's reality check) | 495 |
| beats null | scores luck alone reaches on scrambled history | 73 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -4.08 (Sharpe 2.69). **The bar for real genomes: val score above -4.08.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 6.19 |
| formula | - | - | 7.11 |
| style | - | - | 2.29 |

## What works with what (ledger after 19 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+2034.07); Fear & Greed 7d change + Long/short account ratio (+801.34); Long/short account ratio + Stablecoin supply 7d change (+677.12); DeFi TVL 7d change + Long/short account ratio (+313.49); Long/short account ratio + Wikipedia crypto attention (+298.89); Long/short account ratio + S&P 500 5d return (+226.12).

Did not work: Fear & Greed 7d change + Funding rate (-233.91); Stablecoin supply 7d change + US dollar 5d change (-92.33); 10y yield 5d change + News tone 24h (-75.80); Long/short account ratio + Wikipedia attention 7d change (-69.93); VIX level + Wikipedia attention 7d change (-54.63); DeFi TVL 7d change + Funding 7d avg (-53.14).

**Placebo check:** moon-phase inputs rank 41 and 80 of 93 (attention 0.02 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Coin news mentions 7d, ADX trend strength, Relative strength 1d, Options skew 25d, Same-hour seasonality 60d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1990 | 44.92 | -2.64 |
| 1 | 3560 | 128.38 | -37.93 |
| 2 | 1270 | 19.97 | 0.77 |
| 3 | 5360 | 18.93 | 1.44 |
| 4 | 1430 | 46.56 | 0.23 |
| 5 | 5120 | 9.57 | -2.70 |
| 6 | 2750 | 29.15 | 2.40 |
| 7 | 9400 | 17.70 | 1.58 |
| 8 | 3530 | 38.39 | -5.80 |
| 9 | 3520 | 40.77 | 2.13 |
