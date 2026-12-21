# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.74.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.1% | 2.97 | 5.6% |
| Buy & hold, all 20 equal weight | -41.8% | -4.25 | 48.7% |
| Buy & hold, BTC | -44.7% | -5.11 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.64 | 2.28 | 2.99 | 0.00 | 10.4% | +22.7% | 5.48 | 4.8% | 100% | -0.09 | 47% |
| 2 | 4h swing 22 (chop) | neural | 2.86 | 2.88 | 2.84 | 0.00 | 10.9% | +6.8% | 1.73 | 5.6% | 87% | 0.15 | 48% |
| 3 | past best | neural | 2.44 | 2.61 | 2.27 | 0.00 | 10.1% | +11.1% | 2.61 | 7.7% | 97% | -0.11 | 47% |
| 4 | No mirror 4h 76 (chop) | neural | 2.94 | 2.84 | 3.04 | 0.00 | 9.3% | -0.0% | 0.10 | 10.2% | 92% | 0.15 | 47% |
| 5 | past best | neural | 2.70 | 2.74 | 2.67 | 0.00 | 11.1% | +4.4% | 1.30 | 10.0% | 95% | 0.12 | 47% |
| 6 | past best | neural | 2.67 | 2.76 | 2.57 | 0.00 | 9.9% | -2.3% | -0.52 | 9.4% | 95% | 0.13 | 48% |
| 7 | Core 1h twin 9 (crossbred) | neural | 2.79 | 2.60 | 2.99 | 0.00 | 10.9% | +1.6% | 0.59 | 11.6% | 89% | 0.11 | 46% |
| 8 | past best | neural | 2.30 | 2.18 | 2.43 | 0.00 | 10.1% | -4.4% | -1.11 | 12.7% | 97% | 0.06 | 48% |
| 9 | 4h swing 24 (crossbred) | neural | 2.56 | 2.63 | 2.49 | 0.00 | 9.7% | +7.6% | 2.10 | 7.0% | 87% | -0.03 | 48% |
| 10 | past best | neural | 2.68 | 2.92 | 2.44 | 0.00 | 9.7% | -6.3% | -1.72 | 13.3% | 97% | 0.10 | 48% |
| 11 | past best | neural | 2.53 | 2.63 | 2.43 | 0.00 | 11.4% | +5.2% | 1.76 | 5.3% | 95% | 0.09 | 48% |
| 12 | past best | neural | 2.60 | 2.38 | 2.82 | 0.00 | 10.7% | +3.6% | 1.18 | 7.3% | 89% | 0.07 | 48% |
| 13 | Recent year 1h 52 (chop) | neural | 2.58 | 2.46 | 2.69 | 0.00 | 10.5% | +6.6% | 1.56 | 12.2% | 100% | 0.01 | 46% |
| 14 | Core 1h twin 8 (bear) | neural | 2.87 | 2.66 | 3.07 | 0.00 | 10.1% | +18.2% | 4.59 | 4.0% | 95% | -0.09 | 47% |
| 15 | Core 1h 2 (chop) | neural | 2.60 | 2.37 | 2.82 | 0.00 | 10.2% | +2.3% | 0.65 | 9.6% | 97% | 0.20 | 48% |

