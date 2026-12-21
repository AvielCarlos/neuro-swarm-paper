# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.78.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.2% | 1.15 | 6.9% |
| Buy & hold, all 20 equal weight | -41.3% | -4.17 | 48.7% |
| Buy & hold, BTC | -44.7% | -5.11 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | No mirror 4h 76 (chop) | neural | 2.83 | 3.08 | 2.58 | 0.00 | 10.3% | +4.6% | 1.33 | 10.1% | 92% | 0.05 | 48% |
| 2 | 4h swing 24 (crossbred) | neural | 2.70 | 2.56 | 2.83 | 0.00 | 11.1% | +15.4% | 4.21 | 4.1% | 95% | 0.04 | 48% |
| 3 | 4h swing 24 (crossbred) | neural | 2.83 | 3.25 | 2.41 | 0.00 | 10.9% | -7.5% | -2.10 | 12.4% | 97% | 0.22 | 47% |
| 4 | past best | neural | 2.68 | 3.02 | 2.34 | 0.00 | 10.3% | +7.2% | 1.95 | 6.6% | 92% | 0.03 | 48% |
| 5 | No mirror 4h 76 (chop) | neural | 2.69 | 2.48 | 2.90 | 0.00 | 10.6% | -4.2% | -1.16 | 9.7% | 92% | 0.22 | 47% |
| 6 | past best | neural | 2.54 | 2.89 | 2.18 | 0.00 | 10.1% | +8.5% | 2.20 | 7.5% | 97% | -0.08 | 48% |
| 7 | past best | neural | 2.62 | 2.49 | 2.76 | 0.00 | 10.5% | +4.0% | 1.20 | 10.3% | 97% | 0.10 | 47% |
| 8 | past best | neural | 2.75 | 2.70 | 2.80 | 0.00 | 10.3% | +11.2% | 2.96 | 6.0% | 89% | 0.01 | 48% |
| 9 | past best | neural | 2.88 | 2.74 | 3.02 | 0.00 | 10.3% | -3.0% | -0.72 | 9.4% | 92% | 0.13 | 48% |
| 10 | past best | neural | 2.50 | 2.44 | 2.55 | 0.00 | 11.6% | +5.3% | 1.61 | 5.2% | 92% | 0.13 | 48% |
| 11 | past best | neural | 2.53 | 2.42 | 2.63 | 0.00 | 8.7% | +16.7% | 4.40 | 6.1% | 92% | -0.09 | 47% |
| 12 | past best | neural | 2.52 | 2.30 | 2.74 | 0.00 | 11.5% | +13.0% | 3.37 | 5.3% | 92% | -0.03 | 48% |
| 13 | past best | neural | 2.47 | 2.39 | 2.55 | 0.00 | 9.7% | +13.3% | 3.89 | 4.1% | 92% | -0.04 | 47% |
| 14 | past best | neural | 2.93 | 3.11 | 2.75 | 0.00 | 14.3% | +4.0% | 1.19 | 7.8% | 95% | 0.10 | 48% |
| 15 | past best | neural | 2.76 | 2.48 | 3.05 | 0.00 | 10.2% | -5.0% | -1.27 | 10.0% | 92% | 0.21 | 48% |

