# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.69.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.5% | 1.18 | 9.1% |
| Buy & hold, all 50 equal weight | -44.7% | -4.65 | 49.9% |
| Buy & hold, BTC | -45.0% | -5.16 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 3.41 | 2.97 | 3.85 | 0.00 | 9.8% | +11.4% | 2.72 | 7.9% | 100% | 0.12 | 48% |
| 2 | Recent majors 62 (all) | neural | 3.28 | 3.28 | 3.27 | 0.00 | 8.9% | +3.9% | 1.20 | 10.8% | 100% | 0.09 | 46% |
| 3 | past best | neural | 3.09 | 2.86 | 3.32 | 0.00 | 10.7% | -7.7% | -1.86 | 15.3% | 100% | 0.17 | 46% |
| 4 | past best | neural | 3.10 | 3.09 | 3.11 | 0.00 | 11.0% | +13.5% | 3.12 | 6.3% | 97% | -0.06 | 47% |
| 5 | Recent majors 62 (all) | neural | 2.97 | 2.96 | 2.99 | 0.00 | 8.8% | -3.9% | -1.08 | 12.5% | 100% | 0.16 | 44% |
| 6 | Recent year 4h 59 (crossbred) | neural | 2.97 | 2.98 | 2.96 | 0.00 | 9.8% | +2.4% | 0.81 | 9.5% | 100% | 0.11 | 45% |
| 7 | Core 1h 2 (chop) | neural | 2.97 | 2.91 | 3.03 | 0.00 | 11.2% | -4.4% | -1.00 | 15.2% | 100% | 0.20 | 46% |
| 8 | past best | neural | 3.27 | 3.07 | 3.46 | 0.00 | 10.5% | +1.6% | 0.53 | 9.1% | 97% | 0.20 | 47% |
| 9 | Recent alts 69 (crossbred) | neural | 3.14 | 2.86 | 3.43 | 0.00 | 9.7% | -8.6% | -2.40 | 13.6% | 95% | 0.24 | 47% |
| 10 | Recent year 4h 59 (crossbred) | neural | 2.80 | 2.58 | 3.01 | 0.00 | 10.8% | +7.3% | 2.04 | 9.7% | 100% | 0.08 | 47% |
| 11 | Recent majors 62 (all) | neural | 3.14 | 3.31 | 2.98 | 0.00 | 9.1% | -6.2% | -1.78 | 14.3% | 100% | 0.18 | 43% |
| 12 | Recent alts 69 (crossbred) | neural | 2.96 | 2.88 | 3.04 | 0.00 | 10.0% | -5.3% | -1.53 | 12.0% | 97% | 0.17 | 46% |
| 13 | Recent year 4h 59 (crossbred) | neural | 3.13 | 3.26 | 2.99 | 0.00 | 9.6% | -5.1% | -1.47 | 11.0% | 95% | 0.18 | 47% |
| 14 | past best | neural | 2.96 | 2.83 | 3.10 | 0.00 | 11.4% | -0.4% | -0.00 | 7.9% | 95% | 0.17 | 47% |
| 15 | past best | neural | 3.45 | 3.17 | 3.72 | 0.00 | 10.1% | +12.6% | 3.07 | 7.4% | 92% | 0.09 | 48% |

