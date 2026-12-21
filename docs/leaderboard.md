# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.88.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.9% | 1.36 | 5.5% |
| Buy & hold, all 20 equal weight | -40.9% | -4.13 | 48.7% |
| Buy & hold, BTC | -44.7% | -5.13 | 50.1% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.60 | 2.64 | 2.56 | 0.00 | 11.7% | +5.5% | 1.69 | 5.2% | 95% | 0.12 | 48% |
| 2 | 4h swing 22 (chop) | neural | 3.07 | 3.28 | 2.86 | 0.00 | 14.0% | +3.1% | 0.96 | 7.8% | 92% | 0.10 | 48% |
| 3 | Bot styles 19 (crossbred) | neural | 2.78 | 3.11 | 2.45 | 0.00 | 10.3% | +6.5% | 1.76 | 6.6% | 89% | 0.04 | 48% |
| 4 | past best | neural | 2.51 | 2.21 | 2.81 | 0.00 | 10.2% | +6.8% | 1.86 | 6.7% | 87% | 0.01 | 47% |
| 5 | 4h swing twin 29 (crossbred) | neural | 2.96 | 2.86 | 3.06 | 0.00 | 9.8% | -4.2% | -1.06 | 9.4% | 95% | 0.13 | 48% |
| 6 | 4h swing twin 29 (crossbred) | neural | 2.71 | 3.05 | 2.36 | 0.00 | 9.9% | -1.1% | -0.17 | 12.5% | 87% | 0.05 | 47% |
| 7 | 4h swing 22 (chop) | neural | 2.75 | 2.45 | 3.06 | 0.00 | 9.3% | +6.8% | 1.77 | 6.5% | 89% | 0.17 | 48% |
| 8 | past best | neural | 2.71 | 2.52 | 2.91 | 0.00 | 10.5% | -2.8% | -0.55 | 14.6% | 92% | 0.11 | 47% |
| 9 | Recent majors 64 (crossbred) | neural | 2.41 | 2.34 | 2.47 | 0.00 | 10.7% | -1.1% | -0.16 | 9.6% | 89% | 0.03 | 48% |
| 10 | past best | neural | 2.74 | 2.70 | 2.78 | 0.00 | 9.1% | +10.1% | 2.82 | 3.9% | 84% | -0.04 | 47% |
| 11 | Alts 4h 49 (crossbred) | neural | 2.52 | 2.35 | 2.70 | 0.00 | 10.6% | +3.4% | 1.02 | 9.4% | 87% | 0.13 | 48% |
| 12 | Alts 1h 44 (crossbred) | neural | 2.56 | 2.76 | 2.35 | 0.00 | 10.4% | +11.6% | 2.98 | 7.6% | 84% | -0.03 | 48% |
| 13 | past best | neural | 2.56 | 2.68 | 2.43 | 0.00 | 8.8% | -5.6% | -1.74 | 10.2% | 92% | 0.15 | 47% |
| 14 | Alts 1h 44 (crossbred) | neural | 2.53 | 2.58 | 2.49 | 0.00 | 10.7% | +17.6% | 4.07 | 6.5% | 84% | -0.08 | 47% |
| 15 | Recent majors 64 (crossbred) | neural | 2.36 | 2.28 | 2.44 | 0.00 | 10.8% | +3.3% | 1.03 | 9.7% | 84% | 0.09 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.62, 58% positive. Correlation between validation score and test Sharpe: 0.15 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Fear & Greed 7d change | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding rate | 1.00 |
| Distance from 7d mean | 1.00 |
| Daily pivot distance | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +11.9% return, Sharpe 4.66, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.98 | 79% | +22.6% | 4.61 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.18 | 76% | -6.4% | -1.72 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.61 | 68% | +18.6% | 5.14 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.64 | 66% | +20.2% | 5.21 |
| 5 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.42 | 71% | +5.0% | 1.47 |
| 6 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.52 | 71% | +14.8% | 3.10 |
| 7 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.26 | 55% | +5.8% | 1.43 |
| 8 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.06 | 63% | -0.7% | -0.01 |
| 9 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.51 | 58% | +18.2% | 4.98 |
| 10 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.38 | 63% | +14.5% | 3.83 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -8.2% return, Sharpe -4.63, max drawdown 9.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +20.49·Funding carry -10.21·Trend-following +5.99·Moving-average trend +2.86·Momentum rotation +2.58·Mean reversion | Past best | 0.66 | 55% | -7.4% | -5.18 |
| 2 | +11.42·Funding carry -9.80·Trend-following +6.89·Moving-average trend +2.18·Mean reversion +0.84·Momentum rotation | Past best | 0.71 | 53% | -11.8% | -4.17 |
| 3 | +22.16·Funding carry -11.38·Trend-following +4.91·Moving-average trend +2.55·Mean reversion -1.09·Grid | Past best | 0.56 | 53% | -6.0% | -5.27 |
| 4 | -3.76·Trend-following +2.91·Moving-average trend -2.44·Funding carry +0.79·Momentum rotation +0.34·DCA (buy the dip) | Past best | 0.35 | 45% | -14.4% | -4.87 |
| 5 | +22.69·Funding carry -9.36·Trend-following +5.42·Moving-average trend +2.38·Mean reversion +1.07·Pairs / relative value | Past best | 0.69 | 58% | -1.2% | -1.26 |
| 6 | -2.20·Trend-following +1.22·Funding carry -1.17·Momentum rotation +0.74·Moving-average trend -0.61·Grid | Past best | 0.53 | 58% | -13.8% | -4.29 |
| 7 | +15.15·Funding carry -11.84·Trend-following +7.30·Moving-average trend +3.75·Mean reversion +0.93·Momentum rotation | Past best | 0.74 | 55% | -6.8% | -4.28 |
| 8 | -4.40·Trend-following +2.71·Moving-average trend -2.29·Funding carry +0.68·Momentum rotation -0.64·Pairs / relative value | Past best | 0.55 | 50% | -12.9% | -4.69 |
| 9 | -2.80·Trend-following -1.91·Momentum rotation +1.34·Funding carry +1.18·Moving-average trend +0.62·Mean reversion | Past best | 0.66 | 47% | -7.9% | -4.11 |
| 10 | +14.68·Funding carry -9.62·Trend-following +4.79·Moving-average trend -1.61·Cascade fade +1.41·Pairs / relative value | Past best | 0.68 | 61% | -3.0% | -2.71 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +16.9% | +17.6% | +15.4% | +17.9% |
| Core 1h twin (all 1h) | +9.1% | +8.5% | +9.2% | +9.6% |
| Core 1h triplet (all 1h) | +7.7% | +7.3% | +4.3% | +9.3% |
| Bot styles (all 1h) | +4.0% | +3.0% | +2.5% | +5.5% |
| 4h swing (all 4h) | +5.6% | +7.1% | +5.5% | +5.0% |
| 4h swing twin (all 4h) | -3.7% | -4.1% | -2.8% | -3.9% |
| Majors 1h (majors 1h) | +1.5% | +1.9% | +4.1% | +0.8% |
| Majors 4h (majors 4h) | +12.9% | +13.0% | +15.3% | +11.3% |
| Alts 1h (alts 1h) | +10.2% | +10.4% | +9.9% | +11.4% |
| Alts 4h (alts 4h) | +12.7% | +13.2% | +11.5% | +13.2% |
| Recent year 1h (all 1h recent) | +8.8% | +9.3% | +9.2% | +8.2% |
| Recent year 4h (all 4h recent) | -0.2% | +0.5% | -3.1% | +1.3% |
| Recent majors (majors 1h recent) | +3.0% | +4.4% | +1.3% | +3.7% |
| Recent alts (alts 1h recent) | +1.4% | +3.1% | +3.8% | +1.6% |
| No mirror 1h (all 1h) | -1.6% | -0.7% | +0.8% | -2.6% |
| No mirror 4h (all 4h) | -4.3% | -3.5% | -4.8% | -5.0% |

