# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.91.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +8.3% | 2.58 | 5.7% |
| Buy & hold, all 20 equal weight | -41.7% | -4.23 | 49.0% |
| Buy & hold, BTC | -45.0% | -5.17 | 50.2% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.65 | 2.46 | 2.85 | 0.00 | 11.1% | +2.8% | 0.85 | 7.4% | 89% | -0.06 | 48% |
| 2 | Bot styles 19 (crossbred) | neural | 2.67 | 2.79 | 2.55 | 0.00 | 11.7% | +4.5% | 1.40 | 5.2% | 89% | 0.13 | 48% |
| 3 | past best | neural | 2.55 | 2.40 | 2.71 | 0.00 | 10.9% | +11.8% | 2.80 | 9.1% | 87% | -0.02 | 48% |
| 4 | past best | neural | 2.72 | 2.63 | 2.81 | 0.00 | 9.8% | +10.6% | 2.94 | 3.9% | 87% | -0.04 | 47% |
| 5 | past best | neural | 2.69 | 2.65 | 2.73 | 0.00 | 10.6% | +10.1% | 2.59 | 5.8% | 82% | -0.04 | 48% |
| 6 | past best | neural | 2.52 | 2.37 | 2.66 | 0.00 | 11.4% | +2.0% | 0.68 | 5.6% | 87% | 0.01 | 48% |
| 7 | 4h swing twin 29 (crossbred) | neural | 2.23 | 2.11 | 2.35 | 0.00 | 11.4% | -4.4% | -0.98 | 13.5% | 89% | 0.03 | 46% |
| 8 | past best | neural | 2.36 | 2.42 | 2.30 | 0.00 | 10.0% | +19.6% | 4.23 | 6.3% | 87% | -0.16 | 48% |
| 9 | Core 1h twin 9 (crossbred) | neural | 2.44 | 2.27 | 2.60 | 0.00 | 11.2% | +8.6% | 3.06 | 4.0% | 92% | -0.01 | 46% |
| 10 | 4h swing twin 29 (crossbred) | neural | 2.27 | 1.84 | 2.71 | 0.00 | 12.4% | -6.5% | -1.81 | 11.6% | 95% | 0.20 | 46% |
| 11 | past best | neural | 2.40 | 2.43 | 2.36 | 0.00 | 10.9% | +17.3% | 4.03 | 5.6% | 82% | -0.13 | 48% |
| 12 | 4h swing twin 29 (crossbred) | neural | 2.21 | 2.17 | 2.26 | 0.00 | 11.4% | +19.0% | 4.51 | 4.1% | 84% | -0.04 | 48% |
| 13 | No mirror 4h 76 (chop) | neural | 2.58 | 2.35 | 2.80 | 0.00 | 11.0% | -15.7% | -4.04 | 19.9% | 89% | 0.32 | 45% |
| 14 | Recent year 4h 59 (crossbred) | neural | 2.54 | 2.24 | 2.84 | 0.00 | 11.4% | -2.0% | -0.52 | 9.2% | 89% | 0.10 | 48% |
| 15 | Recent alts 68 (bull) | neural | 2.57 | 2.23 | 2.91 | 0.00 | 10.6% | +7.3% | 2.00 | 6.7% | 87% | 0.00 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe -3.20, 35% positive. Correlation between validation score and test Sharpe: 0.21 (near zero means validation skill did not carry forward).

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
| S&P 500 5d return | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 1.00 |
| Daily pivot distance | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +14.3% return, Sharpe 5.01, max drawdown 3.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.05 | 79% | +23.2% | 4.71 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.17 | 76% | -6.8% | -1.84 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.67 | 71% | +19.0% | 5.24 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.70 | 71% | +20.6% | 5.31 |
| 5 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.60 | 74% | +15.5% | 3.22 |
| 6 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.51 | 68% | +5.0% | 1.48 |
| 7 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.31 | 55% | +5.3% | 1.33 |
| 8 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.07 | 66% | -1.1% | -0.09 |
| 9 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.53 | 58% | +18.1% | 4.95 |
| 10 | -1.50·[US dollar 5d change × News: Fed & macro] -2.36·[10y yield 5d change] +0.54·[max(ADX trend strength, Permutation entropy 2d)] -0.08·[Funding carry vs market] | 1.33 | 61% | +11.8% | 1.91 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.7% return, Sharpe -3.47, max drawdown 3.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +20.49·Funding carry -10.21·Trend-following +5.99·Moving-average trend +2.86·Momentum rotation +2.58·Mean reversion | Past best | 0.67 | 55% | -7.4% | -5.18 |
| 2 | -2.80·Trend-following -1.91·Momentum rotation +1.34·Funding carry +1.18·Moving-average trend +0.62·Mean reversion | Recent year 1h | 0.68 | 45% | -8.1% | -4.21 |
| 3 | +14.68·Funding carry -9.62·Trend-following +4.79·Moving-average trend -1.61·Cascade fade +1.41·Pairs / relative value | Past best | 0.69 | 58% | -2.8% | -2.55 |
| 4 | +16.38·Funding carry +7.34·Moving-average trend +4.58·Mean reversion -2.39·Grid +1.58·Pairs / relative value | Past best | 0.14 | 34% | +3.9% | 1.82 |
| 5 | +21.85·Funding carry -11.37·Trend-following +7.64·Moving-average trend +3.53·Mean reversion +2.36·Momentum rotation | Past best | 0.71 | 58% | +0.8% | 0.77 |
| 6 | +20.47·Funding carry -9.70·Trend-following +1.34·Momentum rotation +1.16·Moving-average trend -1.09·DCA (buy the dip) | Past best | 0.57 | 58% | +3.2% | 2.50 |
| 7 | +15.15·Funding carry -11.84·Trend-following +7.30·Moving-average trend +3.75·Mean reversion +0.93·Momentum rotation | Past best | 0.72 | 58% | -6.9% | -4.24 |
| 8 | +13.52·Funding carry -10.27·Trend-following +3.93·Moving-average trend +1.71·DCA (buy the dip) +1.48·Mean reversion | Past best | 0.39 | 53% | -4.4% | -2.59 |
| 9 | -4.40·Trend-following +2.71·Moving-average trend -2.29·Funding carry +0.68·Momentum rotation -0.64·Pairs / relative value | Past best | 0.54 | 47% | -12.8% | -4.83 |
| 10 | +11.73·Funding carry -11.41·Trend-following +4.79·Moving-average trend -2.61·Pairs / relative value -2.28·Grid | Past best | 0.60 | 55% | -5.8% | -4.17 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -17.4% | -17.6% | -16.5% | -17.1% |
| Core 1h twin (all 1h) | -4.5% | -4.2% | -3.5% | -6.2% |
| Core 1h triplet (all 1h) | -4.2% | -4.8% | -5.1% | -3.7% |
| Bot styles (all 1h) | +1.3% | +2.6% | +1.2% | +1.3% |
| 4h swing (all 4h) | -1.1% | -0.6% | -0.1% | -1.1% |
| 4h swing twin (all 4h) | +2.7% | +3.6% | +0.6% | +3.6% |
| Majors 1h (majors 1h) | -15.1% | -14.6% | -14.3% | -14.5% |
| Majors 4h (majors 4h) | -4.0% | -4.0% | -2.9% | -4.8% |
| Alts 1h (alts 1h) | -16.3% | -16.2% | -19.3% | -16.1% |
| Alts 4h (alts 4h) | -1.2% | +0.2% | +1.2% | -2.0% |
| Recent year 1h (all 1h recent) | -1.5% | -6.0% | +1.4% | -1.5% |
| Recent year 4h (all 4h recent) | -4.8% | -3.6% | -4.1% | -5.6% |
| Recent majors (majors 1h recent) | -9.7% | -9.8% | -13.8% | -7.6% |
| Recent alts (alts 1h recent) | +0.0% | +3.2% | -3.7% | +0.4% |
| No mirror 1h (all 1h) | +0.5% | +0.3% | +0.5% | -1.3% |
| No mirror 4h (all 4h) | -8.5% | -7.5% | -9.7% | -7.9% |

