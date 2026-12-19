# Overnight research leaderboard

History 2022-01-19 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.73.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -11.3% | -3.37 | 15.8% |
| Buy & hold, all 20 equal weight | -40.1% | -4.02 | 50.7% |
| Buy & hold, BTC | -43.2% | -4.90 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.13 | 2.38 | 1.87 | 0.19 | 11.3% | -19.0% | -5.29 | 20.2% | 66% | 0.26 | 36% |
| 2 | Core 1h twin 9 (crossbred) | neural | 1.48 | 1.86 | 1.10 | 0.06 | 12.3% | -7.1% | -2.86 | 9.6% | 63% | 0.14 | 29% |
| 3 | 4h swing 22 (chop) | neural | 1.57 | 1.73 | 1.41 | 0.05 | 9.6% | -10.3% | -3.17 | 15.1% | 68% | 0.25 | 36% |
| 4 | Recent year 1h 52 (chop) | neural | 1.97 | 2.54 | 1.40 | 0.25 | 12.6% | -19.5% | -5.55 | 20.4% | 71% | 0.27 | 34% |
| 5 | Core 1h triplet 12 (bull) | neural | 1.89 | 2.07 | 1.71 | 0.10 | 11.7% | -7.2% | -1.66 | 16.7% | 71% | 0.28 | 48% |
| 6 | Core 1h triplet 12 (bull) | neural | 1.74 | 2.24 | 1.24 | 0.15 | 14.3% | -16.5% | -4.32 | 20.0% | 55% | 0.27 | 36% |
| 7 | past best | neural | 2.23 | 2.23 | 2.24 | 0.14 | 16.2% | -17.6% | -3.73 | 21.3% | 71% | 0.33 | 45% |
| 8 | No mirror 4h 78 (formula) | formula | 1.46 | 1.16 | 1.76 | 0.48 | 12.5% | +13.1% | 3.51 | 4.5% | 68% | 0.05 | 31% |
| 9 | Recent majors 62 (all) | neural | 1.11 | 1.37 | 0.86 | 0.02 | 11.5% | -15.6% | -3.83 | 19.9% | 55% | 0.31 | 46% |
| 10 | past best | neural | 1.53 | 1.73 | 1.32 | 0.05 | 13.7% | -10.0% | -2.24 | 17.7% | 63% | 0.35 | 47% |
| 11 | Core 1h twin 9 (crossbred) | neural | 1.92 | 2.50 | 1.34 | 0.24 | 12.7% | -10.9% | -3.88 | 13.1% | 76% | 0.21 | 35% |
| 12 | Recent year 1h 52 (chop) | neural | 1.06 | 1.19 | 0.93 | 0.01 | 15.2% | -8.1% | -1.90 | 16.5% | 58% | 0.31 | 45% |
| 13 | Core 1h twin 9 (crossbred) | neural | 1.51 | 2.51 | 0.51 | 0.24 | 14.8% | -10.2% | -3.06 | 15.4% | 66% | 0.17 | 45% |
| 14 | Core 1h twin 9 (crossbred) | neural | 1.85 | 2.58 | 1.12 | 0.27 | 15.2% | -6.7% | -1.69 | 12.6% | 68% | 0.22 | 47% |
| 15 | Core 1h twin 9 (crossbred) | neural | 1.13 | 1.53 | 0.73 | 0.03 | 12.2% | -5.1% | -1.50 | 11.8% | 71% | 0.08 | 38% |

