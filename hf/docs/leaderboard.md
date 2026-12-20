# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.40.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.9% | 4.27 | 2.9% |
| Buy & hold, all 6 equal weight | +5.5% | 2.52 | 14.6% |
| Buy & hold, BTC | +3.5% | 1.63 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m 12 (chop) | neural | 7.83 | 7.78 | 7.89 | 0.00 | 12.4% | -6.5% | -1.31 | 14.4% | 78% | -0.51 | 176% |
| 2 | HF 15m formulas 17 (formula) | formula | 6.95 | 6.98 | 6.91 | 0.95 | 2.4% | +3.7% | 4.55 | 3.2% | 84% | 0.07 | 34% |
| 3 | past best | neural | 7.60 | 7.47 | 7.72 | 0.00 | 13.9% | +5.1% | 1.72 | 15.1% | 75% | -0.40 | 201% |
| 4 | past best | formula | 6.82 | 6.48 | 7.15 | 0.93 | 3.7% | -0.8% | -0.38 | 6.4% | 81% | -0.52 | 58% |
| 5 | past best | formula | 7.08 | 7.14 | 7.01 | 0.96 | 3.2% | +5.3% | 4.48 | 4.6% | 81% | 0.08 | 51% |
| 6 | past best | formula | 7.18 | 7.03 | 7.34 | 0.95 | 3.2% | +5.4% | 4.59 | 4.5% | 81% | 0.08 | 50% |
| 7 | past best | neural | 7.59 | 6.21 | 8.98 | 0.00 | 14.0% | +3.2% | 1.30 | 13.6% | 78% | -0.44 | 200% |
| 8 | HF 15m formulas 17 (formula) | formula | 7.05 | 6.83 | 7.27 | 0.95 | 3.1% | +5.4% | 4.57 | 4.5% | 88% | 0.07 | 51% |
| 9 | past best | formula | 6.35 | 6.38 | 6.32 | 0.93 | 4.8% | -0.9% | -0.31 | 7.4% | 75% | -0.65 | 69% |
| 10 | past best | formula | 6.53 | 6.48 | 6.57 | 0.93 | 4.2% | -1.9% | -0.99 | 7.6% | 78% | -0.59 | 68% |
| 11 | HF 15m formulas 17 (formula) | formula | 6.33 | 6.07 | 6.58 | 0.92 | 4.0% | +9.4% | 6.20 | 5.8% | 75% | 0.04 | 63% |
| 12 | past best | formula | 6.74 | 7.00 | 6.48 | 0.95 | 4.6% | -0.9% | -0.26 | 7.5% | 72% | -0.68 | 73% |
| 13 | past best | formula | 6.67 | 6.55 | 6.78 | 0.94 | 3.5% | -0.5% | -0.17 | 6.0% | 81% | -0.51 | 58% |
| 14 | HF 15m formulas 17 (formula) | formula | 6.88 | 7.05 | 6.72 | 0.95 | 3.3% | +5.3% | 4.38 | 5.0% | 78% | 0.08 | 52% |
| 15 | past best | formula | 6.44 | 6.30 | 6.59 | 0.93 | 4.0% | -1.0% | -0.52 | 6.5% | 75% | -0.54 | 62% |

