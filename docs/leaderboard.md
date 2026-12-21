# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.89.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | 0.06 | 7.9% |
| Buy & hold, all 20 equal weight | -41.5% | -4.21 | 48.9% |
| Buy & hold, BTC | -45.0% | -5.18 | 50.2% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.77 | 2.19 | 3.34 | 0.00 | 10.7% | -2.2% | -0.57 | 8.2% | 92% | 0.15 | 47% |
| 2 | past best | neural | 2.66 | 2.76 | 2.56 | 0.02 | 11.7% | +4.5% | 1.40 | 5.2% | 95% | 0.13 | 48% |
| 3 | past best | neural | 2.42 | 2.01 | 2.82 | 0.00 | 10.7% | -5.3% | -1.44 | 13.6% | 97% | 0.13 | 47% |
| 4 | past best | neural | 2.51 | 2.23 | 2.80 | 0.00 | 10.6% | +6.5% | 1.78 | 6.7% | 84% | 0.01 | 47% |
| 5 | Recent year 4h 59 (crossbred) | neural | 2.62 | 2.73 | 2.52 | 0.02 | 8.8% | -5.3% | -1.65 | 10.1% | 89% | 0.15 | 47% |
| 6 | 4h swing twin 29 (crossbred) | neural | 2.46 | 2.47 | 2.45 | 0.01 | 10.5% | -4.5% | -1.27 | 9.5% | 82% | 0.14 | 48% |
| 7 | past best | neural | 2.78 | 2.73 | 2.82 | 0.02 | 9.1% | +10.6% | 2.94 | 3.9% | 87% | -0.04 | 47% |
| 8 | past best | neural | 2.26 | 2.22 | 2.29 | 0.00 | 11.3% | -4.5% | -1.01 | 13.5% | 92% | 0.03 | 46% |
| 9 | No mirror 4h 76 (chop) | neural | 2.46 | 2.43 | 2.49 | 0.01 | 11.2% | +20.3% | 4.52 | 5.4% | 89% | -0.10 | 47% |
| 10 | past best | neural | 2.49 | 2.46 | 2.52 | 0.01 | 11.4% | +2.6% | 0.87 | 5.1% | 82% | 0.00 | 48% |
| 11 | Bot styles 19 (crossbred) | neural | 2.62 | 2.49 | 2.75 | 0.01 | 10.6% | -3.4% | -1.06 | 9.4% | 92% | 0.13 | 47% |
| 12 | Recent alts 69 (crossbred) | neural | 2.74 | 2.55 | 2.93 | 0.01 | 10.5% | -3.1% | -0.63 | 14.6% | 95% | 0.11 | 47% |
| 13 | past best | neural | 2.64 | 2.42 | 2.85 | 0.01 | 10.2% | +2.8% | 0.85 | 7.4% | 92% | -0.06 | 48% |
| 14 | past best | neural | 2.33 | 2.36 | 2.29 | 0.01 | 10.0% | +18.7% | 4.08 | 6.3% | 84% | -0.15 | 48% |
| 15 | past best | neural | 2.55 | 2.39 | 2.72 | 0.01 | 10.9% | +11.7% | 2.79 | 9.1% | 92% | -0.02 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe -2.81, 35% positive. Correlation between validation score and test Sharpe: 0.05 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Skewness 7d | 1.00 |
| 10y yield 5d change | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 1.00 |
| Regression slope 3d | 1.00 |
| Daily pivot distance | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +14.2% return, Sharpe 4.99, max drawdown 3.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.98 | 76% | +23.1% | 4.69 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.17 | 76% | -6.7% | -1.81 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.62 | 68% | +18.9% | 5.22 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.65 | 68% | +20.5% | 5.28 |
| 5 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.53 | 74% | +15.3% | 3.19 |
| 6 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.43 | 68% | +5.0% | 1.47 |
| 7 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.27 | 55% | +5.5% | 1.36 |
| 8 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.06 | 63% | -1.0% | -0.07 |
| 9 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.50 | 58% | +18.0% | 4.94 |
| 10 | -1.50·[US dollar 5d change × News: Fed & macro] -2.36·[10y yield 5d change] +0.54·[max(ADX trend strength, Permutation entropy 2d)] -0.08·[Funding carry vs market] | 1.27 | 61% | +11.6% | 1.89 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -5.7% return, Sharpe -4.21, max drawdown 6.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +20.49·Funding carry -10.21·Trend-following +5.99·Moving-average trend +2.86·Momentum rotation +2.58·Mean reversion | Past best | 0.70 | 55% | -7.3% | -5.15 |
| 2 | +11.42·Funding carry -9.80·Trend-following +6.89·Moving-average trend +2.18·Mean reversion +0.84·Momentum rotation | Bot styles | 0.73 | 50% | -11.9% | -4.22 |
| 3 | +22.69·Funding carry -9.36·Trend-following +5.42·Moving-average trend +2.38·Mean reversion +1.07·Pairs / relative value | Core 1h twin | 0.71 | 61% | -0.8% | -0.85 |
| 4 | +14.68·Funding carry -9.62·Trend-following +4.79·Moving-average trend -1.61·Cascade fade +1.41·Pairs / relative value | Past best | 0.73 | 58% | -2.8% | -2.57 |
| 5 | +22.16·Funding carry -11.38·Trend-following +4.91·Moving-average trend +2.55·Mean reversion -1.09·Grid | Alts 4h | 0.60 | 53% | -5.9% | -5.04 |
| 6 | +15.69·Funding carry -11.38·Trend-following +4.91·Moving-average trend +1.36·RSI reversion +0.92·DCA (buy the dip) | Alts 4h | 0.84 | 58% | -4.9% | -3.97 |
| 7 | +20.47·Funding carry -9.70·Trend-following +1.34·Momentum rotation +1.16·Moving-average trend -1.09·DCA (buy the dip) | Past best | 0.60 | 58% | +3.1% | 2.48 |
| 8 | -2.80·Trend-following -1.91·Momentum rotation +1.34·Funding carry +1.18·Moving-average trend +0.62·Mean reversion | Past best | 0.71 | 50% | -8.1% | -4.19 |
| 9 | +15.02·Funding carry -9.33·Trend-following +4.58·Moving-average trend +3.06·Mean reversion +0.77·Grid | Bot styles | 0.75 | 55% | +0.8% | 0.91 |
| 10 | +21.14·Funding carry -9.45·Trend-following +7.46·Moving-average trend +3.48·Mean reversion +2.66·Pairs / relative value | Past best | 0.66 | 58% | -6.4% | -5.17 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -12.1% | -11.9% | -17.3% | -10.8% |
| Core 1h twin (all 1h) | +4.3% | +3.9% | +5.2% | +4.4% |
| Core 1h triplet (all 1h) | -1.8% | -1.9% | -1.4% | -2.1% |
| Bot styles (all 1h) | -3.9% | -1.0% | -3.1% | -3.2% |
| 4h swing (all 4h) | -10.0% | -10.2% | -14.0% | -8.9% |
| 4h swing twin (all 4h) | +7.9% | +7.4% | +6.2% | +7.9% |
| Majors 1h (majors 1h) | -2.1% | -1.7% | -1.0% | -2.6% |
| Majors 4h (majors 4h) | +3.7% | +6.1% | +6.6% | +3.0% |
| Alts 1h (alts 1h) | -10.8% | -10.8% | -7.1% | -12.7% |
| Alts 4h (alts 4h) | -3.3% | -1.4% | -2.6% | -4.1% |
| Recent year 1h (all 1h recent) | +0.3% | +0.5% | +7.5% | -1.4% |
| Recent year 4h (all 4h recent) | +0.0% | +2.2% | -0.6% | -0.1% |
| Recent majors (majors 1h recent) | -20.1% | -20.1% | -20.1% | -20.0% |
| Recent alts (alts 1h recent) | -7.9% | -4.9% | -8.6% | -5.7% |
| No mirror 1h (all 1h) | -10.3% | -10.5% | -8.4% | -10.1% |
| No mirror 4h (all 4h) | +1.6% | +2.9% | +0.3% | -0.7% |

