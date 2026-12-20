# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.56.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +1.0% | 3.04 | 1.4% |
| Buy & hold, all 6 equal weight | +8.6% | 3.68 | 14.6% |
| Buy & hold, BTC | +8.2% | 3.27 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | style | 5.51 | 5.69 | 5.33 | 0.84 | 0.9% | -2.3% | -7.24 | 2.7% | 78% | -0.07 | 23% |
| 2 | past best | style | 4.42 | 4.13 | 4.70 | 0.70 | 1.0% | -1.1% | -4.25 | 1.3% | 91% | -0.04 | 19% |
| 3 | past best | formula | 6.54 | 6.26 | 6.82 | 0.74 | 2.3% | +3.7% | 4.52 | 3.0% | 81% | -0.08 | 33% |
| 4 | past best | style | 5.61 | 5.59 | 5.64 | 0.83 | 1.8% | -2.4% | -7.68 | 2.6% | 75% | -0.06 | 24% |
| 5 | past best | formula | 6.14 | 5.91 | 6.37 | 0.70 | 3.3% | +7.2% | 5.91 | 4.8% | 78% | 0.11 | 49% |
| 6 | past best | style | 4.95 | 4.93 | 4.98 | 0.78 | 1.3% | -2.4% | -6.30 | 2.7% | 81% | -0.10 | 25% |
| 7 | past best | style | 5.37 | 5.19 | 5.56 | 0.80 | 1.7% | -2.5% | -6.23 | 2.9% | 78% | -0.10 | 28% |
| 8 | HF 15m formulas 15 (formula) | formula | 6.02 | 5.56 | 6.49 | 0.66 | 3.8% | +9.4% | 6.17 | 5.9% | 69% | 0.11 | 62% |
| 9 | past best | style | 5.49 | 5.15 | 5.82 | 0.80 | 1.8% | -2.0% | -4.50 | 3.1% | 75% | -0.14 | 28% |
| 10 | past best | style | 5.51 | 5.52 | 5.49 | 0.83 | 1.3% | -1.9% | -6.17 | 2.1% | 81% | -0.07 | 22% |
| 11 | past best | formula | 5.59 | 5.56 | 5.62 | 0.66 | 4.7% | -1.1% | -0.64 | 6.4% | 69% | -0.50 | 57% |
| 12 | HF 15m formulas 15 (formula) | formula | 6.20 | 5.74 | 6.65 | 0.68 | 2.9% | +5.9% | 6.11 | 4.1% | 69% | 0.11 | 38% |
| 13 | past best | style | 5.73 | 5.49 | 5.98 | 0.83 | 1.4% | -1.7% | -6.76 | 1.9% | 75% | -0.05 | 20% |
| 14 | HF 15m formulas 15 (formula) | formula | 5.51 | 5.39 | 5.63 | 0.64 | 3.2% | +15.2% | 12.89 | 3.1% | 69% | -0.06 | 45% |
| 15 | past best | style | 5.28 | 5.12 | 5.44 | 0.80 | 1.6% | -1.9% | -5.43 | 2.4% | 78% | -0.10 | 24% |