Across all 1939 hall-of-fame genomes: median test Sharpe 0.55, 56% positive. Correlation between validation score and test Sharpe: 0.20 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| MACD hist | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| S&P 500 5d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Skewness 7d | 1.00 |
| 10y yield 5d change | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Distance from 7d mean | 1.00 |
| Funding rate | 1.00 |
| Daily pivot distance | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +12.1% return, Sharpe 4.74, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.91 | 76% | +22.9% | 4.65 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.01 | 76% | -6.5% | -1.77 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.59 | 66% | +18.8% | 5.18 |
| 4 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.35 | 68% | +5.6% | 1.64 |
| 5 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.62 | 68% | +20.5% | 5.27 |
| 6 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.47 | 74% | +15.2% | 3.16 |
| 7 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.57 | 55% | +19.1% | 5.20 |
| 8 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.43 | 63% | +15.5% | 4.07 |
| 9 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.17 | 55% | +5.6% | 1.38 |
| 10 | -0.91·[S&P 500 20d return × Cascade shock (decaying)] +0.19·[Ichimoku cloud distance] -56.34·[(10y yield 5d change - Open interest 1d change)] -0.37·[(Elliott phase cos - Hour cos)] | 1.77 | 79% | +3.3% | 1.08 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -13.5% return, Sharpe -4.91, max drawdown 15.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -2.98·Funding carry -2.93·Trend-following +1.92·Moving-average trend +0.70·Cascade fade +0.28·DCA (buy the dip) | Past best | 0.52 | 55% | -14.2% | -5.03 |
| 2 | -12.31·Funding carry -10.48·Trend-following +4.80·Moving-average trend +1.89·Pairs / relative value -1.15·Grid | Past best | 0.30 | 42% | -12.6% | -5.21 |
| 3 | -7.38·Funding carry -5.67·Trend-following -0.84·Grid +0.82·Momentum rotation +0.77·BTC lead-lag | Past best | 0.28 | 50% | -14.1% | -4.90 |
| 4 | -3.65·Funding carry -3.42·Trend-following +1.12·Moving-average trend -0.53·Grid +0.31·DCA (buy the dip) | Past best | 0.28 | 42% | -12.7% | -5.16 |
| 5 | -2.20·Trend-following +1.22·Funding carry -1.17·Momentum rotation +0.74·Moving-average trend -0.61·Grid | Past best | 0.49 | 58% | -13.9% | -4.31 |
| 6 | -3.70·Funding carry -3.13·Trend-following -0.41·Pairs / relative value -0.39·Momentum rotation -0.33·Grid | Past best | 0.31 | 45% | -14.1% | -4.87 |
| 7 | +13.40·Funding carry -9.41·Trend-following +5.71·Moving-average trend +3.60·Mean reversion -1.44·Cascade fade | Past best | 0.61 | 53% | -6.1% | -4.08 |
| 8 | -3.76·Trend-following +2.91·Moving-average trend -2.44·Funding carry +0.79·Momentum rotation +0.34·DCA (buy the dip) | Past best | 0.31 | 45% | -16.8% | -4.83 |
| 9 | -11.45·Funding carry -10.63·Trend-following +4.95·Moving-average trend +1.09·RSI reversion +0.87·Pairs / relative value | Recent year 4h | 0.30 | 39% | -12.5% | -4.77 |
| 10 | -3.93·Funding carry -3.16·Trend-following +1.28·Mean reversion +1.09·Moving-average trend -1.04·Pairs / relative value | Past best | 0.29 | 47% | -14.3% | -5.19 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +4.6% | +4.3% | +2.0% | +6.1% |
| Core 1h twin (all 1h) | +11.4% | +12.0% | +10.3% | +11.4% |
| Core 1h triplet (all 1h) | -7.3% | -5.8% | -10.1% | -6.3% |
| Bot styles (all 1h) | +3.3% | +5.0% | +1.3% | +4.4% |
| 4h swing (all 4h) | +4.6% | +4.5% | +3.3% | +4.7% |
| 4h swing twin (all 4h) | +2.8% | +2.5% | +1.8% | +2.4% |
| Majors 1h (majors 1h) | +10.0% | +10.3% | +10.3% | +9.8% |
| Majors 4h (majors 4h) | -3.5% | -3.2% | -0.7% | -6.0% |
| Alts 1h (alts 1h) | +9.0% | +8.4% | +7.6% | +10.0% |
| Alts 4h (alts 4h) | +7.1% | +6.5% | +6.4% | +7.5% |
| Recent year 1h (all 1h recent) | +2.7% | +3.3% | +3.5% | +3.3% |
| Recent year 4h (all 4h recent) | -2.7% | -2.2% | -3.5% | -1.8% |
| Recent majors (majors 1h recent) | -4.1% | -3.3% | -11.2% | -1.9% |
| Recent alts (alts 1h recent) | +6.4% | +6.4% | +2.4% | +7.6% |
| No mirror 1h (all 1h) | +0.4% | -0.4% | +1.1% | +0.3% |
| No mirror 4h (all 4h) | +0.6% | -0.2% | +1.1% | +0.2% |

