# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.89.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +5.3% | 1.88 | 5.1% |
| Buy & hold, all 20 equal weight | -40.8% | -4.11 | 48.7% |
| Buy & hold, BTC | -44.1% | -5.02 | 49.8% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.99 | 3.21 | 2.78 | 0.00 | 14.0% | +4.1% | 1.22 | 7.8% | 92% | 0.10 | 48% |
| 2 | past best | neural | 2.43 | 2.41 | 2.44 | 0.00 | 11.7% | +6.0% | 1.83 | 5.2% | 87% | 0.12 | 48% |
| 3 | past best | neural | 2.72 | 2.55 | 2.89 | 0.00 | 9.3% | +7.8% | 2.00 | 6.5% | 87% | 0.17 | 48% |
| 4 | past best | neural | 2.83 | 2.81 | 2.84 | 0.00 | 10.3% | -3.7% | -0.91 | 9.4% | 95% | 0.13 | 48% |
| 5 | past best | neural | 2.62 | 2.52 | 2.72 | 0.00 | 10.3% | +10.8% | 2.88 | 6.0% | 89% | 0.02 | 48% |
| 6 | past best | neural | 2.42 | 2.19 | 2.66 | 0.00 | 10.4% | +8.1% | 2.21 | 6.7% | 84% | 0.00 | 47% |
| 7 | Bot styles 19 (crossbred) | neural | 2.59 | 2.52 | 2.67 | 0.00 | 10.2% | +7.0% | 1.90 | 8.7% | 89% | 0.01 | 47% |
| 8 | past best | neural | 2.10 | 2.03 | 2.16 | 0.00 | 10.7% | -1.3% | -0.20 | 13.2% | 97% | 0.05 | 48% |
| 9 | Majors 1h 34 (crossbred) | neural | 2.57 | 2.96 | 2.18 | 0.00 | 10.2% | +8.2% | 2.13 | 7.5% | 89% | -0.08 | 48% |
| 10 | past best | neural | 2.58 | 2.49 | 2.67 | 0.00 | 10.6% | +3.3% | 1.01 | 10.3% | 95% | 0.10 | 47% |
| 11 | Recent year 4h 59 (crossbred) | neural | 2.68 | 2.49 | 2.88 | 0.00 | 10.7% | -0.6% | -0.11 | 8.7% | 92% | 0.08 | 48% |
| 12 | past best | neural | 2.68 | 2.76 | 2.61 | 0.00 | 10.6% | +4.6% | 1.39 | 8.5% | 95% | 0.13 | 47% |
| 13 | No mirror 4h 76 (chop) | neural | 2.64 | 2.41 | 2.86 | 0.00 | 10.7% | -15.9% | -4.40 | 18.0% | 87% | 0.28 | 45% |
| 14 | past best | neural | 2.44 | 2.15 | 2.73 | 0.00 | 10.6% | -2.6% | -0.80 | 9.4% | 92% | 0.13 | 47% |
| 15 | past best | neural | 2.48 | 2.74 | 2.22 | 0.00 | 11.1% | -2.3% | -0.44 | 13.6% | 82% | 0.19 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.85, 60% positive. Correlation between validation score and test Sharpe: 0.24 (near zero means validation skill did not carry forward).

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
| Fear & Greed 7d change | 1.00 |
| 10y yield 5d change | 1.00 |
| Distance from 7d mean | 1.00 |
| Funding rate | 1.00 |
| Long/short account ratio | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +11.9% return, Sharpe 4.66, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.97 | 79% | +22.5% | 4.59 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.09 | 76% | -6.3% | -1.70 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.61 | 66% | +18.6% | 5.12 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.64 | 68% | +20.1% | 5.19 |
| 5 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.39 | 68% | +5.1% | 1.50 |
| 6 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.49 | 71% | +14.7% | 3.08 |
| 7 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.55 | 55% | +18.4% | 5.04 |
| 8 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.40 | 61% | +14.8% | 3.90 |
| 9 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.21 | 55% | +5.9% | 1.45 |
| 10 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.04 | 66% | -0.7% | -0.01 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -12.0% return, Sharpe -4.88, max drawdown 13.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.70·Funding carry -3.13·Trend-following -0.41·Pairs / relative value -0.39·Momentum rotation -0.33·Grid | Recent alts | 0.38 | 53% | -13.9% | -4.92 |
| 2 | -2.98·Funding carry -2.93·Trend-following +1.92·Moving-average trend +0.70·Cascade fade +0.28·DCA (buy the dip) | Recent alts | 0.56 | 50% | -13.8% | -4.92 |
| 3 | -3.76·Trend-following +2.91·Moving-average trend -2.44·Funding carry +0.79·Momentum rotation +0.34·DCA (buy the dip) | Past best | 0.36 | 45% | -14.2% | -4.79 |
| 4 | +13.40·Funding carry -9.41·Trend-following +5.71·Moving-average trend +3.60·Mean reversion -1.44·Cascade fade | Core 1h twin | 0.67 | 53% | -5.6% | -3.81 |
| 5 | -12.31·Funding carry -10.48·Trend-following +4.80·Moving-average trend +1.89·Pairs / relative value -1.15·Grid | Past best | 0.34 | 47% | -12.5% | -5.19 |
| 6 | -3.65·Funding carry -3.42·Trend-following +1.12·Moving-average trend -0.53·Grid +0.31·DCA (buy the dip) | Recent alts | 0.34 | 45% | -12.8% | -5.16 |
| 7 | -4.40·Trend-following +2.71·Moving-average trend -2.29·Funding carry +0.68·Momentum rotation -0.64·Pairs / relative value | Past best | 0.61 | 47% | -12.7% | -4.66 |
| 8 | +20.49·Funding carry -10.21·Trend-following +5.99·Moving-average trend +2.86·Momentum rotation +2.58·Mean reversion | Past best | 0.67 | 55% | -7.4% | -5.17 |
| 9 | +11.42·Funding carry -9.80·Trend-following +6.89·Moving-average trend +2.18·Mean reversion +0.84·Momentum rotation | Past best | 0.72 | 53% | -11.6% | -4.14 |
| 10 | -2.80·Trend-following -1.91·Momentum rotation +1.34·Funding carry +1.18·Moving-average trend +0.62·Mean reversion | Past best | 0.72 | 53% | -7.9% | -4.10 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +9.8% | +9.7% | +8.0% | +10.0% |
| Core 1h twin (all 1h) | -0.8% | +0.1% | +3.0% | -1.6% |
| Core 1h triplet (all 1h) | +9.4% | +9.8% | +8.5% | +10.4% |
| Bot styles (all 1h) | +6.4% | +7.6% | +8.7% | +5.0% |
| 4h swing (all 4h) | +13.1% | +14.6% | +12.8% | +13.6% |
| 4h swing twin (all 4h) | +9.8% | +11.5% | +10.7% | +8.9% |
| Majors 1h (majors 1h) | +1.7% | +3.7% | +3.2% | +0.5% |
| Majors 4h (majors 4h) | -0.2% | +2.2% | +0.3% | -1.2% |
| Alts 1h (alts 1h) | +2.5% | +2.0% | +5.0% | +1.9% |
| Alts 4h (alts 4h) | +14.1% | +14.1% | +10.4% | +14.8% |
| Recent year 1h (all 1h recent) | +0.9% | +1.0% | -2.1% | +2.6% |
| Recent year 4h (all 4h recent) | +1.5% | +2.6% | -0.6% | +1.7% |
| Recent majors (majors 1h recent) | +3.9% | +4.7% | +1.0% | +6.2% |
| Recent alts (alts 1h recent) | +3.9% | +4.9% | +3.6% | +4.4% |
| No mirror 1h (all 1h) | +3.8% | +5.3% | +4.6% | +2.3% |
| No mirror 4h (all 4h) | -4.2% | -4.3% | -4.9% | -4.7% |

