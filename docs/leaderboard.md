# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.79.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -5.4% | -2.23 | 11.0% |
| Buy & hold, all 20 equal weight | -41.3% | -4.19 | 50.7% |
| Buy & hold, BTC | -44.0% | -5.04 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Majors 1h 34 (crossbred) | neural | 2.13 | 2.49 | 1.77 | 0.02 | 10.5% | -10.2% | -4.09 | 12.9% | 92% | 0.12 | 47% |
| 2 | Bot styles 19 (crossbred) | neural | 1.89 | 1.88 | 1.90 | 0.00 | 13.4% | -8.5% | -2.75 | 12.8% | 89% | 0.20 | 45% |
| 3 | past best | neural | 1.98 | 2.09 | 1.87 | 0.00 | 13.6% | -6.9% | -2.08 | 12.4% | 79% | 0.17 | 49% |
| 4 | past best | neural | 2.01 | 1.93 | 2.09 | 0.00 | 11.3% | +5.8% | 1.96 | 5.8% | 87% | 0.02 | 46% |
| 5 | past best | neural | 2.07 | 2.04 | 2.10 | 0.00 | 12.3% | -7.7% | -2.36 | 14.4% | 82% | 0.10 | 51% |
| 6 | 4h swing twin 29 (crossbred) | neural | 2.16 | 2.29 | 2.02 | 0.01 | 14.4% | -5.2% | -1.19 | 13.7% | 92% | 0.00 | 46% |
| 7 | past best | neural | 1.87 | 2.11 | 1.63 | 0.00 | 10.4% | -8.2% | -2.73 | 12.6% | 84% | 0.13 | 46% |
| 8 | Alts 1h 44 (crossbred) | neural | 2.58 | 2.15 | 3.01 | 0.01 | 12.8% | +9.7% | 2.56 | 6.5% | 92% | -0.08 | 46% |
| 9 | past best | neural | 2.37 | 2.44 | 2.30 | 0.01 | 12.9% | -0.9% | -0.16 | 11.5% | 84% | 0.08 | 45% |
| 10 | Core 1h 4 (crossbred) | neural | 2.17 | 2.23 | 2.11 | 0.01 | 13.0% | +8.3% | 2.35 | 6.7% | 84% | -0.00 | 48% |
| 11 | Recent alts 69 (crossbred) | neural | 2.35 | 2.22 | 2.47 | 0.01 | 11.8% | +2.5% | 0.82 | 9.3% | 82% | 0.07 | 50% |
| 12 | past best | neural | 1.92 | 2.06 | 1.78 | 0.00 | 12.9% | -4.1% | -0.97 | 11.7% | 82% | -0.04 | 46% |
| 13 | Core 1h 4 (crossbred) | neural | 2.31 | 2.15 | 2.48 | 0.01 | 10.8% | -7.9% | -2.25 | 13.0% | 74% | 0.22 | 47% |
| 14 | past best | neural | 2.08 | 2.16 | 1.99 | 0.01 | 11.1% | -4.1% | -1.08 | 7.4% | 87% | 0.13 | 48% |
| 15 | Alts 1h 44 (crossbred) | neural | 2.04 | 1.81 | 2.28 | 0.00 | 12.6% | +4.7% | 1.53 | 7.9% | 84% | 0.02 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe -1.60, 35% positive. Correlation between validation score and test Sharpe: -0.15 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Fibonacci level gap | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Moon phase cos (placebo) | 0.99 |
| MACD hist | 0.90 |
| Skewness 7d | 0.90 |
| Funding rate | 0.90 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +6.9% return, Sharpe 1.83, max drawdown 7.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.91 | 87% | +23.5% | 4.77 |
| 2 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.53 | 66% | +15.1% | 3.18 |
| 3 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.15 | 58% | +5.6% | 1.40 |
| 4 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.14 | 66% | -0.6% | 0.02 |
| 5 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.22 | 66% | -7.7% | -1.76 |
| 6 | +1.10·[Regression slope 14d when Options skew 25d > 0] -1.18·[Fibonacci level gap when Weekday cos > 0] -34.99·[(10y yield 5d change - Wikipedia crypto attention)] +1.10·[VIX level] | 1.51 | 68% | +2.0% | 0.68 |
| 7 | -0.65·[min(Regression slope 14d, BTC 1d move)] -0.09·[max(Return 1d, Regression slope 3d)] -41.47·[(10y yield 5d change - Wikipedia crypto attention)] -2.25·[(Fear & Greed level - Moon phase sin (placebo))] | 1.47 | 71% | +0.1% | 0.13 |
| 8 | +0.82·[min(VIX level, Regression slope 14d)] +1.04·[min(News: Adoption & partnerships, Regression slope 3d)] -20.05·[(10y yield 5d change - Wikipedia crypto attention)] +1.71·[max(Variance ratio (Hurst proxy), DeFi TVL 7d change)] | 1.41 | 68% | +2.1% | 0.65 |
| 9 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.56 | 71% | +12.6% | 3.40 |
| 10 | -0.89·[min(News: Fed & macro, Kurtosis 7d)] +0.81·[S&P 500 20d return when Volatility of volatility > 0] -17.87·[(10y yield 5d change - Wikipedia crypto attention)] | 1.57 | 71% | +2.1% | 0.72 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -8.0% return, Sharpe -5.37, max drawdown 9.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -13.58·Funding carry -5.08·Trend-following +3.43·Moving-average trend +2.83·Mean reversion +1.42·Pairs / relative value | Past best | 0.70 | 55% | -11.5% | -5.56 |
| 2 | +21.85·Funding carry -11.37·Trend-following +7.64·Moving-average trend +3.53·Mean reversion +2.36·Momentum rotation | Past best | 0.93 | 55% | +0.6% | 0.60 |
| 3 | +12.71·Funding carry -10.65·Trend-following +3.29·Moving-average trend -1.80·Cascade fade -1.52·Grid | Past best | 0.56 | 53% | -6.4% | -5.60 |
| 4 | +22.12·Funding carry -8.91·Trend-following +3.52·Moving-average trend +1.26·Momentum rotation -1.21·Cascade fade | Core 1h triplet | 0.79 | 58% | -11.2% | -4.85 |
| 5 | -12.17·Funding carry -6.64·Trend-following +3.13·Moving-average trend +2.05·Pairs / relative value +1.84·Mean reversion | Past best | 0.60 | 55% | -11.7% | -5.62 |
| 6 | +20.38·Funding carry -9.57·Trend-following +5.46·Moving-average trend +4.08·Momentum rotation +2.06·Pairs / relative value | Bot styles | 0.76 | 47% | +4.3% | 3.55 |
| 7 | -7.49·Trend-following +4.96·Moving-average trend +2.09·Pairs / relative value +1.58·Mean reversion +1.57·Momentum rotation | Past best | 0.54 | 55% | -14.9% | -4.85 |
| 8 | +13.35·Funding carry -10.99·Trend-following +4.71·Moving-average trend -3.93·Cascade fade +3.48·Mean reversion | Past best | 0.58 | 58% | -7.8% | -4.87 |
| 9 | +11.66·Funding carry -9.01·Trend-following +6.38·Moving-average trend +2.40·DCA (buy the dip) +1.33·Mean reversion | Past best | 0.70 | 50% | -7.1% | -5.94 |
| 10 | +21.32·Funding carry -10.77·Trend-following +4.40·Moving-average trend +4.10·Pairs / relative value +1.43·Mean reversion | Bot styles | 0.73 | 58% | -6.4% | -3.98 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +2.3% | +2.3% | +1.6% | +2.6% |
| Core 1h twin (all 1h) | +2.2% | +2.3% | +1.9% | +1.3% |
| Core 1h triplet (all 1h) | +4.9% | +6.8% | +2.7% | +6.1% |
| Bot styles (all 1h) | -10.4% | -10.7% | -15.9% | -8.3% |
| 4h swing (all 4h) | -1.8% | +1.0% | -2.5% | -1.6% |
| 4h swing twin (all 4h) | +1.1% | +3.4% | +1.9% | +1.9% |
| Majors 1h (majors 1h) | +2.1% | +3.6% | +7.9% | +0.1% |
| Majors 4h (majors 4h) | -10.1% | -8.8% | -8.2% | -12.1% |
| Alts 1h (alts 1h) | +6.1% | +6.7% | +7.9% | +5.9% |
| Alts 4h (alts 4h) | +4.5% | +5.7% | +6.9% | +2.9% |
| Recent year 1h (all 1h recent) | -10.3% | -10.3% | -18.0% | -10.0% |
| Recent year 4h (all 4h recent) | -0.7% | +0.4% | -0.6% | -1.0% |
| Recent majors (majors 1h recent) | -12.2% | -12.4% | -13.9% | -12.6% |
| Recent alts (alts 1h recent) | +2.5% | +3.1% | +1.5% | +2.8% |
| No mirror 1h (all 1h) | -9.6% | -9.1% | -8.4% | -9.2% |
| No mirror 4h (all 4h) | -4.8% | -4.8% | -7.9% | -2.3% |

