# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.68.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +7.7% | 5.85 | 4.6% |
| Buy & hold, all 6 equal weight | +9.7% | 4.10 | 14.6% |
| Buy & hold, BTC | +8.4% | 3.32 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | style | 6.05 | 6.02 | 6.08 | 0.91 | 1.5% | -2.6% | -8.16 | 2.8% | 81% | -0.06 | 24% |
| 2 | past best | style | 5.51 | 5.46 | 5.56 | 0.89 | 1.3% | -2.9% | -8.62 | 3.1% | 75% | -0.08 | 23% |
| 3 | past best | formula | 7.52 | 6.80 | 8.23 | 0.92 | 0.1% | -0.0% | -0.43 | 0.3% | 6% | -0.01 | 1% |
| 4 | HF 5m styles 5 (style) | style | 4.92 | 4.70 | 5.14 | 0.83 | 1.1% | -2.5% | -8.23 | 2.8% | 78% | -0.07 | 21% |
| 5 | HF 5m 3 (formula) | formula | 6.50 | 6.31 | 6.68 | 0.89 | 3.0% | +7.6% | 6.20 | 4.8% | 72% | 0.11 | 49% |
| 6 | HF 5m styles 5 (style) | style | 5.73 | 5.73 | 5.73 | 0.90 | 1.3% | -2.1% | -6.83 | 2.3% | 78% | -0.07 | 22% |
| 7 | past best | style | 5.68 | 5.43 | 5.93 | 0.88 | 1.6% | -2.8% | -6.97 | 3.2% | 78% | -0.10 | 28% |
| 8 | HF 5m styles 5 (style) | style | 4.70 | 4.41 | 4.99 | 0.81 | 0.9% | -1.4% | -5.43 | 1.6% | 94% | -0.04 | 19% |
| 9 | past best | style | 5.85 | 5.57 | 6.12 | 0.89 | 1.2% | -2.2% | -6.09 | 2.4% | 78% | -0.12 | 21% |
| 10 | HF 5m styles 5 (style) | style | 5.56 | 5.27 | 5.85 | 0.87 | 1.4% | -2.4% | -5.99 | 2.6% | 69% | -0.12 | 22% |
| 11 | past best | neural | 6.50 | 6.34 | 6.66 | 0.01 | 11.7% | +3.0% | 1.26 | 19.9% | 75% | -1.13 | 197% |
| 12 | HF 5m styles 5 (style) | style | 5.63 | 5.71 | 5.56 | 0.90 | 0.9% | -2.5% | -7.89 | 2.7% | 75% | -0.07 | 23% |
| 13 | past best | formula | 5.73 | 5.76 | 5.70 | 0.86 | 7.4% | +17.3% | 5.91 | 11.0% | 62% | 0.24 | 118% |
| 14 | past best | style | 5.87 | 5.49 | 6.25 | 0.89 | 1.5% | -2.3% | -5.16 | 3.1% | 78% | -0.14 | 28% |
| 15 | HF 5m styles 7 (formula) | formula | 6.25 | 6.15 | 6.36 | 0.88 | 2.2% | +4.6% | 5.90 | 3.3% | 69% | 0.11 | 30% |

