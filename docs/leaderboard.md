# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.79.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +7.3% | 2.34 | 4.8% |
| Buy & hold, all 20 equal weight | -42.3% | -4.33 | 50.5% |
| Buy & hold, BTC | -45.0% | -5.18 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 3.19 | 3.09 | 3.29 | 0.01 | 9.6% | +1.7% | 0.60 | 8.2% | 100% | 0.12 | 48% |
| 2 | past best | neural | 3.16 | 3.13 | 3.19 | 0.01 | 11.1% | +16.5% | 3.95 | 4.8% | 100% | -0.02 | 48% |
| 3 | past best | neural | 2.95 | 2.91 | 3.00 | 0.00 | 11.0% | +4.0% | 1.14 | 6.6% | 100% | 0.02 | 48% |
| 4 | past best | neural | 2.97 | 3.07 | 2.87 | 0.01 | 10.4% | +3.0% | 0.94 | 8.6% | 100% | -0.00 | 46% |
| 5 | past best | neural | 3.09 | 2.98 | 3.20 | 0.01 | 9.2% | +10.3% | 2.85 | 3.9% | 97% | -0.04 | 47% |
| 6 | past best | neural | 3.00 | 2.72 | 3.28 | 0.00 | 11.2% | +3.4% | 0.99 | 7.4% | 100% | -0.07 | 47% |
| 7 | past best | neural | 2.85 | 2.82 | 2.88 | 0.00 | 10.4% | +6.1% | 1.75 | 4.8% | 100% | -0.11 | 47% |
| 8 | past best | neural | 2.99 | 2.99 | 3.00 | 0.01 | 11.0% | +9.4% | 2.43 | 7.3% | 97% | -0.06 | 47% |
| 9 | past best | neural | 2.84 | 2.72 | 2.95 | 0.00 | 10.0% | +7.7% | 2.62 | 4.6% | 100% | 0.02 | 47% |
| 10 | past best | neural | 3.03 | 2.79 | 3.28 | 0.00 | 11.1% | +3.5% | 1.12 | 5.8% | 97% | 0.08 | 47% |
| 11 | past best | neural | 2.93 | 2.73 | 3.13 | 0.00 | 11.1% | +9.7% | 2.73 | 4.5% | 100% | -0.04 | 48% |
| 12 | past best | neural | 2.74 | 2.61 | 2.87 | 0.00 | 10.3% | +3.4% | 1.08 | 8.5% | 100% | 0.08 | 47% |
| 13 | past best | neural | 3.08 | 3.18 | 2.97 | 0.01 | 10.4% | +6.7% | 1.78 | 6.4% | 97% | -0.03 | 48% |
| 14 | past best | neural | 2.81 | 2.75 | 2.87 | 0.00 | 11.4% | -3.1% | -0.83 | 9.0% | 100% | -0.05 | 47% |
| 15 | past best | neural | 3.08 | 3.10 | 3.06 | 0.01 | 11.4% | +18.1% | 3.90 | 5.1% | 97% | -0.16 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe -5.01, 31% positive. Correlation between validation score and test Sharpe: -0.03 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Skewness 7d | 1.00 |
| 10y yield 5d change | 1.00 |
| Daily pivot distance | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.0% return, Sharpe 2.73, max drawdown 4.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.15 | 87% | +22.9% | 4.65 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.06 | 76% | -6.6% | -1.79 |
| 3 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.65 | 68% | +3.7% | 1.13 |
| 4 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.73 | 71% | +14.7% | 3.08 |
| 5 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.36 | 61% | +4.9% | 1.25 |
| 6 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.42 | 63% | -2.6% | -0.63 |
| 7 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.38 | 61% | -8.3% | -1.92 |
| 8 | -1.50·[US dollar 5d change × News: Fed & macro] -2.36·[10y yield 5d change] +0.54·[max(ADX trend strength, Permutation entropy 2d)] -0.08·[Funding carry vs market] | 1.42 | 74% | +10.8% | 1.78 |
| 9 | +0.43·[max(Hacker News crypto attention, News: Regulation)] -1.33·[min(RSI, Regression slope 3d)] -39.51·[(10y yield 5d change - Moon phase sin (placebo))] +1.20·[S&P 500 5d return when News: Lawsuits & fraud > 0] | 1.33 | 55% | -4.0% | -0.86 |
| 10 | +0.74·[Fibonacci level gap × Regression slope 14d] -6.56·[Elliott phase cos when BTC implied vol (DVOL) > 0] -50.64·[(10y yield 5d change - Wikipedia crypto attention)] -1.72·[(Distance from 7d mean - Volatility of volatility)] | 1.48 | 63% | +2.5% | 0.85 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.04, max drawdown 2.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +50.59·Funding carry +5.45·Moving-average trend +0.96·DCA (buy the dip) -0.94·Momentum rotation +0.87·Mean reversion | Past best | 0.75 | 58% | +5.3% | 4.28 |
| 2 | +11.73·Funding carry -11.41·Trend-following +4.79·Moving-average trend -2.61·Pairs / relative value -2.28·Grid | Past best | 0.56 | 61% | -5.9% | -4.28 |
| 3 | +20.38·Funding carry -9.57·Trend-following +5.46·Moving-average trend +4.08·Momentum rotation +2.06·Pairs / relative value | Past best | 0.50 | 53% | +4.4% | 3.70 |
| 4 | +15.15·Funding carry -11.84·Trend-following +7.30·Moving-average trend +3.75·Mean reversion +0.93·Momentum rotation | Bot styles | 0.72 | 58% | -7.0% | -4.28 |
| 5 | +20.47·Funding carry -9.70·Trend-following +1.34·Momentum rotation +1.16·Moving-average trend -1.09·DCA (buy the dip) | Past best | 0.47 | 58% | +3.6% | 2.76 |
| 6 | +22.94·Funding carry -8.81·Trend-following +5.27·Moving-average trend +2.71·Mean reversion +1.59·DCA (buy the dip) | Past best | 0.45 | 50% | +1.4% | 1.46 |
| 7 | +21.87·Funding carry -9.59·Trend-following +5.39·Moving-average trend +1.31·Momentum rotation +1.26·Mean reversion | Core 1h twin | 0.53 | 55% | -3.3% | -3.46 |
| 8 | +15.81·Funding carry -10.43·Trend-following +6.52·Moving-average trend +2.87·Momentum rotation +2.66·Mean reversion | Past best | 0.63 | 53% | -2.3% | -1.91 |
| 9 | +15.31·Funding carry -9.05·Trend-following +5.15·Moving-average trend +1.52·Mean reversion +0.60·Short-term reversal | Past best | 0.86 | 58% | +1.9% | 2.97 |
| 10 | -12.41·Funding carry -9.44·Trend-following +4.67·Moving-average trend +2.71·Pairs / relative value +1.50·Momentum rotation | Past best | 0.31 | 42% | -11.4% | -5.87 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -6.4% | -6.3% | -2.2% | -8.8% |
| Core 1h twin (all 1h) | -4.7% | -4.7% | -9.5% | -4.0% |
| Core 1h triplet (all 1h) | -2.2% | -3.2% | -5.4% | -0.9% |
| Bot styles (all 1h) | +0.1% | -0.3% | -0.9% | +0.9% |
| 4h swing (all 4h) | -16.4% | -16.3% | -18.0% | -15.5% |
| 4h swing twin (all 4h) | -6.3% | -6.4% | -8.2% | -5.4% |
| Majors 1h (majors 1h) | -13.6% | -13.6% | -13.4% | -13.7% |
| Majors 4h (majors 4h) | -9.6% | -8.9% | -11.3% | -9.5% |
| Alts 1h (alts 1h) | -5.6% | -5.4% | -1.3% | -8.0% |
| Alts 4h (alts 4h) | -15.1% | -15.1% | -14.8% | -15.2% |
| Recent year 1h (all 1h recent) | +8.5% | +8.2% | +17.9% | +4.3% |
| Recent year 4h (all 4h recent) | -12.4% | -12.4% | -14.7% | -10.2% |
| Recent majors (majors 1h recent) | +0.6% | -0.2% | -0.6% | +0.9% |
| Recent alts (alts 1h recent) | -18.3% | -17.2% | -15.8% | -18.5% |
| No mirror 1h (all 1h) | -10.3% | -11.1% | -20.6% | -8.9% |
| No mirror 4h (all 4h) | -0.2% | +0.3% | +6.9% | -3.2% |

