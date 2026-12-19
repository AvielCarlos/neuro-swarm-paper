# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.89.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -9.1% | -6.36 | 10.8% |
| Buy & hold, all 6 equal weight | +13.0% | 5.04 | 14.6% |
| Buy & hold, BTC | +10.4% | 3.82 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 8.53 | 8.45 | 8.60 | 0.63 | 6.7% | -17.6% | -9.46 | 20.1% | 78% | -0.39 | 19% |
| 2 | HF 15m formulas 15 (formula) | formula | 8.52 | 8.46 | 8.57 | 0.64 | 5.9% | -15.5% | -5.09 | 19.4% | 78% | -1.18 | 117% |
| 3 | past best | formula | 5.27 | 4.91 | 5.64 | 0.24 | 5.4% | +8.0% | 3.75 | 14.2% | 75% | 0.34 | 92% |
| 4 | HF 15m formulas 15 (formula) | formula | 6.66 | 6.25 | 7.06 | 0.38 | 3.2% | -6.9% | -4.93 | 8.9% | 72% | -0.53 | 55% |
| 5 | HF 15m formulas 15 (formula) | formula | 7.18 | 6.55 | 7.82 | 0.41 | 3.6% | -11.1% | -7.69 | 12.5% | 72% | -0.57 | 54% |
| 6 | past best | formula | 5.95 | 6.84 | 5.06 | 0.45 | 2.9% | -9.4% | -4.91 | 11.5% | 59% | -0.73 | 74% |
| 7 | HF 15m formulas 17 (formula) | formula | 5.07 | 6.16 | 3.99 | 0.35 | 0.0% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 8 | past best | formula | 4.18 | 3.87 | 4.50 | 0.16 | 2.3% | -4.0% | -5.29 | 5.4% | 62% | -0.22 | 42% |
| 9 | past best | formula | 4.94 | 3.63 | 6.25 | 0.14 | 0.6% | +0.0% | 0.19 | 0.1% | 9% | 0.00 | 1% |
| 10 | HF 15m formulas 15 (formula) | formula | 3.62 | 3.61 | 3.62 | 0.14 | 3.9% | +13.0% | 8.07 | 8.1% | 62% | -0.01 | 61% |
| 11 | past best | formula | 6.56 | 6.66 | 6.46 | 0.43 | 2.5% | -7.0% | -7.79 | 7.2% | 59% | -0.23 | 40% |
| 12 | past best | formula | 3.90 | 3.69 | 4.12 | 0.14 | 2.4% | -5.0% | -6.31 | 6.0% | 62% | -0.23 | 45% |
| 13 | past best | formula | 3.87 | 3.82 | 3.91 | 0.15 | 2.5% | -4.9% | -6.07 | 5.9% | 62% | -0.24 | 46% |
| 14 | past best | formula | 3.93 | 3.68 | 4.17 | 0.14 | 2.0% | -3.9% | -5.72 | 4.9% | 59% | -0.21 | 38% |
| 15 | past best | formula | 4.13 | 3.65 | 4.61 | 0.14 | 2.2% | -4.7% | -6.73 | 5.2% | 59% | -0.21 | 39% |

