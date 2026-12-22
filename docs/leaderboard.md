# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.69.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -6.1% | -1.92 | 13.2% |
| Buy & hold, all 50 equal weight | -44.7% | -4.65 | 49.9% |
| Buy & hold, BTC | -44.9% | -5.14 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 3.33 | 3.35 | 3.31 | 0.00 | 9.1% | +2.9% | 0.95 | 10.7% | 100% | 0.10 | 46% |
| 2 | past best | neural | 3.30 | 3.33 | 3.26 | 0.00 | 8.9% | -9.8% | -3.13 | 15.1% | 100% | 0.21 | 42% |
| 3 | Recent year 4h 59 (crossbred) | neural | 3.31 | 3.11 | 3.50 | 0.00 | 8.5% | -19.8% | -5.71 | 20.3% | 100% | 0.27 | 33% |
| 4 | Recent year 4h 59 (crossbred) | neural | 3.35 | 3.35 | 3.35 | 0.00 | 9.6% | -2.2% | -0.48 | 13.5% | 100% | 0.14 | 47% |
| 5 | Recent majors 62 (all) | neural | 3.39 | 3.27 | 3.52 | 0.00 | 10.2% | -4.6% | -1.21 | 14.8% | 100% | 0.17 | 46% |
| 6 | Core 1h 2 (chop) | neural | 3.39 | 3.46 | 3.33 | 0.00 | 10.4% | -3.4% | -0.77 | 14.6% | 97% | 0.15 | 47% |
| 7 | past best | neural | 3.18 | 3.28 | 3.09 | 0.00 | 11.5% | -5.8% | -1.58 | 13.9% | 100% | 0.21 | 44% |
| 8 | past best | neural | 3.46 | 3.06 | 3.87 | 0.00 | 9.7% | +10.6% | 2.56 | 7.9% | 97% | 0.12 | 48% |
| 9 | past best | neural | 3.19 | 3.25 | 3.14 | 0.00 | 9.5% | -6.4% | -1.81 | 14.4% | 100% | 0.18 | 43% |
| 10 | 4h swing 24 (crossbred) | neural | 3.31 | 3.27 | 3.36 | 0.00 | 9.0% | -6.4% | -1.94 | 12.8% | 95% | 0.18 | 46% |
| 11 | past best | neural | 3.19 | 3.18 | 3.19 | 0.00 | 8.5% | -2.3% | -0.65 | 11.4% | 97% | 0.12 | 43% |
| 12 | Recent majors 62 (all) | neural | 3.27 | 3.40 | 3.14 | 0.00 | 10.0% | -5.4% | -1.47 | 13.8% | 100% | 0.18 | 45% |
| 13 | past best | neural | 3.19 | 3.30 | 3.07 | 0.00 | 9.5% | -4.0% | -1.15 | 10.9% | 97% | 0.17 | 47% |
| 14 | past best | neural | 3.29 | 3.42 | 3.16 | 0.00 | 9.5% | -2.1% | -0.49 | 14.4% | 97% | 0.12 | 45% |
| 15 | Alts 1h 44 (crossbred) | neural | 3.06 | 3.18 | 2.94 | 0.00 | 10.8% | -10.6% | -2.92 | 15.7% | 100% | 0.19 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe -0.26, 48% positive. Correlation between validation score and test Sharpe: 0.16 (near zero means validation skill did not carry forward).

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
| 10y yield 5d change | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Daily pivot distance | 1.00 |
| Fear & Greed 7d change | 1.00 |
| VIX level | 1.00 |
| Distance from 7d mean | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +16.3% return, Sharpe 6.50, max drawdown 1.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 1.85 | 74% | -5.4% | -1.44 |
| 2 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.04 | 76% | +24.3% | 4.80 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.60 | 63% | +20.2% | 5.48 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.65 | 66% | +21.6% | 5.50 |
| 5 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.75 | 61% | +20.8% | 5.60 |
| 6 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.49 | 71% | +15.3% | 3.18 |
| 7 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.59 | 63% | +16.4% | 4.28 |
| 8 | -0.49·[min(Weekday cos, Weekday cos)] -0.25·[max(Halving cycle cos, Bollinger %B)] -38.67·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[max(BTC 1d move, Regression projection 14d->3d)] | 1.74 | 63% | +27.0% | 5.55 |
| 9 | +1.30·[(Stablecoin supply 7d change - S&P 500 5d return)] -0.72·[Funding carry vs market] -35.55·[(10y yield 5d change - Open interest 1d change)] +0.50·[min(Correlation to BTC 7d, Elliott phase cos)] | 1.85 | 76% | +3.2% | 0.98 |
| 10 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.18 | 66% | -2.8% | -0.45 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -12.6% return, Sharpe -5.31, max drawdown 14.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.86·Moving-average trend -3.47·Trend-following -3.26·Funding carry +1.67·DCA (buy the dip) +0.87·Short-term reversal | Past best | 0.74 | 58% | -16.6% | -5.28 |
| 2 | +9.69·Grid +9.27·Cascade fade +4.38·Moving-average trend +4.05·RSI reversion +3.56·DCA (buy the dip) | Alts 4h | 0.46 | 53% | -12.2% | -5.31 |
| 3 | +13.34·DCA (buy the dip) +5.41·Funding carry -4.22·Short-term reversal -3.28·Pairs / relative value +3.24·Grid | No mirror 4h | 0.42 | 55% | -14.3% | -5.34 |
| 4 | +9.72·DCA (buy the dip) +7.10·RSI reversion +5.22·Hour-of-day seasonality +4.79·Moving-average trend +4.46·Cascade fade | Past best | 0.52 | 53% | -14.0% | -5.13 |
| 5 | +25.82·Funding carry -8.77·Trend-following +6.66·DCA (buy the dip) +2.45·Pairs / relative value -1.69·Mean reversion | Core 1h twin | 1.39 | 11% | -5.6% | -4.89 |
| 6 | +16.42·DCA (buy the dip) -6.01·Breakout -5.19·Trend-following -3.92·Funding carry +2.34·BTC lead-lag | 4h swing | 0.44 | 47% | -16.2% | -5.55 |
| 7 | +15.88·Funding carry -3.37·Pairs / relative value +2.75·DCA (buy the dip) -2.09·Breakout -2.08·Moving-average trend | Past best | 0.16 | 50% | -15.4% | -5.34 |
| 8 | +21.70·Funding carry -10.58·Trend-following +8.85·DCA (buy the dip) -2.61·Mean reversion -1.82·Grid | Core 1h twin | 1.41 | 11% | -7.6% | -5.10 |
| 9 | +1.92·DCA (buy the dip) +0.90·Short-term reversal -0.79·Pairs / relative value +0.45·Grid +0.40·Momentum rotation | Past best | 0.36 | 53% | -15.1% | -5.41 |
| 10 | +11.42·Funding carry -9.80·Trend-following +6.89·Moving-average trend +2.18·Mean reversion +0.84·Momentum rotation | Past best | 0.15 | 39% | -14.5% | -4.87 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -0.8% | -0.5% | -0.7% | -1.0% |
| Core 1h twin (all 1h) | +4.9% | +5.2% | -1.5% | +5.9% |
| Core 1h triplet (all 1h) | -1.3% | -1.8% | -3.2% | -1.2% |
| Bot styles (all 1h) | -1.9% | -2.1% | -3.9% | -1.7% |
| 4h swing (all 4h) | +0.6% | +1.3% | +1.8% | +0.6% |
| 4h swing twin (all 4h) | -4.6% | -4.6% | -0.9% | -4.8% |
| Majors 1h (majors 1h) | +1.0% | +0.4% | +3.1% | +0.8% |
| Majors 4h (majors 4h) | +9.5% | +9.4% | +10.8% | +9.6% |
| Alts 1h (alts 1h) | -11.0% | -10.2% | -9.3% | -11.1% |
| Alts 4h (alts 4h) | +17.1% | +16.7% | +14.5% | +17.5% |
| Recent year 1h (all 1h recent) | -6.6% | -7.5% | -2.1% | -7.3% |
| Recent year 4h (all 4h recent) | -7.0% | -6.3% | -8.0% | -7.1% |
| Recent majors (majors 1h recent) | -4.1% | -4.1% | -8.7% | -3.4% |
| Recent alts (alts 1h recent) | +2.8% | +3.0% | -3.3% | +3.6% |
| No mirror 1h (all 1h) | -6.8% | -7.3% | -9.8% | -6.6% |
| No mirror 4h (all 4h) | +1.7% | +1.2% | +8.9% | +0.9% |