Species teams on the test window: neural -0.1%; formula +14.2%; style -5.7%.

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
| val Sharpe | weak practice score | 2185 |
| val drawdown | big losses in practice | 848 |
| exposure | barely trading | 442 |
| months won | one lucky month carrying the rest | 2466 |
| up and down markets | only winning in one market direction | 1264 |
| deflated Sharpe | best-of-many-tries luck | 3174 |
| enough trades | too few bets to judge | 40 |
| t-stat | returns not clearly above zero | 2638 |
| both coin groups | edge on only a few coins | 920 |
| early and late | edge in only one stretch of time | 2212 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3178 |
| beats null | scores luck alone reaches on scrambled history | 2655 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.36 (Sharpe 0.36); Core 1h triplet reached val score -2.19 (Sharpe 0.53); 4h swing twin reached val score -1.00 (Sharpe 1.17); Majors 1h reached val score -1.64 (Sharpe 0.76). **The bar for real genomes: val score above -1.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.81 | 2.21 | 1.89 |
| formula | 2.67 | 2.04 | 1.78 |
| style | 1.25 | 0.66 | 0.20 |

## What works with what (ledger after 30 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+43.00); Coin news tone 7d + Long/short account ratio (+37.72); Fear & Greed 7d change + S&P 500 5d return (+29.06); Market dispersion + S&P 500 5d return (+18.96); S&P 500 5d return + VIX 5d change (+10.30); S&P 500 5d return + Stablecoin supply 7d change (+8.43).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3206.12); 10y yield 5d change + VIX 5d change (-2199.45); 10y yield 5d change + Moon phase sin (placebo) (-1983.91); 10y yield 5d change + Fear & Greed level (-1020.70); 10y yield 5d change + S&P 500 20d return (-898.35); 10y yield 5d change + US dollar 5d change (-894.68).

