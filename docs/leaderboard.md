# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.91.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.0% | 0.74 | 6.6% |
| Buy & hold, all 20 equal weight | -42.8% | -4.41 | 50.2% |
| Buy & hold, BTC | -45.5% | -5.27 | 51.1% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 3.21 | 3.14 | 3.28 | 0.00 | 9.8% | +1.5% | 0.56 | 8.2% | 100% | 0.13 | 48% |
| 2 | past best | neural | 3.02 | 2.85 | 3.20 | 0.00 | 9.6% | +3.9% | 1.13 | 7.4% | 100% | -0.07 | 47% |
| 3 | past best | neural | 2.88 | 2.81 | 2.94 | 0.00 | 10.0% | +7.9% | 2.68 | 4.6% | 100% | 0.03 | 47% |
| 4 | past best | neural | 2.83 | 2.92 | 2.74 | 0.00 | 11.3% | -0.5% | 0.00 | 9.2% | 100% | -0.02 | 47% |
| 5 | past best | neural | 3.17 | 2.80 | 3.55 | 0.00 | 10.0% | -4.2% | -1.13 | 9.2% | 97% | 0.11 | 48% |
| 6 | past best | neural | 3.07 | 2.87 | 3.26 | 0.00 | 11.1% | +4.2% | 1.32 | 5.8% | 100% | 0.08 | 47% |
| 7 | past best | neural | 2.75 | 2.69 | 2.81 | 0.00 | 10.3% | +3.6% | 1.12 | 8.5% | 100% | 0.08 | 47% |
| 8 | past best | neural | 2.96 | 2.85 | 3.07 | 0.00 | 10.2% | +10.6% | 2.53 | 9.1% | 97% | -0.02 | 48% |
| 9 | past best | neural | 2.84 | 2.94 | 2.74 | 0.00 | 10.9% | +0.2% | 0.15 | 10.3% | 100% | 0.08 | 45% |
| 10 | past best | neural | 2.85 | 2.84 | 2.86 | 0.00 | 11.4% | -2.7% | -0.68 | 9.0% | 100% | -0.05 | 47% |
| 11 | past best | neural | 2.87 | 2.63 | 3.11 | 0.00 | 10.2% | +3.1% | 0.85 | 8.2% | 100% | -0.00 | 47% |
| 12 | past best | neural | 3.01 | 3.07 | 2.96 | 0.00 | 11.5% | +19.6% | 4.19 | 5.1% | 97% | -0.16 | 47% |
| 13 | past best | neural | 3.01 | 3.15 | 2.88 | 0.00 | 11.0% | +8.7% | 2.27 | 7.3% | 97% | -0.05 | 47% |
| 14 | past best | neural | 2.98 | 2.61 | 3.35 | 0.00 | 10.9% | +5.7% | 1.52 | 7.4% | 100% | -0.05 | 47% |
| 15 | past best | neural | 2.75 | 2.57 | 2.93 | 0.00 | 11.0% | +15.2% | 3.32 | 5.7% | 100% | -0.10 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe -4.18, 31% positive. Correlation between validation score and test Sharpe: 0.13 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Coin news tone 7d | 1.00 |
| Funding carry vs market | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Distance from 7d mean | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Open interest 1d change | 1.00 |
| VIX level | 1.00 |
| 10y yield 5d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.3% return, Sharpe 2.84, max drawdown 4.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.11 | 79% | +23.7% | 4.81 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.10 | 76% | -7.3% | -2.00 |
| 3 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.60 | 63% | +4.6% | 1.37 |
| 4 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.68 | 71% | +15.9% | 3.31 |
| 5 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.33 | 61% | +4.6% | 1.17 |
| 6 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.42 | 66% | -2.9% | -0.71 |
| 7 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.17 | 68% | -1.5% | -0.19 |
| 8 | +0.74·[Fibonacci level gap × Regression slope 14d] -6.56·[Elliott phase cos when BTC implied vol (DVOL) > 0] -50.64·[(10y yield 5d change - Wikipedia crypto attention)] -1.72·[(Distance from 7d mean - Volatility of volatility)] | 1.47 | 66% | +3.2% | 1.04 |
| 9 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.37 | 61% | -8.6% | -1.99 |
| 10 | +0.43·[max(Hacker News crypto attention, News: Regulation)] -1.33·[min(RSI, Regression slope 3d)] -39.51·[(10y yield 5d change - Moon phase sin (placebo))] +1.20·[S&P 500 5d return when News: Lawsuits & fraud > 0] | 1.35 | 58% | -4.3% | -0.94 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.6% return, Sharpe -0.60, max drawdown 2.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +50.59·Funding carry +5.45·Moving-average trend +0.96·DCA (buy the dip) -0.94·Momentum rotation +0.87·Mean reversion | Past best | 0.68 | 61% | +5.3% | 4.23 |
| 2 | +11.73·Funding carry -11.41·Trend-following +4.79·Moving-average trend -2.61·Pairs / relative value -2.28·Grid | Past best | 0.51 | 58% | -5.8% | -4.19 |
| 3 | +20.47·Funding carry -9.70·Trend-following +1.34·Momentum rotation +1.16·Moving-average trend -1.09·DCA (buy the dip) | Past best | 0.44 | 55% | +3.4% | 2.67 |
| 4 | +15.15·Funding carry -11.84·Trend-following +7.30·Moving-average trend +3.75·Mean reversion +0.93·Momentum rotation | Past best | 0.65 | 55% | -7.1% | -4.35 |
| 5 | +22.94·Funding carry -8.81·Trend-following +5.27·Moving-average trend +2.71·Mean reversion +1.59·DCA (buy the dip) | Past best | 0.42 | 47% | +1.3% | 1.42 |
| 6 | +21.42·Funding carry -11.26·Trend-following +5.69·Moving-average trend +3.93·Momentum rotation -1.96·Cascade fade | Past best | 0.50 | 53% | -10.9% | -5.44 |
| 7 | +51.48·Funding carry +8.69·Moving-average trend +2.89·Mean reversion +1.65·Pairs / relative value -1.45·Momentum rotation | Bot styles | 0.60 | 61% | +5.8% | 4.20 |
| 8 | +15.81·Funding carry -10.43·Trend-following +6.52·Moving-average trend +2.87·Momentum rotation +2.66·Mean reversion | Past best | 0.56 | 53% | -2.4% | -1.99 |
| 9 | +15.26·Funding carry -11.07·Trend-following +6.31·Moving-average trend +3.68·Mean reversion -2.58·Cascade fade | Core 1h triplet | 0.56 | 55% | -0.7% | -0.58 |
| 10 | +21.87·Funding carry -9.59·Trend-following +5.39·Moving-average trend +1.31·Momentum rotation +1.26·Mean reversion | Past best | 0.49 | 53% | -3.3% | -3.43 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -14.7% | -14.7% | -15.0% | -15.4% |
| Core 1h twin (all 1h) | +0.0% | +0.0% | +0.0% | +0.0% |
| Core 1h triplet (all 1h) | -1.6% | -1.4% | -2.2% | -1.5% |
| Bot styles (all 1h) | +2.5% | +2.0% | +1.1% | +2.4% |
| 4h swing (all 4h) | -15.0% | -15.4% | -13.6% | -14.4% |
| 4h swing twin (all 4h) | +1.1% | +1.4% | +0.4% | +1.1% |
| Majors 1h (majors 1h) | -7.1% | -8.7% | +0.4% | -5.8% |
| Majors 4h (majors 4h) | -4.1% | -4.4% | -5.5% | -3.7% |
| Alts 1h (alts 1h) | -10.7% | -10.2% | -10.7% | -9.6% |
| Alts 4h (alts 4h) | -3.6% | -3.4% | -4.5% | -3.3% |
| Recent year 1h (all 1h recent) | -8.3% | -8.2% | -5.5% | -11.1% |
| Recent year 4h (all 4h recent) | +0.2% | -0.7% | +1.8% | -0.3% |
| Recent majors (majors 1h recent) | +1.1% | +1.8% | +1.3% | +1.5% |
| Recent alts (alts 1h recent) | -10.2% | -10.0% | -5.7% | -11.0% |
| No mirror 1h (all 1h) | -13.3% | -10.1% | -12.2% | -12.8% |
| No mirror 4h (all 4h) | +6.7% | +6.0% | +7.0% | +6.4% |

