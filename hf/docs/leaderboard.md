# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.52.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.7% | 6.82 | 2.5% |
| Buy & hold, all 6 equal weight | +16.8% | 6.24 | 14.6% |
| Buy & hold, BTC | +15.0% | 5.17 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 5.00 | 4.45 | 5.55 | 0.50 | 6.0% | +12.9% | 5.57 | 14.1% | 53% | 0.38 | 92% |
| 2 | past best | formula | 5.33 | 5.07 | 5.59 | 0.58 | 2.6% | -3.0% | -4.70 | 4.5% | 66% | -0.18 | 36% |
| 3 | past best | formula | 4.75 | 4.19 | 5.31 | 0.47 | 0.6% | +0.0% | 0.29 | 0.1% | 9% | 0.00 | 1% |
| 4 | past best | neural | 8.36 | 7.16 | 9.55 | 0.01 | 6.8% | +13.3% | 5.94 | 9.0% | 66% | -0.13 | 104% |
| 5 | past best | formula | 4.53 | 5.02 | 4.04 | 0.57 | 0.2% | +0.0% | 0.00 | 0.0% | 12% | 0.00 | 0% |
| 6 | past best | formula | 5.46 | 5.21 | 5.70 | 0.59 | 4.6% | -15.7% | -10.75 | 15.9% | 69% | -0.43 | 68% |
| 7 | past best | formula | 5.07 | 5.14 | 4.99 | 0.58 | 2.8% | -4.5% | -6.60 | 5.2% | 66% | -0.19 | 39% |
| 8 | past best | formula | 5.44 | 5.42 | 5.45 | 0.62 | 2.6% | -4.7% | -7.46 | 4.9% | 72% | -0.17 | 36% |
| 9 | past best | formula | 5.05 | 4.66 | 5.44 | 0.53 | 2.4% | -4.2% | -6.68 | 4.9% | 62% | -0.18 | 35% |
| 10 | HF 5m 2 (chop) | neural | 7.81 | 7.67 | 7.95 | 0.02 | 6.8% | -4.0% | -1.62 | 12.6% | 66% | -0.35 | 103% |
| 11 | past best | formula | 5.27 | 4.89 | 5.65 | 0.55 | 2.3% | -3.9% | -6.74 | 4.3% | 62% | -0.16 | 33% |
| 12 | past best | formula | 5.06 | 5.24 | 4.88 | 0.60 | 2.9% | -4.1% | -5.46 | 5.4% | 62% | -0.21 | 42% |
| 13 | past best | formula | 4.85 | 4.66 | 5.05 | 0.53 | 2.6% | -4.2% | -6.24 | 4.9% | 66% | -0.19 | 38% |
| 14 | past best | neural | 6.43 | 4.94 | 7.91 | 0.00 | 4.6% | +6.8% | 4.66 | 5.9% | 66% | -0.11 | 67% |
| 15 | HF 5m 2 (chop) | neural | 7.21 | 7.48 | 6.93 | 0.02 | 4.8% | +0.2% | 0.34 | 6.7% | 69% | -0.35 | 66% |

