# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.98.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +7.4% | 2.29 | 6.2% |
| Buy & hold, all 20 equal weight | -42.7% | -4.39 | 50.0% |
| Buy & hold, BTC | -45.4% | -5.24 | 51.0% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.82 | 2.82 | 2.81 | 0.00 | 11.3% | +1.2% | 0.45 | 8.2% | 92% | 0.13 | 48% |
| 2 | past best | neural | 2.73 | 2.59 | 2.87 | 0.00 | 10.8% | +11.4% | 2.71 | 9.1% | 89% | -0.02 | 48% |
| 3 | past best | neural | 2.82 | 2.59 | 3.05 | 0.00 | 10.0% | +1.8% | 0.58 | 7.4% | 92% | -0.06 | 48% |
| 4 | past best | neural | 2.66 | 2.72 | 2.61 | 0.00 | 11.9% | +24.1% | 5.03 | 5.1% | 92% | -0.16 | 47% |
| 5 | past best | neural | 2.82 | 2.46 | 3.17 | 0.00 | 10.1% | -1.3% | -0.24 | 10.9% | 89% | 0.05 | 48% |
| 6 | past best | neural | 2.82 | 2.82 | 2.82 | 0.00 | 9.1% | +9.8% | 2.75 | 3.9% | 87% | -0.04 | 47% |
| 7 | past best | neural | 2.68 | 2.67 | 2.69 | 0.00 | 11.4% | +1.5% | 0.53 | 6.4% | 87% | 0.01 | 48% |
| 8 | past best | neural | 2.56 | 2.38 | 2.74 | 0.00 | 11.0% | +3.2% | 1.07 | 6.0% | 87% | 0.06 | 47% |
| 9 | past best | neural | 2.46 | 1.89 | 3.03 | 0.00 | 11.5% | -2.3% | -0.57 | 10.5% | 89% | 0.10 | 47% |
| 10 | past best | neural | 2.51 | 2.11 | 2.91 | 0.00 | 10.7% | +5.3% | 1.42 | 7.4% | 87% | -0.05 | 47% |
| 11 | past best | neural | 2.37 | 2.26 | 2.48 | 0.00 | 11.0% | +7.1% | 2.01 | 4.8% | 84% | -0.10 | 47% |
| 12 | past best | neural | 2.90 | 2.99 | 2.82 | 0.00 | 10.5% | +12.4% | 3.10 | 5.8% | 87% | -0.05 | 48% |
| 13 | past best | neural | 2.53 | 2.63 | 2.44 | 0.00 | 10.1% | +20.8% | 4.47 | 6.3% | 95% | -0.16 | 47% |
| 14 | past best | neural | 2.36 | 2.15 | 2.56 | 0.00 | 11.0% | -6.3% | -1.69 | 9.5% | 84% | 0.19 | 48% |
| 15 | past best | neural | 2.37 | 2.24 | 2.51 | 0.00 | 10.3% | +1.6% | 0.56 | 8.5% | 87% | 0.09 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe -4.30, 32% positive. Correlation between validation score and test Sharpe: 0.23 (near zero means validation skill did not carry forward).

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
| 10y yield 5d change | 1.00 |
| Distance from 7d mean | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Daily pivot distance | 1.00 |
| VIX level | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.5% return, Sharpe 2.90, max drawdown 4.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.10 | 79% | +24.2% | 4.88 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.16 | 76% | -7.3% | -1.99 |
| 3 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.56 | 66% | +4.8% | 1.44 |
| 4 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.66 | 66% | +16.3% | 3.38 |
| 5 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.31 | 58% | +4.6% | 1.18 |
| 6 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.32 | 63% | -8.6% | -1.97 |
| 7 | +0.74·[Fibonacci level gap × Regression slope 14d] -6.56·[Elliott phase cos when BTC implied vol (DVOL) > 0] -50.64·[(10y yield 5d change - Wikipedia crypto attention)] -1.72·[(Distance from 7d mean - Volatility of volatility)] | 1.53 | 68% | +3.3% | 1.08 |
| 8 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.15 | 66% | -1.4% | -0.15 |
| 9 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.36 | 66% | -2.8% | -0.69 |
| 10 | +0.82·[min(VIX level, Regression slope 14d)] +1.04·[min(News: Adoption & partnerships, Regression slope 3d)] -20.05·[(10y yield 5d change - Wikipedia crypto attention)] +1.71·[max(Variance ratio (Hurst proxy), DeFi TVL 7d change)] | 1.38 | 61% | +2.8% | 0.82 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.1% return, Sharpe -2.74, max drawdown 3.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +20.49·Funding carry -10.21·Trend-following +5.99·Moving-average trend +2.86·Momentum rotation +2.58·Mean reversion | Past best | 0.65 | 55% | -7.4% | -5.25 |
| 2 | +14.68·Funding carry -9.62·Trend-following +4.79·Moving-average trend -1.61·Cascade fade +1.41·Pairs / relative value | Past best | 0.65 | 61% | -2.2% | -2.07 |
| 3 | +11.73·Funding carry -11.41·Trend-following +4.79·Moving-average trend -2.61·Pairs / relative value -2.28·Grid | Past best | 0.59 | 58% | -5.7% | -4.16 |
| 4 | +21.85·Funding carry -11.37·Trend-following +7.64·Moving-average trend +3.53·Mean reversion +2.36·Momentum rotation | Past best | 0.68 | 53% | +0.9% | 0.94 |
| 5 | +16.38·Funding carry +7.34·Moving-average trend +4.58·Mean reversion -2.39·Grid +1.58·Pairs / relative value | Majors 4h | 0.22 | 37% | +3.8% | 1.83 |
| 6 | +15.15·Funding carry -11.84·Trend-following +7.30·Moving-average trend +3.75·Mean reversion +0.93·Momentum rotation | Past best | 0.70 | 61% | -7.0% | -4.31 |
| 7 | +20.47·Funding carry -9.70·Trend-following +1.34·Momentum rotation +1.16·Moving-average trend -1.09·DCA (buy the dip) | Past best | 0.52 | 55% | +3.4% | 2.62 |
| 8 | +21.42·Funding carry -11.26·Trend-following +5.69·Moving-average trend +3.93·Momentum rotation -1.96·Cascade fade | Past best | 0.61 | 58% | -10.8% | -5.39 |
| 9 | -12.41·Funding carry -9.44·Trend-following +4.67·Moving-average trend +2.71·Pairs / relative value +1.50·Momentum rotation | Past best | 0.32 | 45% | -12.1% | -5.99 |
| 10 | +50.59·Funding carry +5.45·Moving-average trend +0.96·DCA (buy the dip) -0.94·Momentum rotation +0.87·Mean reversion | Past best | 0.64 | 55% | +5.3% | 4.19 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -14.2% | -14.1% | -13.7% | -14.2% |
| Core 1h twin (all 1h) | +5.4% | +5.0% | +4.4% | +5.9% |
| Core 1h triplet (all 1h) | -3.3% | -2.9% | -2.7% | -3.5% |
| Bot styles (all 1h) | -10.7% | -11.5% | -11.2% | -10.8% |
| 4h swing (all 4h) | -7.5% | -7.5% | -6.0% | -5.8% |
| 4h swing twin (all 4h) | -12.4% | -12.4% | -6.1% | -11.2% |
| Majors 1h (majors 1h) | +7.6% | +9.0% | +6.7% | +8.0% |
| Majors 4h (majors 4h) | +4.1% | +5.0% | +3.8% | +4.3% |
| Alts 1h (alts 1h) | -8.1% | -8.0% | -10.0% | -9.2% |
| Alts 4h (alts 4h) | -3.8% | -1.8% | -2.1% | -2.0% |
| Recent year 1h (all 1h recent) | -18.3% | -18.4% | -18.6% | -18.6% |
| Recent year 4h (all 4h recent) | -9.3% | -10.2% | -12.2% | -8.5% |
| Recent majors (majors 1h recent) | +4.8% | +5.2% | +4.7% | +4.9% |
| Recent alts (alts 1h recent) | -12.6% | -12.5% | -12.8% | -12.4% |
| No mirror 1h (all 1h) | -14.4% | -14.7% | -17.9% | -14.0% |
| No mirror 4h (all 4h) | +1.1% | +0.7% | -0.5% | +1.5% |

