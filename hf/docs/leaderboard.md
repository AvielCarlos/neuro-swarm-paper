# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -4.07.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -3.9% | -4.56 | 5.1% |
| Buy & hold, all 6 equal weight | +9.7% | 4.09 | 14.6% |
| Buy & hold, BTC | +8.2% | 3.24 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 17 (formula) | formula | 9.35 | 9.54 | 9.15 | 0.70 | 0.1% | -0.0% | -0.65 | 0.3% | 6% | -0.01 | 1% |
| 2 | HF 15m formulas 17 (formula) | formula | 8.78 | 8.57 | 8.98 | 0.58 | 0.1% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 3 | past best | formula | 5.83 | 5.87 | 5.79 | 0.27 | 10.4% | -14.1% | -4.86 | 16.7% | 81% | -1.17 | 116% |
| 4 | past best | formula | 6.01 | 6.00 | 6.03 | 0.29 | 5.7% | -5.1% | -3.74 | 7.6% | 78% | -0.54 | 55% |
| 5 | HF 15m formulas 17 (formula) | formula | 7.72 | 6.79 | 8.64 | 0.37 | 0.1% | -0.0% | -0.50 | 0.3% | 6% | -0.01 | 1% |
| 6 | past best | formula | 5.80 | 5.86 | 5.73 | 0.27 | 11.8% | -16.8% | -4.88 | 19.9% | 78% | -1.40 | 139% |
| 7 | HF 15m formulas 17 (formula) | formula | 7.82 | 6.87 | 8.77 | 0.38 | 0.1% | -0.0% | -0.24 | 0.2% | 6% | -0.01 | 1% |
| 8 | past best | style | 6.28 | 5.96 | 6.61 | 0.80 | 1.6% | -2.1% | -4.65 | 3.1% | 78% | -0.14 | 28% |
| 9 | past best | formula | 5.64 | 5.66 | 5.62 | 0.25 | 4.2% | -1.1% | -0.61 | 6.4% | 69% | -0.50 | 57% |
| 10 | past best | style | 6.48 | 6.50 | 6.46 | 0.84 | 1.5% | -2.0% | -6.12 | 2.3% | 75% | -0.08 | 26% |
| 11 | past best | formula | 5.72 | 5.64 | 5.80 | 0.25 | 4.7% | +9.5% | 6.49 | 4.2% | 69% | -0.00 | 67% |
| 12 | HF 15m formulas 17 (formula) | formula | 7.27 | 7.78 | 6.76 | 0.48 | 0.1% | +0.0% | 0.47 | 0.1% | 6% | -0.00 | 1% |
| 13 | past best | formula | 5.77 | 5.46 | 6.09 | 0.23 | 4.5% | +10.1% | 6.17 | 5.7% | 69% | 0.06 | 67% |
| 14 | past best | formula | 5.68 | 5.64 | 5.72 | 0.25 | 4.3% | +10.4% | 5.99 | 5.4% | 66% | 0.12 | 68% |
| 15 | past best | formula | 5.41 | 5.08 | 5.73 | 0.20 | 2.2% | +1.7% | 2.09 | 3.4% | 69% | 0.04 | 33% |

