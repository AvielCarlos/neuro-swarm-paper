# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.16.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -1.3% | -0.68 | 7.0% |
| Buy & hold, all 6 equal weight | +6.6% | 2.97 | 14.6% |
| Buy & hold, BTC | +6.1% | 2.59 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 6.99 | 6.99 | 7.00 | 0.94 | 0.2% | +0.0% | 0.00 | 0.0% | 9% | 0.00 | 0% |
| 2 | past best | style | 5.26 | 5.20 | 5.31 | 0.57 | 0.9% | -1.9% | -6.20 | 2.6% | 81% | -0.06 | 22% |
| 3 | past best | neural | 4.53 | 3.85 | 5.20 | 0.01 | 13.8% | -7.3% | -1.40 | 15.5% | 62% | -0.55 | 195% |
| 4 | past best | neural | 5.79 | 5.27 | 6.32 | 0.02 | 13.9% | -2.5% | -0.06 | 16.9% | 72% | -0.51 | 201% |
| 5 | past best | formula | 6.24 | 5.51 | 6.98 | 0.87 | 2.0% | -0.6% | -0.65 | 5.4% | 62% | -0.06 | 34% |
| 6 | past best | neural | 6.34 | 5.22 | 7.45 | 0.02 | 7.0% | -8.4% | -3.61 | 11.1% | 75% | -0.37 | 109% |
| 7 | HF 15m formulas 17 (formula) | formula | 5.22 | 5.34 | 5.09 | 0.85 | 3.0% | +7.0% | 6.11 | 3.9% | 69% | 0.07 | 48% |
| 8 | HF 15m formulas 15 (formula) | formula | 4.81 | 4.59 | 5.03 | 0.80 | 2.7% | -1.0% | -1.02 | 3.8% | 62% | -0.32 | 34% |
| 9 | past best | formula | 4.76 | 4.69 | 4.83 | 0.81 | 4.1% | +6.6% | 4.44 | 6.1% | 72% | 0.14 | 61% |
| 10 | HF 15m formulas 17 (formula) | formula | 5.56 | 5.77 | 5.35 | 0.88 | 2.0% | +3.3% | 5.05 | 2.7% | 69% | 0.04 | 28% |
| 11 | HF 15m formulas 17 (formula) | formula | 5.49 | 5.78 | 5.20 | 0.88 | 3.7% | +6.8% | 5.18 | 5.5% | 66% | 0.10 | 54% |
| 12 | HF 15m formulas 15 (formula) | formula | 4.52 | 4.27 | 4.78 | 0.77 | 4.8% | +8.8% | 4.77 | 7.2% | 66% | 0.19 | 74% |
| 13 | HF 15m formulas 17 (formula) | formula | 5.26 | 5.11 | 5.40 | 0.84 | 3.9% | +7.7% | 5.38 | 6.0% | 66% | 0.06 | 61% |
| 14 | HF 15m formulas 17 (formula) | formula | 4.99 | 4.66 | 5.32 | 0.80 | 5.3% | +10.1% | 4.80 | 8.5% | 69% | 0.15 | 89% |
| 15 | HF 15m formulas 15 (formula) | formula | 4.67 | 4.65 | 4.68 | 0.80 | 4.3% | +8.2% | 4.98 | 6.1% | 69% | 0.16 | 66% |

