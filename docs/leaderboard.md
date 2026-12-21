# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.78.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +1.4% | 0.58 | 7.0% |
| Buy & hold, all 20 equal weight | -41.9% | -4.27 | 48.7% |
| Buy & hold, BTC | -44.7% | -5.12 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.75 | 2.90 | 2.60 | 0.02 | 11.1% | -6.3% | -1.51 | 14.9% | 100% | 0.28 | 47% |
| 2 | past best | neural | 2.70 | 2.63 | 2.78 | 0.01 | 10.2% | +19.1% | 5.06 | 3.9% | 95% | -0.04 | 47% |
| 3 | past best | neural | 2.31 | 2.10 | 2.52 | 0.00 | 10.0% | -6.0% | -1.58 | 12.7% | 100% | 0.07 | 48% |
| 4 | Bot styles 19 (crossbred) | neural | 2.59 | 2.60 | 2.58 | 0.01 | 10.1% | +3.1% | 1.06 | 5.3% | 92% | 0.11 | 48% |
| 5 | past best | neural | 2.71 | 2.73 | 2.69 | 0.01 | 9.7% | -2.8% | -0.65 | 9.4% | 95% | 0.13 | 48% |
| 6 | Recent year 4h 59 (crossbred) | neural | 2.62 | 2.75 | 2.50 | 0.01 | 10.2% | -7.7% | -2.10 | 13.3% | 100% | 0.10 | 48% |
| 7 | past best | neural | 2.49 | 2.50 | 2.48 | 0.00 | 11.2% | +2.9% | 0.81 | 12.6% | 95% | 0.15 | 48% |
| 8 | past best | neural | 2.66 | 2.42 | 2.89 | 0.00 | 10.3% | +2.6% | 0.88 | 7.3% | 89% | 0.07 | 48% |
| 9 | past best | neural | 2.58 | 2.40 | 2.75 | 0.00 | 10.2% | -3.8% | -1.01 | 9.7% | 92% | 0.22 | 47% |
| 10 | past best | neural | 2.48 | 2.49 | 2.48 | 0.00 | 9.4% | +0.8% | 0.33 | 11.8% | 97% | 0.07 | 46% |
| 11 | Core 1h triplet 14 (crossbred) | neural | 2.94 | 3.05 | 2.83 | 0.02 | 10.4% | +8.3% | 2.58 | 4.7% | 92% | 0.05 | 48% |
| 12 | past best | neural | 2.51 | 2.37 | 2.64 | 0.00 | 12.5% | +6.7% | 1.85 | 10.6% | 95% | 0.01 | 48% |
| 13 | Bot styles 19 (crossbred) | neural | 2.25 | 2.31 | 2.18 | 0.00 | 11.4% | +30.0% | 6.61 | 5.5% | 100% | -0.18 | 46% |
| 14 | past best | neural | 2.62 | 2.74 | 2.49 | 0.01 | 10.8% | +4.3% | 1.31 | 7.1% | 89% | 0.16 | 47% |
| 15 | Alts 1h 42 (chop) | neural | 2.46 | 2.52 | 2.40 | 0.00 | 10.7% | +9.9% | 2.44 | 11.3% | 92% | 0.11 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.95, 59% positive. Correlation between validation score and test Sharpe: 0.07 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| MACD hist | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Distance from 7d mean | 1.00 |
| Funding rate | 1.00 |
| Long/short account ratio | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +12.4% return, Sharpe 4.83, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.90 | 76% | +23.4% | 4.75 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 1.98 | 76% | -6.9% | -1.87 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.59 | 68% | +19.3% | 5.29 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.62 | 68% | +20.8% | 5.36 |
| 5 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.32 | 68% | +5.9% | 1.73 |
| 6 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.45 | 66% | +15.7% | 3.27 |
| 7 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.53 | 58% | +19.3% | 5.26 |
| 8 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.40 | 66% | +15.8% | 4.12 |
| 9 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.19 | 55% | +5.1% | 1.28 |
| 10 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.03 | 63% | -1.6% | -0.21 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -13.8% return, Sharpe -5.09, max drawdown 15.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -2.98·Funding carry -2.93·Trend-following +1.92·Moving-average trend +0.70·Cascade fade +0.28·DCA (buy the dip) | Past best | 0.46 | 50% | -14.9% | -5.17 |
| 2 | -12.31·Funding carry -10.48·Trend-following +4.80·Moving-average trend +1.89·Pairs / relative value -1.15·Grid | Past best | 0.24 | 42% | -12.8% | -5.24 |
| 3 | -3.70·Funding carry -3.13·Trend-following -0.41·Pairs / relative value -0.39·Momentum rotation -0.33·Grid | Past best | 0.28 | 45% | -14.3% | -4.95 |
| 4 | -3.65·Funding carry -3.42·Trend-following +1.12·Moving-average trend -0.53·Grid +0.31·DCA (buy the dip) | Past best | 0.22 | 42% | -12.9% | -5.20 |
| 5 | -7.38·Funding carry -5.67·Trend-following -0.84·Grid +0.82·Momentum rotation +0.77·BTC lead-lag | Past best | 0.22 | 45% | -14.0% | -4.87 |
| 6 | -3.93·Funding carry -3.16·Trend-following +1.28·Mean reversion +1.09·Moving-average trend -1.04·Pairs / relative value | Past best | 0.25 | 47% | -15.0% | -5.37 |
| 7 | -11.52·Funding carry -10.58·Trend-following +7.15·Moving-average trend +2.35·Mean reversion +1.01·Pairs / relative value | Past best | 0.27 | 39% | -11.9% | -4.98 |
| 8 | -13.06·Trend-following -11.78·Funding carry +7.01·Moving-average trend -1.51·Pairs / relative value +1.13·Momentum rotation | Recent year 4h | 0.23 | 39% | -13.2% | -5.49 |
| 9 | -3.91·Trend-following -3.69·Funding carry +1.05·Moving-average trend +0.51·DCA (buy the dip) -0.33·Grid | Past best | 0.29 | 47% | -14.2% | -4.72 |
| 10 | +20.49·Funding carry -10.21·Trend-following +5.99·Moving-average trend +2.86·Momentum rotation +2.58·Mean reversion | Past best | 0.57 | 55% | -7.5% | -5.28 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +8.2% | +9.2% | +6.2% | +8.9% |
| Core 1h twin (all 1h) | +6.2% | +7.3% | +3.3% | +7.3% |
| Core 1h triplet (all 1h) | +11.6% | +11.6% | +7.5% | +13.7% |
| Bot styles (all 1h) | +15.5% | +15.2% | +11.5% | +17.2% |
| 4h swing (all 4h) | +4.6% | +5.2% | +3.6% | +5.9% |
| 4h swing twin (all 4h) | +0.8% | +1.1% | +1.4% | +1.2% |
| Majors 1h (majors 1h) | +1.8% | +2.0% | +1.3% | +1.9% |
| Majors 4h (majors 4h) | +7.9% | +7.4% | +8.1% | +6.9% |
| Alts 1h (alts 1h) | +1.9% | +2.5% | +2.4% | +2.6% |
| Alts 4h (alts 4h) | +13.6% | +13.2% | +8.7% | +15.3% |
| Recent year 1h (all 1h recent) | -4.0% | -1.9% | -5.8% | -3.4% |
| Recent year 4h (all 4h recent) | -2.0% | +0.0% | -2.9% | -1.3% |
| Recent majors (majors 1h recent) | +4.5% | +5.1% | +1.3% | +4.9% |
| Recent alts (alts 1h recent) | -0.3% | +1.7% | -3.0% | -0.2% |
| No mirror 1h (all 1h) | +2.2% | +1.9% | +6.2% | -0.1% |
| No mirror 4h (all 4h) | +5.9% | +5.8% | +4.5% | +6.4% |