Across all 299 hall-of-fame genomes: median test Sharpe -4.17, 8% positive. Correlation between validation score and test Sharpe: 0.60 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| Regression projection 14d->3d | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| S&P 500 20d return | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Funding carry vs market | 1.00 |
| Fear & Greed level | 1.00 |
| Regression slope 14d | 1.00 |
| Elliott leg vs prior same-dir | 1.00 |
| Open interest 1d change | 1.00 |
| Spot ETF net flows 5d | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| Hacker News crypto attention | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -3.9% return, Sharpe -4.56, max drawdown 5.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.22·[max(Kurtosis 7d, News: Regulation)] +0.37·[Moon phase sin (placebo) when Options skew 25d > 0] +0.29·[max(Weekday cos, Options skew 25d)] +1.40·[Elliott leg extension × VIX 5d change] | 9.35 | 6% | -0.0% | -0.65 |
| 2 | -0.19·[min(Permutation entropy 2d, DeFi TVL 7d change)] -0.05·[Weekday sin × Coin news mentions 7d] +1.32·[Elliott leg extension × VIX 5d change] | 8.78 | 6% | +0.0% | 0.00 |
| 3 | +0.29·[(Headline volume 24h - Ichimoku tenkan-kijun)] +50.08·[(DeFi TVL 7d change - US dollar 5d change)] +1.63·[Regression projection 14d->3d when News: Adoption & partnerships > 0] +1.08·[max(Autocorrelation 3d, VIX level)] | 5.83 | 81% | -14.1% | -4.86 |
| 4 | -41.17·[(US dollar 5d change - DeFi TVL 7d change)] +3.86·[(VIX level - Skewness 7d)] -0.59·[ADX trend strength] +0.74·[VIX 5d change when Return 7d > 0] | 6.01 | 78% | -5.1% | -3.74 |
| 5 | +0.20·[Regression slope 14d when Open interest 1d change > 0] +0.16·[Daily pivot distance × Options skew 25d] +0.48·[Variance ratio (Hurst proxy) × Options skew 25d] +1.51·[Elliott leg extension × VIX 5d change] | 7.72 | 6% | -0.0% | -0.50 |
| 6 | +0.22·[(Headline volume 24h - Hour cos)] +53.70·[(DeFi TVL 7d change - US dollar 5d change)] +0.15·[Elliott phase sin × News: Adoption & partnerships] +1.08·[max(Fear & Greed level, Weekday cos)] | 5.80 | 78% | -16.8% | -4.88 |
| 7 | -0.09·[Correlation to BTC 7d when Return 12h > 0] +0.18·[Volatility of volatility when Options skew 25d > 0] +1.39·[Elliott leg extension × VIX 5d change] | 7.82 | 6% | -0.0% | -0.24 |
| 8 | -0.78·[(Donchian position - Relative strength 7d)] +22.14·[(Fear & Greed level - Long/short account ratio)] -2.97·[News: Regulation × VIX level] +1.46·[(Elliott leg vs prior same-dir - Autocorrelation 3d)] | 5.64 | 69% | -1.1% | -0.61 |
| 9 | +33.48·[(Coin news tone 7d - Long/short account ratio)] +5.31·[Stablecoin supply 7d change] -0.38·[(Coin Wikipedia attention - Elliott phase sin)] +1.53·[US dollar 5d change when Kaufman efficiency > 0] | 5.72 | 69% | +9.5% | 6.49 |
| 10 | +0.15·[Permutation entropy 2d] -0.09·[min(Volatility of volatility, Coin Wikipedia attention)] -0.48·[(Fibonacci level gap - BTC implied vol (DVOL))] +1.41·[Elliott leg extension × VIX 5d change] | 7.27 | 6% | +0.0% | 0.47 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.2% return, Sharpe -6.60, max drawdown 2.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +9.36·Funding carry +2.05·Cascade fade -1.89·Moving-average trend -0.96·Grid -0.62·DCA (buy the dip) | Past best | 6.28 | 78% | -2.1% | -4.65 |
| 2 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 6.48 | 75% | -2.0% | -6.12 |
| 3 | +8.85·Funding carry +1.82·Cascade fade -1.59·DCA (buy the dip) -1.43·Moving-average trend -1.16·Trend-following | Past best | 5.85 | 75% | -2.1% | -6.39 |
| 4 | +10.10·Funding carry -1.91·DCA (buy the dip) -1.87·Moving-average trend -1.21·BTC lead-lag +1.15·Momentum rotation | Past best | 6.11 | 75% | -2.2% | -6.08 |
| 5 | +27.64·Funding carry -8.08·Moving-average trend +7.11·Cascade fade -6.95·Mean reversion -3.66·Pairs / relative value | Past best | 5.87 | 75% | -2.9% | -8.79 |
| 6 | +11.67·Funding carry -3.22·Moving-average trend +1.03·Trend-following -0.96·DCA (buy the dip) +0.91·Cascade fade | Past best | 6.13 | 75% | -2.8% | -6.84 |
| 7 | +23.24·Funding carry +5.99·Cascade fade -5.12·Trend-following -4.39·Moving-average trend +3.90·Grid | Past best | 3.94 | 75% | -2.3% | -6.29 |
| 8 | +16.49·Funding carry +4.80·Cascade fade -3.57·Trend-following -2.67·Moving-average trend +2.49·Pairs / relative value | Past best | 4.15 | 72% | -2.0% | -6.81 |
| 9 | +10.98·Funding carry -3.50·Moving-average trend -2.26·DCA (buy the dip) -1.43·Momentum rotation -1.06·RSI reversion | Past best | 5.49 | 69% | -3.6% | -8.32 |
| 10 | +9.79·Funding carry -1.82·Moving-average trend +1.22·Cascade fade +0.87·Grid -0.79·BTC lead-lag | Past best | 6.21 | 81% | -1.9% | -6.36 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | -2.6% | -2.2% | -2.1% | -2.6% |
| HF 15m formulas (all 15m) | -0.0% | +0.0% | -0.0% | +0.0% |

