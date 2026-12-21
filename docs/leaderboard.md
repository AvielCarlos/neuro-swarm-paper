# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.77.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +10.5% | 3.50 | 5.0% |
| Buy & hold, all 20 equal weight | -41.6% | -4.22 | 48.7% |
| Buy & hold, BTC | -44.7% | -5.13 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.52 | 2.41 | 2.63 | 0.00 | 10.3% | +0.4% | 0.22 | 11.1% | 100% | 0.09 | 48% |
| 2 | past best | neural | 2.61 | 2.30 | 2.91 | 0.00 | 10.3% | +21.3% | 5.26 | 4.8% | 97% | -0.08 | 47% |
| 3 | past best | neural | 2.59 | 2.61 | 2.56 | 0.00 | 11.0% | +15.2% | 4.16 | 4.1% | 95% | 0.04 | 48% |
| 4 | 4h swing 22 (chop) | neural | 2.68 | 2.51 | 2.84 | 0.00 | 10.8% | +2.9% | 0.97 | 7.3% | 92% | 0.07 | 48% |
| 5 | past best | neural | 2.77 | 2.78 | 2.75 | 0.00 | 10.3% | +12.1% | 3.17 | 6.0% | 92% | 0.01 | 48% |
| 6 | past best | neural | 2.62 | 2.76 | 2.48 | 0.00 | 10.1% | -2.9% | -0.68 | 9.4% | 89% | 0.13 | 48% |
| 7 | past best | neural | 2.27 | 2.11 | 2.44 | 0.00 | 10.0% | -5.7% | -1.46 | 12.8% | 100% | 0.07 | 48% |
| 8 | past best | neural | 2.69 | 2.86 | 2.53 | 0.00 | 10.2% | +5.6% | 1.59 | 10.1% | 95% | 0.05 | 48% |
| 9 | past best | neural | 2.35 | 2.28 | 2.43 | 0.00 | 11.7% | +7.2% | 1.84 | 10.1% | 97% | 0.01 | 47% |
| 10 | past best | neural | 2.41 | 2.36 | 2.46 | 0.00 | 10.9% | +13.4% | 3.46 | 5.3% | 92% | -0.03 | 48% |
| 11 | No mirror 1h 74 (crossbred) | neural | 2.44 | 2.55 | 2.34 | 0.00 | 10.3% | +6.8% | 1.95 | 7.2% | 95% | -0.00 | 48% |
| 12 | Core 1h triplet 14 (crossbred) | neural | 2.81 | 3.06 | 2.55 | 0.00 | 11.0% | -6.8% | -1.64 | 14.9% | 95% | 0.28 | 47% |
| 13 | past best | neural | 2.42 | 2.54 | 2.30 | 0.00 | 10.0% | +10.9% | 2.88 | 8.6% | 95% | -0.01 | 48% |
| 14 | 4h swing 22 (chop) | neural | 2.56 | 2.52 | 2.59 | 0.00 | 10.0% | +3.1% | 0.94 | 8.6% | 87% | 0.21 | 47% |
| 15 | past best | neural | 2.90 | 3.26 | 2.53 | 0.00 | 14.6% | +4.3% | 1.28 | 7.8% | 92% | 0.10 | 48% |