Across all 300 hall-of-fame genomes: median test Sharpe -1.32, 35% positive. Correlation between validation score and test Sharpe: 0.91 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Donchian position | 1.00 |
| Regression projection 3d->1d | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Open interest 1d change | 1.00 |
| Spot ETF net flows 5d | 1.00 |
| Coin Wikipedia attention | 1.00 |
| S&P 500 20d return | 1.00 |
| Elliott leg extension | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +3.9% return, Sharpe 4.27, max drawdown 2.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.09·[Relative strength 7d] -0.19·[Trend 30d (vol-scaled)] -2.40·[Long/short account ratio] +0.21·[max(News tone 24h, Spot ETF net flows 5d)] | 6.95 | 84% | +3.7% | 4.55 |
| 2 | -1.16·[Trend 30d (vol-scaled) when Long/short account ratio > 0] +0.23·[(Distance from 7d mean - VIX 5d change)] +0.37·[(News: ETF & institutional - S&P 500 20d return)] -21.49·[(Long/short account ratio - Fear & Greed level)] | 6.82 | 81% | -0.8% | -0.38 |
| 3 | -0.57·[Elliott leg extension] +0.59·[max(Relative strength 1d, Distance from 7d mean)] +2.73·[max(US dollar 5d change, Elliott phase sin)] -18.68·[Long/short account ratio] | 7.08 | 81% | +5.3% | 4.48 |
| 4 | -0.57·[max(Elliott phase sin, Wikipedia attention 7d change)] +0.66·[max(US dollar 5d change, Return 1d)] +3.18·[VIX level × BTC implied vol (DVOL)] -24.34·[Long/short account ratio] | 7.18 | 81% | +5.4% | 4.59 |
| 5 | -0.82·[Return 3d] +0.46·[min(Autocorrelation 3d, Nasdaq 5d return)] -21.71·[(Long/short account ratio - Fear & Greed 7d change)] +1.34·[Autocorrelation 3d] | 7.05 | 88% | +5.4% | 4.57 |
| 6 | +0.16·[DI+ minus DI-] -3.93·[(Funding 7d avg - Fear & Greed level)] +1.45·[min(S&P 500 5d return, News: Regulation)] -18.64·[(Long/short account ratio - Fear & Greed level)] | 6.35 | 75% | -0.9% | -0.31 |
| 7 | -0.33·[max(Return 4h, Return 12h)] -18.77·[(Long/short account ratio - Fear & Greed level)] -0.41·[Elliott leg vs prior same-dir × Elliott phase sin] -0.61·[Variance ratio (Hurst proxy) when ADX trend strength > 0] | 6.53 | 78% | -1.9% | -0.99 |
| 8 | -0.37·[Long/short account ratio × Implied minus realised vol] -0.10·[(Volatility of volatility - News tone 24h)] -1.22·[Long/short account ratio] +0.39·[Fear & Greed 7d change] | 6.33 | 75% | +9.4% | 6.20 |
| 9 | +1.93·[Fear & Greed level] -15.56·[(Long/short account ratio - Fear & Greed level)] +3.85·[max(Cascade shock (decaying), ADX trend strength)] -1.01·[min(Return 3d, Skewness 7d)] | 6.74 | 72% | -0.9% | -0.26 |
| 10 | +1.44·[(Halving cycle cos - Variance ratio (Hurst proxy))] +0.46·[max(Distance from 1d mean, Wikipedia attention 7d change)] +0.88·[Wikipedia crypto attention] -21.09·[(Long/short account ratio - Fear & Greed level)] | 6.67 | 81% | -0.5% | -0.17 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.6% return, Sharpe -6.19, max drawdown 1.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +17.28·Funding carry -7.25·Moving-average trend +4.20·Grid +2.64·Cascade fade -2.06·BTC lead-lag | Past best | 3.43 | 88% | -1.8% | -5.08 |
| 2 | +4.41·Funding carry +0.71·Breakout +0.67·Cascade fade -0.46·Pairs / relative value +0.43·DCA (buy the dip) | Past best | 3.37 | 84% | -2.7% | -7.14 |
| 3 | +7.84·Funding carry -2.12·Moving-average trend +1.39·Cascade fade -1.20·BTC lead-lag +0.97·Mean reversion | Past best | 3.80 | 84% | -1.8% | -6.41 |
| 4 | +13.87·Funding carry +3.45·Cascade fade -2.87·Moving-average trend -1.41·BTC lead-lag +1.29·DCA (buy the dip) | Past best | 3.09 | 88% | -1.6% | -4.83 |
| 5 | +2.56·Grid +1.37·Hour-of-day seasonality +1.03·Moving-average trend +0.61·RSI reversion -0.47·Funding carry | Past best | 1.08 | 3% | +0.0% | 0.00 |
| 6 | +6.07·Funding carry -1.30·Moving-average trend +1.08·Cascade fade +1.01·Breakout +0.76·DCA (buy the dip) | Past best | 4.27 | 88% | -1.2% | -4.12 |
| 7 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 3.86 | 88% | -1.3% | -3.87 |
| 8 | +20.82·Funding carry +5.60·Cascade fade -4.81·Moving-average trend -3.33·Mean reversion -2.07·Pairs / relative value | Past best | 3.69 | 84% | -1.8% | -4.98 |
| 9 | +13.89·Funding carry +3.81·Grid -3.60·Moving-average trend +1.89·Cascade fade -1.61·Trend-following | Past best | 2.87 | 88% | -1.2% | -4.03 |
| 10 | +8.85·Funding carry +1.82·Cascade fade -1.59·DCA (buy the dip) -1.43·Moving-average trend -1.16·Trend-following | Past best | 3.75 | 84% | -1.1% | -3.14 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | -10.4% | -10.8% | -12.3% | -15.5% |
| HF 15m formulas (all 15m) | +6.2% | +6.2% | +7.1% | +0.9% |

Species teams on the test window: neural -3.5%; formula +3.9%; style -1.6%.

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
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 82 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 91 |
| val drawdown | big losses in practice | 1 |
| exposure | barely trading | 72 |
| months won | one lucky month carrying the rest | 92 |
| up and down markets | only winning in one market direction | 92 |
| deflated Sharpe | best-of-many-tries luck | 380 |
| enough trades | too few bets to judge | 52 |
| t-stat | returns not clearly above zero | 272 |
| both coin groups | edge on only a few coins | 98 |
| early and late | edge in only one stretch of time | 99 |
| reality check | luck from trying thousands of genomes (White's reality check) | 284 |
| beats null | scores luck alone reaches on scrambled history | 49 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -6.47 (Sharpe 3.28). **The bar for real genomes: val score above -6.47.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 7.36 |
| formula | - | - | 7.13 |
| style | - | - | 3.05 |

## What works with what (ledger after 18 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1804.15); Fear & Greed 7d change + Long/short account ratio (+713.10); Long/short account ratio + Stablecoin supply 7d change (+594.17); DeFi TVL 7d change + Long/short account ratio (+255.27); Long/short account ratio + Wikipedia crypto attention (+242.27); Long/short account ratio + Options skew 25d (+191.79).

Did not work: Fear & Greed 7d change + Funding rate (-275.19); Stablecoin supply 7d change + US dollar 5d change (-108.62); 10y yield 5d change + News tone 24h (-89.17); Long/short account ratio + Wikipedia attention 7d change (-83.21); VIX level + Wikipedia attention 7d change (-64.53); DeFi TVL 7d change + Funding 7d avg (-62.52).

**Placebo check:** moon-phase inputs rank 44 and 62 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: ADX trend strength, Options skew 25d, Elliott phase cos, US dollar 5d change, Headline volume 24h, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 3780 | 51.45 | -2.71 |
| 11 | 4650 | 67.02 | -23.42 |
| 12 | 2450 | 16.28 | 2.31 |
| 13 | 3320 | 15.52 | -3.00 |
| 14 | 3240 | 35.11 | 0.24 |
| 15 | 7230 | 11.04 | 3.29 |
| 16 | 2790 | 39.69 | 0.70 |
| 17 | 7180 | 18.09 | 3.71 |
| 18 | 3980 | 24.39 | -5.83 |
| 19 | 3270 | 27.16 | -0.29 |