Across all 300 hall-of-fame genomes: median test Sharpe -3.95, 9% positive. Correlation between validation score and test Sharpe: 0.87 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 1.00 |
| Weekday cos | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |
| S&P 500 20d return | 1.00 |
| Donchian position | 1.00 |
| S&P 500 5d return | 1.00 |
| Hour cos | 1.00 |
| Regression slope 14d | 1.00 |
| Fear & Greed level | 1.00 |
| Halving cycle sin | 1.00 |
| BTC 1d move | 1.00 |
| Long/short account ratio | 1.00 |
| Ichimoku cloud distance | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -9.1% return, Sharpe -6.36, max drawdown 10.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.22·[(Headline volume 24h - Hour cos)] +53.70·[(DeFi TVL 7d change - US dollar 5d change)] +0.15·[Elliott phase sin × News: Adoption & partnerships] +1.08·[max(Fear & Greed level, Weekday cos)] | 8.53 | 78% | -17.6% | -9.46 |
| 2 | +0.29·[(Headline volume 24h - Ichimoku tenkan-kijun)] +50.08·[(DeFi TVL 7d change - US dollar 5d change)] +1.63·[Regression projection 14d->3d when News: Adoption & partnerships > 0] +1.08·[max(Autocorrelation 3d, VIX level)] | 8.52 | 78% | -15.5% | -5.09 |
| 3 | -1.72·[XS rank 30d return × DeFi TVL 7d change] +0.91·[(Stablecoin supply 7d change - Long/short account ratio)] -0.09·[Funding 7d avg when Coin Wikipedia attention > 0] +5.81·[Wikipedia crypto attention × 10y yield 5d change] | 5.27 | 75% | +8.0% | 3.75 |
| 4 | +0.81·[(Wikipedia attention 7d change - News: Adoption & partnerships)] +23.05·[(DeFi TVL 7d change - US dollar 5d change)] +0.24·[DeFi TVL 7d change × Elliott leg vs prior same-dir] +1.31·[Market dispersion × XS rank 30d return] | 6.66 | 72% | -6.9% | -4.93 |
| 5 | +1.04·[max(Wikipedia attention 7d change, Wikipedia crypto attention)] +22.81·[(DeFi TVL 7d change - US dollar 5d change)] +0.22·[Implied minus realised vol] +1.31·[Market dispersion] | 7.18 | 72% | -11.1% | -7.69 |
| 6 | -0.41·[(10y yield 5d change - Headline volume 24h)] -0.07·[(Stablecoin supply 7d change - OBV trend)] -3.53·[(US dollar 5d change - DeFi TVL 7d change)] -0.72·[Moon phase cos (placebo)] | 5.95 | 59% | -9.4% | -4.91 |
| 7 | -1.88·[max(BTC on-chain transactions 7d change, Distance from 7d mean)] -2.17·[Ichimoku tenkan-kijun] -3.04·[Moon phase cos (placebo)] -0.72·[min(Elliott leg extension, Daily pivot distance)] | 5.07 | 6% | +0.0% | 0.00 |
| 8 | -0.14·[Halving cycle cos × Autocorrelation 3d] +31.97·[(Fear & Greed 7d change - Funding rate)] +0.10·[Elliott phase cos when Donchian position > 0] +0.78·[max(BTC implied vol (DVOL), DeFi TVL 7d change)] | 4.18 | 62% | -4.0% | -5.29 |
| 9 | -2.28·[Elliott phase cos × Hour cos] -1.39·[S&P 500 5d return × VIX level] -3.02·[Return 7d when News: Fed & macro > 0] -4.60·[(Ichimoku tenkan-kijun - Variance ratio (Hurst proxy))] | 4.94 | 9% | +0.0% | 0.19 |
| 10 | +1.14·[(10y yield 5d change - Funding carry vs market)] +48.48·[News tone 24h × Headline volume 24h] -1.81·[Regression slope 3d when Ichimoku tenkan-kijun > 0] | 3.62 | 62% | +13.0% | 8.07 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.9% return, Sharpe -6.82, max drawdown 2.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +9.61·Funding carry +1.98·Cascade fade -1.67·Trend-following -0.86·Pairs / relative value -0.42·BTC lead-lag | Past best | 5.42 | 66% | -1.5% | -5.44 |
| 2 | +4.24·Funding carry -1.00·Moving-average trend -0.67·Trend-following -0.62·RSI reversion +0.53·Pairs / relative value | Past best | 4.85 | 62% | -1.8% | -6.50 |
| 3 | +10.99·Funding carry -2.38·Moving-average trend +1.76·Pairs / relative value +1.22·Cascade fade -1.04·Trend-following | Past best | 4.60 | 62% | -2.0% | -6.96 |
| 4 | +10.87·Funding carry -1.74·Moving-average trend +1.69·Cascade fade -1.15·Trend-following +0.92·Mean reversion | Past best | 4.22 | 69% | -1.7% | -6.04 |
| 5 | +10.98·Funding carry -2.59·Moving-average trend +1.87·Pairs / relative value +1.39·Cascade fade -1.10·Trend-following | Past best | 4.32 | 62% | -2.4% | -7.42 |
| 6 | +10.00·Trend-following +7.03·Pairs / relative value +3.87·Grid -3.28·Momentum rotation -2.79·BTC lead-lag | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +8.13·Trend-following -4.53·Moving-average trend +4.05·Grid -3.78·Momentum rotation -2.63·BTC lead-lag | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +7.22·Pairs / relative value +6.84·Trend-following -5.15·Moving-average trend +4.23·Cascade fade +3.76·Grid | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +9.26·Trend-following +4.57·Cascade fade +4.51·Grid -4.19·Moving-average trend -2.59·BTC lead-lag | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +10.03·Trend-following +6.39·Pairs / relative value +4.25·Grid -3.92·BTC lead-lag -3.46·Funding carry | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | -0.5% | -0.2% | -0.8% | -3.0% |
| HF 15m formulas (all 15m) | -13.3% | -13.4% | -12.9% | -13.0% |