Across all 1939 hall-of-fame genomes: median test Sharpe 1.05, 62% positive. Correlation between validation score and test Sharpe: 0.33 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| MACD hist | 1.00 |
| S&P 500 5d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Distance from 7d mean | 1.00 |
| Daily pivot distance | 1.00 |
| VIX level | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +12.3% return, Sharpe 4.79, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 1.97 | 76% | -6.7% | -1.82 |
| 2 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.82 | 76% | +23.2% | 4.70 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.51 | 68% | +19.0% | 5.23 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.55 | 68% | +20.6% | 5.31 |
| 5 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.24 | 66% | +5.9% | 1.71 |
| 6 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.38 | 71% | +15.5% | 3.21 |
| 7 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.53 | 55% | +19.3% | 5.24 |
| 8 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.39 | 63% | +15.7% | 4.10 |
| 9 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.12 | 55% | +5.3% | 1.33 |
| 10 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.02 | 63% | -1.4% | -0.16 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -13.9% return, Sharpe -4.91, max drawdown 16.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.70·Funding carry -3.13·Trend-following -0.41·Pairs / relative value -0.39·Momentum rotation -0.33·Grid | Past best | 0.24 | 45% | -14.2% | -4.94 |
| 2 | -3.65·Funding carry -3.42·Trend-following +1.12·Moving-average trend -0.53·Grid +0.31·DCA (buy the dip) | Past best | 0.17 | 45% | -12.8% | -5.19 |
| 3 | -2.20·Trend-following +1.22·Funding carry -1.17·Momentum rotation +0.74·Moving-average trend -0.61·Grid | Past best | 0.42 | 53% | -14.0% | -4.36 |
| 4 | -2.98·Funding carry -2.93·Trend-following +1.92·Moving-average trend +0.70·Cascade fade +0.28·DCA (buy the dip) | Past best | 0.41 | 55% | -14.7% | -5.16 |
| 5 | -7.38·Funding carry -5.67·Trend-following -0.84·Grid +0.82·Momentum rotation +0.77·BTC lead-lag | Past best | 0.18 | 53% | -14.1% | -4.90 |
| 6 | -3.93·Funding carry -3.16·Trend-following +1.28·Mean reversion +1.09·Moving-average trend -1.04·Pairs / relative value | Past best | 0.19 | 47% | -14.3% | -5.19 |
| 7 | +13.40·Funding carry -9.41·Trend-following +5.71·Moving-average trend +3.60·Mean reversion -1.44·Cascade fade | Past best | 0.50 | 50% | -5.7% | -3.88 |
| 8 | -3.91·Trend-following -3.69·Funding carry +1.05·Moving-average trend +0.51·DCA (buy the dip) -0.33·Grid | Past best | 0.25 | 50% | -14.1% | -4.71 |
| 9 | +20.49·Funding carry -10.21·Trend-following +5.99·Moving-average trend +2.86·Momentum rotation +2.58·Mean reversion | Past best | 0.51 | 53% | -7.4% | -5.19 |
| 10 | +21.68·Funding carry -9.52·Trend-following +5.01·Moving-average trend +1.82·Mean reversion -1.75·Cascade fade | Core 1h triplet | 0.50 | 53% | -8.9% | -5.36 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +15.8% | +17.3% | +10.7% | +18.1% |
| Core 1h twin (all 1h) | +10.1% | +13.0% | +4.2% | +11.4% |
| Core 1h triplet (all 1h) | +6.3% | +6.7% | +5.7% | +6.1% |
| Bot styles (all 1h) | -0.8% | -0.2% | +2.1% | -2.9% |
| 4h swing (all 4h) | +4.8% | +5.2% | +2.9% | +6.3% |
| 4h swing twin (all 4h) | +1.0% | +2.4% | +1.6% | +0.7% |
| Majors 1h (majors 1h) | +20.8% | +23.4% | +18.5% | +21.2% |
| Majors 4h (majors 4h) | +14.0% | +14.4% | +13.3% | +14.2% |
| Alts 1h (alts 1h) | +15.5% | +18.1% | +12.9% | +16.5% |
| Alts 4h (alts 4h) | +13.2% | +17.6% | +7.8% | +14.7% |
| Recent year 1h (all 1h recent) | -0.2% | +0.4% | -0.8% | -0.1% |
| Recent year 4h (all 4h recent) | +6.2% | +6.2% | +4.6% | +7.1% |
| Recent majors (majors 1h recent) | +11.1% | +12.1% | +9.9% | +12.6% |
| Recent alts (alts 1h recent) | +3.4% | +6.5% | +5.1% | +3.6% |
| No mirror 1h (all 1h) | +12.4% | +15.4% | +11.8% | +12.2% |
| No mirror 4h (all 4h) | +13.2% | +13.5% | +9.3% | +15.5% |