Species teams on the test window: neural +3.2%; formula +12.1%; style -13.5%.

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

3178 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1645 |
| val drawdown | big losses in practice | 350 |
| exposure | barely trading | 353 |
| months won | one lucky month carrying the rest | 1754 |
| up and down markets | only winning in one market direction | 814 |
| deflated Sharpe | best-of-many-tries luck | 3166 |
| enough trades | too few bets to judge | 22 |
| t-stat | returns not clearly above zero | 1860 |
| both coin groups | edge on only a few coins | 643 |
| early and late | edge in only one stretch of time | 1725 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3092 |
| beats null | scores luck alone reaches on scrambled history | 2050 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.35 (Sharpe 0.46); Core 1h triplet reached val score -1.83 (Sharpe 0.41); 4h swing twin reached val score -0.98 (Sharpe 1.20); Majors 1h reached val score -2.42 (Sharpe -0.03). **The bar for real genomes: val score above -0.98.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.90 | 1.88 | 2.16 |
| formula | 2.72 | 1.79 | 1.57 |
| style | 1.29 | -0.92 | 0.91 |

## What works with what (ledger after 33 batch(es), older votes fade)

Worked best together: Coin news tone 7d + Long/short account ratio (+34.79); Halving cycle cos + S&P 500 5d return (+26.41); Fear & Greed 7d change + S&P 500 5d return (+16.41); Market dispersion + S&P 500 5d return (+11.64); Coin news tone 7d + Ichimoku cloud distance (+7.06); S&P 500 5d return + VIX 5d change (+6.33).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3055.29); 10y yield 5d change + VIX 5d change (-1931.23); 10y yield 5d change + Moon phase sin (placebo) (-1824.86); 10y yield 5d change + Wikipedia attention 7d change (-824.07); 10y yield 5d change + US dollar 5d change (-745.97); 10y yield 5d change + Fear & Greed level (-739.63).