Species teams on the test window: neural +3.9%; formula +11.9%; style -8.2%.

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

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1643 |
| val drawdown | big losses in practice | 474 |
| exposure | barely trading | 441 |
| months won | one lucky month carrying the rest | 1746 |
| up and down markets | only winning in one market direction | 1014 |
| deflated Sharpe | best-of-many-tries luck | 3171 |
| enough trades | too few bets to judge | 52 |
| t-stat | returns not clearly above zero | 1907 |
| both coin groups | edge on only a few coins | 672 |
| early and late | edge in only one stretch of time | 1710 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3114 |
| beats null | scores luck alone reaches on scrambled history | 2291 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.04 (Sharpe 0.12); Core 1h triplet reached val score -2.63 (Sharpe 0.83); 4h swing twin reached val score -0.76 (Sharpe 1.16); Majors 1h reached val score -0.27 (Sharpe 1.40). **The bar for real genomes: val score above -0.27.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.58 | 2.46 | 2.04 |
| formula | 2.95 | 1.74 | 1.70 |
| style | 1.30 | 0.25 | 0.19 |

## What works with what (ledger after 31 batch(es), older votes fade)

Worked best together: Coin news tone 7d + Long/short account ratio (+37.10); Halving cycle cos + S&P 500 5d return (+36.55); Fear & Greed 7d change + S&P 500 5d return (+24.20); Market dispersion + S&P 500 5d return (+16.11); S&P 500 5d return + VIX 5d change (+8.76); Coin news tone 7d + Ichimoku cloud distance (+7.20).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3129.85); 10y yield 5d change + VIX 5d change (-2091.46); 10y yield 5d change + Moon phase sin (placebo) (-1896.36); 10y yield 5d change + S&P 500 20d return (-971.44); 10y yield 5d change + Fear & Greed level (-911.19); 10y yield 5d change + US dollar 5d change (-822.40).