Across all 1939 hall-of-fame genomes: median test Sharpe 0.46, 53% positive. Correlation between validation score and test Sharpe: 0.14 (near zero means validation skill did not carry forward).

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
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Fear & Greed 7d change | 1.00 |
| 10y yield 5d change | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 1.00 |
| Funding 7d avg | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +16.3% return, Sharpe 6.51, max drawdown 1.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 1.93 | 76% | -5.5% | -1.44 |
| 2 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.11 | 74% | +24.3% | 4.80 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.65 | 66% | +20.3% | 5.48 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.70 | 68% | +21.6% | 5.51 |
| 5 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.75 | 58% | +21.0% | 5.64 |
| 6 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.54 | 66% | +15.4% | 3.19 |
| 7 | -0.49·[min(Weekday cos, Weekday cos)] -0.25·[max(Halving cycle cos, Bollinger %B)] -38.67·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[max(BTC 1d move, Regression projection 14d->3d)] | 1.67 | 63% | +26.9% | 5.52 |
| 8 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.58 | 63% | +16.5% | 4.31 |
| 9 | +1.30·[(Stablecoin supply 7d change - S&P 500 5d return)] -0.72·[Funding carry vs market] -35.55·[(10y yield 5d change - Open interest 1d change)] +0.50·[min(Correlation to BTC 7d, Elliott phase cos)] | 1.92 | 76% | +3.3% | 1.01 |
| 10 | -0.91·[S&P 500 20d return × Cascade shock (decaying)] +0.19·[Ichimoku cloud distance] -56.34·[(10y yield 5d change - Open interest 1d change)] -0.37·[(Elliott phase cos - Hour cos)] | 1.93 | 76% | +3.2% | 1.04 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -12.5% return, Sharpe -5.16, max drawdown 13.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +23.17·Funding carry -8.38·Trend-following +7.31·Moving-average trend +2.79·Cascade fade +2.38·Pairs / relative value | Past best | -0.16 | 37% | -10.1% | -4.99 |
| 2 | +11.83·Funding carry -11.20·Trend-following +6.97·Moving-average trend +3.26·Mean reversion -1.71·Cascade fade | Past best | 0.10 | 39% | -13.1% | -5.26 |
| 3 | +3.86·Moving-average trend -3.47·Trend-following -3.26·Funding carry +1.67·DCA (buy the dip) +0.87·Short-term reversal | Past best | 0.73 | 58% | -16.6% | -5.25 |
| 4 | +14.55·Funding carry -12.12·Trend-following +6.80·Moving-average trend +1.90·Mean reversion +1.06·DCA (buy the dip) | Past best | 0.27 | 42% | -11.7% | -5.13 |
| 5 | +19.17·Funding carry +11.80·Moving-average trend -11.43·Trend-following +5.09·Mean reversion +3.56·Momentum rotation | Past best | -0.16 | 34% | -10.8% | -4.97 |
| 6 | +20.49·Funding carry -10.21·Trend-following +5.99·Moving-average trend +2.86·Momentum rotation +2.58·Mean reversion | Past best | -0.07 | 34% | -12.2% | -5.36 |
| 7 | +11.42·Funding carry -9.80·Trend-following +6.89·Moving-average trend +2.18·Mean reversion +0.84·Momentum rotation | Past best | 0.26 | 45% | -14.8% | -4.81 |
| 8 | +20.35·Funding carry -11.41·Trend-following +7.20·Moving-average trend +5.68·Momentum rotation +5.35·Mean reversion | Past best | -0.15 | 39% | -15.0% | -5.50 |
| 9 | +15.01·Funding carry -8.82·Trend-following +6.70·Moving-average trend +3.39·Mean reversion +2.61·Momentum rotation | Past best | -0.26 | 37% | -12.7% | -4.85 |
| 10 | +15.01·Funding carry -11.51·Trend-following +5.71·Moving-average trend -4.87·Grid +3.98·Momentum rotation | Past best | 0.01 | 37% | -13.0% | -5.08 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +1.0% | +0.9% | +5.0% | +0.1% |
| Core 1h twin (all 1h) | +13.4% | +13.6% | +12.1% | +13.7% |
| Core 1h triplet (all 1h) | +11.5% | +13.6% | +10.8% | +11.4% |
| Bot styles (all 1h) | +11.2% | +13.3% | +5.5% | +11.9% |
| 4h swing (all 4h) | -6.3% | -6.9% | -3.3% | -6.9% |
| 4h swing twin (all 4h) | +15.3% | +16.5% | +12.5% | +15.6% |
| Majors 1h (majors 1h) | +11.7% | +12.1% | +11.2% | +12.2% |
| Majors 4h (majors 4h) | -1.7% | -0.0% | +1.4% | -2.0% |
| Alts 1h (alts 1h) | -12.8% | -12.3% | -10.5% | -13.2% |
| Alts 4h (alts 4h) | +15.3% | +15.6% | +12.5% | +15.8% |
| Recent year 1h (all 1h recent) | +0.3% | -0.4% | +1.9% | -0.1% |
| Recent year 4h (all 4h recent) | +1.5% | +1.2% | +1.6% | +1.4% |
| Recent majors (majors 1h recent) | -2.1% | -3.2% | -9.1% | -1.2% |
| Recent alts (alts 1h recent) | -8.0% | -7.3% | -8.6% | -8.0% |
| No mirror 1h (all 1h) | +15.7% | +16.0% | +18.9% | +15.3% |
| No mirror 4h (all 4h) | -10.3% | -9.9% | -7.1% | -10.8% |