Across all 299 hall-of-fame genomes: median test Sharpe -1.46, 22% positive. Correlation between validation score and test Sharpe: 0.71 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| Kurtosis 7d | 1.00 |
| Fear & Greed level | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Donchian position | 1.00 |
| S&P 500 20d return | 1.00 |
| Open interest 1d change | 1.00 |
| Ichimoku cloud distance | 1.00 |
| News tone 24h | 1.00 |
| Funding 7d avg | 1.00 |
| Long/short account ratio | 1.00 |
| Regression projection 3d->1d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -1.3% return, Sharpe -0.68, max drawdown 7.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -6.27·[(Elliott leg vs prior same-dir - VIX 5d change)] -0.46·[min(Wikipedia attention 7d change, Donchian position)] +1.95·[Weekday cos when Daily pivot distance > 0] +0.46·[max(Autocorrelation 3d, Nasdaq 5d return)] | 6.99 | 9% | +0.0% | 0.00 |
| 2 | -1.73·[RSI × Correlation to BTC 7d] +0.22·[Hacker News crypto attention × Options skew 25d] +29.42·[Moon phase cos (placebo) × News tone shift (24h vs 7d)] +0.33·[min(Regression projection 3d->1d, News: Lawsuits & fraud)] | 6.24 | 62% | -0.6% | -0.65 |
| 3 | +0.69·[(S&P 500 5d return - XS rank 30d return)] +3.47·[min(News tone shift (24h vs 7d), VIX level)] -7.13·[(Long/short account ratio - Fear & Greed 7d change)] -0.76·[max(Volatility of volatility, Relative strength 7d)] | 5.22 | 69% | +7.0% | 6.11 |
| 4 | +3.24·[(Fear & Greed level - Long/short account ratio)] -0.14·[News: Hacks & exploits] -1.16·[Stablecoin supply 7d change when Fear & Greed level > 0] +1.46·[Fear & Greed level when Weekday sin > 0] | 4.81 | 62% | -1.0% | -1.02 |
| 5 | +0.22·[Elliott leg extension when Volume surprise > 0] +19.79·[(Fear & Greed 7d change - Long/short account ratio)] -0.13·[10y yield 5d change when BTC on-chain transactions 7d change > 0] -0.64·[Weekday cos × XS rank 1d return] | 4.76 | 72% | +6.6% | 4.44 |
| 6 | -2.10·[Moon phase cos (placebo)] +0.65·[News tone shift (24h vs 7d) × Halving cycle cos] -25.42·[Long/short account ratio] +0.64·[max(Autocorrelation 3d, Elliott phase sin)] | 5.56 | 69% | +3.3% | 5.05 |
| 7 | -0.29·[Weekday sin] -0.60·[Headline volume 24h when News: ETF & institutional > 0] -21.70·[Long/short account ratio] -0.81·[Moon phase cos (placebo) when Return 4h > 0] | 5.49 | 66% | +6.8% | 5.18 |
| 8 | +10.12·[(Fear & Greed 7d change - Long/short account ratio)] -0.79·[News: Lawsuits & fraud when Regression slope 14d > 0] +0.51·[min(Regression projection 14d->3d, XS rank 30d return)] +0.25·[min(Ichimoku cloud distance, Implied minus realised vol)] | 4.52 | 66% | +8.8% | 4.77 |
| 9 | -3.57·[Regression slope 3d when News: Hacks & exploits > 0] +0.45·[min(Return 1d, Moon phase sin (placebo))] -29.56·[Long/short account ratio] +0.60·[min(Autocorrelation 3d, Nasdaq 5d return)] | 5.26 | 66% | +7.7% | 5.38 |
| 10 | -3.40·[max(VIX level, Skewness 7d)] +1.34·[max(Nasdaq 5d return, News: Hacks & exploits)] -25.43·[Long/short account ratio] -2.33·[(Correlation to BTC 7d - S&P 500 5d return)] | 4.99 | 69% | +10.1% | 4.80 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.5% return, Sharpe -4.98, max drawdown 2.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +16.07·Funding carry -4.02·Moving-average trend +2.63·Cascade fade -2.62·Momentum rotation -2.54·Trend-following | Past best | 5.26 | 81% | -1.9% | -6.20 |
| 2 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 4.80 | 69% | -1.8% | -5.35 |
| 3 | +8.64·Funding carry +2.18·Cascade fade -2.05·Moving-average trend +1.43·Pairs / relative value +1.35·Mean reversion | Past best | 3.88 | 91% | -0.8% | -3.64 |
| 4 | +9.36·Funding carry +2.05·Cascade fade -1.89·Moving-average trend -0.96·Grid -0.62·DCA (buy the dip) | Past best | 4.53 | 72% | -1.8% | -4.16 |
| 5 | +8.85·Funding carry +1.82·Cascade fade -1.59·DCA (buy the dip) -1.43·Moving-average trend -1.16·Trend-following | Past best | 4.40 | 75% | -1.4% | -4.21 |
| 6 | +6.07·Funding carry -1.30·Moving-average trend +1.08·Cascade fade +1.01·Breakout +0.76·DCA (buy the dip) | Past best | 4.71 | 75% | -1.4% | -4.64 |
| 7 | +20.82·Funding carry +5.60·Cascade fade -4.81·Moving-average trend -3.33·Mean reversion -2.07·Pairs / relative value | Past best | 4.47 | 62% | -2.0% | -5.39 |
| 8 | +10.10·Funding carry -1.91·DCA (buy the dip) -1.87·Moving-average trend -1.21·BTC lead-lag +1.15·Momentum rotation | Past best | 4.37 | 72% | -1.7% | -5.48 |
| 9 | +8.96·Funding carry -2.55·Moving-average trend +1.57·Cascade fade -1.08·DCA (buy the dip) -1.06·Momentum rotation | Past best | 3.86 | 75% | -3.2% | -8.75 |
| 10 | +8.50·Funding carry -1.74·Moving-average trend -1.06·BTC lead-lag +0.91·DCA (buy the dip) +0.78·Cascade fade | Past best | 4.07 | 69% | -1.5% | -4.83 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +5.5% | +4.2% | -0.6% | -3.1% |
| HF 15m formulas (all 15m) | +3.1% | +3.3% | +3.4% | +2.6% |