Species teams on the test window: neural +7.4%; formula +8.5%; style -2.1%.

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
| val Sharpe | weak practice score | 2793 |
| val drawdown | big losses in practice | 1118 |
| exposure | barely trading | 529 |
| months won | one lucky month carrying the rest | 2969 |
| up and down markets | only winning in one market direction | 2104 |
| deflated Sharpe | best-of-many-tries luck | 3172 |
| enough trades | too few bets to judge | 75 |
| t-stat | returns not clearly above zero | 3103 |
| both coin groups | edge on only a few coins | 1341 |
| early and late | edge in only one stretch of time | 2852 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3179 |
| beats null | scores luck alone reaches on scrambled history | 3069 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.32 (Sharpe 0.94); Core 1h triplet reached val score -2.44 (Sharpe 0.58); 4h swing twin reached val score -2.00 (Sharpe 0.77); Majors 1h reached val score -1.14 (Sharpe 0.53). **The bar for real genomes: val score above -1.14.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.23 | 2.19 | 1.85 |
| formula | 2.66 | 2.05 | 2.49 |
| style | 0.92 | 1.01 | 0.02 |

## What works with what (ledger after 28 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+59.52); Coin news tone 7d + Long/short account ratio (+42.31); Fear & Greed 7d change + S&P 500 5d return (+40.86); Market dispersion + S&P 500 5d return (+26.24); S&P 500 5d return + VIX 5d change (+14.26); S&P 500 5d return + Stablecoin supply 7d change (+11.66).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3445.15); 10y yield 5d change + VIX 5d change (-2305.77); 10y yield 5d change + Moon phase sin (placebo) (-1988.43); 10y yield 5d change + Fear & Greed level (-1198.32); 10y yield 5d change + US dollar 5d change (-999.98); 10y yield 5d change + S&P 500 5d return (-944.35).