Species teams on the test window: neural +8.3%; formula +14.3%; style -2.7%.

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
| val Sharpe | weak practice score | 2255 |
| val drawdown | big losses in practice | 808 |
| exposure | barely trading | 508 |
| months won | one lucky month carrying the rest | 2486 |
| up and down markets | only winning in one market direction | 1394 |
| deflated Sharpe | best-of-many-tries luck | 3175 |
| enough trades | too few bets to judge | 92 |
| t-stat | returns not clearly above zero | 2695 |
| both coin groups | edge on only a few coins | 993 |
| early and late | edge in only one stretch of time | 2359 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3179 |
| beats null | scores luck alone reaches on scrambled history | 2709 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.46 (Sharpe 1.00); Core 1h triplet reached val score -1.68 (Sharpe 0.52); 4h swing twin reached val score -0.90 (Sharpe 1.38); Majors 1h reached val score -0.98 (Sharpe 1.41). **The bar for real genomes: val score above -0.90.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.47 | 2.15 | 1.66 |
| formula | 2.73 | 2.09 | 1.89 |
| style | 1.08 | 0.84 | 0.09 |

## What works with what (ledger after 29 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+50.59); Coin news tone 7d + Long/short account ratio (+39.23); Fear & Greed 7d change + S&P 500 5d return (+34.74); Market dispersion + S&P 500 5d return (+22.30); S&P 500 5d return + VIX 5d change (+12.12); S&P 500 5d return + Stablecoin supply 7d change (+9.91).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3315.05); 10y yield 5d change + VIX 5d change (-2276.57); 10y yield 5d change + Moon phase sin (placebo) (-2059.13); 10y yield 5d change + Fear & Greed level (-1151.74); 10y yield 5d change + S&P 500 20d return (-951.42); 10y yield 5d change + US dollar 5d change (-895.92).