Species teams on the test window: neural -8.1%; formula -1.3%; style -1.5%.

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

499 genomes scored this batch. 1 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 80 |
| val drawdown | big losses in practice | 1 |
| exposure | barely trading | 70 |
| months won | one lucky month carrying the rest | 116 |
| up and down markets | only winning in one market direction | 80 |
| deflated Sharpe | best-of-many-tries luck | 431 |
| enough trades | too few bets to judge | 43 |
| t-stat | returns not clearly above zero | 495 |
| both coin groups | edge on only a few coins | 85 |
| early and late | edge in only one stretch of time | 95 |
| reality check | luck from trying thousands of genomes (White's reality check) | 497 |
| beats null | scores luck alone reaches on scrambled history | 82 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -4.41 (Sharpe 2.39). **The bar for real genomes: val score above -4.41.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 4.85 |
| formula | - | - | 6.63 |
| style | - | - | 4.59 |

## What works with what (ledger after 16 batch(es), older votes fade)

Worked best together: Long/short account ratio + Stablecoin supply 7d change (+542.11); Long/short account ratio + Options skew 25d (+143.09); Moon phase cos (placebo) + News tone shift (24h vs 7d) (+135.58); Halving cycle sin + Long/short account ratio (+73.22); Long/short account ratio + Open interest 1d change (+64.56); Funding carry vs market + Long/short account ratio (+50.16).

Did not work: Fear & Greed 7d change + Funding rate (-383.05); Stablecoin supply 7d change + US dollar 5d change (-150.34); Fear & Greed level + Long/short account ratio (-139.58); 10y yield 5d change + News tone 24h (-123.42); Long/short account ratio + S&P 500 20d return (-123.14); Long/short account ratio + Wikipedia attention 7d change (-121.34).

**Placebo check:** moon-phase inputs rank 58 and 77 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 1d, Daily pivot distance, Headline volume 24h, Kaufman efficiency, US dollar 5d change, Nasdaq 5d return.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 2660 | 47.23 | -7.18 |
| 11 | 3310 | 67.97 | -21.48 |
| 12 | 1590 | 25.57 | -0.43 |
| 13 | 2870 | 19.76 | -3.00 |
| 14 | 2210 | 33.48 | -1.43 |
| 15 | 7240 | 25.35 | 1.30 |
| 16 | 2780 | 34.52 | -0.62 |
| 17 | 7400 | 22.31 | 2.19 |
| 18 | 3970 | 19.82 | -4.78 |
| 19 | 3330 | 35.27 | -1.63 |