Across all 1939 hall-of-fame genomes: median test Sharpe 1.07, 60% positive. Correlation between validation score and test Sharpe: 0.25 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| MACD hist | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Fear & Greed 7d change | 1.00 |
| 10y yield 5d change | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 1.00 |
| Fibonacci level gap | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +12.4% return, Sharpe 4.83, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.87 | 76% | +23.3% | 4.73 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 1.97 | 79% | -6.8% | -1.85 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.52 | 63% | +19.2% | 5.26 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.55 | 68% | +20.8% | 5.34 |
| 5 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.26 | 68% | +6.1% | 1.79 |
| 6 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.39 | 68% | +15.6% | 3.24 |
| 7 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.54 | 55% | +19.8% | 5.38 |
| 8 | +1.30·[(Stablecoin supply 7d change - S&P 500 5d return)] -0.72·[Funding carry vs market] -35.55·[(10y yield 5d change - Open interest 1d change)] +0.50·[min(Correlation to BTC 7d, Elliott phase cos)] | 1.77 | 76% | +4.2% | 1.25 |
| 9 | -0.91·[S&P 500 20d return × Cascade shock (decaying)] +0.19·[Ichimoku cloud distance] -56.34·[(10y yield 5d change - Open interest 1d change)] -0.37·[(Elliott phase cos - Hour cos)] | 1.74 | 79% | +3.9% | 1.25 |
| 10 | -0.82·[Fear & Greed level when Nasdaq 5d return > 0] -1.12·[Donchian position] -56.39·[(10y yield 5d change - Open interest 1d change)] -0.55·[max(Correlation to BTC 7d, Elliott phase cos)] | 1.72 | 76% | +4.3% | 1.02 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -12.8% return, Sharpe -4.94, max drawdown 14.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -7.38·Funding carry -5.67·Trend-following -0.84·Grid +0.82·Momentum rotation +0.77·BTC lead-lag | Past best | 0.23 | 45% | -14.3% | -4.90 |
| 2 | -3.70·Funding carry -3.13·Trend-following -0.41·Pairs / relative value -0.39·Momentum rotation -0.33·Grid | Past best | 0.30 | 45% | -14.0% | -4.90 |
| 3 | -2.98·Funding carry -2.93·Trend-following +1.92·Moving-average trend +0.70·Cascade fade +0.28·DCA (buy the dip) | Past best | 0.49 | 50% | -14.8% | -5.14 |
| 4 | -2.80·Trend-following -1.91·Momentum rotation +1.34·Funding carry +1.18·Moving-average trend +0.62·Mean reversion | Past best | 0.52 | 45% | -8.2% | -4.24 |
| 5 | -12.31·Funding carry -10.48·Trend-following +4.80·Moving-average trend +1.89·Pairs / relative value -1.15·Grid | Past best | 0.25 | 42% | -12.7% | -5.19 |
| 6 | -3.65·Funding carry -3.42·Trend-following +1.12·Moving-average trend -0.53·Grid +0.31·DCA (buy the dip) | Past best | 0.22 | 42% | -12.9% | -5.17 |
| 7 | +11.83·Funding carry -11.20·Trend-following +6.97·Moving-average trend +3.26·Mean reversion -1.71·Cascade fade | No mirror 1h | 0.61 | 50% | -11.4% | -5.04 |
| 8 | +21.68·Funding carry -9.52·Trend-following +5.01·Moving-average trend +1.82·Mean reversion -1.75·Cascade fade | Past best | 0.61 | 53% | -8.9% | -5.32 |
| 9 | +13.40·Funding carry -9.41·Trend-following +5.71·Moving-average trend +3.60·Mean reversion -1.44·Cascade fade | Past best | 0.60 | 50% | -5.9% | -4.01 |
| 10 | -2.20·Trend-following +1.22·Funding carry -1.17·Momentum rotation +0.74·Moving-average trend -0.61·Grid | Past best | 0.47 | 55% | -14.2% | -4.41 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -0.7% | -0.4% | -0.4% | -0.7% |
| Core 1h twin (all 1h) | +8.1% | +10.1% | +9.1% | +7.2% |
| Core 1h triplet (all 1h) | +14.5% | +15.8% | +15.1% | +14.8% |
| Bot styles (all 1h) | +11.5% | +12.2% | +12.3% | +12.5% |
| 4h swing (all 4h) | +3.1% | +2.4% | +5.2% | +3.1% |
| 4h swing twin (all 4h) | +14.8% | +16.2% | +13.6% | +16.7% |
| Majors 1h (majors 1h) | +8.1% | +8.9% | +5.9% | +9.1% |
| Majors 4h (majors 4h) | +18.8% | +23.5% | +15.6% | +20.3% |
| Alts 1h (alts 1h) | +15.8% | +16.8% | +14.4% | +16.1% |
| Alts 4h (alts 4h) | +17.7% | +18.3% | +11.1% | +20.2% |
| Recent year 1h (all 1h recent) | +6.5% | +6.7% | +3.9% | +7.7% |
| Recent year 4h (all 4h recent) | -3.3% | -2.2% | -6.9% | -1.2% |
| Recent majors (majors 1h recent) | +4.2% | +4.2% | -0.5% | +5.7% |
| Recent alts (alts 1h recent) | -2.7% | -2.6% | -2.9% | -1.3% |
| No mirror 1h (all 1h) | +5.4% | +6.2% | +0.7% | +6.8% |
| No mirror 4h (all 4h) | +1.4% | +2.7% | +1.6% | +2.2% |

