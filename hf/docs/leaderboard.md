# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.99.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -5.8% | -3.73 | 8.1% |
| Buy & hold, all 6 equal weight | +10.6% | 4.39 | 14.6% |
| Buy & hold, BTC | +8.9% | 3.48 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 6.36 | 6.44 | 6.29 | 0.85 | 10.4% | -14.4% | -4.97 | 16.3% | 69% | -1.17 | 116% |
| 2 | past best | formula | 6.34 | 6.43 | 6.24 | 0.85 | 11.8% | -19.3% | -5.75 | 20.0% | 69% | -1.39 | 135% |
| 3 | past best | formula | 6.09 | 6.19 | 5.99 | 0.84 | 0.3% | -1.4% | -9.00 | 2.2% | 19% | 0.00 | 15% |
| 4 | HF 5m styles 7 (formula) | formula | 5.21 | 5.25 | 5.18 | 0.76 | 4.1% | -2.8% | -1.84 | 7.3% | 62% | -0.50 | 56% |
| 5 | past best | formula | 5.33 | 5.30 | 5.37 | 0.76 | 4.4% | +10.0% | 6.52 | 4.6% | 62% | 0.04 | 70% |
| 6 | past best | formula | 5.36 | 5.18 | 5.54 | 0.75 | 2.2% | +1.9% | 2.42 | 3.5% | 62% | 0.04 | 33% |
| 7 | past best | formula | 5.33 | 5.12 | 5.55 | 0.74 | 4.3% | +11.3% | 6.58 | 6.2% | 62% | 0.10 | 69% |
| 8 | past best | style | 6.19 | 6.07 | 6.31 | 0.84 | 1.5% | -2.6% | -7.34 | 3.1% | 62% | -0.09 | 23% |
| 9 | past best | formula | 5.22 | 5.10 | 5.35 | 0.74 | 4.6% | +2.1% | 1.55 | 7.3% | 62% | -0.07 | 64% |
| 10 | past best | formula | 5.22 | 5.11 | 5.33 | 0.74 | 4.6% | +11.1% | 6.04 | 7.1% | 62% | 0.17 | 73% |
| 11 | past best | formula | 5.20 | 5.09 | 5.31 | 0.74 | 4.0% | +9.5% | 6.00 | 6.1% | 62% | 0.15 | 63% |
| 12 | past best | formula | 5.20 | 5.09 | 5.31 | 0.74 | 3.9% | +9.7% | 6.20 | 6.1% | 62% | 0.15 | 62% |
| 13 | past best | formula | 5.19 | 5.07 | 5.31 | 0.74 | 3.8% | +8.5% | 5.95 | 5.7% | 62% | 0.16 | 56% |
| 14 | HF 5m 3 (formula) | formula | 5.50 | 5.20 | 5.80 | 0.75 | 4.2% | +10.6% | 6.20 | 5.4% | 62% | 0.11 | 66% |
| 15 | past best | formula | 5.14 | 5.04 | 5.25 | 0.74 | 2.0% | +4.7% | 6.08 | 3.1% | 62% | 0.07 | 31% |