Species teams on the test window: neural +3.5%; formula +16.3%; style -12.5%.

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
| Hacker News crypto attention | low | 75 | -0.17% | 0.89x |
| News: Fed & macro | high | 126 | +0.10% | 1.03x |
| News: Regulation | high | 110 | +0.09% | 1.03x |
| BTC implied vol (DVOL) | high | 33 | +0.08% | 1.32x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1085 |
| val drawdown | big losses in practice | 563 |
| exposure | barely trading | 410 |
| months won | one lucky month carrying the rest | 1739 |
| up and down markets | only winning in one market direction | 609 |
| deflated Sharpe | best-of-many-tries luck | 3166 |
| enough trades | too few bets to judge | 32 |
| t-stat | returns not clearly above zero | 1787 |
| both coin groups | edge on only a few coins | 594 |
| early and late | edge in only one stretch of time | 1754 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2939 |
| beats null | scores luck alone reaches on scrambled history | 1913 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.16 (Sharpe 0.52); Core 1h triplet reached val score -2.51 (Sharpe 0.20); 4h swing twin reached val score -2.00 (Sharpe -0.12); Majors 1h reached val score -0.72 (Sharpe 0.89). **The bar for real genomes: val score above -0.72.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.80 | 2.38 | 2.21 |
| formula | 3.56 | 1.57 | -0.38 |
| style | 1.44 | -1.29 | 0.82 |

## What works with what (ledger after 38 batch(es), older votes fade)

Worked best together: Coin news tone 7d + Long/short account ratio (+33.21); Halving cycle cos + S&P 500 5d return (+11.72); Coin news tone 7d + Ichimoku cloud distance (+7.27); Market dispersion + S&P 500 5d return (+5.17); Moon phase sin (placebo) + VIX level (+4.48); Fear & Greed 7d change + S&P 500 5d return (+3.23).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3231.54); 10y yield 5d change + Moon phase sin (placebo) (-2143.58); 10y yield 5d change + VIX 5d change (-1403.07); 10y yield 5d change + Open interest 1d change (-1007.58); 10y yield 5d change + Fear & Greed level (-951.09); 10y yield 5d change + Wikipedia attention 7d change (-792.16).

