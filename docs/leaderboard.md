# Overnight research leaderboard

History 2020-01-03 to 2026-10-23 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-23 to 2026-12-22** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.26.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +10.0% | 2.98 | 5.1% |
| Buy & hold, all 50 equal weight | -45.3% | -4.75 | 49.9% |
| Buy & hold, BTC | -44.5% | -5.08 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Core 1h twin 9 (crossbred) | neural | 2.10 | 2.40 | 1.79 | 0.55 | 13.6% | +8.9% | 2.30 | 8.6% | 72% | -0.01 | 47% |
| 2 | 4h swing 24 (crossbred) | neural | 2.28 | 2.57 | 2.00 | 0.65 | 10.2% | +11.5% | 3.13 | 6.3% | 70% | -0.06 | 41% |
| 3 | 4h swing twin 29 (crossbred) | neural | 1.87 | 1.67 | 2.07 | 0.17 | 12.7% | +21.9% | 5.10 | 6.0% | 70% | -0.10 | 47% |
| 4 | past best | neural | 2.11 | 2.43 | 1.79 | 0.57 | 13.2% | -8.1% | -1.98 | 16.2% | 72% | 0.22 | 46% |
| 5 | past best | neural | 1.96 | 2.47 | 1.44 | 0.60 | 14.7% | +16.5% | 4.05 | 5.0% | 72% | -0.00 | 48% |
| 6 | No mirror 4h 79 (crossbred) | neural | 2.16 | 2.41 | 1.90 | 0.56 | 12.1% | +17.5% | 5.07 | 4.3% | 78% | -0.01 | 40% |
| 7 | Core 1h 2 (chop) | neural | 2.10 | 2.32 | 1.89 | 0.50 | 14.0% | +2.6% | 0.88 | 6.4% | 72% | 0.14 | 47% |
| 8 | past best | neural | 1.58 | 1.58 | 1.57 | 0.14 | 11.7% | +0.3% | 0.18 | 7.8% | 65% | 0.08 | 46% |
| 9 | 4h swing 24 (crossbred) | neural | 1.50 | 1.55 | 1.45 | 0.13 | 11.6% | +6.5% | 1.70 | 8.5% | 63% | 0.03 | 41% |
| 10 | No mirror 4h 79 (crossbred) | neural | 1.97 | 1.95 | 1.98 | 0.30 | 14.7% | +15.9% | 4.34 | 5.3% | 81% | 0.04 | 47% |
| 11 | Alts 4h 49 (crossbred) | neural | 2.05 | 1.78 | 2.32 | 0.22 | 14.2% | +7.0% | 1.88 | 8.3% | 74% | 0.01 | 44% |
| 12 | No mirror 4h 79 (crossbred) | neural | 1.85 | 1.95 | 1.75 | 0.30 | 12.3% | +19.7% | 5.87 | 3.9% | 70% | -0.01 | 39% |
| 13 | Alts 1h 44 (crossbred) | neural | 1.33 | 1.70 | 0.96 | 0.18 | 10.6% | +15.7% | 4.01 | 5.5% | 67% | 0.06 | 46% |
| 14 | Bot styles 19 (crossbred) | neural | 2.12 | 2.03 | 2.21 | 0.34 | 18.3% | +23.0% | 5.24 | 6.1% | 74% | -0.13 | 47% |
| 15 | No mirror 4h 79 (crossbred) | neural | 1.85 | 2.12 | 1.59 | 0.39 | 14.2% | +19.9% | 4.88 | 5.3% | 72% | -0.03 | 46% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.35, 63% positive. Correlation between validation score and test Sharpe: 0.19 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| MACD hist | 1.00 |
| Daily pivot distance | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Open interest 1d change | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Skewness 7d | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Long/short account ratio | 0.99 |
| Regression slope 3d | 0.99 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +13.0% return, Sharpe 3.58, max drawdown 4.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.24·[Skewness 7d when Autocorrelation 3d > 0] +0.48·[Donchian position × US dollar 5d change] -32.06·[(Nasdaq 5d return - Fear & Greed level)] -1.03·[max(Open interest 1d change, VIX level)] | 1.43 | 65% | +19.2% | 4.72 |
| 2 | +0.16·[S&P 500 20d return] -0.20·[Long/short account ratio] -0.32·[Regression projection 14d->3d] +2.39·[(Fear & Greed level - Fear & Greed 7d change)] | 2.02 | 67% | +11.8% | 2.53 |
| 3 | +0.67·[Stablecoin supply 7d change × Regression slope 14d] -13.99·[(Nasdaq 5d return - Fear & Greed level)] -0.60·[News: Adoption & partnerships when News tone 24h > 0] +0.78·[max(10y yield 5d change, Halving cycle cos)] | 1.52 | 69% | +14.9% | 4.33 |
| 4 | -0.82·[min(BTC hash rate 14d change, Volatility of volatility)] +0.33·[(VIX 5d change - Halving cycle sin)] -41.04·[(Fear & Greed 7d change - Fear & Greed level)] -0.41·[(Funding rate - News: Adoption & partnerships)] | 2.02 | 70% | +4.8% | 1.09 |
| 5 | -0.80·[max(S&P 500 20d return, Hacker News crypto attention)] +0.50·[max(Weekday sin, Elliott leg vs prior same-dir)] -20.04·[(Nasdaq 5d return - Fear & Greed level)] -0.45·[(Permutation entropy 2d - Relative strength 1d)] | 1.50 | 65% | +14.0% | 4.36 |
| 6 | +1.13·[Skewness 7d × US dollar 5d change] -0.07·[Spot ETF net flows 5d] -48.89·[(10y yield 5d change - Fear & Greed level)] -0.39·[Wikipedia crypto attention when Open interest 1d change > 0] | 1.84 | 70% | +15.7% | 4.47 |
| 7 | +1.00·[min(Market dispersion, Halving cycle cos)] +0.30·[BTC 1h move when Wikipedia attention 7d change > 0] -32.73·[(10y yield 5d change - Fear & Greed level)] -0.79·[min(Headline volume 24h, Volatility of volatility)] | 1.85 | 74% | +16.1% | 4.62 |
| 8 | -0.12·[(Market dispersion - Fear & Greed level)] -29.03·[Funding carry vs market] -0.54·[Moon phase cos (placebo) when Daily pivot distance > 0] | 1.87 | 67% | -9.7% | -5.84 |
| 9 | +0.23·[max(Moon phase cos (placebo), BTC implied vol (DVOL))] +1.35·[min(Kurtosis 7d, Open interest 1d change)] -29.87·[(S&P 500 5d return - Fear & Greed level)] | 1.37 | 67% | +13.7% | 3.52 |
| 10 | -0.86·[Headline volume 24h × Distance from 7d mean] -10.83·[(Fear & Greed 7d change - Fear & Greed level)] +1.03·[10y yield 5d change when Variance ratio (Hurst proxy) > 0] -3.37·[Funding rate × Fear & Greed 7d change] | 1.97 | 69% | +5.1% | 2.09 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +1.3% return, Sharpe 1.52, max drawdown 1.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +67.88·Funding carry +7.94·Trend-following -7.05·Momentum rotation +6.64·Moving-average trend +2.22·DCA (buy the dip) | Alts 4h | 1.10 | 48% | +0.1% | 0.11 |
| 2 | +65.78·Funding carry +8.37·Trend-following -6.66·Momentum rotation +4.50·Moving-average trend +2.70·Pairs / relative value | Past best | 1.12 | 52% | +0.1% | 0.11 |
| 3 | +1.16·Funding carry | Recent year 4h | 0.79 | 48% | +1.5% | 1.78 |
| 4 | +80.49·Funding carry +8.86·Trend-following -6.68·Momentum rotation +4.05·Moving-average trend +3.56·Cascade fade | Majors 4h | 1.08 | 50% | +1.8% | 1.12 |
| 5 | +2.25·Trend-following +1.89·DCA (buy the dip) +0.55·Cascade fade +0.51·Short-term reversal -0.51·Breakout | Past best | 0.98 | 50% | +2.3% | 1.25 |
| 6 | +69.83·Funding carry -4.36·Momentum rotation -4.11·Grid -4.00·Trend-following +1.94·Moving-average trend | Alts 4h | 1.31 | 15% | +0.0% | 0.00 |
| 7 | +68.60·Funding carry +6.64·Moving-average trend +2.86·Pairs / relative value +1.28·Breakout +1.06·Short-term reversal | Alts 4h | 0.39 | 46% | -7.1% | -4.91 |
| 8 | +68.34·Funding carry -7.96·Momentum rotation +7.94·Trend-following +6.33·Moving-average trend +3.20·Mean reversion | Past best | 0.66 | 43% | +2.5% | 1.45 |
| 9 | +1.76·Trend-following +1.52·DCA (buy the dip) +0.90·Pairs / relative value +0.64·Momentum rotation -0.51·Moving-average trend | Past best | 0.71 | 50% | -2.8% | -1.58 |
| 10 | +69.26·Funding carry +8.50·Moving-average trend +8.15·Trend-following -3.80·Momentum rotation +3.64·Cascade fade | Past best | 0.82 | 46% | +3.4% | 1.61 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -2.8% | -2.8% | -5.3% | -2.2% |
| Core 1h twin (all 1h) | +7.6% | +6.8% | -0.8% | +8.7% |
| Core 1h triplet (all 1h) | +13.5% | +13.7% | +15.7% | +13.3% |
| Bot styles (all 1h) | +22.4% | +23.5% | +16.4% | +23.2% |
| 4h swing (all 4h) | +7.7% | +6.9% | +10.4% | +7.3% |
| 4h swing twin (all 4h) | +17.5% | +18.0% | +15.4% | +18.1% |
| Majors 1h (majors 1h) | +2.5% | +3.2% | +2.1% | +2.7% |
| Majors 4h (majors 4h) | -1.3% | -1.1% | -2.9% | -0.7% |
| Alts 1h (alts 1h) | +17.0% | +16.1% | +16.4% | +16.9% |
| Alts 4h (alts 4h) | +12.1% | +12.8% | +9.3% | +12.7% |
| Recent year 1h (all 1h recent) | +9.5% | +10.0% | +8.8% | +9.8% |
| Recent year 4h (all 4h recent) | -2.0% | -2.8% | -0.5% | -2.5% |
| Recent majors (majors 1h recent) | +13.9% | +14.6% | +9.4% | +14.5% |
| Recent alts (alts 1h recent) | +6.1% | +7.7% | +6.0% | +6.1% |
| No mirror 1h (all 1h) | +14.6% | +14.9% | +16.9% | +14.5% |
| No mirror 4h (all 4h) | +17.7% | +16.2% | +11.3% | +18.8% |