**Placebo check:** moon-phase inputs rank 8 and 56 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 1h, Correlation to BTC 7d, Variance ratio (Hurst proxy), Regression projection 3d->1d, VIX 5d change, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 540 | 8.96 | -2.42 |
| 1 | 530 | 5.62 | -3.79 |
| 2 | 530 | 5.36 | -1.35 |
| 3 | 590 | 1.59 | -2.11 |
| 4 | 400 | 5.39 | -1.84 |
| 5 | 3310 | -2.00 | -1.82 |
| 6 | 2280 | 3.33 | -1.43 |
| 7 | 1390 | -0.49 | -2.06 |
| 8 | 1380 | 8.52 | -3.65 |
| 9 | 1250 | 2.08 | -1.98 |
| 10 | 650 | 0.13 | -1.87 |
| 11 | 2430 | 2.58 | -2.06 |
| 12 | 590 | 6.45 | -2.46 |
| 13 | 590 | -1.47 | -2.44 |
| 14 | 400 | -2.90 | -1.88 |
| 15 | 2780 | 0.07 | -1.85 |
| 16 | 2730 | -3.09 | -1.50 |
| 17 | 2770 | 1.67 | -1.92 |
| 18 | 4030 | -0.71 | -1.81 |
| 19 | 940 | 7.38 | -1.66 |
| 20 | 990 | 10.00 | -2.33 |
| 21 | 990 | 9.61 | -3.14 |
| 22 | 990 | 7.15 | -1.16 |
| 23 | 1530 | 1.68 | -1.88 |
| 24 | 990 | 3.22 | -1.51 |
| 25 | 4260 | -0.88 | -1.83 |
| 26 | 2310 | 0.21 | -1.25 |
| 27 | 1440 | -2.90 | -1.99 |
| 28 | 1420 | 3.01 | -1.68 |
| 29 | 1320 | 3.43 | -1.87 |
| 30 | 1640 | 9.03 | -1.93 |
| 31 | 1630 | 8.00 | -3.37 |
| 32 | 1620 | 7.52 | -0.82 |
| 33 | 2350 | 3.19 | -2.04 |
| 34 | 2260 | 6.26 | -1.50 |
| 35 | 5140 | 0.15 | -1.75 |
| 36 | 1370 | 0.95 | -1.83 |
| 37 | 1060 | -2.90 | -1.62 |
| 38 | 1050 | 9.10 | -2.34 |
| 39 | 920 | 4.90 | -1.23 |
| 40 | 1320 | 9.71 | -2.28 |
| 41 | 1310 | 8.32 | -3.59 |
| 42 | 1310 | 3.28 | -1.01 |
| 43 | 1800 | -2.08 | -1.94 |
| 44 | 1600 | -2.90 | -1.30 |
| 45 | 4880 | -0.36 | -1.94 |
| 46 | 3060 | 3.61 | -0.87 |
| 47 | 1840 | 2.19 | -1.89 |
| 48 | 1850 | 8.58 | -3.42 |
| 49 | 2030 | 8.62 | -1.60 |
| 50 | 1310 | 9.23 | -2.78 |
| 51 | 1540 | 5.70 | -3.84 |
| 52 | 1140 | 7.94 | -2.38 |
| 53 | 1420 | 6.48 | -1.58 |
| 54 | 1220 | 8.46 | -1.36 |
| 55 | 3060 | 2.05 | -1.44 |
| 56 | 670 | 5.38 | -0.97 |
| 57 | 600 | 8.31 | -1.47 |
| 58 | 610 | 7.22 | -1.41 |
| 59 | 420 | 9.74 | -1.54 |
| 60 | 2510 | 2.27 | -1.27 |
| 61 | 4450 | -2.13 | -1.31 |
| 62 | 1760 | 10.99 | -0.85 |
| 63 | 2050 | 13.16 | -3.79 |
| 64 | 2020 | 8.83 | -1.70 |
| 65 | 2060 | 4.82 | -1.50 |
| 66 | 3890 | -0.83 | -1.44 |
| 67 | 1380 | -2.90 | -1.80 |
| 68 | 1600 | 6.89 | -2.72 |
| 69 | 1300 | 9.66 | -0.43 |
| 70 | 1280 | 9.71 | -2.16 |
| 71 | 1270 | 6.75 | -3.57 |
| 72 | 1570 | -0.62 | -1.82 |
| 73 | 2960 | 0.79 | -1.78 |
| 74 | 1170 | 3.47 | -2.07 |
| 75 | 610 | 1.34 | -1.26 |
| 76 | 610 | 8.04 | -1.37 |
| 77 | 680 | 1.46 | -1.88 |
| 78 | 2590 | -0.26 | -1.74 |
| 79 | 410 | 4.56 | -1.82 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.26). **0 of 93 signals passed** clearly; 9 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.3 | 2.6 | +168% |
| Halving cycle cos | buy high, sell low | 1.0 | 1.5 | +97% |
| Long/short account ratio | sell high, buy low | 1.0 | 1.4 | +17% |
| Wikipedia crypto attention | buy high, sell low | 0.7 | 0.6 | +41% |
| News: Hacks & exploits | sell high, buy low | 0.6 | 0.6 | +35% |
| Wikipedia attention 7d change | buy high, sell low | 0.1 | 0.9 | +61% |
| US dollar 5d change | sell high, buy low | 0.6 | 0.4 | +25% |
| Return 7d | buy high, sell low | 0.4 | 0.3 | +20% |
| Elliott phase cos | buy high, sell low | 0.3 | 0.4 | +10% |