Species teams on the test window: neural +1.4%; formula +12.4%; style -13.8%.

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
| val Sharpe | weak practice score | 1623 |
| val drawdown | big losses in practice | 306 |
| exposure | barely trading | 352 |
| months won | one lucky month carrying the rest | 1744 |
| up and down markets | only winning in one market direction | 929 |
| deflated Sharpe | best-of-many-tries luck | 3176 |
| enough trades | too few bets to judge | 37 |
| t-stat | returns not clearly above zero | 1855 |
| both coin groups | edge on only a few coins | 709 |
| early and late | edge in only one stretch of time | 1695 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3086 |
| beats null | scores luck alone reaches on scrambled history | 1896 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.79 (Sharpe 0.28); Core 1h triplet reached val score -2.85 (Sharpe -0.73); 4h swing twin reached val score -1.10 (Sharpe 1.13); Majors 1h reached val score -1.16 (Sharpe 1.04). **The bar for real genomes: val score above -1.10.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.05 | 1.96 | 2.18 |
| formula | 2.75 | 1.74 | 1.59 |
| style | 1.07 | -0.93 | 0.69 |

## What works with what (ledger after 35 batch(es), older votes fade)

Worked best together: Coin news tone 7d + Long/short account ratio (+30.00); Halving cycle cos + S&P 500 5d return (+19.08); Fear & Greed 7d change + S&P 500 5d return (+10.80); Market dispersion + S&P 500 5d return (+8.41); Coin news tone 7d + Ichimoku cloud distance (+6.23); S&P 500 5d return + VIX 5d change (+4.57).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-2985.93); 10y yield 5d change + Moon phase sin (placebo) (-1762.18); 10y yield 5d change + VIX 5d change (-1679.58); 10y yield 5d change + Wikipedia attention 7d change (-851.26); 10y yield 5d change + Fear & Greed level (-716.57); 10y yield 5d change + Fear & Greed 7d change (-614.85).