Across all 1940 hall-of-fame genomes: median test Sharpe -2.39, 24% positive. Correlation between validation score and test Sharpe: -0.30 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Ichimoku cloud distance | 1.00 |
| MACD hist | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Fibonacci level gap | 1.00 |
| VIX level | 1.00 |
| Skewness 7d | 1.00 |
| Regression slope 3d | 1.00 |
| Nasdaq 5d return | 1.00 |
| Moon phase sin (placebo) | 1.00 |
| Distance from 7d mean | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +5.2% return, Sharpe 1.76, max drawdown 6.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.46 | 68% | +13.1% | 3.51 |
| 2 | -11.39·[(10y yield 5d change - Wikipedia crypto attention)] +1.16·[min(Volatility of volatility, Fear & Greed level)] -0.62·[Autocorrelation 3d] +3.75·[max(News tone shift (24h vs 7d), Elliott phase cos)] | 1.21 | 71% | +0.3% | 0.20 |
| 3 | -0.89·[min(News: Fed & macro, Kurtosis 7d)] +0.81·[S&P 500 20d return when Volatility of volatility > 0] -17.87·[(10y yield 5d change - Wikipedia crypto attention)] | 1.51 | 71% | +2.4% | 0.83 |
| 4 | -12.36·[max(10y yield 5d change, S&P 500 20d return)] +0.84·[Cascade shock (decaying)] +1.54·[(Hacker News crypto attention - Fear & Greed 7d change)] -0.23·[Coin Wikipedia attention when Open interest 1d change > 0] | 1.03 | 58% | +3.5% | 1.07 |
| 5 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 0.92 | 61% | +6.3% | 1.55 |
| 6 | -10.58·[(10y yield 5d change - VIX 5d change)] +0.27·[Elliott leg extension] -1.54·[Open interest 1d change] +0.25·[(Skewness 7d - Return 3d)] | 1.29 | 68% | +1.4% | 0.47 |
| 7 | -10.53·[min(Moon phase cos (placebo), DeFi TVL 7d change)] +0.11·[min(Ichimoku tenkan-kijun, Halving cycle sin)] -0.47·[VIX level] | 1.19 | 53% | -9.2% | -3.20 |
| 8 | +0.57·[RSI × VIX level] +0.70·[(US dollar 5d change - Distance from 7d mean)] -12.05·[max(Trend 30d (vol-scaled), Fear & Greed 7d change)] -2.18·[Hour sin when Return 7d > 0] | 0.13 | 42% | -13.7% | -4.82 |
| 9 | +0.23·[Skewness 7d] +0.71·[Moon phase cos (placebo)] -12.17·[max(Stablecoin supply 7d change, Long/short account ratio)] +0.55·[Same-hour seasonality 60d × Halving cycle cos] | 1.10 | 68% | +28.7% | 6.98 |
| 10 | -10.61·[Moon phase sin (placebo) × VIX level] +0.70·[(Skewness 7d - Volatility of volatility)] +0.55·[max(Distance from 7d mean, Return 3d)] | 0.85 | 55% | -13.9% | -4.49 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -7.7% return, Sharpe -5.31, max drawdown 9.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +11.53·Funding carry -11.05·Trend-following +4.37·Moving-average trend -2.17·Cascade fade -1.81·Grid | Recent year 4h | 0.59 | 55% | -12.0% | -4.82 |
| 2 | +13.35·Funding carry -10.99·Trend-following +4.71·Moving-average trend -3.93·Cascade fade +3.48·Mean reversion | Past best | 0.69 | 63% | -7.7% | -4.87 |
| 3 | -10.22·Trend-following +9.55·Funding carry +5.28·Moving-average trend -3.85·Cascade fade +1.18·Mean reversion | Past best | 0.49 | 47% | -8.6% | -5.38 |
| 4 | +15.15·Funding carry -10.51·Trend-following +9.09·Moving-average trend +3.79·Grid +2.68·Mean reversion | Alts 4h | 0.58 | 53% | -1.5% | -1.54 |
| 5 | +11.51·Funding carry -10.35·Trend-following +6.69·Moving-average trend +1.90·Mean reversion +1.39·Pairs / relative value | Alts 4h | 0.68 | 50% | -8.6% | -6.17 |
| 6 | +14.87·Funding carry -8.55·Trend-following +5.53·Moving-average trend -2.88·Cascade fade +2.75·Grid | Alts 4h | 0.55 | 53% | -10.8% | -6.74 |
| 7 | -10.80·Trend-following +9.70·Funding carry +4.06·Moving-average trend -3.99·Cascade fade +2.30·Momentum rotation | No mirror 1h | 0.55 | 53% | -10.4% | -5.93 |
| 8 | +8.03·Funding carry -6.21·Trend-following +4.10·Moving-average trend -2.55·Cascade fade +1.75·Mean reversion | Past best | 0.69 | 53% | -7.0% | -4.65 |
| 9 | +5.46·Funding carry -4.85·Trend-following -3.23·Cascade fade -0.85·Momentum rotation +0.72·Moving-average trend | Past best | 0.35 | 47% | -11.2% | -5.52 |
| 10 | +13.27·Funding carry -11.30·Trend-following +7.10·Moving-average trend +3.05·Mean reversion -3.00·Cascade fade | Recent year 4h | 0.69 | 53% | -10.3% | -5.43 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -7.8% | -5.4% | -7.7% | -8.1% |
| Core 1h twin (all 1h) | -9.4% | -8.8% | -10.1% | -9.0% |
| Core 1h triplet (all 1h) | -10.6% | -8.3% | -8.2% | -9.6% |
| Bot styles (all 1h) | -10.6% | -9.9% | -12.7% | -10.3% |
| 4h swing (all 4h) | -8.7% | -7.7% | -5.8% | -9.8% |
| 4h swing twin (all 4h) | +8.1% | +9.3% | +9.0% | +7.5% |
| Majors 1h (majors 1h) | -15.7% | -15.2% | -13.9% | -17.8% |
| Majors 4h (majors 4h) | -11.3% | -10.6% | -10.7% | -11.1% |
| Alts 1h (alts 1h) | -10.6% | -10.0% | -12.2% | -10.7% |
| Alts 4h (alts 4h) | -6.0% | -5.4% | -6.1% | -2.9% |
| Recent year 1h (all 1h recent) | -15.5% | -15.9% | -17.2% | -15.5% |
| Recent year 4h (all 4h recent) | -15.9% | -14.4% | -17.2% | -12.1% |
| Recent majors (majors 1h recent) | -11.6% | -12.3% | -13.1% | -12.4% |
| Recent alts (alts 1h recent) | -3.4% | -4.5% | -3.9% | -3.6% |
| No mirror 1h (all 1h) | -1.0% | -2.8% | -1.2% | -0.9% |
| No mirror 4h (all 4h) | -1.8% | -3.3% | -1.9% | -1.9% |