Species teams on the test window: neural +5.3%; formula +11.9%; style -12.0%.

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
| val Sharpe | weak practice score | 1640 |
| val drawdown | big losses in practice | 348 |
| exposure | barely trading | 362 |
| months won | one lucky month carrying the rest | 1767 |
| up and down markets | only winning in one market direction | 1125 |
| deflated Sharpe | best-of-many-tries luck | 3172 |
| enough trades | too few bets to judge | 42 |
| t-stat | returns not clearly above zero | 1895 |
| both coin groups | edge on only a few coins | 630 |
| early and late | edge in only one stretch of time | 1701 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3134 |
| beats null | scores luck alone reaches on scrambled history | 1883 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.73 (Sharpe 0.72); Core 1h triplet reached val score -1.84 (Sharpe 0.35); 4h swing twin reached val score -1.75 (Sharpe 0.47); Majors 1h reached val score -1.30 (Sharpe 1.08). **The bar for real genomes: val score above -1.30.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.11 | 2.26 | 2.20 |
| formula | 2.89 | 1.78 | 1.60 |
| style | 1.49 | -0.72 | 0.62 |

## What works with what (ledger after 32 batch(es), older votes fade)

Worked best together: Coin news tone 7d + Long/short account ratio (+36.28); Halving cycle cos + S&P 500 5d return (+31.07); Fear & Greed 7d change + S&P 500 5d return (+19.99); Market dispersion + S&P 500 5d return (+13.70); S&P 500 5d return + VIX 5d change (+7.44); Coin news tone 7d + Ichimoku cloud distance (+7.22).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3091.45); 10y yield 5d change + VIX 5d change (-2008.58); 10y yield 5d change + Moon phase sin (placebo) (-1856.40); 10y yield 5d change + S&P 500 20d return (-839.90); 10y yield 5d change + US dollar 5d change (-825.96); 10y yield 5d change + Fear & Greed level (-821.05).