Species teams on the test window: neural +10.0%; formula +13.0%; style +1.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 8 | +1.21% | 0.74x |
| Headline volume 24h | high | 81 | +0.74% | 1.35x |
| Implied minus realised vol | low | 22 | -0.67% | 1.87x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| News tone 24h | low | 5 | +0.62% | 1.67x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 31 | -0.42% | 1.33x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News: Lawsuits & fraud | high | 142 | +0.37% | 1.06x |
| Stablecoin supply 7d change | high | 33 | +0.29% | 0.65x |
| Headline volume 24h | low | 6 | +0.19% | 0.64x |
| News: ETF & institutional | high | 157 | +0.16% | 1.02x |
| Hacker News crypto attention | low | 107 | -0.15% | 0.92x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1270 |
| val drawdown | big losses in practice | 2272 |
| exposure | barely trading | 774 |
| months won | one lucky month carrying the rest | 2200 |
| up and down markets | only winning in one market direction | 1702 |
| deflated Sharpe | best-of-many-tries luck | 3179 |
| enough trades | too few bets to judge | 338 |
| t-stat | returns not clearly above zero | 2659 |
| both coin groups | edge on only a few coins | 1698 |
| early and late | edge in only one stretch of time | 2122 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3179 |
| beats null | scores luck alone reaches on scrambled history | 2550 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -3.43 (Sharpe -0.50); Core 1h triplet reached val score -2.29 (Sharpe 0.62); 4h swing twin reached val score -2.37 (Sharpe 0.05); Majors 1h reached val score -2.11 (Sharpe 0.17). **The bar for real genomes: val score above -2.11.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 5.15 | 2.25 | 1.70 |
| formula | 4.24 | 2.21 | 0.53 |
| style | 4.28 | 1.19 | -1.52 |

