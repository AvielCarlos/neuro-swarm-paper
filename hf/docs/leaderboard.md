# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.06.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -2.1% | -5.11 | 3.0% |
| Buy & hold, all 6 equal weight | +8.0% | 3.07 | 14.6% |
| Buy & hold, BTC | +5.6% | 2.10 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 4.94 | 3.59 | 6.30 | 0.40 | 0.3% | -0.3% | -9.70 | 0.4% | 22% | -0.00 | 0% |
| 2 | past best | formula | 3.83 | 3.98 | 3.68 | 0.45 | 0.6% | +0.0% | 0.21 | 0.1% | 9% | 0.00 | 1% |
| 3 | past best | formula | 4.75 | 4.74 | 4.76 | 0.54 | 2.5% | -2.4% | -3.63 | 4.5% | 56% | -0.17 | 36% |
| 4 | past best | formula | 4.79 | 5.07 | 4.51 | 0.58 | 2.8% | -3.9% | -5.48 | 5.2% | 56% | -0.19 | 39% |
| 5 | past best | formula | 4.45 | 4.15 | 4.76 | 0.47 | 2.7% | -3.7% | -5.46 | 4.9% | 56% | -0.19 | 38% |
| 6 | past best | formula | 5.58 | 5.52 | 5.63 | 0.62 | 3.2% | -3.4% | -3.44 | 7.0% | 59% | -0.29 | 35% |
| 7 | past best | formula | 4.15 | 1.74 | 6.57 | 0.21 | 1.4% | -0.2% | -0.22 | 4.9% | 16% | 0.16 | 24% |
| 8 | past best | formula | 4.54 | 4.51 | 4.57 | 0.51 | 2.1% | -3.7% | -6.30 | 4.3% | 56% | -0.16 | 33% |
| 9 | past best | formula | 4.99 | 5.34 | 4.64 | 0.61 | 2.4% | -3.9% | -6.15 | 4.9% | 56% | -0.17 | 36% |
| 10 | past best | formula | 3.21 | 3.83 | 2.60 | 0.43 | 0.1% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 11 | past best | formula | 4.02 | 4.21 | 3.83 | 0.48 | 3.2% | -4.5% | -5.57 | 5.9% | 56% | -0.22 | 45% |
| 12 | past best | formula | 2.78 | 1.93 | 3.62 | 0.23 | 1.2% | +0.9% | 1.82 | 3.2% | 6% | 0.11 | 14% |
| 13 | past best | formula | 4.28 | 4.07 | 4.49 | 0.46 | 2.3% | -3.8% | -5.95 | 4.9% | 56% | -0.17 | 35% |
| 14 | past best | formula | 4.00 | 3.70 | 4.31 | 0.42 | 2.7% | -3.9% | -5.50 | 5.2% | 56% | -0.19 | 39% |
| 15 | past best | formula | 2.47 | 3.01 | 1.92 | 0.34 | 1.2% | +0.0% | 0.00 | 0.0% | 9% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe -5.10, 4% positive. Correlation between validation score and test Sharpe: 0.80 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 1.00 |
| Weekday cos | 1.00 |
| S&P 500 20d return | 1.00 |
| Open interest 1d change | 1.00 |
| Donchian position | 1.00 |
| Kurtosis 7d | 1.00 |
| Regression slope 14d | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Fear & Greed level | 1.00 |
| News tone 24h | 1.00 |
| S&P 500 5d return | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| Bollinger %B | 1.00 |
| Funding carry vs market | 1.00 |
| Stablecoin supply 7d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -2.1% return, Sharpe -5.11, max drawdown 3.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +4.85·[(Fear & Greed level - Elliott leg extension)] +2.48·[(Fear & Greed level - OBV trend)] -7.36·[(BTC 1d move - Skewness 7d)] -14.59·[RSI when Ichimoku cloud distance > 0] | 4.94 | 22% | -0.3% | -9.70 |
| 2 | -2.28·[Elliott phase cos × Hour cos] -1.39·[S&P 500 5d return × VIX level] -3.02·[Return 7d when News: Fed & macro > 0] -4.60·[(Ichimoku tenkan-kijun - Variance ratio (Hurst proxy))] | 3.83 | 9% | +0.0% | 0.21 |
| 3 | -1.00·[Wikipedia attention 7d change × Halving cycle sin] +32.09·[(Fear & Greed 7d change - Funding rate)] -0.30·[min(Elliott phase cos, Hour cos)] -0.27·[max(Headline volume 24h, Stablecoin supply 7d change)] | 4.75 | 56% | -2.4% | -3.63 |
| 4 | +0.11·[(Nasdaq 5d return - Fear & Greed 7d change)] +31.59·[(Fear & Greed 7d change - Funding rate)] +0.06·[Kaufman efficiency × Hour cos] +0.44·[(News tone 24h - BTC hash rate 14d change)] | 4.79 | 56% | -3.9% | -5.48 |
| 5 | -0.97·[VIX level × Halving cycle sin] +31.26·[(Fear & Greed 7d change - Funding rate)] -0.16·[Ichimoku tenkan-kijun] +0.32·[min(Headline volume 24h, DeFi TVL 7d change)] | 4.45 | 56% | -3.7% | -5.46 |
| 6 | +1.60·[Stablecoin supply 7d change] -0.12·[Variance ratio (Hurst proxy) × Fear & Greed level] +4.09·[(News tone 24h - Skewness 7d)] +0.19·[OBV trend × Donchian position] | 5.58 | 59% | -3.4% | -3.44 |
| 7 | -6.58·[Distance from 1d mean × XS rank 30d return] -7.11·[(Elliott leg vs prior same-dir - VIX level)] -2.59·[Correlation to BTC 7d × Volatility regime] -12.56·[max(Ichimoku cloud distance, RSI)] | 4.15 | 16% | -0.2% | -0.22 |
| 8 | -0.22·[(Kurtosis 7d - Fear & Greed 7d change)] +32.13·[(Fear & Greed 7d change - Funding rate)] +0.15·[max(Ichimoku tenkan-kijun, Volume surprise)] -0.43·[min(10y yield 5d change, BTC implied vol (DVOL))] | 4.54 | 56% | -3.7% | -6.30 |
| 9 | -0.11·[min(Moon phase sin (placebo), Variance ratio (Hurst proxy))] +30.53·[(Fear & Greed 7d change - Funding rate)] +0.10·[Elliott leg extension × Hour cos] -0.67·[Headline volume 24h × DeFi TVL 7d change] | 4.99 | 56% | -3.9% | -6.15 |
| 10 | -10.06·[max(Return 1d, Volatility of volatility)] -4.93·[max(Regression slope 3d, Variance ratio (Hurst proxy))] -4.62·[Skewness 7d when Daily pivot distance > 0] -0.70·[News: ETF & institutional when News tone 24h > 0] | 3.21 | 16% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.5% return, Sharpe -6.04, max drawdown 2.4%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.57·Funding carry +0.92·Grid -0.86·Momentum rotation +0.75·Cascade fade +0.50·Pairs / relative value | HF 5m styles | 5.96 | 62% | -2.3% | -7.86 |
| 2 | +4.11·Funding carry +1.47·Grid +1.32·Pairs / relative value -1.01·Momentum rotation +0.58·Cascade fade | HF 5m styles | 6.47 | 59% | -1.7% | -6.06 |
| 3 | +6.44·Funding carry -1.96·Momentum rotation +0.95·DCA (buy the dip) +0.49·Hour-of-day seasonality +0.48·RSI reversion | Past best | 7.54 | 62% | -1.2% | -9.82 |
| 4 | +4.24·Funding carry -1.00·Moving-average trend -0.67·Trend-following -0.62·RSI reversion +0.53·Pairs / relative value | HF 5m styles | 5.58 | 66% | -1.3% | -3.67 |
| 5 | +4.65·Funding carry -0.96·Trend-following +0.88·Cascade fade -0.63·Momentum rotation -0.62·RSI reversion | HF 5m styles | 4.77 | 59% | -1.1% | -3.28 |
| 6 | +4.54·Funding carry -0.71·BTC lead-lag +0.63·Grid -0.60·Momentum rotation +0.50·Mean reversion | HF 5m styles | 4.33 | 56% | -2.2% | -6.02 |
| 7 | +4.12·Funding carry -1.21·Momentum rotation +0.96·Grid +0.82·Cascade fade +0.54·Mean reversion | HF 5m styles | 4.90 | 59% | -1.8% | -4.86 |
| 8 | +4.28·Funding carry +1.29·Grid -1.02·Momentum rotation +0.71·Mean reversion +0.56·DCA (buy the dip) | HF 5m styles | 5.03 | 56% | -1.9% | -6.67 |
| 9 | +4.65·Funding carry -1.06·Momentum rotation +1.00·Cascade fade +0.72·Grid +0.53·Moving-average trend | HF 5m styles | 4.64 | 59% | -2.1% | -5.89 |
| 10 | +3.03·Funding carry +0.86·Mean reversion -0.82·Momentum rotation -0.77·Moving-average trend +0.63·Pairs / relative value | HF 5m styles | 5.10 | 62% | -1.0% | -3.52 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +3.7% | +2.3% | +2.5% | +2.3% |
| HF 5m styles (all 5m) | -1.4% | -1.3% | -1.3% | -1.5% |