**Placebo check:** moon-phase inputs rank 9 and 56 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: BTC 1d move, Correlation to BTC 7d, DI+ minus DI-, Regression projection 3d->1d, VIX 5d change, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1040 | 9.02 | -2.60 |
| 1 | 1050 | 6.31 | -3.23 |
| 2 | 1030 | 5.72 | -1.24 |
| 3 | 1320 | 0.56 | -2.19 |
| 4 | 1130 | 5.84 | -1.55 |
| 5 | 2400 | 0.96 | -2.11 |
| 6 | 1600 | -0.48 | -1.12 |
| 7 | 1090 | -2.90 | -1.83 |
| 8 | 1080 | 10.96 | 0.38 |
| 9 | 820 | 4.80 | 1.02 |
| 10 | 2370 | 1.26 | -1.50 |
| 11 | 3630 | 2.35 | -2.16 |
| 12 | 1460 | 9.89 | -2.16 |
| 13 | 1470 | -2.90 | -1.68 |
| 14 | 1330 | 3.78 | -1.40 |
| 15 | 2800 | 1.64 | -2.49 |
| 16 | 2730 | -0.11 | -1.57 |
| 17 | 2800 | 0.28 | -2.26 |
| 18 | 5020 | 3.69 | -0.22 |
| 19 | 940 | 5.91 | 1.49 |
| 20 | 1120 | 8.67 | -2.01 |
| 21 | 1140 | 9.54 | -3.41 |
| 22 | 1120 | 5.98 | -0.91 |
| 23 | 1460 | 1.05 | -1.94 |
| 24 | 1240 | 1.83 | -1.75 |
| 25 | 3590 | -0.00 | -1.95 |
| 26 | 2440 | -0.38 | -1.56 |
| 27 | 1460 | -2.90 | -2.20 |
| 28 | 1480 | 4.66 | -0.78 |
| 29 | 1400 | 4.27 | 1.28 |
| 30 | 950 | 8.50 | -2.01 |
| 31 | 940 | 7.89 | -3.72 |
| 32 | 940 | 3.93 | -1.20 |
| 33 | 1230 | 1.04 | -1.85 |
| 34 | 900 | -2.90 | -1.93 |
| 35 | 5810 | -2.35 | -1.92 |
| 36 | 3070 | 4.15 | -2.36 |
| 37 | 2070 | -2.90 | -1.74 |
| 38 | 2100 | 9.03 | -0.72 |
| 39 | 2400 | 1.95 | 0.07 |
| 40 | 1140 | 8.37 | -2.31 |
| 41 | 1140 | 7.47 | -3.84 |
| 42 | 1150 | 5.11 | -1.57 |
| 43 | 1760 | 1.79 | -2.20 |
| 44 | 1260 | 4.05 | -1.34 |
| 45 | 4710 | 3.31 | -1.91 |
| 46 | 3100 | 0.90 | -1.40 |
| 47 | 1860 | -2.90 | -1.93 |
| 48 | 1880 | 10.64 | 0.35 |
| 49 | 2050 | 6.51 | 0.99 |
| 50 | 1130 | 9.67 | -2.35 |
| 51 | 1140 | 10.06 | -3.81 |
| 52 | 950 | 3.39 | -1.81 |
| 53 | 1430 | 4.63 | -0.97 |
| 54 | 960 | 7.76 | -0.47 |
| 55 | 3110 | 4.63 | -1.71 |
| 56 | 690 | 5.21 | -1.03 |
| 57 | 630 | 10.84 | -0.96 |
| 58 | 620 | 8.48 | -1.78 |
| 59 | 440 | 7.83 | 0.99 |
| 60 | 2920 | 6.39 | -1.28 |
| 61 | 5040 | 1.77 | -1.71 |
| 62 | 2060 | 11.51 | -1.16 |
| 63 | 2350 | 8.80 | -3.04 |
| 64 | 2320 | 7.58 | -1.17 |
| 65 | 2160 | 1.05 | -2.33 |
| 66 | 3150 | 0.18 | -0.43 |
| 67 | 1410 | -0.97 | -2.21 |
| 68 | 1630 | 11.79 | 0.76 |
| 69 | 1300 | 7.46 | 0.95 |
| 70 | 1000 | 9.02 | -2.02 |
| 71 | 1020 | 7.64 | -3.30 |
| 72 | 1270 | -2.67 | -1.65 |
| 73 | 2550 | -0.08 | -1.96 |
| 74 | 830 | 3.84 | -1.53 |
| 75 | 1310 | 6.95 | -1.40 |
| 76 | 1170 | 9.99 | 0.94 |
| 77 | 1680 | 1.01 | -2.00 |
| 78 | 3570 | -2.07 | -1.54 |
| 79 | 1110 | 4.84 | 0.88 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.2). **0 of 93 signals passed** clearly; 9 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.3 | 2.3 | +144% |
| Halving cycle cos | buy high, sell low | 1.2 | 1.3 | +83% |
| Wikipedia crypto attention | buy high, sell low | 0.8 | 0.6 | +38% |
| Long/short account ratio | sell high, buy low | 0.1 | 1.4 | +19% |
| US dollar 5d change | sell high, buy low | 0.5 | 0.7 | +47% |
| Return 7d | buy high, sell low | 0.5 | 0.5 | +28% |
| Wikipedia attention 7d change | buy high, sell low | 0.1 | 0.9 | +60% |
| Elliott leg extension | buy high, sell low | 0.3 | 0.2 | +9% |
| Elliott phase cos | buy high, sell low | 0.1 | 0.3 | +10% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 2413 genomes, 8.18 luck checks failed on average, 33 beat the null, 0 passed all, best val score 0.64; all signals: 627 genomes, 3.74 luck checks failed on average, 378 beat the null, 0 passed all, best val score 1.49.