Species teams on the test window: neural -6.1%; formula +16.3%; style -12.6%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.29x |
| News tone 24h | high | 5 | +2.16% | 0.82x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.30x |
| Implied minus realised vol | low | 22 | -0.67% | 1.62x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.09x |
| Headline volume 24h | high | 60 | +0.59% | 1.31x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.51x |
| Hacker News crypto attention | high | 23 | -0.31% | 1.24x |
| News: Adoption & partnerships | high | 102 | +0.31% | 1.00x |
| News: Lawsuits & fraud | high | 107 | +0.31% | 1.01x |
| News: ETF & institutional | high | 121 | +0.27% | 0.96x |
| Hacker News crypto attention | low | 75 | -0.17% | 0.88x |
| News: Fed & macro | high | 126 | +0.10% | 1.03x |
| News: Regulation | high | 110 | +0.09% | 1.03x |
| BTC implied vol (DVOL) | high | 33 | +0.08% | 1.32x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1151 |
| val drawdown | big losses in practice | 510 |
| exposure | barely trading | 567 |
| months won | one lucky month carrying the rest | 1749 |
| up and down markets | only winning in one market direction | 717 |
| deflated Sharpe | best-of-many-tries luck | 3171 |
| enough trades | too few bets to judge | 70 |
| t-stat | returns not clearly above zero | 1781 |
| both coin groups | edge on only a few coins | 647 |
| early and late | edge in only one stretch of time | 1711 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2985 |
| beats null | scores luck alone reaches on scrambled history | 2043 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -0.30 (Sharpe 1.52); Core 1h triplet reached val score -1.61 (Sharpe 0.70); 4h swing twin reached val score -0.13 (Sharpe 1.53); Majors 1h reached val score -1.87 (Sharpe 1.16). **The bar for real genomes: val score above -0.13.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.85 | 2.99 | 2.63 |
| formula | 3.05 | 1.53 | 1.04 |
| style | 4.69 | -3.23 | 0.41 |