Across all 300 hall-of-fame genomes: median test Sharpe -2.53, 8% positive. Correlation between validation score and test Sharpe: 0.89 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Fear & Greed level | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Funding carry vs market | 1.00 |
| BTC 1d move | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| Hacker News crypto attention | 1.00 |
| Spot ETF net flows 5d | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| DI+ minus DI- | 1.00 |
| Regression slope 14d | 1.00 |
| S&P 500 5d return | 1.00 |
| S&P 500 20d return | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +5.1% return, Sharpe 5.71, max drawdown 2.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.74·[Weekday sin] +29.01·[(Open interest 1d change - Long/short account ratio)] -3.08·[min(News: Adoption & partnerships, Nasdaq 5d return)] -0.90·[(Fear & Greed level - DeFi TVL 7d change)] | 6.54 | 81% | +3.7% | 4.52 |
| 2 | +1.10·[DeFi TVL 7d change] +13.51·[(Wikipedia crypto attention - Long/short account ratio)] -0.56·[min(Regression projection 14d->3d, Funding 7d avg)] -1.00·[max(VIX level, Open interest 1d change)] | 6.14 | 78% | +7.2% | 5.91 |
| 3 | +1.67·[Funding carry vs market × RSI] +1.04·[Fear & Greed level] +34.43·[(Options skew 25d - Long/short account ratio)] +1.28·[VIX level × Funding rate] | 6.02 | 69% | +9.4% | 6.17 |
| 4 | -0.78·[(Donchian position - Relative strength 7d)] +22.14·[(Fear & Greed level - Long/short account ratio)] -2.97·[News: Regulation × VIX level] +1.46·[(Elliott leg vs prior same-dir - Autocorrelation 3d)] | 5.59 | 69% | -1.1% | -0.64 |
| 5 | -0.75·[(Elliott phase sin - Return 7d)] -4.90·[Autocorrelation 3d] +30.58·[(News tone shift (24h vs 7d) - Long/short account ratio)] -0.84·[min(Fear & Greed 7d change, Fear & Greed level)] | 6.20 | 69% | +5.9% | 6.11 |
| 6 | -1.76·[max(Volatility regime, OBV trend)] +0.17·[max(Bollinger %B, ADX trend strength)] +28.05·[(DeFi TVL 7d change - Long/short account ratio)] +0.36·[Return 7d when News tone 24h > 0] | 5.51 | 69% | +15.2% | 12.89 |
| 7 | +0.09·[(Moon phase sin (placebo) - Relative strength 1d)] +22.02·[(Fear & Greed level - Long/short account ratio)] -3.06·[News: Regulation × Kurtosis 7d] +1.35·[min(Elliott leg vs prior same-dir, Hour sin)] | 5.51 | 69% | -1.8% | -1.02 |
| 8 | -3.51·[min(Permutation entropy 2d, News tone shift (24h vs 7d))] +22.86·[(DeFi TVL 7d change - Long/short account ratio)] -1.98·[(Weekday sin - Return 1d)] -0.26·[Stablecoin supply 7d change when Volatility of volatility > 0] | 5.50 | 69% | +11.8% | 10.22 |
| 9 | -4.33·[Long/short account ratio] -0.50·[Correlation to BTC 7d × Halving cycle sin] +0.34·[min(Halving cycle sin, Nasdaq 5d return)] | 5.43 | 72% | +15.9% | 5.49 |
| 10 | +46.16·[(Stablecoin supply 7d change - Long/short account ratio)] -1.89·[Volatility regime × Wikipedia crypto attention] +0.28·[max(DeFi TVL 7d change, S&P 500 20d return)] +2.68·[max(Skewness 7d, Regression slope 3d)] | 5.51 | 69% | +10.1% | 5.79 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.1% return, Sharpe -6.78, max drawdown 2.4%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +16.07·Funding carry -4.02·Moving-average trend +2.63·Cascade fade -2.62·Momentum rotation -2.54·Trend-following | Past best | 5.51 | 78% | -2.3% | -7.24 |
| 2 | +8.64·Funding carry +2.18·Cascade fade -2.05·Moving-average trend +1.43·Pairs / relative value +1.35·Mean reversion | Past best | 4.42 | 91% | -1.1% | -4.25 |
| 3 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 5.61 | 75% | -2.4% | -7.68 |
| 4 | +17.28·Funding carry -7.25·Moving-average trend +4.20·Grid +2.64·Cascade fade -2.06·BTC lead-lag | Past best | 4.95 | 81% | -2.4% | -6.30 |
| 5 | +11.67·Funding carry -3.22·Moving-average trend +1.03·Trend-following -0.96·DCA (buy the dip) +0.91·Cascade fade | Past best | 5.37 | 78% | -2.5% | -6.23 |
| 6 | +9.36·Funding carry +2.05·Cascade fade -1.89·Moving-average trend -0.96·Grid -0.62·DCA (buy the dip) | Past best | 5.49 | 75% | -2.0% | -4.50 |
| 7 | +6.07·Funding carry -1.30·Moving-average trend +1.08·Cascade fade +1.01·Breakout +0.76·DCA (buy the dip) | Past best | 5.51 | 81% | -1.9% | -6.17 |
| 8 | +11.62·Funding carry +2.80·Pairs / relative value +2.13·Mean reversion -1.96·Moving-average trend +1.63·Cascade fade | Past best | 5.73 | 75% | -1.7% | -6.76 |
| 9 | +8.85·Funding carry +1.82·Cascade fade -1.59·DCA (buy the dip) -1.43·Moving-average trend -1.16·Trend-following | Past best | 5.28 | 78% | -1.9% | -5.43 |
| 10 | +20.82·Funding carry +5.60·Cascade fade -4.81·Moving-average trend -3.33·Mean reversion -2.07·Pairs / relative value | Past best | 5.38 | 72% | -2.6% | -6.64 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | -2.6% | -2.8% | -2.6% | -2.5% |
| HF 15m formulas (all 15m) | +10.2% | +10.0% | +9.5% | +6.7% |