Across all 299 hall-of-fame genomes: median test Sharpe -3.83, 4% positive. Correlation between validation score and test Sharpe: 0.85 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Regression projection 14d->3d | 1.00 |
| Fear & Greed level | 1.00 |
| S&P 500 20d return | 1.00 |
| Funding carry vs market | 1.00 |
| Regression slope 14d | 1.00 |
| Open interest 1d change | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| Hacker News crypto attention | 1.00 |
| DI+ minus DI- | 1.00 |
| Spot ETF net flows 5d | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.7% return, Sharpe 5.85, max drawdown 4.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.20·[Regression slope 14d when Open interest 1d change > 0] +0.16·[Daily pivot distance × Options skew 25d] +0.48·[Variance ratio (Hurst proxy) × Options skew 25d] +1.51·[Elliott leg extension × VIX 5d change] | 7.52 | 6% | -0.0% | -0.43 |
| 2 | +1.10·[DeFi TVL 7d change] +13.51·[(Wikipedia crypto attention - Long/short account ratio)] -0.56·[min(Regression projection 14d->3d, Funding 7d avg)] -1.00·[max(VIX level, Open interest 1d change)] | 6.50 | 72% | +7.6% | 6.20 |
| 3 | -4.33·[Long/short account ratio] -0.50·[Correlation to BTC 7d × Halving cycle sin] +0.34·[min(Halving cycle sin, Nasdaq 5d return)] | 5.73 | 62% | +17.3% | 5.91 |
| 4 | +42.45·[(Stablecoin supply 7d change - Long/short account ratio)] -0.98·[Halving cycle sin × Hour cos] +0.56·[Regression projection 14d->3d] +0.90·[(News: Fed & macro - Kurtosis 7d)] | 6.25 | 69% | +4.6% | 5.90 |
| 5 | +0.57·[Elliott leg extension] +7.63·[(S&P 500 20d return - Long/short account ratio)] +0.99·[Moon phase sin (placebo) when News: Regulation > 0] +1.48·[Ichimoku tenkan-kijun] | 5.84 | 69% | +5.6% | 4.65 |
| 6 | -1.74·[Weekday sin] +29.01·[(Open interest 1d change - Long/short account ratio)] -3.08·[min(News: Adoption & partnerships, Nasdaq 5d return)] -0.90·[(Fear & Greed level - DeFi TVL 7d change)] | 6.46 | 69% | +3.3% | 4.07 |
| 7 | +0.38·[Same-hour seasonality 60d when DeFi TVL 7d change > 0] -0.89·[(Fear & Greed level - Hacker News crypto attention)] +1.59·[Volatility of volatility × Halving cycle cos] +6.05·[(S&P 500 20d return - Long/short account ratio)] | 5.73 | 69% | +1.7% | 2.10 |
| 8 | -0.78·[(Donchian position - Relative strength 7d)] +22.14·[(Fear & Greed level - Long/short account ratio)] -2.97·[News: Regulation × VIX level] +1.46·[(Elliott leg vs prior same-dir - Autocorrelation 3d)] | 5.91 | 69% | -1.6% | -1.01 |
| 9 | -0.91·[Funding 7d avg] -0.47·[Correlation to BTC 7d] +0.29·[(Stablecoin supply 7d change - Kaufman efficiency)] +7.80·[(S&P 500 20d return - Long/short account ratio)] | 5.87 | 69% | +5.6% | 6.41 |
| 10 | +0.71·[min(Halving cycle sin, S&P 500 5d return)] -5.14·[Long/short account ratio] -0.90·[Moon phase sin (placebo) when Elliott leg extension > 0] +0.20·[(Return 12h - Correlation to BTC 7d)] | 5.70 | 66% | +16.0% | 6.32 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.6% return, Sharpe -8.05, max drawdown 2.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 6.05 | 81% | -2.6% | -8.16 |
| 2 | +27.64·Funding carry -8.08·Moving-average trend +7.11·Cascade fade -6.95·Mean reversion -3.66·Pairs / relative value | Past best | 5.51 | 75% | -2.9% | -8.62 |
| 3 | +9.63·Funding carry +2.33·Pairs / relative value -2.25·Moving-average trend +1.68·Cascade fade -1.25·BTC lead-lag | HF 5m styles | 4.92 | 78% | -2.5% | -8.23 |
| 4 | +6.07·Funding carry -1.30·Moving-average trend +1.08·Cascade fade +1.01·Breakout +0.76·DCA (buy the dip) | HF 5m styles | 5.73 | 78% | -2.1% | -6.83 |
| 5 | +11.67·Funding carry -3.22·Moving-average trend +1.03·Trend-following -0.96·DCA (buy the dip) +0.91·Cascade fade | Past best | 5.68 | 78% | -2.8% | -6.97 |
| 6 | +8.64·Funding carry +2.18·Cascade fade -2.05·Moving-average trend +1.43·Pairs / relative value +1.35·Mean reversion | HF 5m styles | 4.70 | 94% | -1.4% | -5.43 |
| 7 | +10.10·Funding carry -1.91·DCA (buy the dip) -1.87·Moving-average trend -1.21·BTC lead-lag +1.15·Momentum rotation | Past best | 5.85 | 78% | -2.2% | -6.09 |
| 8 | +12.19·Funding carry -2.63·Moving-average trend +1.41·Mean reversion +1.14·Hour-of-day seasonality +1.11·Pairs / relative value | HF 5m styles | 5.56 | 69% | -2.4% | -5.99 |
| 9 | +16.07·Funding carry -4.02·Moving-average trend +2.63·Cascade fade -2.62·Momentum rotation -2.54·Trend-following | HF 5m styles | 5.63 | 75% | -2.5% | -7.89 |
| 10 | +9.36·Funding carry +2.05·Cascade fade -1.89·Moving-average trend -0.96·Grid -0.62·DCA (buy the dip) | Past best | 5.87 | 78% | -2.3% | -5.16 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +7.7% | +7.7% | +8.3% | +8.5% |
| HF 5m styles (all 5m) | -2.0% | -2.0% | -2.1% | -2.3% |