Species teams on the test window: neural +2.0%; formula +8.3%; style -0.6%.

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
| val Sharpe | weak practice score | 2591 |
| val drawdown | big losses in practice | 1082 |
| exposure | barely trading | 471 |
| months won | one lucky month carrying the rest | 2813 |
| up and down markets | only winning in one market direction | 1686 |
| deflated Sharpe | best-of-many-tries luck | 3177 |
| enough trades | too few bets to judge | 52 |
| t-stat | returns not clearly above zero | 3064 |
| both coin groups | edge on only a few coins | 1202 |
| early and late | edge in only one stretch of time | 2696 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3171 |
| beats null | scores luck alone reaches on scrambled history | 3062 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.18 (Sharpe -0.60); Core 1h triplet reached val score -1.36 (Sharpe 1.26); 4h swing twin reached val score -1.17 (Sharpe 1.61); Majors 1h reached val score -1.49 (Sharpe 0.79). **The bar for real genomes: val score above -1.17.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.46 | 2.35 | 2.60 |
| formula | 2.81 | 1.97 | 2.38 |
| style | 0.71 | 0.75 | 0.40 |

## What works with what (ledger after 27 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+70.03); Fear & Greed 7d change + S&P 500 5d return (+48.08); Coin news tone 7d + Long/short account ratio (+40.25); Market dispersion + S&P 500 5d return (+30.87); S&P 500 5d return + VIX 5d change (+16.78); S&P 500 5d return + Stablecoin supply 7d change (+13.72).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3648.15); 10y yield 5d change + VIX 5d change (-2335.55); 10y yield 5d change + Moon phase sin (placebo) (-2135.34); 10y yield 5d change + Fear & Greed level (-1360.59); 10y yield 5d change + US dollar 5d change (-1201.24); 10y yield 5d change + S&P 500 5d return (-1111.00).