Across all 300 hall-of-fame genomes: median test Sharpe -5.41, 2% positive. Correlation between validation score and test Sharpe: 0.87 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Coin Wikipedia attention | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Regression slope 14d | 1.00 |
| S&P 500 20d return | 1.00 |
| Regression projection 14d->3d | 1.00 |
| Fear & Greed level | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| Elliott leg vs prior same-dir | 1.00 |
| DI+ minus DI- | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Funding 7d avg | 1.00 |
| Spot ETF net flows 5d | 1.00 |
| S&P 500 5d return | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -5.8% return, Sharpe -3.73, max drawdown 8.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.29·[(Headline volume 24h - Ichimoku tenkan-kijun)] +50.08·[(DeFi TVL 7d change - US dollar 5d change)] +1.63·[Regression projection 14d->3d when News: Adoption & partnerships > 0] +1.08·[max(Autocorrelation 3d, VIX level)] | 6.36 | 69% | -14.4% | -4.97 |
| 2 | +0.22·[(Headline volume 24h - Hour cos)] +53.70·[(DeFi TVL 7d change - US dollar 5d change)] +0.15·[Elliott phase sin × News: Adoption & partnerships] +1.08·[max(Fear & Greed level, Weekday cos)] | 6.34 | 69% | -19.3% | -5.75 |
| 3 | +11.03·[(XS rank 30d return - Spot ETF net flows 5d)] -0.85·[Implied minus realised vol × Cascade shock (decaying)] -0.26·[Cascade shock (decaying)] +0.05·[min(DeFi TVL 7d change, Kaufman efficiency)] | 6.09 | 19% | -1.4% | -9.00 |
| 4 | -0.78·[(Donchian position - Relative strength 7d)] +22.14·[(Fear & Greed level - Long/short account ratio)] -2.97·[News: Regulation × VIX level] +1.46·[(Elliott leg vs prior same-dir - Autocorrelation 3d)] | 5.21 | 62% | -2.8% | -1.84 |
| 5 | +33.48·[(Coin news tone 7d - Long/short account ratio)] +5.31·[Stablecoin supply 7d change] -0.38·[(Coin Wikipedia attention - Elliott phase sin)] +1.53·[US dollar 5d change when Kaufman efficiency > 0] | 5.33 | 62% | +10.0% | 6.52 |
| 6 | +0.38·[Same-hour seasonality 60d when DeFi TVL 7d change > 0] -0.89·[(Fear & Greed level - Hacker News crypto attention)] +1.59·[Volatility of volatility × Halving cycle cos] +6.05·[(S&P 500 20d return - Long/short account ratio)] | 5.36 | 62% | +1.9% | 2.42 |
| 7 | +10.48·[(Stablecoin supply 7d change - Long/short account ratio)] +1.80·[Fear & Greed 7d change when Funding 7d avg > 0] +0.47·[min(Return 1h, Cascade shock (decaying))] | 5.33 | 62% | +11.3% | 6.58 |
| 8 | +0.93·[Fear & Greed 7d change] -0.58·[US dollar 5d change] -1.35·[(Kurtosis 7d - Fear & Greed 7d change)] +8.96·[(S&P 500 20d return - Long/short account ratio)] | 5.22 | 62% | +2.1% | 1.55 |
| 9 | -0.91·[max(Trend 30d (vol-scaled), Skewness 7d)] +54.35·[(Stablecoin supply 7d change - Long/short account ratio)] +3.11·[max(Elliott phase sin, ADX trend strength)] -0.14·[Regression projection 3d->1d × Volatility of volatility] | 5.22 | 62% | +11.1% | 6.04 |
| 10 | -0.43·[max(Weekday sin, RSI)] +47.24·[(Stablecoin supply 7d change - Long/short account ratio)] -0.88·[min(Wikipedia crypto attention, Return 1d)] -1.45·[min(Nasdaq 5d return, Hour cos)] | 5.20 | 62% | +9.5% | 6.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.3% return, Sharpe -6.50, max drawdown 2.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +10.57·Funding carry -3.17·Moving-average trend +2.04·Cascade fade -1.32·RSI reversion -1.15·Momentum rotation | Past best | 6.19 | 62% | -2.6% | -7.34 |
| 2 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 6.90 | 72% | -2.7% | -7.74 |
| 3 | +11.72·Funding carry -2.95·Moving-average trend +2.71·Cascade fade -1.60·Trend-following -1.46·BTC lead-lag | Past best | 5.07 | 69% | -2.4% | -5.96 |
| 4 | +9.36·Funding carry +2.05·Cascade fade -1.89·Moving-average trend -0.96·Grid -0.62·DCA (buy the dip) | Past best | 6.30 | 69% | -2.1% | -4.56 |
| 5 | +13.28·Funding carry +2.78·Cascade fade -2.71·Moving-average trend -2.06·Trend-following +2.04·Pairs / relative value | Past best | 5.43 | 75% | -1.7% | -5.96 |
| 6 | +9.84·Funding carry -2.46·Moving-average trend +1.90·Cascade fade -1.69·Momentum rotation -1.50·DCA (buy the dip) | Past best | 5.95 | 56% | -4.1% | -11.35 |
| 7 | +10.98·Funding carry -3.50·Moving-average trend -2.26·DCA (buy the dip) -1.43·Momentum rotation -1.06·RSI reversion | Past best | 5.81 | 62% | -3.6% | -8.50 |
| 8 | +11.67·Funding carry -3.22·Moving-average trend +1.03·Trend-following -0.96·DCA (buy the dip) +0.91·Cascade fade | Past best | 6.22 | 75% | -2.8% | -6.80 |
| 9 | +12.15·Funding carry -3.05·Moving-average trend +2.42·Cascade fade +1.83·Grid -1.57·BTC lead-lag | Past best | 5.57 | 66% | -2.7% | -7.84 |
| 10 | +10.10·Funding carry -1.91·DCA (buy the dip) -1.87·Moving-average trend -1.21·BTC lead-lag +1.15·Momentum rotation | Past best | 6.53 | 72% | -2.2% | -6.12 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | -1.7% | -0.7% | -0.2% | -1.7% |
| HF 5m styles (all 5m) | +5.3% | +4.8% | +5.5% | +2.5% |