## What works with what (ledger after 41 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+7.20); S&P 500 5d return + XS rank 1d return (+0.94); Funding carry vs market + S&P 500 5d return (+0.69); Halving cycle cos + VIX 5d change (+0.40); Fear & Greed 7d change + S&P 500 5d return (+0.18); Coin news tone 7d + S&P 500 5d return (+0.18).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3017.73); 10y yield 5d change + Moon phase sin (placebo) (-2049.51); 10y yield 5d change + Open interest 1d change (-1590.59); 10y yield 5d change + VIX 5d change (-1504.98); 10y yield 5d change + Wikipedia attention 7d change (-1315.43); 10y yield 5d change + Fear & Greed 7d change (-1261.43).

**Placebo check:** moon-phase inputs rank 3 and 75 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Correlation to BTC 7d, VIX 5d change, Variance ratio (Hurst proxy), Regression projection 3d->1d, BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 650 | 9.28 | -1.63 |
| 1 | 670 | 7.66 | -4.31 |
| 2 | 660 | 10.46 | -0.44 |
| 3 | 1010 | -0.62 | -2.43 |
| 4 | 560 | 4.87 | -0.87 |
| 5 | 1210 | -1.24 | -2.11 |
| 6 | 620 | -0.58 | -2.24 |
| 7 | 500 | -0.02 | -2.54 |
| 8 | 390 | 11.68 | -3.18 |
| 9 | 290 | 6.50 | -0.22 |
| 10 | 820 | -2.19 | -2.57 |
| 11 | 1630 | 0.77 | -2.15 |
| 12 | 480 | 9.25 | -2.01 |
| 13 | 630 | -2.90 | -2.29 |
| 14 | 370 | 8.14 | -0.73 |
| 15 | 390 | -0.18 | -2.25 |
| 16 | 390 | -0.19 | -2.46 |
| 17 | 380 | -0.59 | -2.51 |
| 18 | 1700 | 0.45 | -2.15 |
| 19 | 190 | 3.80 | -0.55 |
| 20 | 270 | 10.06 | -2.36 |
| 21 | 270 | 4.38 | -4.44 |
| 22 | 260 | 8.28 | -0.92 |
| 23 | 280 | 1.94 | -2.52 |
| 24 | 190 | 4.28 | -0.21 |
| 25 | 1310 | -0.56 | -2.30 |
| 26 | 310 | 1.60 | -2.70 |
| 27 | 300 | -0.38 | -2.69 |
| 28 | 300 | 4.89 | -2.51 |
| 29 | 190 | 4.37 | -0.27 |
| 30 | 1580 | 11.92 | -2.46 |
| 31 | 1590 | 7.57 | -4.64 |
| 32 | 1590 | 7.82 | -1.57 |
| 33 | 3330 | 1.64 | -1.25 |
| 34 | 2370 | 7.63 | -0.89 |
| 35 | 6400 | 2.83 | -2.17 |
| 36 | 4150 | 1.10 | -0.45 |
| 37 | 2210 | -2.90 | -2.85 |
| 38 | 1810 | 11.97 | -2.75 |
| 39 | 2170 | 6.73 | -0.82 |
| 40 | 510 | 10.11 | -1.79 |
| 41 | 510 | 9.81 | -4.17 |
| 42 | 510 | 8.90 | -0.72 |
| 43 | 810 | -0.45 | -2.42 |
| 44 | 430 | 5.99 | -0.55 |
| 45 | 1690 | 2.31 | -0.80 |
| 46 | 790 | 3.06 | -1.49 |
| 47 | 710 | 0.46 | -2.55 |
| 48 | 590 | 10.42 | -2.77 |
| 49 | 400 | 8.40 | -0.27 |
| 50 | 310 | 18.40 | -2.84 |
| 51 | 370 | 20.83 | -4.95 |
| 52 | 260 | 15.94 | -2.51 |
| 53 | 270 | 4.55 | -2.21 |
| 54 | 190 | 11.48 | -2.18 |
| 55 | 1520 | 0.06 | -2.32 |
| 56 | 820 | 6.22 | -1.95 |
| 57 | 640 | 1.70 | -4.01 |
| 58 | 450 | 10.36 | -3.50 |
| 59 | 340 | 11.71 | -2.39 |
| 60 | 2830 | 5.90 | -1.62 |
| 61 | 4240 | 4.66 | -2.13 |
| 62 | 1370 | 15.51 | -1.09 |
| 63 | 2120 | 20.57 | -5.01 |
| 64 | 1680 | 16.17 | -1.83 |
| 65 | 920 | 5.39 | -2.52 |
| 66 | 1510 | 2.37 | -1.87 |
| 67 | 600 | 2.47 | -2.95 |
| 68 | 610 | 17.00 | -2.76 |
| 69 | 430 | 12.47 | -1.62 |
| 70 | 510 | 9.63 | -2.27 |
| 71 | 630 | 10.03 | -4.44 |
| 72 | 810 | 2.33 | -2.37 |
| 73 | 1530 | 2.03 | -1.58 |
| 74 | 370 | 6.09 | -0.56 |
| 75 | 600 | -0.09 | -2.87 |
| 76 | 450 | 6.70 | -1.22 |
| 77 | 730 | 0.99 | -2.61 |
| 78 | 1590 | 1.96 | -1.53 |
| 79 | 350 | 6.64 | -0.39 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.55). **0 of 106 signals passed** clearly; 13 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| 10y yield 5d change | sell high, buy low | 2.7 | 1.0 | +48% |
| Hour sin | buy high, sell low | 2.3 | 1.0 | +59% |
| Hour cos | buy high, sell low | 2.3 | 1.0 | +59% |
| Market dispersion | buy high, sell low | 2.1 | 0.8 | +47% |
| Stablecoin supply 7d change | buy high, sell low | 1.1 | 1.3 | +79% |
| Halving cycle cos | buy high, sell low | 1.5 | 0.9 | +57% |
| Same-hour seasonality 60d | sell high, buy low | 1.0 | 1.3 | +59% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.9 | 0.3 | +19% |
| Elliott phase cos | buy high, sell low | 1.5 | 0.4 | +10% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.2 | 1.5 | +77% |
| BTC implied vol (DVOL) | sell high, buy low | 0.9 | 0.7 | +17% |
| Distance from 7d mean | buy high, sell low | 0.3 | 0.7 | +39% |
| Donchian position | buy high, sell low | 0.2 | 0.5 | +28% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it): with: 1200 genomes, 8.55 luck checks failed on average, 57 beat the null, 0 passed all, their 40 best by practice score made a median +4.0% on the test (68% positive), best val score -0.44; without: 1200 genomes, 8.9 luck checks failed on average, 27 beat the null, 0 passed all, their 40 best by practice score made a median -1.0% on the test (42% positive), best val score -1.32.