Species teams on the test window: neural +2.1%; formula -2.1%; style -1.5%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.16x |
| BTC implied vol (DVOL) | high | 31 | -0.17% | 1.83x |
| Long/short account ratio | low | 12 | +0.17% | 1.39x |
| News: Regulation | high | 17 | -0.14% | 1.03x |
| Long/short account ratio | high | 17 | -0.13% | 1.07x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.21x |
| News: Hacks & exploits | high | 16 | +0.13% | 1.14x |
| Implied minus realised vol | low | 80 | -0.11% | 1.95x |
| News: Regulation | low | 17 | +0.08% | 0.87x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.69x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.83x |
| News: Fed & macro | low | 11 | -0.04% | 0.62x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.98x |
| News: ETF & institutional | low | 15 | +0.03% | 1.21x |
| News: Hacks & exploits | low | 16 | +0.03% | 0.86x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 117 |
| val drawdown | big losses in practice | 2 |
| exposure | barely trading | 144 |
| months won | one lucky month carrying the rest | 352 |
| up and down markets | only winning in one market direction | 125 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 93 |
| t-stat | returns not clearly above zero | 495 |
| both coin groups | edge on only a few coins | 137 |
| early and late | edge in only one stretch of time | 197 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 466 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -1.94 (Sharpe 1.93). **The bar for real genomes: val score above -1.94.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 5.42 |
| formula | - | - | 4.81 |
| style | - | - | 5.74 |