Species teams on the test window: neural +10.5%; formula +12.3%; style -13.9%.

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
| val Sharpe | weak practice score | 1727 |
| val drawdown | big losses in practice | 320 |
| exposure | barely trading | 270 |
| months won | one lucky month carrying the rest | 1776 |
| up and down markets | only winning in one market direction | 914 |
| deflated Sharpe | best-of-many-tries luck | 3175 |
| enough trades | too few bets to judge | 2 |
| t-stat | returns not clearly above zero | 1862 |
| both coin groups | edge on only a few coins | 636 |
| early and late | edge in only one stretch of time | 1719 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3090 |
| beats null | scores luck alone reaches on scrambled history | 2137 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.80 (Sharpe 0.22); Core 1h triplet reached val score -1.08 (Sharpe 0.96); 4h swing twin reached val score -1.42 (Sharpe 1.47); Majors 1h reached val score -0.61 (Sharpe 1.06). **The bar for real genomes: val score above -0.61.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.76 | 2.16 | 2.28 |
| formula | 2.56 | 1.75 | 1.57 |
| style | 1.02 | -0.99 | 0.94 |

## What works with what (ledger after 34 batch(es), older votes fade)

Worked best together: Coin news tone 7d + Long/short account ratio (+31.00); Halving cycle cos + S&P 500 5d return (+22.45); Fear & Greed 7d change + S&P 500 5d return (+13.37); Market dispersion + S&P 500 5d return (+9.90); Coin news tone 7d + Ichimoku cloud distance (+6.33); S&P 500 5d return + VIX 5d change (+5.38).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3015.93); 10y yield 5d change + VIX 5d change (-1794.45); 10y yield 5d change + Moon phase sin (placebo) (-1794.00); 10y yield 5d change + Wikipedia attention 7d change (-840.32); 10y yield 5d change + Fear & Greed level (-724.45); 10y yield 5d change + US dollar 5d change (-680.90).