Species teams on the test window: neural -11.3%; formula +5.2%; style -7.7%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| News tone shift (24h vs 7d) | low | 11 | -1.08% | 1.67x |
| Headline volume 24h | high | 34 | +0.91% | 1.32x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| Hacker News crypto attention | high | 20 | -0.57% | 1.22x |
| News tone shift (24h vs 7d) | high | 22 | +0.45% | 0.82x |
| News: Lawsuits & fraud | high | 59 | +0.43% | 1.02x |
| News: Regulation | high | 55 | -0.41% | 1.13x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| News: Adoption & partnerships | high | 58 | +0.34% | 1.03x |
| Hacker News crypto attention | low | 60 | -0.18% | 0.87x |
| News: ETF & institutional | high | 61 | +0.16% | 0.91x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1927 |
| val drawdown | big losses in practice | 1112 |
| exposure | barely trading | 506 |
| months won | one lucky month carrying the rest | 2184 |
| up and down markets | only winning in one market direction | 1058 |
| deflated Sharpe | best-of-many-tries luck | 3179 |
| enough trades | too few bets to judge | 33 |
| t-stat | returns not clearly above zero | 2986 |
| both coin groups | edge on only a few coins | 966 |
| early and late | edge in only one stretch of time | 2174 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3179 |
| beats null | scores luck alone reaches on scrambled history | 3174 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.19 (Sharpe 0.44); Core 1h triplet reached val score -3.00 (Sharpe 0.00); 4h swing twin reached val score -1.34 (Sharpe 0.34); Majors 1h reached val score -0.59 (Sharpe 1.24). **The bar for real genomes: val score above -0.59.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.66 | 2.74 | 1.40 |
| formula | 3.24 | 0.64 | 0.34 |
| style | 1.47 | -0.12 | 0.30 |

## What works with what (ledger after 13 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+752.46); Halving cycle sin + S&P 500 5d return (+627.64); Fear & Greed 7d change + S&P 500 5d return (+487.48); Nasdaq 5d return + Wikipedia crypto attention (+364.42); S&P 500 5d return + Volatility of volatility (+338.27); Market dispersion + S&P 500 5d return (+336.73).

Did not work: Skewness 7d + US dollar 5d change (-872.53); Fear & Greed level + Nasdaq 5d return (-361.17); Options skew 25d + S&P 500 20d return (-321.09); Long/short account ratio + Nasdaq 5d return (-319.08); Moon phase sin (placebo) + S&P 500 20d return (-292.64); Long/short account ratio + VIX level (-259.28).

**Placebo check:** moon-phase inputs rank 14 and 16 of 93 (attention 1.00 / 0.98). A high rank would mean genomes are fitting noise.