## What works with what (ledger after 3 batch(es), older votes fade)

Worked best together: Correlation to BTC 7d + Volume surprise (-0.01); BTC on-chain transactions 7d change + Regression slope 14d (-0.01); Fear & Greed level + S&P 500 20d return (-0.02); Daily pivot distance + Volume surprise (-0.03); Coin Wikipedia attention + Permutation entropy 2d (-0.05); Coin news mentions 7d + OBV trend (-0.05).

Did not work: Fear & Greed 7d change + Funding rate (-1487.98); Long/short account ratio + S&P 500 20d return (-924.64); Fear & Greed 7d change + US dollar 5d change (-480.07); Long/short account ratio + S&P 500 5d return (-333.59); Long/short account ratio + Wikipedia attention 7d change (-326.00); BTC 1h move + Long/short account ratio (-317.97).

**Placebo check:** moon-phase inputs rank 35 and 38 of 93 (attention 0.20 / 0.11). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, BTC implied vol (DVOL), Fear & Greed 7d change, Permutation entropy 2d, Coin news tone 7d, RSI.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 2690 | 53.21 | -9.11 |
| 1 | 2690 | 67.19 | -34.23 |
| 2 | 1280 | 25.68 | -1.87 |
| 3 | 4970 | 22.26 | -3.00 |
| 4 | 1230 | 25.36 | -3.66 |
| 5 | 5510 | 24.69 | -1.49 |
| 6 | 3380 | 29.98 | -3.86 |
| 7 | 8740 | 24.46 | -1.79 |
| 8 | 7420 | 25.20 | -1.94 |
| 9 | 4410 | 31.15 | -4.90 |