## What works with what (ledger after 39 batch(es), older votes fade)

Worked best together: Coin news tone 7d + Long/short account ratio (+31.09); Moon phase sin (placebo) + VIX level (+16.33); Halving cycle cos + S&P 500 5d return (+9.96); Coin news tone 7d + Ichimoku cloud distance (+6.89); Market dispersion + S&P 500 5d return (+4.39); S&P 500 5d return + VIX 5d change (+2.39).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3114.93); 10y yield 5d change + Moon phase sin (placebo) (-1977.41); 10y yield 5d change + VIX 5d change (-1336.22); 10y yield 5d change + Open interest 1d change (-1201.45); 10y yield 5d change + Fear & Greed level (-985.69); 10y yield 5d change + Wikipedia attention 7d change (-917.87).

**Placebo check:** moon-phase inputs rank 5 and 59 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: DI+ minus DI-, Variance ratio (Hurst proxy), VIX 5d change, BTC 1d move, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 280 | 8.72 | 1.25 |
| 1 | 280 | 7.16 | -4.04 |
| 2 | 270 | 7.68 | 2.15 |
| 3 | 290 | 0.43 | -2.05 |
| 4 | 190 | 2.47 | 1.94 |
| 5 | 1520 | 0.52 | -1.89 |
| 6 | 750 | -0.87 | -1.96 |
| 7 | 630 | 2.47 | -2.11 |
| 8 | 510 | 8.86 | 1.06 |
| 9 | 390 | 2.96 | 1.72 |
| 10 | 320 | -0.63 | -2.11 |
| 11 | 1270 | 0.37 | -2.02 |
| 12 | 310 | 8.16 | 1.70 |
| 13 | 310 | 1.17 | -1.61 |
| 14 | 200 | 1.38 | 1.30 |
| 15 | 1240 | -2.90 | -2.57 |
| 16 | 1240 | 0.94 | -2.06 |
| 17 | 1240 | 2.49 | -2.14 |
| 18 | 3160 | 0.72 | -1.99 |
| 19 | 440 | 4.83 | 1.73 |
| 20 | 730 | 9.58 | 1.15 |
| 21 | 730 | 10.86 | -4.03 |
| 22 | 720 | 8.99 | 1.71 |
| 23 | 1120 | -0.89 | -2.03 |
| 24 | 610 | 2.83 | 2.01 |
| 25 | 1760 | -0.31 | -2.07 |
| 26 | 900 | 3.06 | -2.09 |
| 27 | 700 | -0.88 | -2.11 |
| 28 | 600 | 4.26 | 0.00 |
| 29 | 440 | 4.45 | 1.56 |
| 30 | 1270 | 10.81 | 0.62 |
| 31 | 1400 | 8.22 | -3.21 |
| 32 | 1290 | 6.88 | -1.55 |
| 33 | 2350 | 5.64 | -2.84 |
| 34 | 1810 | 5.15 | 0.94 |
| 35 | 4890 | -1.00 | -1.62 |
| 36 | 1510 | 7.64 | -2.47 |
| 37 | 1050 | -2.90 | -2.03 |
| 38 | 1050 | 8.87 | 0.13 |
| 39 | 920 | 7.45 | 0.58 |
| 40 | 310 | 7.97 | 1.22 |
| 41 | 310 | 5.16 | -4.03 |
| 42 | 300 | 6.13 | 1.96 |
| 43 | 330 | 0.26 | -2.24 |
| 44 | 220 | 0.88 | 1.91 |
| 45 | 1970 | -2.56 | -1.83 |
| 46 | 370 | 0.24 | -2.20 |
| 47 | 340 | -2.90 | -2.27 |
| 48 | 350 | 9.32 | 0.74 |
| 49 | 220 | 0.77 | 1.62 |
| 50 | 380 | 14.16 | 1.03 |
| 51 | 560 | 8.84 | -4.17 |
| 52 | 410 | 8.60 | 1.62 |
| 53 | 550 | 2.03 | -2.18 |
| 54 | 300 | 0.27 | 1.80 |
| 55 | 1860 | -2.90 | -1.88 |
| 56 | 910 | 5.22 | -2.09 |
| 57 | 710 | -0.15 | -2.04 |
| 58 | 700 | 10.14 | -0.32 |
| 59 | 460 | 9.59 | 2.37 |
| 60 | 3630 | 5.13 | -3.30 |
| 61 | 5490 | -0.83 | -1.79 |
| 62 | 1980 | 9.70 | 0.71 |
| 63 | 2270 | 11.95 | -3.14 |
| 64 | 2280 | 9.96 | 0.72 |
| 65 | 1470 | 2.94 | -2.40 |
| 66 | 2040 | 3.34 | -1.44 |
| 67 | 950 | 0.25 | -2.06 |
| 68 | 970 | 12.13 | 1.33 |
| 69 | 670 | 6.74 | 1.76 |
| 70 | 400 | 7.23 | 1.36 |
| 71 | 490 | 6.19 | -3.79 |
| 72 | 620 | 0.20 | -2.11 |
| 73 | 1060 | 0.68 | -2.04 |
| 74 | 310 | 3.29 | 1.84 |
| 75 | 580 | 2.69 | -1.84 |
| 76 | 510 | 8.31 | 1.45 |
| 77 | 680 | -1.07 | -2.07 |
| 78 | 1870 | -0.67 | -1.41 |
| 79 | 360 | 5.23 | 1.79 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 93 signals passed** clearly; 13 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.5 | 2.1 | +136% |
| Halving cycle cos | buy high, sell low | 0.8 | 1.2 | +80% |
| Wikipedia attention 7d change | buy high, sell low | 1.2 | 0.6 | +39% |
| Wikipedia crypto attention | buy high, sell low | 1.6 | 0.1 | +10% |
| DeFi TVL 7d change | buy high, sell low | 1.4 | 0.3 | +19% |
| Weekday cos | sell high, buy low | 0.4 | 1.2 | +79% |
| Weekday sin | sell high, buy low | 0.5 | 0.7 | +39% |
| Elliott leg extension | buy high, sell low | 0.6 | 0.4 | +20% |
| S&P 500 5d return | buy high, sell low | 0.5 | 0.4 | +23% |
| MACD hist | buy high, sell low | 0.2 | 0.3 | +19% |
| Nasdaq 5d return | buy high, sell low | 0.3 | 0.1 | +3% |
| Funding carry vs market | buy high, sell low vs other coins | 0.1 | 0.3 | +4% |
| Funding 7d avg | buy high, sell low vs other coins | 0.1 | 0.2 | +4% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 1496 genomes, 7.93 luck checks failed on average, 1 beat the null, 0 passed all, best val score 0.87; all signals: 1544 genomes, 3.03 luck checks failed on average, 1073 beat the null, 0 passed all, best val score 2.33.