Species teams on the test window: neural -5.4%; formula +6.9%; style -8.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| Headline volume 24h | high | 60 | +0.61% | 1.33x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| Hacker News crypto attention | high | 23 | -0.34% | 1.24x |
| News: Lawsuits & fraud | high | 107 | +0.24% | 1.01x |
| News: Adoption & partnerships | high | 102 | +0.24% | 0.98x |
| News: ETF & institutional | high | 121 | +0.17% | 0.94x |
| News tone shift (24h vs 7d) | low | 19 | -0.16% | 1.48x |
| BTC implied vol (DVOL) | high | 33 | +0.14% | 1.26x |
| Hacker News crypto attention | low | 75 | -0.10% | 0.89x |
| News: Hacks & exploits | high | 96 | +0.10% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1608 |
| val drawdown | big losses in practice | 625 |
| exposure | barely trading | 436 |
| months won | one lucky month carrying the rest | 1723 |
| up and down markets | only winning in one market direction | 878 |
| deflated Sharpe | best-of-many-tries luck | 3168 |
| enough trades | too few bets to judge | 10 |
| t-stat | returns not clearly above zero | 2368 |
| both coin groups | edge on only a few coins | 592 |
| early and late | edge in only one stretch of time | 1735 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3149 |
| beats null | scores luck alone reaches on scrambled history | 2403 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.10 (Sharpe 0.40); Core 1h triplet reached val score -2.20 (Sharpe 0.42); 4h swing twin reached val score -1.61 (Sharpe 0.22); Majors 1h reached val score -1.90 (Sharpe 0.75). **The bar for real genomes: val score above -1.10.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.36 | 2.54 | 1.48 |
| formula | 2.45 | 1.18 | 1.90 |
| style | 1.12 | 0.08 | 0.96 |