Species teams on the test window: neural -6.1%; formula -9.1%; style -1.9%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.15x |
| BTC implied vol (DVOL) | high | 31 | -0.22% | 1.87x |
| Long/short account ratio | low | 12 | +0.17% | 1.38x |
| Implied minus realised vol | low | 81 | -0.16% | 2.01x |
| News: Regulation | high | 17 | -0.14% | 1.03x |
| Long/short account ratio | high | 17 | -0.13% | 1.06x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.20x |
| News: Regulation | low | 17 | +0.08% | 0.87x |
| Headline volume 24h | low | 17 | -0.08% | 0.74x |
| News: Hacks & exploits | high | 17 | +0.05% | 1.23x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.68x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.82x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.98x |
| News: ETF & institutional | low | 15 | +0.03% | 1.20x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 114 |
| val drawdown | big losses in practice | 7 |
| exposure | barely trading | 133 |
| months won | one lucky month carrying the rest | 417 |
| up and down markets | only winning in one market direction | 128 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 113 |
| t-stat | returns not clearly above zero | 474 |
| both coin groups | edge on only a few coins | 155 |
| early and late | edge in only one stretch of time | 184 |
| reality check | luck from trying thousands of genomes (White's reality check) | 498 |
| beats null | scores luck alone reaches on scrambled history | 95 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -8.09 (Sharpe 1.47). **The bar for real genomes: val score above -8.09.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 30.81 | 2.67 |
| formula | - | 28.21 | 7.35 |
| style | - | 27.49 | 3.62 |

## What works with what (ledger after 6 batch(es), older votes fade)

Worked best together: News: Adoption & partnerships + Regression projection 14d->3d (+4.13); Fear & Greed level + Weekday cos (+2.73); Wikipedia attention 7d change + Wikipedia crypto attention (+0.82); Headline volume 24h + Hour cos (+0.55); Elliott phase sin + News: Adoption & partnerships (+0.37); Elliott phase cos + Implied minus realised vol (+0.17).

Did not work: Fear & Greed 7d change + Funding rate (-1452.55); 10y yield 5d change + News tone 24h (-626.91); Long/short account ratio + Wikipedia attention 7d change (-580.06); Long/short account ratio + S&P 500 20d return (-567.85); DeFi TVL 7d change + US dollar 5d change (-557.98); Long/short account ratio + Stablecoin supply 7d change (-533.47).

**Placebo check:** moon-phase inputs rank 32 and 59 of 93 (attention 0.06 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, RSI, News: Lawsuits & fraud, Coin news tone 7d, BTC 1h move, Nasdaq 5d return.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 6070 | 84.26 | -6.26 |
| 11 | 6160 | 135.83 | -30.11 |
| 12 | 2430 | 25.23 | -2.31 |
| 13 | 4520 | -2.83 | -2.97 |
| 14 | 4370 | 41.51 | -2.96 |
| 15 | 9980 | 15.53 | 2.45 |
| 16 | 3500 | 34.50 | -3.80 |
| 17 | 9380 | 9.48 | 0.49 |
| 18 | 3880 | 24.77 | -8.19 |
| 19 | 4350 | 33.26 | -4.36 |