Species teams on the test window: neural -5.5%; formula +7.7%; style -2.6%.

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

499 genomes scored this batch. 45 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 40 |
| val drawdown | big losses in practice | 0 |
| exposure | barely trading | 76 |
| months won | one lucky month carrying the rest | 116 |
| up and down markets | only winning in one market direction | 40 |
| deflated Sharpe | best-of-many-tries luck | 333 |
| enough trades | too few bets to judge | 14 |
| t-stat | returns not clearly above zero | 169 |
| both coin groups | edge on only a few coins | 50 |
| early and late | edge in only one stretch of time | 70 |
| reality check | luck from trying thousands of genomes (White's reality check) | 439 |
| beats null | scores luck alone reaches on scrambled history | 157 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 37.41 | 5.03 |
| formula | - | 26.96 | 4.61 |
| style | - | 33.34 | 3.69 |

## What works with what (ledger after 11 batch(es), older votes fade)

Worked best together: Long/short account ratio + Stablecoin supply 7d change (+723.12); Funding carry vs market + Long/short account ratio (+132.94); Long/short account ratio + Options skew 25d (+38.08); Coin news tone 7d + Long/short account ratio (+35.11); Long/short account ratio + News tone 24h (+31.64); Long/short account ratio + Open interest 1d change (+27.80).

Did not work: Fear & Greed 7d change + Funding rate (-863.30); Stablecoin supply 7d change + US dollar 5d change (-337.18); 10y yield 5d change + News tone 24h (-278.16); Long/short account ratio + S&P 500 20d return (-276.08); Long/short account ratio + Wikipedia attention 7d change (-257.38); VIX level + Wikipedia attention 7d change (-201.29).

**Placebo check:** moon-phase inputs rank 33 and 34 of 93 (attention 0.14 / 0.09). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Coin news mentions 7d, Coin news tone 7d, US dollar 5d change, Nasdaq 5d return, Hour sin.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 5960 | 86.18 | -10.70 |
| 1 | 5870 | 123.46 | -32.48 |
| 2 | 2310 | 27.97 | 0.59 |
| 3 | 6980 | 11.39 | 1.64 |
| 4 | 4060 | 37.46 | -0.80 |
| 5 | 5800 | 28.79 | 1.65 |
| 6 | 3140 | 36.17 | -1.83 |
| 7 | 10010 | 12.34 | 1.37 |
| 8 | 2850 | -2.91 | -3.00 |
| 9 | 3600 | 38.62 | -3.57 |