Across all 300 hall-of-fame genomes: median test Sharpe -4.43, 13% positive. Correlation between validation score and test Sharpe: 0.75 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 1.00 |
| Regression slope 14d | 1.00 |
| Weekday cos | 1.00 |
| Coin Wikipedia attention | 1.00 |
| S&P 500 20d return | 1.00 |
| Open interest 1d change | 1.00 |
| News tone 24h | 1.00 |
| Kurtosis 7d | 1.00 |
| Fear & Greed level | 1.00 |
| Donchian position | 1.00 |
| S&P 500 5d return | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Funding carry vs market | 1.00 |
| Funding 7d avg | 1.00 |
| Halving cycle sin | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -1.3% return, Sharpe -2.60, max drawdown 3.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.72·[XS rank 30d return × DeFi TVL 7d change] +0.91·[(Stablecoin supply 7d change - Long/short account ratio)] -0.09·[Funding 7d avg when Coin Wikipedia attention > 0] +5.81·[Wikipedia crypto attention × 10y yield 5d change] | 5.00 | 53% | +12.9% | 5.57 |
| 2 | -1.00·[Wikipedia attention 7d change × Halving cycle sin] +32.09·[(Fear & Greed 7d change - Funding rate)] -0.30·[min(Elliott phase cos, Hour cos)] -0.27·[max(Headline volume 24h, Stablecoin supply 7d change)] | 5.33 | 66% | -3.0% | -4.70 |
| 3 | -2.28·[Elliott phase cos × Hour cos] -1.39·[S&P 500 5d return × VIX level] -3.02·[Return 7d when News: Fed & macro > 0] -4.60·[(Ichimoku tenkan-kijun - Variance ratio (Hurst proxy))] | 4.75 | 9% | +0.0% | 0.29 |
| 4 | -1.38·[Wikipedia attention 7d change] -1.30·[(Relative strength 1d - Permutation entropy 2d)] -2.01·[max(Trend 30d (vol-scaled), Autocorrelation 3d)] -53.42·[Long/short account ratio] | 4.53 | 12% | +0.0% | 0.00 |
| 5 | +37.75·[(DeFi TVL 7d change - Funding 7d avg)] +1.20·[Regression projection 14d->3d] -0.37·[DI+ minus DI-] +0.21·[Elliott leg vs prior same-dir] | 5.46 | 69% | -15.7% | -10.75 |
| 6 | +0.11·[(Nasdaq 5d return - Fear & Greed 7d change)] +31.59·[(Fear & Greed 7d change - Funding rate)] +0.06·[Kaufman efficiency × Hour cos] +0.44·[(News tone 24h - BTC hash rate 14d change)] | 5.07 | 66% | -4.5% | -6.60 |
| 7 | -0.11·[min(Moon phase sin (placebo), Variance ratio (Hurst proxy))] +30.53·[(Fear & Greed 7d change - Funding rate)] +0.10·[Elliott leg extension × Hour cos] -0.67·[Headline volume 24h × DeFi TVL 7d change] | 5.44 | 72% | -4.7% | -7.46 |
| 8 | -0.58·[max(Fear & Greed level, Variance ratio (Hurst proxy))] +31.24·[(Fear & Greed 7d change - Funding rate)] +0.15·[Regression slope 3d × Hour cos] +0.29·[Stablecoin supply 7d change] | 5.05 | 62% | -4.2% | -6.68 |
| 9 | -0.22·[(Kurtosis 7d - Fear & Greed 7d change)] +32.13·[(Fear & Greed 7d change - Funding rate)] +0.15·[max(Ichimoku tenkan-kijun, Volume surprise)] -0.43·[min(10y yield 5d change, BTC implied vol (DVOL))] | 5.27 | 62% | -3.9% | -6.74 |
| 10 | -0.14·[Halving cycle cos × Autocorrelation 3d] +31.97·[(Fear & Greed 7d change - Funding rate)] +0.10·[Elliott phase cos when Donchian position > 0] +0.78·[max(BTC implied vol (DVOL), DeFi TVL 7d change)] | 5.06 | 62% | -4.1% | -5.46 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.3% return, Sharpe -8.51, max drawdown 2.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.11·Funding carry +1.47·Grid +1.32·Pairs / relative value -1.01·Momentum rotation +0.58·Cascade fade | Past best | 6.72 | 69% | -2.6% | -10.17 |
| 2 | +4.24·Funding carry -1.00·Moving-average trend -0.67·Trend-following -0.62·RSI reversion +0.53·Pairs / relative value | Past best | 5.57 | 78% | -2.1% | -7.34 |
| 3 | +10.18·Funding carry +1.99·Cascade fade -0.89·Momentum rotation -0.87·RSI reversion -0.85·Trend-following | HF 5m styles | 4.94 | 62% | -2.7% | -9.30 |
| 4 | +4.65·Funding carry -0.96·Trend-following +0.88·Cascade fade -0.63·Momentum rotation -0.62·RSI reversion | Past best | 5.22 | 62% | -2.0% | -6.83 |
| 5 | +4.43·Funding carry +1.27·Cascade fade -1.17·Momentum rotation +0.96·Mean reversion +0.87·Grid | Past best | 4.77 | 69% | -1.9% | -6.67 |
| 6 | +4.12·Funding carry -1.21·Momentum rotation +0.96·Grid +0.82·Cascade fade +0.54·Mean reversion | Past best | 4.91 | 66% | -2.7% | -9.21 |
| 7 | +9.87·Funding carry +1.95·Cascade fade -1.37·Momentum rotation -0.80·Trend-following -0.68·Pairs / relative value | HF 5m styles | 5.10 | 56% | -3.0% | -10.66 |
| 8 | +10.12·Funding carry +2.11·Cascade fade -1.56·Momentum rotation -1.11·Trend-following -0.62·BTC lead-lag | HF 5m styles | 5.05 | 62% | -2.7% | -8.83 |
| 9 | +10.87·Funding carry -1.74·Moving-average trend +1.69·Cascade fade -1.15·Trend-following +0.92·Mean reversion | HF 5m styles | 4.89 | 69% | -2.1% | -7.31 |
| 10 | +9.87·Funding carry +1.94·Cascade fade -1.59·Momentum rotation -1.19·Trend-following +0.65·DCA (buy the dip) | HF 5m styles | 5.12 | 62% | -2.8% | -10.77 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | -1.1% | -1.7% | -2.7% | -5.2% |
| HF 5m styles (all 5m) | +2.4% | +2.6% | +2.0% | +1.6% |