**Placebo check:** moon-phase inputs rank 5 and 62 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Kurtosis 7d, DI+ minus DI-, Variance ratio (Hurst proxy), VIX 5d change, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 750 | 10.36 | 1.08 |
| 1 | 760 | 6.35 | -3.97 |
| 2 | 750 | 7.05 | 1.92 |
| 3 | 1170 | 0.61 | -2.06 |
| 4 | 610 | 4.99 | 1.51 |
| 5 | 1210 | -0.88 | -2.04 |
| 6 | 640 | 1.46 | -2.06 |
| 7 | 540 | -2.16 | -2.14 |
| 8 | 450 | 10.77 | 1.25 |
| 9 | 310 | -1.23 | 1.53 |
| 10 | 320 | 1.12 | -2.04 |
| 11 | 1290 | 0.50 | -2.07 |
| 12 | 310 | 9.22 | 0.82 |
| 13 | 310 | -2.90 | -2.51 |
| 14 | 200 | 1.77 | 1.60 |
| 15 | 390 | 0.29 | -2.09 |
| 16 | 390 | 1.95 | -2.07 |
| 17 | 390 | -2.07 | -2.09 |
| 18 | 1980 | 0.65 | -1.50 |
| 19 | 190 | 1.40 | 1.21 |
| 20 | 730 | 10.92 | 1.26 |
| 21 | 740 | 7.93 | -4.19 |
| 22 | 740 | 8.06 | 1.78 |
| 23 | 1130 | -0.79 | -2.07 |
| 24 | 610 | 2.33 | 1.90 |
| 25 | 1860 | 0.27 | -1.98 |
| 26 | 890 | 3.88 | -2.00 |
| 27 | 710 | -2.20 | -2.06 |
| 28 | 680 | 5.24 | -2.00 |
| 29 | 470 | 4.16 | 1.55 |
| 30 | 930 | 9.00 | 0.09 |
| 31 | 930 | 8.45 | -2.73 |
| 32 | 930 | 2.68 | -0.87 |
| 33 | 1350 | 1.33 | -2.58 |
| 34 | 900 | 7.94 | 0.98 |
| 35 | 5100 | -0.52 | -1.69 |
| 36 | 3040 | 0.68 | -2.49 |
| 37 | 1750 | -2.90 | -1.70 |
| 38 | 1600 | 10.72 | 0.47 |
| 39 | 1800 | 6.43 | 0.45 |
| 40 | 310 | 9.54 | 1.18 |
| 41 | 310 | 7.27 | -4.24 |
| 42 | 310 | 7.53 | 1.75 |
| 43 | 330 | 0.63 | -2.18 |
| 44 | 210 | 4.27 | 1.34 |
| 45 | 1680 | 0.43 | -1.93 |
| 46 | 360 | 1.20 | -2.13 |
| 47 | 350 | 0.08 | -2.26 |
| 48 | 350 | 6.82 | 0.59 |
| 49 | 220 | 3.58 | 1.53 |
| 50 | 720 | 12.72 | 1.08 |
| 51 | 840 | 13.65 | -3.12 |
| 52 | 820 | 8.47 | 1.62 |
| 53 | 1060 | 6.35 | -2.28 |
| 54 | 600 | 11.47 | 1.72 |
| 55 | 1690 | 0.30 | -1.99 |
| 56 | 900 | 6.94 | -1.74 |
| 57 | 720 | -0.13 | -1.83 |
| 58 | 660 | 9.45 | -1.18 |
| 59 | 500 | 7.68 | 1.87 |
| 60 | 3240 | 5.43 | -2.29 |
| 61 | 4210 | 0.26 | -1.85 |
| 62 | 1750 | 10.60 | 0.62 |
| 63 | 2030 | 12.91 | -3.93 |
| 64 | 2020 | 10.66 | 0.87 |
| 65 | 860 | -0.05 | -2.12 |
| 66 | 1270 | 1.40 | -1.55 |
| 67 | 560 | 0.53 | -2.06 |
| 68 | 550 | 13.19 | 1.03 |
| 69 | 390 | 8.99 | 1.77 |
| 70 | 620 | 11.86 | 0.62 |
| 71 | 620 | 4.66 | -3.98 |
| 72 | 880 | 0.28 | -2.05 |
| 73 | 1490 | 0.03 | -1.81 |
| 74 | 430 | 4.95 | 1.60 |
| 75 | 310 | -0.04 | -2.06 |
| 76 | 310 | 8.04 | 1.44 |
| 77 | 320 | -0.68 | -2.11 |
| 78 | 2180 | -1.46 | -1.52 |
| 79 | 200 | 4.42 | 1.42 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 93 signals passed** clearly; 14 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.5 | 2.2 | +137% |
| Wikipedia crypto attention | buy high, sell low | 1.7 | 0.8 | +49% |
| Halving cycle cos | buy high, sell low | 0.9 | 1.3 | +82% |
| Weekday cos | sell high, buy low | 0.5 | 1.1 | +72% |
| Wikipedia attention 7d change | buy high, sell low | 0.8 | 0.8 | +54% |
| DeFi TVL 7d change | buy high, sell low | 1.1 | 0.1 | +5% |
| Weekday sin | sell high, buy low | 0.8 | 0.3 | +20% |
| S&P 500 5d return | buy high, sell low | 0.3 | 0.5 | +34% |
| Regression slope 14d | buy high, sell low | 0.6 | 0.0 | +1% |
| MACD hist | buy high, sell low | 0.1 | 0.5 | +26% |
| Elliott leg extension | buy high, sell low | 0.2 | 0.2 | +11% |
| Funding carry vs market | sell high, buy low | 0.4 | 0.1 | +2% |
| US dollar 5d change | sell high, buy low | 0.2 | 0.1 | +8% |
| BTC implied vol (DVOL) | sell high, buy low | 0.2 | 0.1 | +3% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 1495 genomes, 7.68 luck checks failed on average, 12 beat the null, 0 passed all, best val score 0.37; all signals: 1545 genomes, 2.93 luck checks failed on average, 1187 beat the null, 0 passed all, best val score 2.06.