**Placebo check:** moon-phase inputs rank 7 and 46 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: ADX trend strength, DI+ minus DI-, Variance ratio (Hurst proxy), Regression projection 3d->1d, VIX 5d change, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 960 | 10.00 | 0.05 |
| 1 | 970 | 6.41 | -3.90 |
| 2 | 960 | 8.15 | 1.20 |
| 3 | 1450 | 0.90 | -2.15 |
| 4 | 950 | 8.16 | 1.17 |
| 5 | 3370 | -0.52 | -2.05 |
| 6 | 2430 | -0.65 | -1.01 |
| 7 | 1470 | 0.29 | -2.15 |
| 8 | 1470 | 9.99 | 0.57 |
| 9 | 1390 | 5.94 | 1.16 |
| 10 | 650 | 4.00 | -1.85 |
| 11 | 2480 | -0.93 | -2.10 |
| 12 | 590 | 9.30 | 0.35 |
| 13 | 590 | -2.07 | -1.84 |
| 14 | 400 | 7.42 | 1.19 |
| 15 | 2220 | -1.77 | -2.13 |
| 16 | 2160 | 4.05 | -1.92 |
| 17 | 2210 | 1.95 | -2.14 |
| 18 | 4090 | -0.45 | -1.70 |
| 19 | 720 | 4.85 | 1.33 |
| 20 | 1180 | 9.46 | 0.10 |
| 21 | 1190 | 6.72 | -3.60 |
| 22 | 1200 | 9.50 | 1.31 |
| 23 | 1970 | 0.80 | -2.07 |
| 24 | 1290 | 8.28 | 1.26 |
| 25 | 2540 | 1.95 | -2.05 |
| 26 | 1400 | -3.33 | -1.68 |
| 27 | 1040 | -2.90 | -2.05 |
| 28 | 1020 | 5.02 | -1.74 |
| 29 | 810 | 6.10 | 1.04 |
| 30 | 1760 | 9.35 | -0.39 |
| 31 | 1830 | 9.03 | -2.88 |
| 32 | 1790 | 5.31 | -1.04 |
| 33 | 2740 | 2.24 | -2.08 |
| 34 | 2680 | 8.38 | 0.20 |
| 35 | 4960 | -1.81 | -1.97 |
| 36 | 1380 | 5.74 | -1.95 |
| 37 | 1060 | 1.20 | -1.88 |
| 38 | 1050 | 11.27 | -0.78 |
| 39 | 930 | 8.41 | 0.36 |
| 40 | 1280 | 10.17 | -0.15 |
| 41 | 1300 | 6.37 | -3.83 |
| 42 | 1280 | 7.75 | 1.12 |
| 43 | 2070 | -0.72 | -2.07 |
| 44 | 1330 | 0.83 | 1.22 |
| 45 | 4020 | 2.61 | -2.09 |
| 46 | 2120 | 4.33 | -1.34 |
| 47 | 1390 | 0.67 | -2.14 |
| 48 | 1370 | 11.92 | 0.54 |
| 49 | 1330 | 3.80 | 1.19 |
| 50 | 630 | 11.98 | 0.06 |
| 51 | 640 | 7.78 | -3.52 |
| 52 | 520 | 9.86 | 1.14 |
| 53 | 590 | 1.47 | -2.13 |
| 54 | 410 | 5.99 | 1.15 |
| 55 | 3520 | 2.38 | -1.74 |
| 56 | 1720 | 5.82 | -1.24 |
| 57 | 1340 | 9.99 | -1.49 |
| 58 | 1260 | 8.24 | -1.52 |
| 59 | 1130 | 10.81 | 1.29 |
| 60 | 2550 | 5.80 | -1.34 |
| 61 | 4470 | 1.91 | -1.75 |
| 62 | 1620 | 8.50 | 0.55 |
| 63 | 2070 | 9.79 | -3.23 |
| 64 | 1690 | 8.97 | -0.47 |
| 65 | 830 | 4.99 | -1.02 |
| 66 | 3350 | 0.88 | -0.64 |
| 67 | 730 | -2.90 | -3.00 |
| 68 | 860 | 11.16 | 0.13 |
| 69 | 530 | 8.08 | 0.48 |
| 70 | 1140 | 8.33 | -0.83 |
| 71 | 1120 | 3.69 | -3.85 |
| 72 | 1770 | -0.73 | -1.79 |
| 73 | 2720 | -0.43 | -1.82 |
| 74 | 930 | 4.24 | 1.11 |
| 75 | 1490 | 2.36 | -0.87 |
| 76 | 1470 | 8.16 | 1.25 |
| 77 | 2830 | 0.19 | -1.76 |
| 78 | 5320 | 0.07 | -1.79 |
| 79 | 1470 | 5.52 | 0.75 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.22). **0 of 93 signals passed** clearly; 13 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.1 | 2.6 | +160% |
| Halving cycle cos | buy high, sell low | 1.2 | 1.3 | +81% |
| Wikipedia crypto attention | buy high, sell low | 1.4 | 0.7 | +44% |
| US dollar 5d change | sell high, buy low | 0.8 | 0.9 | +56% |
| Wikipedia attention 7d change | buy high, sell low | 0.4 | 1.3 | +80% |
| Return 7d | buy high, sell low | 0.9 | 0.5 | +28% |
| BTC implied vol (DVOL) | sell high, buy low | 0.1 | 0.8 | +30% |
| Same-hour seasonality 60d | sell high, buy low | 0.7 | 0.0 | +1% |
| Elliott phase cos | buy high, sell low | 0.4 | 0.2 | +5% |
| Ichimoku cloud distance | buy high, sell low | 0.5 | 0.1 | +4% |
| Elliott leg extension | buy high, sell low | 0.2 | 0.3 | +15% |
| XS rank 30d return | buy high, sell low | 0.5 | 0.0 | +0% |
| XS rank 30d return | buy high, sell low vs other coins | 0.5 | 0.0 | +0% |
| Implied minus realised vol | buy high, sell low | 0.2 | 0.1 | +5% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 1609 genomes, 8.05 luck checks failed on average, 73 beat the null, 0 passed all, best val score 1.03; all signals: 1431 genomes, 3.0 luck checks failed on average, 1106 beat the null, 0 passed all, best val score 1.33.