Species teams on the test window: neural -8.4%; formula -5.8%; style -2.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.14x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.91x |
| Long/short account ratio | low | 12 | +0.17% | 1.37x |
| Implied minus realised vol | low | 82 | -0.14% | 2.06x |
| News: Regulation | high | 17 | -0.14% | 1.02x |
| Long/short account ratio | high | 17 | -0.13% | 1.06x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.19x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.31x |
| News: Regulation | low | 17 | +0.08% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.68x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.82x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |
| News: Hacks & exploits | low | 16 | +0.03% | 0.85x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 40 |
| val drawdown | big losses in practice | 25 |
| exposure | barely trading | 84 |
| months won | one lucky month carrying the rest | 289 |
| up and down markets | only winning in one market direction | 44 |
| deflated Sharpe | best-of-many-tries luck | 468 |
| enough trades | too few bets to judge | 21 |
| t-stat | returns not clearly above zero | 435 |
| both coin groups | edge on only a few coins | 70 |
| early and late | edge in only one stretch of time | 92 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 80 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -5.62 (Sharpe 1.31). **The bar for real genomes: val score above -5.62.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 29.76 | 3.41 |
| formula | - | 12.01 | 7.62 |
| style | - | 34.18 | 4.16 |

## What works with what (ledger after 9 batch(es), older votes fade)

Worked best together: News: Adoption & partnerships + Regression projection 14d->3d (+5.95); Fear & Greed level + Weekday cos (+3.73); Trend 30d (vol-scaled) + Weekday sin (+1.36); News: Regulation + VIX level (+1.25); Donchian position + Stablecoin supply 7d change (+0.91); Ichimoku cloud distance + News tone 24h (+0.90).

Did not work: Fear & Greed 7d change + Funding rate (-1132.10); Long/short account ratio + S&P 500 20d return (-477.74); Stablecoin supply 7d change + US dollar 5d change (-423.93); 10y yield 5d change + News tone 24h (-385.00); Fear & Greed level + Long/short account ratio (-383.44); Long/short account ratio + Wikipedia attention 7d change (-356.23).

**Placebo check:** moon-phase inputs rank 36 and 39 of 93 (attention 0.04 / 0.03). A high rank would mean genomes are fitting noise.

Least used: BTC 1h move, Relative strength 7d, Permutation entropy 2d, US dollar 5d change, Coin news tone 7d, Nasdaq 5d return.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 2640 | 62.91 | -8.34 |
| 1 | 3580 | 87.32 | -62.76 |
| 2 | 1250 | 17.48 | -0.12 |
| 3 | 5320 | 15.77 | 0.35 |
| 4 | 1380 | 17.42 | -2.37 |
| 5 | 5990 | 25.95 | -1.34 |
| 6 | 3640 | 36.16 | -1.56 |
| 7 | 9600 | 10.59 | 0.69 |
| 8 | 4000 | 32.13 | -5.62 |
| 9 | 4760 | 33.88 | -1.89 |