**Placebo check:** moon-phase inputs rank 8 and 42 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 1h, DI+ minus DI-, Variance ratio (Hurst proxy), Regression projection 3d->1d, VIX 5d change, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 530 | 8.69 | 0.44 |
| 1 | 530 | 6.60 | -3.61 |
| 2 | 530 | 6.72 | 1.00 |
| 3 | 580 | -0.08 | -2.08 |
| 4 | 410 | 2.29 | 0.97 |
| 5 | 2710 | -2.90 | -2.07 |
| 6 | 1690 | 3.94 | -1.22 |
| 7 | 1140 | -2.90 | -1.59 |
| 8 | 1120 | 9.49 | 0.28 |
| 9 | 930 | 4.51 | 1.16 |
| 10 | 1590 | -2.90 | -1.46 |
| 11 | 3290 | -0.32 | -1.99 |
| 12 | 1100 | 10.71 | 0.28 |
| 13 | 1300 | -2.90 | -2.63 |
| 14 | 1070 | 7.24 | 1.23 |
| 15 | 4030 | -0.96 | -2.03 |
| 16 | 4030 | -1.52 | -1.81 |
| 17 | 4040 | 2.18 | -2.03 |
| 18 | 6980 | 0.57 | -1.67 |
| 19 | 1310 | 6.56 | 1.47 |
| 20 | 540 | 8.01 | 0.37 |
| 21 | 530 | 5.38 | -3.68 |
| 22 | 530 | 7.90 | 1.46 |
| 23 | 600 | -0.24 | -2.23 |
| 24 | 410 | 2.11 | 0.92 |
| 25 | 2580 | 1.78 | -1.83 |
| 26 | 630 | 5.08 | -1.52 |
| 27 | 600 | -0.90 | -2.15 |
| 28 | 600 | 1.68 | -0.61 |
| 29 | 410 | 0.76 | 1.60 |
| 30 | 1200 | 6.18 | -0.47 |
| 31 | 1260 | 4.70 | -3.50 |
| 32 | 1250 | 7.07 | -0.51 |
| 33 | 1800 | 0.19 | -2.27 |
| 34 | 1320 | 2.83 | 0.47 |
| 35 | 5990 | 0.82 | -1.80 |
| 36 | 3030 | 3.55 | -1.99 |
| 37 | 2060 | -1.06 | -2.17 |
| 38 | 2060 | 10.43 | 0.02 |
| 39 | 2390 | 5.31 | 0.33 |
| 40 | 1140 | 11.48 | 0.86 |
| 41 | 1140 | 8.13 | -4.04 |
| 42 | 1130 | 9.39 | 1.29 |
| 43 | 1720 | -0.02 | -2.06 |
| 44 | 1250 | 6.88 | 1.26 |
| 45 | 3740 | 0.65 | -2.01 |
| 46 | 830 | 0.28 | -1.21 |
| 47 | 730 | 0.27 | -2.28 |
| 48 | 740 | 9.66 | 1.19 |
| 49 | 540 | 5.73 | 1.21 |
| 50 | 1130 | 16.67 | 0.51 |
| 51 | 1130 | 8.01 | -4.16 |
| 52 | 930 | 6.89 | 0.98 |
| 53 | 1420 | 6.33 | -1.45 |
| 54 | 950 | 9.84 | 1.02 |
| 55 | 2710 | -2.90 | -2.14 |
| 56 | 670 | 5.62 | -1.08 |
| 57 | 610 | 7.27 | -1.95 |
| 58 | 610 | 7.98 | -2.06 |
| 59 | 420 | 8.12 | 1.13 |
| 60 | 3300 | 3.99 | -1.56 |
| 61 | 6310 | 0.69 | -1.87 |
| 62 | 2110 | 11.79 | 0.30 |
| 63 | 2630 | 8.58 | -3.05 |
| 64 | 2560 | 9.42 | 0.22 |
| 65 | 2810 | 2.98 | -2.31 |
| 66 | 3690 | 2.87 | -0.52 |
| 67 | 1780 | -2.90 | -2.83 |
| 68 | 2030 | 11.46 | 0.46 |
| 69 | 1780 | 9.07 | 1.28 |
| 70 | 590 | 8.42 | 0.28 |
| 71 | 590 | 5.62 | -3.67 |
| 72 | 680 | 1.07 | -1.73 |
| 73 | 2530 | 1.67 | -1.68 |
| 74 | 400 | 4.16 | 0.93 |
| 75 | 600 | 3.58 | -1.48 |
| 76 | 590 | 6.46 | 1.23 |
| 77 | 670 | -0.55 | -2.08 |
| 78 | 3330 | -1.43 | -1.81 |
| 79 | 410 | 6.90 | 1.14 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.22). **0 of 93 signals passed** clearly; 9 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.1 | 2.5 | +154% |
| Halving cycle cos | buy high, sell low | 1.1 | 1.3 | +83% |
| Wikipedia crypto attention | buy high, sell low | 1.2 | 0.5 | +31% |
| US dollar 5d change | sell high, buy low | 0.7 | 0.8 | +52% |
| Return 7d | buy high, sell low | 0.5 | 0.7 | +39% |
| 10y yield 5d change | sell high, buy low | 0.1 | 1.1 | +66% |
| Elliott phase cos | buy high, sell low | 0.3 | 0.4 | +11% |
| Ichimoku cloud distance | buy high, sell low | 0.2 | 0.3 | +18% |
| Open interest 1d change | buy high, sell low | 0.0 | 0.4 | +5% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 1483 genomes, 8.27 luck checks failed on average, 16 beat the null, 0 passed all, best val score 0.86; all signals: 1557 genomes, 3.49 luck checks failed on average, 809 beat the null, 0 passed all, best val score 1.48.