Species teams on the test window: neural +9.1%; formula +12.4%; style -12.8%.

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
| val Sharpe | weak practice score | 1616 |
| val drawdown | big losses in practice | 295 |
| exposure | barely trading | 331 |
| months won | one lucky month carrying the rest | 1769 |
| up and down markets | only winning in one market direction | 762 |
| deflated Sharpe | best-of-many-tries luck | 3173 |
| enough trades | too few bets to judge | 1 |
| t-stat | returns not clearly above zero | 1860 |
| both coin groups | edge on only a few coins | 597 |
| early and late | edge in only one stretch of time | 1692 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3075 |
| beats null | scores luck alone reaches on scrambled history | 2478 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score 0.15 (Sharpe 2.56); Core 1h triplet reached val score -1.66 (Sharpe 0.37); 4h swing twin reached val score -2.01 (Sharpe -0.39); Majors 1h reached val score -1.28 (Sharpe 0.90). **The bar for real genomes: val score above 0.15.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.27 | 1.98 | 2.27 |
| formula | 2.60 | 1.68 | 1.56 |
| style | 1.03 | -0.74 | 0.75 |

## What works with what (ledger after 36 batch(es), older votes fade)

Worked best together: Coin news tone 7d + Long/short account ratio (+29.68); Halving cycle cos + S&P 500 5d return (+16.22); Fear & Greed 7d change + S&P 500 5d return (+8.56); Market dispersion + S&P 500 5d return (+7.15); Coin news tone 7d + Ichimoku cloud distance (+6.27); S&P 500 5d return + VIX 5d change (+3.89).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-2995.08); 10y yield 5d change + Moon phase sin (placebo) (-1807.76); 10y yield 5d change + VIX 5d change (-1592.09); 10y yield 5d change + Wikipedia attention 7d change (-848.98); 10y yield 5d change + Fear & Greed level (-720.20); 10y yield 5d change + Fear & Greed 7d change (-578.92).