Species teams on the test window: neural -6.0%; formula +5.1%; style -2.1%.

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

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 41 |
| val drawdown | big losses in practice | 40 |
| exposure | barely trading | 79 |
| months won | one lucky month carrying the rest | 90 |
| up and down markets | only winning in one market direction | 42 |
| deflated Sharpe | best-of-many-tries luck | 494 |
| enough trades | too few bets to judge | 15 |
| t-stat | returns not clearly above zero | 296 |
| both coin groups | edge on only a few coins | 52 |
| early and late | edge in only one stretch of time | 71 |
| reality check | luck from trying thousands of genomes (White's reality check) | 494 |
| beats null | scores luck alone reaches on scrambled history | 85 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -4.96 (Sharpe 3.42). **The bar for real genomes: val score above -4.96.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 6.04 |
| formula | - | - | 6.29 |
| style | - | - | 5.47 |

## What works with what (ledger after 12 batch(es), older votes fade)

Worked best together: Long/short account ratio + Stablecoin supply 7d change (+1120.57); Long/short account ratio + Options skew 25d (+115.05); Funding carry vs market + Long/short account ratio (+101.22); Coin news tone 7d + Long/short account ratio (+75.12); Long/short account ratio + Open interest 1d change (+69.81); Moon phase cos (placebo) + News tone shift (24h vs 7d) (+37.12).

Did not work: Fear & Greed 7d change + Funding rate (-733.80); Stablecoin supply 7d change + US dollar 5d change (-286.61); 10y yield 5d change + News tone 24h (-236.44); Long/short account ratio + Wikipedia attention 7d change (-218.77); Long/short account ratio + S&P 500 20d return (-173.08); VIX level + Wikipedia attention 7d change (-171.10).

**Placebo check:** moon-phase inputs rank 40 and 41 of 93 (attention 0.15 / 0.05). A high rank would mean genomes are fitting noise.

Least used: Volume surprise, Coin news tone 7d, US dollar 5d change, Coin news mentions 7d, Nasdaq 5d return, Hour sin.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 3760 | 92.95 | -12.88 |
| 11 | 3710 | 139.18 | -34.99 |
| 12 | 1290 | 27.73 | -0.59 |
| 13 | 2100 | 41.12 | 1.80 |
| 14 | 1710 | 40.18 | 0.49 |
| 15 | 9240 | 9.56 | 2.04 |
| 16 | 3490 | 54.19 | 0.40 |
| 17 | 9690 | 14.72 | 0.14 |
| 18 | 3860 | 18.25 | -6.79 |
| 19 | 4260 | 38.81 | -0.69 |