Species teams on the test window: neural -6.4%; formula -3.9%; style -2.2%.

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
| Hacker News crypto attention | low | 10 | +0.04% | 0.82x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |
| News: Hacks & exploits | low | 16 | +0.03% | 0.85x |

## Luck filter (every check a genome must pass before it can go live)

499 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 45 |
| val drawdown | big losses in practice | 29 |
| exposure | barely trading | 122 |
| months won | one lucky month carrying the rest | 148 |
| up and down markets | only winning in one market direction | 65 |
| deflated Sharpe | best-of-many-tries luck | 494 |
| enough trades | too few bets to judge | 67 |
| t-stat | returns not clearly above zero | 354 |
| both coin groups | edge on only a few coins | 99 |
| early and late | edge in only one stretch of time | 109 |
| reality check | luck from trying thousands of genomes (White's reality check) | 499 |
| beats null | scores luck alone reaches on scrambled history | 90 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -11.24 (Sharpe -3.77). **The bar for real genomes: val score above -11.24.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 5.36 |
| formula | - | - | 6.12 |
| style | - | - | 6.08 |

## What works with what (ledger after 10 batch(es), older votes fade)

Worked best together: Long/short account ratio + Stablecoin supply 7d change (+139.58); News: Adoption & partnerships + Regression projection 14d->3d (+8.76); Skewness 7d + VIX level (+6.70); Hacker News crypto attention + Long/short account ratio (+6.61); News: Regulation + VIX level (+5.34); Fear & Greed level + Weekday cos (+5.03).

Did not work: Fear & Greed 7d change + Funding rate (-1015.65); Stablecoin supply 7d change + US dollar 5d change (-396.69); Long/short account ratio + S&P 500 20d return (-365.08); 10y yield 5d change + News tone 24h (-327.25); Long/short account ratio + Wikipedia attention 7d change (-302.80); Fear & Greed level + Long/short account ratio (-256.18).

**Placebo check:** moon-phase inputs rank 33 and 59 of 93 (attention 0.17 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Permutation entropy 2d, Volume surprise, Coin news mentions 7d, Coin news tone 7d, US dollar 5d change, Nasdaq 5d return.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 6140 | 80.89 | -11.23 |
| 11 | 6110 | 129.89 | -33.07 |
| 12 | 2420 | 15.73 | -0.75 |
| 13 | 4340 | -2.90 | 1.43 |
| 14 | 4260 | 42.54 | -2.42 |
| 15 | 7590 | 9.57 | -0.52 |
| 16 | 1780 | 37.78 | -2.05 |
| 17 | 7390 | 11.41 | 1.88 |
| 18 | 1430 | 11.87 | -13.48 |
| 19 | 1700 | 40.04 | -1.05 |