**Placebo check:** moon-phase inputs rank 4 and 65 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: DI+ minus DI-, Correlation to BTC 7d, Variance ratio (Hurst proxy), VIX 5d change, Relative strength 7d, Regression projection 3d->1d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 530 | 10.36 | 0.93 |
| 1 | 540 | 7.42 | -3.59 |
| 2 | 530 | 5.68 | 1.35 |
| 3 | 590 | 1.04 | -1.97 |
| 4 | 400 | -0.37 | 1.23 |
| 5 | 2630 | 2.72 | -1.89 |
| 6 | 650 | -0.88 | -1.13 |
| 7 | 610 | -2.05 | -1.99 |
| 8 | 600 | 7.40 | 1.36 |
| 9 | 420 | 2.19 | 1.43 |
| 10 | 1630 | 2.13 | -1.81 |
| 11 | 3560 | -1.00 | -1.89 |
| 12 | 1130 | 6.73 | 0.05 |
| 13 | 1290 | -1.01 | -1.66 |
| 14 | 1060 | 3.42 | 0.92 |
| 15 | 4020 | 2.75 | -1.90 |
| 16 | 3980 | -0.87 | -2.05 |
| 17 | 4000 | -0.86 | -1.87 |
| 18 | 8000 | -1.79 | -1.79 |
| 19 | 1340 | 5.72 | 1.34 |
| 20 | 980 | 10.43 | 0.41 |
| 21 | 990 | 8.24 | -2.83 |
| 22 | 980 | 6.47 | 1.47 |
| 23 | 1480 | 0.76 | -1.92 |
| 24 | 1000 | 8.25 | 1.26 |
| 25 | 3750 | -0.71 | -1.83 |
| 26 | 1710 | -0.17 | -1.56 |
| 27 | 1330 | -2.90 | -1.90 |
| 28 | 1200 | 2.78 | -2.06 |
| 29 | 1030 | 6.34 | 1.09 |
| 30 | 1620 | 7.10 | -0.43 |
| 31 | 1620 | 8.34 | -3.50 |
| 32 | 1640 | 5.21 | -0.26 |
| 33 | 2350 | 1.53 | -1.99 |
| 34 | 2240 | 5.33 | 0.33 |
| 35 | 4980 | -1.24 | -1.75 |
| 36 | 2360 | 1.95 | -1.58 |
| 37 | 1740 | -2.90 | -2.01 |
| 38 | 1570 | 6.29 | -0.25 |
| 39 | 1900 | 4.00 | 0.14 |
| 40 | 1150 | 10.38 | -0.06 |
| 41 | 1150 | 8.23 | -3.54 |
| 42 | 1140 | 8.81 | 1.08 |
| 43 | 1750 | 0.90 | -2.01 |
| 44 | 1250 | 2.81 | 1.36 |
| 45 | 4490 | 1.02 | -2.01 |
| 46 | 2140 | -0.13 | -1.73 |
| 47 | 1630 | 0.84 | -1.92 |
| 48 | 1440 | 9.98 | 0.10 |
| 49 | 1510 | 7.43 | 1.29 |
| 50 | 640 | 13.16 | 0.58 |
| 51 | 630 | 13.18 | -3.10 |
| 52 | 530 | 8.07 | 1.37 |
| 53 | 590 | 0.46 | -1.99 |
| 54 | 410 | 7.60 | 0.92 |
| 55 | 3180 | -1.09 | -1.67 |
| 56 | 1800 | 2.29 | -0.94 |
| 57 | 1190 | 4.01 | -1.89 |
| 58 | 1170 | 7.79 | 0.01 |
| 59 | 1000 | 8.08 | 1.16 |
| 60 | 2920 | 3.49 | -1.15 |
| 61 | 5140 | 0.27 | -1.81 |
| 62 | 2040 | 10.50 | 0.35 |
| 63 | 2360 | 14.23 | -3.04 |
| 64 | 2300 | 10.22 | -0.24 |
| 65 | 840 | 2.22 | -1.30 |
| 66 | 3500 | 0.38 | -0.96 |
| 67 | 730 | 0.34 | -2.02 |
| 68 | 870 | 12.94 | 0.28 |
| 69 | 530 | 7.93 | 0.97 |
| 70 | 1120 | 11.21 | 0.06 |
| 71 | 1130 | 4.44 | -3.39 |
| 72 | 1800 | 0.63 | -1.09 |
| 73 | 2860 | -0.00 | -1.96 |
| 74 | 960 | 4.38 | 0.68 |
| 75 | 610 | -0.50 | -2.08 |
| 76 | 600 | 7.01 | 1.15 |
| 77 | 690 | -0.66 | -2.00 |
| 78 | 3570 | 0.08 | -1.38 |
| 79 | 430 | 4.42 | 0.94 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 93 signals passed** clearly; 18 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.3 | 2.6 | +149% |
| Wikipedia crypto attention | buy high, sell low | 1.3 | 1.5 | +87% |
| Halving cycle cos | buy high, sell low | 1.1 | 1.3 | +74% |
| Donchian position | buy high, sell low | 0.6 | 1.5 | +76% |
| Same-hour seasonality 60d | sell high, buy low | 1.6 | 0.3 | +16% |
| Distance from 7d mean | buy high, sell low | 0.3 | 1.4 | +74% |
| Return 7d | buy high, sell low | 0.8 | 0.8 | +43% |
| Wikipedia attention 7d change | buy high, sell low | 0.1 | 1.5 | +84% |
| Hacker News crypto attention | buy high, sell low | 0.5 | 1.0 | +58% |
| Ichimoku cloud distance | buy high, sell low | 0.6 | 0.7 | +37% |
| Regression projection 14d->3d | sell high, buy low | 0.5 | 0.7 | +35% |
| Skewness 7d | buy high, sell low | 0.9 | 0.1 | +3% |
| MACD hist | buy high, sell low | 0.8 | 0.0 | +1% |
| Weekday sin | sell high, buy low | 0.1 | 0.5 | +27% |
| Elliott phase cos | buy high, sell low | 0.3 | 0.3 | +9% |
| US dollar 5d change | sell high, buy low | 0.4 | 0.2 | +9% |
| Fear & Greed 7d change | sell high, buy low | 0.3 | 0.2 | +13% |
| News: Fed & macro | sell high, buy low | 0.2 | 0.1 | +8% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 1608 genomes, 7.96 luck checks failed on average, 3 beat the null, 0 passed all, best val score 0.6; all signals: 1432 genomes, 2.99 luck checks failed on average, 637 beat the null, 0 passed all, best val score 1.58.