Species teams on the test window: neural +3.3%; formula -1.3%; style -2.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.16x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.85x |
| Long/short account ratio | low | 12 | +0.17% | 1.39x |
| News: Regulation | high | 17 | -0.14% | 1.03x |
| Long/short account ratio | high | 17 | -0.13% | 1.07x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.20x |
| Implied minus realised vol | low | 81 | -0.13% | 1.97x |
| News: Regulation | low | 17 | +0.08% | 0.87x |
| News: Hacks & exploits | high | 17 | +0.08% | 1.19x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.68x |
| Headline volume 24h | low | 17 | -0.04% | 0.68x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.82x |
| News: Fed & macro | low | 11 | -0.04% | 0.62x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.98x |
| News: ETF & institutional | low | 15 | +0.03% | 1.20x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 96 |
| val drawdown | big losses in practice | 2 |
| exposure | barely trading | 117 |
| months won | one lucky month carrying the rest | 310 |
| up and down markets | only winning in one market direction | 106 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 72 |
| t-stat | returns not clearly above zero | 476 |
| both coin groups | edge on only a few coins | 110 |
| early and late | edge in only one stretch of time | 139 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 468 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -1.00 (Sharpe 3.26). **The bar for real genomes: val score above -1.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 7.29 |
| formula | - | - | 6.96 |
| style | - | - | 5.23 |

## What works with what (ledger after 5 batch(es), older votes fade)

Worked best together: Regression projection 14d->3d + US dollar 5d change (+0.46); DI+ minus DI- + DeFi TVL 7d change (+0.14); DI+ minus DI- + Elliott leg vs prior same-dir (+0.08); ADX trend strength + BTC 1h move (-0.00); 10y yield 5d change + News: ETF & institutional (-0.00); BTC on-chain transactions 7d change + Regression slope 14d (-0.00).

Did not work: Fear & Greed 7d change + Funding rate (-1444.55); 10y yield 5d change + News tone 24h (-737.54); Long/short account ratio + S&P 500 20d return (-668.05); Fear & Greed 7d change + S&P 500 5d return (-504.41); DeFi TVL 7d change + US dollar 5d change (-490.22); Long/short account ratio + Wikipedia attention 7d change (-381.12).

**Placebo check:** moon-phase inputs rank 35 and 42 of 93 (attention 0.10 / 0.02). A high rank would mean genomes are fitting noise.

Least used: Fear & Greed 7d change, US dollar 5d change, RSI, Permutation entropy 2d, Coin news tone 7d, Nasdaq 5d return.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 4670 | 57.52 | -8.22 |
| 1 | 4630 | 78.58 | -22.72 |
| 2 | 2360 | 20.29 | -0.33 |
| 3 | 5400 | 19.34 | -3.01 |
| 4 | 3050 | 34.74 | -1.52 |
| 5 | 3300 | 12.59 | -1.63 |
| 6 | 2170 | 41.21 | -2.40 |
| 7 | 5850 | 23.13 | -2.37 |
| 8 | 2400 | 20.64 | -1.28 |
| 9 | 2420 | 33.60 | -3.16 |