Species teams on the test window: neural +7.3%; formula +8.0%; style +0.0%.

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
| val Sharpe | weak practice score | 2726 |
| val drawdown | big losses in practice | 1177 |
| exposure | barely trading | 374 |
| months won | one lucky month carrying the rest | 2990 |
| up and down markets | only winning in one market direction | 1335 |
| deflated Sharpe | best-of-many-tries luck | 3175 |
| enough trades | too few bets to judge | 36 |
| t-stat | returns not clearly above zero | 3107 |
| both coin groups | edge on only a few coins | 1118 |
| early and late | edge in only one stretch of time | 2747 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3166 |
| beats null | scores luck alone reaches on scrambled history | 3117 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.52 (Sharpe 0.14); Core 1h triplet reached val score -2.70 (Sharpe 0.46); 4h swing twin reached val score -1.16 (Sharpe 0.54); Majors 1h reached val score -0.49 (Sharpe 1.06). **The bar for real genomes: val score above -0.49.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.84 | 2.41 | 2.94 |
| formula | 3.02 | 1.98 | 2.27 |
| style | 0.74 | 0.62 | 0.60 |

## What works with what (ledger after 26 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+82.38); Fear & Greed 7d change + S&P 500 5d return (+56.56); Coin news tone 7d + Long/short account ratio (+38.72); Market dispersion + S&P 500 5d return (+36.32); S&P 500 5d return + VIX 5d change (+19.74); S&P 500 5d return + Stablecoin supply 7d change (+16.14).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3845.07); 10y yield 5d change + VIX 5d change (-2371.79); 10y yield 5d change + Moon phase sin (placebo) (-2310.31); 10y yield 5d change + Fear & Greed level (-1550.82); 10y yield 5d change + US dollar 5d change (-1435.99); 10y yield 5d change + S&P 500 5d return (-1307.06).