Least used: Relative strength 1d, Regression projection 3d->1d, Elliott phase sin, OBV trend, Relative strength 7d, ADX trend strength.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 990 | 14.39 | -0.74 |
| 1 | 1030 | 7.12 | -3.46 |
| 2 | 1010 | 10.37 | -0.86 |
| 3 | 1320 | -2.90 | -1.71 |
| 4 | 990 | 6.58 | -1.84 |
| 5 | 2650 | -0.41 | -1.76 |
| 6 | 1190 | 2.02 | -2.06 |
| 7 | 990 | -1.60 | -2.91 |
| 8 | 970 | 12.32 | -2.43 |
| 9 | 780 | 7.56 | -0.00 |
| 10 | 2270 | -1.29 | -1.60 |
| 11 | 3670 | 1.89 | -1.62 |
| 12 | 1350 | 12.58 | -0.53 |
| 13 | 1390 | -2.90 | -3.00 |
| 14 | 1260 | 7.82 | -0.76 |
| 15 | 880 | 0.87 | -1.72 |
| 16 | 870 | -0.21 | -1.71 |
| 17 | 880 | -2.90 | -1.75 |
| 18 | 3540 | -0.53 | -1.62 |
| 19 | 390 | 7.07 | -0.78 |
| 20 | 880 | 12.49 | -1.63 |
| 21 | 890 | 9.19 | -3.48 |
| 22 | 840 | 12.01 | -0.62 |
| 23 | 1100 | 0.80 | -1.71 |
| 24 | 820 | 6.62 | -1.14 |
| 25 | 3240 | -0.92 | -1.42 |
| 26 | 1750 | 0.14 | -1.58 |
| 27 | 1160 | -0.89 | -1.74 |
| 28 | 1160 | 6.76 | -1.31 |
| 29 | 990 | 7.71 | -1.32 |
| 30 | 1420 | 12.14 | -1.55 |
| 31 | 1410 | 7.41 | -3.07 |
| 32 | 1410 | 7.17 | -0.77 |
| 33 | 1920 | 3.96 | -1.87 |
| 34 | 1840 | 11.75 | -0.59 |
| 35 | 6480 | 0.86 | -1.53 |
| 36 | 3440 | -1.43 | -1.51 |
| 37 | 2250 | -2.90 | -1.79 |
| 38 | 2120 | 11.65 | -1.57 |
| 39 | 2660 | 8.70 | -1.00 |
| 40 | 1010 | 11.32 | -1.37 |
| 41 | 1010 | 6.97 | -3.66 |
| 42 | 990 | 10.13 | -0.98 |
| 43 | 1320 | -0.91 | -1.89 |
| 44 | 1060 | 9.05 | -1.05 |
| 45 | 3380 | 1.55 | -1.64 |
| 46 | 2180 | 4.44 | -0.83 |
| 47 | 1410 | 2.42 | -1.82 |
| 48 | 1410 | 10.36 | -1.77 |
| 49 | 1330 | 8.10 | -1.02 |
| 50 | 1600 | 22.52 | -1.46 |
| 51 | 2000 | 19.06 | -3.79 |
| 52 | 1070 | 16.73 | -0.47 |
| 53 | 1430 | 3.79 | -1.85 |
| 54 | 1200 | 16.91 | -1.04 |
| 55 | 3610 | 5.26 | -1.63 |
| 56 | 1850 | 5.47 | -1.06 |
| 57 | 1380 | 13.04 | -2.49 |
| 58 | 1300 | 13.39 | -1.94 |
| 59 | 1290 | 16.15 | -0.72 |
| 60 | 1400 | 4.80 | -1.55 |
| 61 | 4480 | 2.87 | -1.69 |
| 62 | 1060 | 14.50 | -0.99 |
| 63 | 1510 | 21.30 | -3.58 |
| 64 | 930 | 13.45 | -1.80 |
| 65 | 2090 | 2.31 | -2.00 |
| 66 | 3430 | -0.32 | -1.48 |
| 67 | 1390 | 9.63 | -2.00 |
| 68 | 2420 | 25.98 | -2.22 |
| 69 | 1300 | 17.20 | -1.29 |
| 70 | 590 | 13.83 | -1.36 |
| 71 | 590 | 9.23 | -3.27 |
| 72 | 670 | -0.87 | -1.49 |
| 73 | 2430 | 1.57 | -1.13 |
| 74 | 400 | 5.42 | -1.20 |
| 75 | 1150 | 6.67 | -1.79 |
| 76 | 1190 | 13.23 | -0.86 |
| 77 | 1930 | -0.15 | -1.78 |
| 78 | 2880 | 2.27 | -0.80 |
| 79 | 990 | 7.85 | -1.09 |