**Placebo check:** moon-phase inputs rank 8 and 63 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: DI+ minus DI-, Correlation to BTC 7d, Variance ratio (Hurst proxy), VIX 5d change, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1170 | 10.71 | 0.07 |
| 1 | 1190 | 6.15 | -3.55 |
| 2 | 1170 | 6.79 | 1.26 |
| 3 | 1940 | 1.17 | -1.93 |
| 4 | 1250 | 5.93 | 0.94 |
| 5 | 2640 | -3.79 | -1.84 |
| 6 | 1690 | -2.40 | -1.28 |
| 7 | 1130 | -2.90 | -1.98 |
| 8 | 1130 | 10.41 | 0.59 |
| 9 | 950 | 4.56 | 1.20 |
| 10 | 650 | 2.17 | -1.22 |
| 11 | 2770 | 0.93 | -1.94 |
| 12 | 600 | 9.88 | 0.39 |
| 13 | 610 | 0.42 | -2.85 |
| 14 | 420 | 2.02 | 1.44 |
| 15 | 3420 | 0.25 | -1.93 |
| 16 | 3360 | 1.86 | -1.21 |
| 17 | 3410 | 0.86 | -1.89 |
| 18 | 6600 | -1.30 | -1.93 |
| 19 | 1070 | 3.26 | 1.54 |
| 20 | 910 | 9.78 | 0.99 |
| 21 | 1120 | 5.67 | -3.47 |
| 22 | 910 | 7.25 | 1.33 |
| 23 | 1450 | 6.33 | -1.88 |
| 24 | 1040 | 6.34 | 1.12 |
| 25 | 2580 | 0.23 | -1.96 |
| 26 | 1360 | 0.50 | -1.33 |
| 27 | 1050 | 4.58 | -1.42 |
| 28 | 970 | 6.06 | -1.06 |
| 29 | 820 | 4.54 | 1.23 |
| 30 | 1610 | 10.42 | 0.30 |
| 31 | 1650 | 9.14 | -3.08 |
| 32 | 1620 | 2.18 | -0.68 |
| 33 | 2370 | -2.62 | -2.20 |
| 34 | 2260 | 4.89 | 0.63 |
| 35 | 6840 | -1.15 | -1.62 |
| 36 | 3460 | 1.94 | -2.48 |
| 37 | 2340 | 0.43 | -2.03 |
| 38 | 2110 | 10.27 | -0.66 |
| 39 | 2660 | 5.62 | 0.87 |
| 40 | 900 | 11.41 | 0.32 |
| 41 | 1050 | 8.12 | -3.27 |
| 42 | 960 | 8.98 | 1.38 |
| 43 | 1370 | -1.34 | -1.90 |
| 44 | 1050 | 3.53 | 1.35 |
| 45 | 3730 | 0.56 | -1.88 |
| 46 | 1820 | 0.99 | -1.33 |
| 47 | 1410 | -2.15 | -1.56 |
| 48 | 1230 | 10.56 | 1.28 |
| 49 | 1270 | 5.10 | 1.18 |
| 50 | 1200 | 12.68 | 0.71 |
| 51 | 1270 | 12.25 | -3.85 |
| 52 | 890 | 10.51 | 1.24 |
| 53 | 1410 | 1.29 | -1.93 |
| 54 | 980 | 9.75 | 1.20 |
| 55 | 2820 | -0.09 | -1.48 |
| 56 | 680 | 8.33 | -1.23 |
| 57 | 630 | 7.23 | -1.94 |
| 58 | 630 | 10.01 | -1.95 |
| 59 | 440 | 7.33 | 1.32 |
| 60 | 1360 | 5.89 | -1.34 |
| 61 | 4350 | 1.81 | -2.16 |
| 62 | 1060 | 8.63 | 0.13 |
| 63 | 1260 | 9.98 | -2.92 |
| 64 | 910 | 8.25 | -0.13 |
| 65 | 840 | 5.48 | -1.24 |
| 66 | 3300 | -0.89 | -1.95 |
| 67 | 740 | 7.40 | -0.90 |
| 68 | 860 | 9.86 | 0.29 |
| 69 | 540 | 9.87 | 0.82 |
| 70 | 1140 | 11.66 | 0.74 |
| 71 | 1280 | 7.70 | -3.09 |
| 72 | 1590 | 2.36 | -1.45 |
| 73 | 3270 | 1.20 | -1.93 |
| 74 | 1030 | 6.45 | 1.00 |
| 75 | 590 | 1.52 | -1.99 |
| 76 | 590 | 8.26 | 1.19 |
| 77 | 660 | 1.87 | -1.92 |
| 78 | 3830 | 0.72 | -1.45 |
| 79 | 410 | 3.76 | 1.14 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.22). **0 of 93 signals passed** clearly; 9 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.2 | 2.4 | +139% |
| Halving cycle cos | buy high, sell low | 1.0 | 1.3 | +74% |
| Wikipedia crypto attention | buy high, sell low | 1.0 | 1.0 | +58% |
| Return 7d | buy high, sell low | 1.0 | 0.5 | +27% |
| Ichimoku cloud distance | buy high, sell low | 0.4 | 0.5 | +23% |
| Elliott phase cos | buy high, sell low | 0.1 | 0.4 | +11% |
| US dollar 5d change | sell high, buy low | 0.2 | 0.2 | +14% |
| Hacker News crypto attention | buy high, sell low | 0.3 | 0.1 | +7% |
| Weekday cos | sell high, buy low | 0.1 | 0.3 | +16% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 1577 genomes, 8.03 luck checks failed on average, 31 beat the null, 0 passed all, best val score 1.09; all signals: 1463 genomes, 2.88 luck checks failed on average, 1171 beat the null, 0 passed all, best val score 1.54.