**Placebo check:** moon-phase inputs rank 7 and 53 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: DI+ minus DI-, Variance ratio (Hurst proxy), BTC 1d move, Regression projection 3d->1d, VIX 5d change, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 530 | 7.52 | -2.11 |
| 1 | 530 | 7.28 | -3.04 |
| 2 | 530 | 7.49 | -1.30 |
| 3 | 590 | -2.90 | -2.48 |
| 4 | 410 | 5.73 | -1.62 |
| 5 | 3290 | 1.27 | -2.12 |
| 6 | 2250 | -1.81 | -0.94 |
| 7 | 1400 | -2.90 | -2.15 |
| 8 | 1380 | 10.46 | 0.63 |
| 9 | 1280 | 5.10 | 0.97 |
| 10 | 1300 | -0.56 | -1.22 |
| 11 | 2310 | 0.48 | -1.82 |
| 12 | 980 | 9.66 | -1.73 |
| 13 | 1000 | -2.90 | -2.19 |
| 14 | 800 | 3.46 | -0.73 |
| 15 | 4020 | -0.32 | -2.13 |
| 16 | 3940 | 3.43 | -0.92 |
| 17 | 3950 | -0.85 | -2.08 |
| 18 | 5790 | -0.89 | -0.93 |
| 19 | 1280 | 1.84 | 1.16 |
| 20 | 810 | 9.05 | -2.34 |
| 21 | 800 | 7.73 | -3.41 |
| 22 | 800 | 6.83 | -1.60 |
| 23 | 1230 | 1.11 | -2.06 |
| 24 | 720 | 7.34 | -1.45 |
| 25 | 3990 | 1.02 | -2.07 |
| 26 | 1690 | 1.11 | -1.41 |
| 27 | 1320 | 0.05 | -2.18 |
| 28 | 1180 | 5.01 | -0.73 |
| 29 | 1170 | 4.72 | 1.11 |
| 30 | 1840 | 8.51 | -2.27 |
| 31 | 1840 | 7.73 | -3.57 |
| 32 | 1820 | 7.38 | -1.18 |
| 33 | 2720 | 0.84 | -1.90 |
| 34 | 2770 | 5.59 | -1.43 |
| 35 | 4750 | 0.76 | -1.77 |
| 36 | 1390 | 2.55 | -2.14 |
| 37 | 1070 | -2.90 | -2.19 |
| 38 | 1070 | 11.07 | -0.34 |
| 39 | 930 | 5.06 | 0.31 |
| 40 | 1360 | 9.92 | -1.79 |
| 41 | 1370 | 5.05 | -3.74 |
| 42 | 1360 | 7.11 | -1.27 |
| 43 | 2250 | 1.05 | -2.07 |
| 44 | 1720 | 3.72 | -1.19 |
| 45 | 3440 | 0.95 | -1.85 |
| 46 | 2140 | 4.83 | -1.02 |
| 47 | 1400 | -0.37 | -2.04 |
| 48 | 1400 | 9.69 | 0.53 |
| 49 | 1330 | 3.52 | 1.03 |
| 50 | 1290 | 7.93 | -3.08 |
| 51 | 1330 | 6.03 | -3.74 |
| 52 | 1080 | 4.64 | -1.22 |
| 53 | 1420 | 1.93 | -1.49 |
| 54 | 1190 | 5.74 | -0.67 |
| 55 | 2910 | 2.11 | -2.01 |
| 56 | 670 | 3.92 | -1.02 |
| 57 | 610 | 2.66 | -2.09 |
| 58 | 600 | 7.60 | -2.06 |
| 59 | 420 | 8.71 | 1.37 |
| 60 | 2900 | 2.61 | -1.24 |
| 61 | 5170 | 1.93 | -1.81 |
| 62 | 2020 | 7.62 | -0.69 |
| 63 | 2330 | 8.85 | -3.83 |
| 64 | 2280 | 10.41 | -1.43 |
| 65 | 2680 | 8.36 | -1.34 |
| 66 | 4470 | 1.72 | -0.46 |
| 67 | 1740 | 8.90 | -1.64 |
| 68 | 2010 | 12.57 | 0.40 |
| 69 | 1780 | 10.88 | 0.96 |
| 70 | 590 | 8.52 | -1.89 |
| 71 | 590 | 6.04 | -3.58 |
| 72 | 680 | -2.52 | -1.68 |
| 73 | 2510 | 1.54 | -1.91 |
| 74 | 400 | 5.08 | -1.49 |
| 75 | 1250 | 6.07 | -1.42 |
| 76 | 1120 | 8.95 | 1.17 |
| 77 | 1680 | 1.44 | -2.21 |
| 78 | 4630 | 0.12 | -1.41 |
| 79 | 970 | 4.71 | 1.10 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.1). **0 of 93 signals passed** clearly; 11 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.3 | 2.5 | +154% |
| Halving cycle cos | buy high, sell low | 1.2 | 1.3 | +84% |
| Return 7d | buy high, sell low | 0.7 | 0.8 | +43% |
| Long/short account ratio | sell high, buy low | 0.1 | 1.3 | +19% |
| Wikipedia crypto attention | buy high, sell low | 0.9 | 0.4 | +24% |
| US dollar 5d change | sell high, buy low | 0.4 | 0.7 | +44% |
| Wikipedia attention 7d change | buy high, sell low | 0.1 | 0.7 | +46% |
| Ichimoku cloud distance | buy high, sell low | 0.2 | 0.3 | +18% |
| Elliott phase cos | buy high, sell low | 0.1 | 0.4 | +11% |
| VIX 5d change | buy high, sell low | 0.2 | 0.1 | +7% |
| Elliott leg extension | buy high, sell low | 0.2 | 0.1 | +8% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 2420 genomes, 8.05 luck checks failed on average, 23 beat the null, 0 passed all, best val score -0.08; all signals: 620 genomes, 3.26 luck checks failed on average, 426 beat the null, 0 passed all, best val score 1.34.