**Placebo check:** moon-phase inputs rank 6 and 47 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: News: Fed & macro, Autocorrelation 3d, Kurtosis 7d, VIX 5d change, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 850 | 6.39 | -2.04 |
| 1 | 840 | 6.49 | -3.79 |
| 2 | 850 | 9.20 | -1.26 |
| 3 | 1080 | 1.74 | -2.02 |
| 4 | 800 | 2.81 | -1.41 |
| 5 | 3690 | 0.85 | -1.85 |
| 6 | 2260 | -1.89 | -1.39 |
| 7 | 1400 | -2.90 | -2.07 |
| 8 | 1360 | 10.34 | -2.71 |
| 9 | 1240 | 2.35 | -0.28 |
| 10 | 1710 | 0.35 | -1.11 |
| 11 | 2580 | 2.19 | -1.77 |
| 12 | 1110 | 9.67 | -1.88 |
| 13 | 1130 | -2.90 | -1.36 |
| 14 | 940 | 3.34 | -1.22 |
| 15 | 4010 | 1.96 | -1.85 |
| 16 | 3990 | 2.35 | -1.10 |
| 17 | 4050 | 1.95 | -1.84 |
| 18 | 7930 | -0.47 | -1.87 |
| 19 | 1310 | 4.32 | -1.02 |
| 20 | 1130 | 9.19 | -2.45 |
| 21 | 1130 | 7.61 | -3.53 |
| 22 | 1110 | 4.37 | -1.05 |
| 23 | 1410 | 1.30 | -1.87 |
| 24 | 1220 | 5.30 | -1.09 |
| 25 | 2970 | -0.70 | -1.96 |
| 26 | 1790 | 1.49 | -1.57 |
| 27 | 1160 | 1.23 | -1.82 |
| 28 | 1170 | 4.73 | -1.05 |
| 29 | 990 | 1.67 | -0.35 |
| 30 | 940 | 10.42 | -1.21 |
| 31 | 920 | 7.98 | -3.29 |
| 32 | 940 | 6.70 | -1.20 |
| 33 | 1230 | 2.41 | -2.15 |
| 34 | 890 | 3.96 | -1.20 |
| 35 | 5730 | -1.05 | -1.70 |
| 36 | 2990 | -0.12 | -2.23 |
| 37 | 2030 | -2.90 | -1.32 |
| 38 | 2010 | 8.53 | -1.89 |
| 39 | 2360 | 3.10 | -1.12 |
| 40 | 1330 | 7.97 | -1.82 |
| 41 | 1350 | 6.26 | -3.82 |
| 42 | 1330 | 8.00 | -0.69 |
| 43 | 1790 | 1.81 | -1.93 |
| 44 | 1600 | 4.07 | -1.50 |
| 45 | 5060 | -0.66 | -1.83 |
| 46 | 2840 | 1.80 | -1.19 |
| 47 | 1730 | 2.02 | -0.81 |
| 48 | 1750 | 8.47 | -3.10 |
| 49 | 1860 | 6.62 | -1.26 |
| 50 | 1150 | 11.46 | -2.14 |
| 51 | 1120 | 7.81 | -3.64 |
| 52 | 940 | 9.80 | -1.47 |
| 53 | 1450 | 3.35 | -2.16 |
| 54 | 970 | 8.94 | -1.32 |
| 55 | 3370 | 0.52 | -1.68 |
| 56 | 670 | 5.25 | -1.38 |
| 57 | 600 | -1.78 | -1.17 |
| 58 | 610 | 6.95 | -1.85 |
| 59 | 420 | 6.71 | -1.68 |
| 60 | 2170 | 6.33 | -1.26 |
| 61 | 3890 | 5.22 | -2.17 |
| 62 | 1520 | 11.50 | -1.52 |
| 63 | 2000 | 13.20 | -3.61 |
| 64 | 1500 | 8.04 | -1.04 |
| 65 | 2760 | 5.31 | -1.47 |
| 66 | 5470 | -2.59 | -1.96 |
| 67 | 1730 | -0.10 | -1.92 |
| 68 | 1980 | 10.11 | -2.49 |
| 69 | 1830 | 8.92 | -0.76 |
| 70 | 1330 | 11.13 | -2.06 |
| 71 | 1300 | 3.56 | -3.31 |
| 72 | 1660 | 0.79 | -1.81 |
| 73 | 3480 | -1.79 | -1.84 |
| 74 | 1170 | 5.69 | -1.06 |
| 75 | 590 | 3.03 | -1.76 |
| 76 | 580 | 9.81 | -1.47 |
| 77 | 670 | 0.29 | -1.72 |
| 78 | 3750 | 0.06 | -1.35 |
| 79 | 420 | 5.32 | -1.45 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 93 signals passed** clearly; 14 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Halving cycle cos | buy high, sell low | 1.0 | 1.5 | +96% |
| Stablecoin supply 7d change | buy high, sell low | 0.2 | 1.7 | +106% |
| S&P 500 20d return | buy high, sell low | 0.3 | 1.6 | +98% |
| Wikipedia crypto attention | buy high, sell low | 1.1 | 0.7 | +46% |
| Wikipedia attention 7d change | buy high, sell low | 0.2 | 1.6 | +100% |
| Hacker News crypto attention | buy high, sell low | 1.3 | 0.2 | +13% |
| 10y yield 5d change | sell high, buy low | 0.3 | 0.8 | +49% |
| Weekday sin | sell high, buy low | 0.6 | 0.3 | +16% |
| Return 7d | buy high, sell low | 0.6 | 0.2 | +14% |
| DeFi TVL 7d change | buy high, sell low | 0.3 | 0.4 | +23% |
| Elliott leg extension | buy high, sell low | 0.1 | 0.4 | +22% |
| Regression projection 14d->3d | sell high, buy low | 0.2 | 0.3 | +17% |
| Elliott phase cos | buy high, sell low | 0.3 | 0.2 | +5% |
| Ichimoku cloud distance | buy high, sell low | 0.3 | 0.1 | +9% |