**Placebo check:** moon-phase inputs rank 5 and 61 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Correlation to BTC 7d, DI+ minus DI-, Variance ratio (Hurst proxy), VIX 5d change, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 530 | 7.58 | -1.85 |
| 1 | 530 | 4.88 | -3.15 |
| 2 | 530 | 6.62 | -1.11 |
| 3 | 590 | 3.87 | -1.73 |
| 4 | 400 | 2.81 | -1.54 |
| 5 | 3100 | -0.88 | -1.71 |
| 6 | 1640 | -1.22 | -1.04 |
| 7 | 1310 | -2.90 | -2.75 |
| 8 | 1270 | 9.36 | -3.04 |
| 9 | 1110 | 6.09 | -1.30 |
| 10 | 650 | 2.16 | -1.14 |
| 11 | 2590 | 1.93 | -1.71 |
| 12 | 590 | 8.87 | -1.58 |
| 13 | 590 | 0.62 | -2.70 |
| 14 | 400 | 5.89 | -1.75 |
| 15 | 2600 | -0.13 | -1.63 |
| 16 | 2570 | -1.57 | -0.97 |
| 17 | 2620 | 1.78 | -1.70 |
| 18 | 5680 | -0.88 | -1.60 |
| 19 | 870 | 6.46 | -1.29 |
| 20 | 540 | 8.09 | -1.98 |
| 21 | 540 | 7.70 | -3.35 |
| 22 | 550 | 4.22 | -0.56 |
| 23 | 600 | 1.75 | -1.67 |
| 24 | 410 | 4.63 | -1.40 |
| 25 | 3250 | -1.13 | -1.85 |
| 26 | 1380 | -1.46 | -1.33 |
| 27 | 1020 | 4.78 | -1.49 |
| 28 | 980 | 6.27 | -1.11 |
| 29 | 850 | -2.90 | -1.77 |
| 30 | 1280 | 5.70 | -2.23 |
| 31 | 1410 | 7.04 | -3.47 |
| 32 | 1380 | 2.14 | -0.61 |
| 33 | 1950 | 4.83 | -1.75 |
| 34 | 1910 | -2.90 | -1.77 |
| 35 | 4790 | -0.10 | -1.63 |
| 36 | 2260 | 0.04 | -1.90 |
| 37 | 1580 | -2.90 | -1.77 |
| 38 | 1460 | 9.46 | -1.98 |
| 39 | 1550 | 3.49 | -1.01 |
| 40 | 1160 | 8.43 | -2.08 |
| 41 | 1160 | 5.90 | -3.72 |
| 42 | 1150 | 4.81 | -0.65 |
| 43 | 1730 | 1.31 | -1.72 |
| 44 | 1260 | 3.97 | -1.45 |
| 45 | 3330 | 0.48 | -1.62 |
| 46 | 2070 | 1.95 | -1.18 |
| 47 | 1410 | -2.90 | -1.74 |
| 48 | 1400 | 10.27 | -3.10 |
| 49 | 1340 | 3.37 | -1.58 |
| 50 | 960 | 6.67 | -2.15 |
| 51 | 1120 | 5.29 | -3.64 |
| 52 | 700 | 7.57 | -1.52 |
| 53 | 1000 | 6.64 | -1.68 |
| 54 | 690 | 7.86 | -1.31 |
| 55 | 2930 | -0.56 | -1.51 |
| 56 | 1780 | 5.32 | -1.29 |
| 57 | 1170 | -1.26 | -1.73 |
| 58 | 1170 | 7.96 | -2.10 |
| 59 | 990 | 7.60 | -1.61 |
| 60 | 2920 | 4.45 | -1.37 |
| 61 | 5180 | -0.09 | -1.61 |
| 62 | 2030 | 9.26 | -2.30 |
| 63 | 2710 | 11.02 | -4.14 |
| 64 | 2270 | 9.95 | -1.26 |
| 65 | 2020 | 7.32 | -1.77 |
| 66 | 3960 | 0.00 | -1.61 |
| 67 | 1390 | 10.68 | -1.60 |
| 68 | 1610 | 9.26 | -1.91 |
| 69 | 1310 | 6.55 | -1.91 |
| 70 | 1080 | 8.37 | -2.04 |
| 71 | 1060 | 6.00 | -3.21 |
| 72 | 1740 | 1.10 | -1.52 |
| 73 | 2830 | 0.01 | -1.65 |
| 74 | 900 | 5.97 | -1.46 |
| 75 | 580 | 2.18 | -1.35 |
| 76 | 590 | 4.00 | -1.48 |
| 77 | 670 | -0.13 | -1.71 |
| 78 | 3730 | -1.60 | -1.45 |
| 79 | 420 | 4.24 | -1.82 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **23 of 93 signals passed**; all islands except one wildcard evolve on these only.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Relative strength 1d | sell high, buy low | 8.5 | 5.0 | +94% |
| Permutation entropy 2d | sell high, buy low vs other coins | 6.7 | 6.0 | +93% |
| Lag gap vs BTC 4h | sell high, buy low vs other coins | 5.0 | 7.0 | +159% |
| Volume surprise | sell high, buy low vs other coins | 7.3 | 4.5 | +86% |
| RSI | sell high, buy low vs other coins | 8.3 | 2.4 | +52% |
| Return 12h | sell high, buy low vs other coins | 8.4 | 2.2 | +50% |
| XS rank 1d return | sell high, buy low | 7.2 | 3.4 | +61% |
| XS rank 1d return | sell high, buy low vs other coins | 7.2 | 3.4 | +61% |
| Return 1h | sell high, buy low vs other coins | 7.9 | 2.6 | +51% |
| ADX trend strength | sell high, buy low vs other coins | 6.4 | 4.0 | +85% |
| Return 1d | sell high, buy low vs other coins | 7.7 | 2.6 | +61% |
| Distance from 1d mean | sell high, buy low vs other coins | 8.1 | 2.1 | +48% |
| Volatility regime | sell high, buy low vs other coins | 6.6 | 3.5 | +80% |
| Relative strength 1d | sell high, buy low vs other coins | 6.6 | 2.9 | +62% |
| OBV trend | sell high, buy low vs other coins | 7.1 | 2.1 | +39% |
| Autocorrelation 3d | sell high, buy low vs other coins | 5.7 | 2.6 | +45% |
| Regression projection 3d->1d | sell high, buy low vs other coins | 4.3 | 3.6 | +85% |
| Kaufman efficiency | sell high, buy low vs other coins | 5.1 | 2.6 | +60% |
| Coin Wikipedia attention | sell high, buy low vs other coins | 4.2 | 3.3 | +44% |
| Variance ratio (Hurst proxy) | sell high, buy low vs other coins | 4.4 | 2.0 | +36% |