**Placebo check:** moon-phase inputs rank 7 and 48 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Correlation to BTC 7d, DI+ minus DI-, Variance ratio (Hurst proxy), Regression projection 3d->1d, VIX 5d change, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 970 | 11.40 | 0.34 |
| 1 | 960 | 7.63 | -3.58 |
| 2 | 950 | 8.70 | 1.29 |
| 3 | 1460 | 0.41 | -2.05 |
| 4 | 930 | 5.02 | 0.95 |
| 5 | 3540 | 1.54 | -2.04 |
| 6 | 2230 | -1.60 | -1.79 |
| 7 | 1330 | -1.02 | -2.03 |
| 8 | 1350 | 10.87 | 1.21 |
| 9 | 1210 | 6.67 | 1.39 |
| 10 | 2250 | 0.06 | -1.51 |
| 11 | 3680 | 3.51 | -1.99 |
| 12 | 1400 | 6.39 | 0.40 |
| 13 | 1370 | -0.91 | -1.83 |
| 14 | 1230 | 6.43 | 0.98 |
| 15 | 870 | 0.43 | -1.97 |
| 16 | 870 | 0.93 | -1.69 |
| 17 | 870 | -1.66 | -2.07 |
| 18 | 4510 | -0.06 | -1.79 |
| 19 | 400 | 3.88 | 1.08 |
| 20 | 540 | 10.32 | 1.13 |
| 21 | 540 | 8.24 | -2.70 |
| 22 | 530 | 8.55 | 1.29 |
| 23 | 590 | 1.70 | -1.86 |
| 24 | 410 | 5.94 | 1.60 |
| 25 | 2190 | -1.57 | -1.94 |
| 26 | 1130 | 3.32 | -1.54 |
| 27 | 850 | -0.10 | -2.00 |
| 28 | 760 | -0.86 | -0.96 |
| 29 | 600 | 3.98 | 1.10 |
| 30 | 1480 | 10.27 | -0.82 |
| 31 | 1560 | 7.13 | -3.14 |
| 32 | 1510 | 3.43 | -1.97 |
| 33 | 2250 | 0.83 | -2.08 |
| 34 | 1990 | 2.56 | 0.14 |
| 35 | 4950 | 0.43 | -1.71 |
| 36 | 1370 | 5.65 | -2.26 |
| 37 | 1060 | -2.90 | -2.22 |
| 38 | 1050 | 11.59 | -0.43 |
| 39 | 930 | 6.94 | 0.35 |
| 40 | 650 | 11.88 | 0.65 |
| 41 | 660 | 6.63 | -3.86 |
| 42 | 650 | 8.93 | 1.32 |
| 43 | 750 | 1.00 | -2.07 |
| 44 | 520 | 2.67 | 1.23 |
| 45 | 3540 | -1.99 | -2.02 |
| 46 | 840 | -1.59 | -1.21 |
| 47 | 740 | 0.72 | -2.06 |
| 48 | 740 | 11.41 | 0.20 |
| 49 | 540 | 6.73 | 1.12 |
| 50 | 640 | 12.41 | 0.19 |
| 51 | 640 | 11.74 | -3.64 |
| 52 | 530 | 10.67 | 1.22 |
| 53 | 600 | 4.67 | -1.40 |
| 54 | 420 | 7.46 | 1.00 |
| 55 | 3840 | -0.87 | -1.98 |
| 56 | 1760 | 1.68 | -0.89 |
| 57 | 1370 | 3.72 | -1.79 |
| 58 | 1340 | 13.82 | -1.60 |
| 59 | 1070 | 9.39 | 1.41 |
| 60 | 2530 | 6.34 | -1.30 |
| 61 | 4460 | -0.29 | -1.84 |
| 62 | 1780 | 9.83 | 0.11 |
| 63 | 2050 | 9.73 | -3.87 |
| 64 | 1980 | 9.14 | -0.58 |
| 65 | 850 | 0.45 | -2.11 |
| 66 | 2960 | 3.51 | -0.54 |
| 67 | 750 | 0.67 | -2.07 |
| 68 | 880 | 11.93 | 0.72 |
| 69 | 540 | 8.57 | 0.70 |
| 70 | 1390 | 9.89 | -0.22 |
| 71 | 1400 | 6.81 | -3.48 |
| 72 | 2550 | 0.15 | -1.16 |
| 73 | 3310 | -1.05 | -2.01 |
| 74 | 1300 | 8.86 | 1.19 |
| 75 | 1160 | 4.59 | -1.00 |
| 76 | 1150 | 9.10 | 1.40 |
| 77 | 1930 | -0.06 | -1.98 |
| 78 | 3750 | -1.10 | -1.59 |
| 79 | 1000 | 3.05 | 1.09 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.08). **0 of 93 signals passed** clearly; 12 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.1 | 2.5 | +154% |
| Halving cycle cos | buy high, sell low | 1.0 | 1.3 | +80% |
| US dollar 5d change | sell high, buy low | 0.6 | 1.0 | +63% |
| Wikipedia crypto attention | buy high, sell low | 0.8 | 0.6 | +39% |
| Wikipedia attention 7d change | buy high, sell low | 0.3 | 1.2 | +75% |
| Return 7d | buy high, sell low | 0.9 | 0.3 | +19% |
| Elliott phase cos | buy high, sell low | 0.3 | 0.4 | +11% |
| Hacker News crypto attention | buy high, sell low | 0.5 | 0.1 | +7% |
| Weekday cos | sell high, buy low | 0.1 | 0.3 | +17% |
| Ichimoku cloud distance | buy high, sell low | 0.3 | 0.1 | +3% |
| News: Fed & macro | sell high, buy low | 0.1 | 0.3 | +17% |
| XS rank 30d return | buy high, sell low | 0.2 | 0.1 | +2% |
| XS rank 30d return | buy high, sell low vs other coins | 0.2 | 0.1 | +2% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 1547 genomes, 8.02 luck checks failed on average, 20 beat the null, 0 passed all, best val score 0.27; all signals: 1492 genomes, 3.06 luck checks failed on average, 1038 beat the null, 0 passed all, best val score 1.62.