**Placebo check:** moon-phase inputs rank 5 and 66 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: DI+ minus DI-, Correlation to BTC 7d, Variance ratio (Hurst proxy), Regression projection 3d->1d, VIX 5d change, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 960 | 10.77 | 0.77 |
| 1 | 960 | 8.25 | -3.03 |
| 2 | 980 | 7.30 | 1.33 |
| 3 | 1480 | -0.97 | -1.95 |
| 4 | 950 | 6.17 | 1.31 |
| 5 | 4040 | 1.96 | -1.94 |
| 6 | 2280 | 3.14 | -1.64 |
| 7 | 1440 | -0.90 | -2.04 |
| 8 | 1410 | 8.87 | 1.13 |
| 9 | 1280 | 5.08 | 0.84 |
| 10 | 2300 | 0.07 | -1.13 |
| 11 | 3690 | -1.26 | -1.95 |
| 12 | 1400 | 10.74 | 0.45 |
| 13 | 1390 | 3.32 | -1.08 |
| 14 | 1250 | 8.73 | 1.38 |
| 15 | 2090 | 2.43 | -1.72 |
| 16 | 2050 | -0.00 | -1.39 |
| 17 | 2070 | -2.90 | -2.02 |
| 18 | 4810 | 1.17 | -1.57 |
| 19 | 620 | 6.25 | 1.27 |
| 20 | 540 | 9.36 | 0.42 |
| 21 | 540 | 9.11 | -3.69 |
| 22 | 540 | 7.47 | 1.30 |
| 23 | 600 | 2.68 | -1.68 |
| 24 | 410 | 3.90 | 1.10 |
| 25 | 2900 | -0.04 | -1.79 |
| 26 | 1270 | 1.54 | -1.52 |
| 27 | 1050 | -2.90 | -1.85 |
| 28 | 1000 | 5.41 | -1.37 |
| 29 | 740 | 6.98 | 1.00 |
| 30 | 2030 | 11.30 | -0.34 |
| 31 | 2030 | 9.07 | -2.77 |
| 32 | 2000 | 5.83 | -0.51 |
| 33 | 3290 | -0.43 | -2.33 |
| 34 | 3110 | 4.81 | 0.27 |
| 35 | 5940 | -0.37 | -1.83 |
| 36 | 2990 | 4.61 | -2.04 |
| 37 | 2020 | -2.15 | -1.78 |
| 38 | 1840 | 10.89 | -0.29 |
| 39 | 1990 | 6.32 | 0.16 |
| 40 | 1050 | 10.70 | 0.41 |
| 41 | 1230 | 6.86 | -3.76 |
| 42 | 1060 | 7.45 | 1.41 |
| 43 | 1600 | 0.87 | -1.99 |
| 44 | 1250 | 4.94 | 1.32 |
| 45 | 4290 | -2.88 | -1.89 |
| 46 | 1980 | 1.27 | -1.57 |
| 47 | 1470 | -0.15 | -1.95 |
| 48 | 1220 | 8.04 | 1.33 |
| 49 | 1390 | 4.42 | 0.88 |
| 50 | 630 | 12.01 | 0.83 |
| 51 | 630 | 8.38 | -2.75 |
| 52 | 520 | 11.81 | 0.97 |
| 53 | 590 | 4.48 | -1.96 |
| 54 | 410 | 7.72 | 0.93 |
| 55 | 2850 | 1.57 | -1.44 |
| 56 | 1770 | 6.56 | -1.13 |
| 57 | 1180 | -0.97 | -2.01 |
| 58 | 1180 | 9.51 | -1.74 |
| 59 | 990 | 6.93 | 1.13 |
| 60 | 4170 | 3.00 | -1.51 |
| 61 | 6720 | -0.66 | -1.79 |
| 62 | 2500 | 9.81 | 0.21 |
| 63 | 2900 | 11.83 | -2.90 |
| 64 | 3240 | 12.28 | 0.15 |
| 65 | 2020 | 7.10 | -1.77 |
| 66 | 3140 | 1.37 | -1.01 |
| 67 | 1380 | -1.01 | -1.90 |
| 68 | 1630 | 13.08 | 0.25 |
| 69 | 1290 | 7.12 | 0.99 |
| 70 | 590 | 11.03 | 0.05 |
| 71 | 590 | 6.11 | -3.44 |
| 72 | 670 | 2.73 | -1.94 |
| 73 | 2460 | -0.10 | -2.00 |
| 74 | 410 | 4.09 | 1.39 |
| 75 | 1150 | 2.43 | -2.06 |
| 76 | 1150 | 8.96 | 0.80 |
| 77 | 1940 | 1.17 | -2.02 |
| 78 | 3840 | -0.92 | -1.73 |
| 79 | 1000 | 4.77 | 1.02 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.62). **0 of 93 signals passed** clearly; 6 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Halving cycle cos | buy high, sell low | 1.0 | 1.4 | +83% |
| Wikipedia attention 7d change | buy high, sell low | 0.5 | 1.4 | +86% |
| Wikipedia crypto attention | buy high, sell low | 1.1 | 0.5 | +30% |
| US dollar 5d change | sell high, buy low | 0.9 | 0.6 | +33% |
| Return 7d | buy high, sell low | 0.9 | 0.5 | +26% |
| Hacker News crypto attention | buy high, sell low | 0.5 | 0.4 | +26% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 1589 genomes, 8.05 luck checks failed on average, 19 beat the null, 0 passed all, best val score 0.58; all signals: 1451 genomes, 2.95 luck checks failed on average, 958 beat the null, 0 passed all, best val score 1.49.