## What works with what (ledger after 20 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+226.07); Fear & Greed 7d change + S&P 500 5d return (+152.67); Halving cycle sin + S&P 500 5d return (+149.96); Market dispersion + S&P 500 5d return (+104.36); Nasdaq 5d return + S&P 500 5d return (+91.15); Funding carry vs market + S&P 500 5d return (+63.75).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-2049.22); 10y yield 5d change + VIX 5d change (-1899.42); Nasdaq 5d return + US dollar 5d change (-1430.18); 10y yield 5d change + Moon phase sin (placebo) (-1354.12); 10y yield 5d change + S&P 500 5d return (-1335.27); 10y yield 5d change + US dollar 5d change (-1296.58).

**Placebo check:** moon-phase inputs rank 12 and 30 of 93 (attention 0.99 / 0.15). A high rank would mean genomes are fitting noise.

Least used: Elliott phase sin, Elliott phase cos, Wikipedia attention 7d change, Regression projection 3d->1d, Relative strength 7d, ADX trend strength.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 530 | 13.13 | -0.61 |
| 1 | 530 | 8.15 | -3.46 |
| 2 | 520 | 10.13 | -0.01 |
| 3 | 590 | -2.55 | -1.78 |
| 4 | 400 | 7.37 | 0.68 |
| 5 | 2410 | 1.79 | -1.57 |
| 6 | 660 | -1.17 | -1.17 |
| 7 | 590 | -2.90 | -2.81 |
| 8 | 590 | 11.63 | -1.32 |
| 9 | 400 | 9.36 | 0.36 |
| 10 | 2420 | 0.01 | -0.99 |
| 11 | 3600 | -0.03 | -1.69 |
| 12 | 1440 | 14.35 | -0.76 |
| 13 | 1440 | -2.90 | -2.20 |
| 14 | 1350 | 6.30 | 0.61 |
| 15 | 4060 | 0.90 | -1.57 |
| 16 | 4040 | 1.65 | -1.03 |
| 17 | 4100 | 1.25 | -1.61 |
| 18 | 5860 | 3.24 | -1.46 |
| 19 | 1370 | 7.82 | 0.84 |
| 20 | 1270 | 13.32 | -0.81 |
| 21 | 1280 | 9.48 | -3.36 |
| 22 | 1270 | 12.60 | 0.09 |
| 23 | 2120 | -2.90 | -1.76 |
| 24 | 1440 | 8.70 | 0.24 |
| 25 | 2740 | 1.85 | -1.57 |
| 26 | 660 | 1.24 | -1.00 |
| 27 | 600 | 0.78 | -1.75 |
| 28 | 600 | 3.55 | -1.86 |
| 29 | 410 | 6.33 | 0.92 |
| 30 | 950 | 11.76 | -1.44 |
| 31 | 950 | 6.70 | -3.37 |
| 32 | 940 | 6.12 | -1.50 |
| 33 | 1230 | 1.53 | -1.74 |
| 34 | 900 | 9.52 | 0.29 |
| 35 | 5190 | 0.86 | -1.53 |
| 36 | 2870 | 3.05 | -1.58 |
| 37 | 1900 | -2.90 | -1.50 |
| 38 | 1900 | 11.79 | -0.90 |
| 39 | 2110 | 9.87 | 0.57 |
| 40 | 1420 | 12.29 | -0.78 |
| 41 | 1400 | 7.84 | -3.32 |
| 42 | 1390 | 10.73 | 0.07 |
| 43 | 2250 | 0.37 | -1.75 |
| 44 | 1730 | 8.06 | 0.77 |
| 45 | 3850 | 0.89 | -1.47 |
| 46 | 830 | 3.81 | -1.07 |
| 47 | 730 | 0.61 | -1.85 |
| 48 | 740 | 11.81 | -0.41 |
| 49 | 530 | 7.77 | 0.10 |
| 50 | 1150 | 17.19 | -0.59 |
| 51 | 1350 | 18.47 | -3.78 |
| 52 | 940 | 16.70 | -0.35 |
| 53 | 1470 | -0.16 | -1.83 |
| 54 | 950 | 15.21 | -0.24 |
| 55 | 3380 | 2.56 | -1.77 |
| 56 | 1810 | 4.56 | -1.01 |
| 57 | 1180 | 13.08 | -1.72 |
| 58 | 1180 | 12.74 | -1.57 |
| 59 | 1010 | 13.78 | -0.67 |
| 60 | 2760 | 6.77 | -1.06 |
| 61 | 5080 | 1.07 | -1.71 |
| 62 | 1880 | 14.30 | -0.53 |
| 63 | 2190 | 14.23 | -4.24 |
| 64 | 2080 | 14.72 | -1.19 |
| 65 | 1640 | 3.94 | -1.08 |
| 66 | 3110 | 4.30 | -0.49 |
| 67 | 1220 | 14.28 | -2.07 |
| 68 | 1320 | 19.26 | -0.75 |
| 69 | 1080 | 16.57 | 0.04 |
| 70 | 590 | 14.04 | -0.17 |
| 71 | 600 | 3.90 | -3.32 |
| 72 | 670 | -2.17 | -1.58 |
| 73 | 2570 | 0.78 | -1.77 |
| 74 | 410 | 5.75 | 0.53 |
| 75 | 1070 | 2.81 | -1.81 |
| 76 | 1040 | 13.99 | -0.35 |
| 77 | 1500 | -0.19 | -1.78 |
| 78 | 2860 | 3.13 | -0.84 |
| 79 | 830 | 8.58 | 0.23 |
