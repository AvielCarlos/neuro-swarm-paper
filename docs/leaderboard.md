# Overnight research leaderboard

History 2020-01-09 to 2026-10-29 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-29 to 2026-12-28** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.18.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -3.3% | -0.86 | 12.8% |
| Buy & hold, all 50 equal weight | -43.1% | -4.41 | 47.5% |
| Buy & hold, BTC | -40.6% | -4.31 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.85 | 3.27 | 2.43 | 0.92 | 10.8% | -5.3% | -1.23 | 17.4% | 81% | 0.18 | 49% |
| 2 | past best | neural | 2.47 | 2.72 | 2.21 | 0.73 | 15.5% | +1.5% | 0.50 | 11.4% | 93% | 0.17 | 49% |
| 3 | 4h swing 22 (chop) | neural | 2.66 | 2.84 | 2.47 | 0.79 | 11.3% | -2.1% | -0.49 | 10.9% | 72% | 0.07 | 48% |
| 4 | 4h swing 20 (bull) | neural | 2.64 | 2.83 | 2.45 | 0.78 | 12.0% | +0.1% | 0.16 | 12.2% | 76% | 0.17 | 49% |
| 5 | past best | neural | 2.80 | 3.32 | 2.29 | 0.94 | 13.1% | +2.2% | 0.72 | 11.3% | 81% | 0.16 | 48% |
| 6 | past best | neural | 2.45 | 2.72 | 2.19 | 0.73 | 11.6% | +6.3% | 1.75 | 10.7% | 78% | 0.06 | 46% |
| 7 | Alts 1h 42 (chop) | neural | 2.30 | 2.21 | 2.40 | 0.44 | 12.0% | +2.4% | 0.80 | 8.9% | 78% | 0.10 | 47% |
| 8 | Alts 1h 42 (chop) | neural | 2.68 | 2.87 | 2.49 | 0.80 | 12.2% | -10.0% | -2.74 | 15.5% | 78% | 0.19 | 48% |
| 9 | Alts 1h 44 (crossbred) | neural | 2.26 | 2.45 | 2.06 | 0.59 | 12.0% | +5.4% | 1.60 | 6.8% | 76% | 0.04 | 48% |
| 10 | past best | neural | 2.36 | 2.80 | 1.93 | 0.77 | 10.3% | +4.9% | 1.44 | 6.3% | 74% | 0.03 | 46% |
| 11 | Alts 1h 42 (chop) | neural | 2.63 | 2.96 | 2.30 | 0.83 | 13.5% | -7.6% | -1.97 | 15.0% | 87% | 0.16 | 49% |
| 12 | Core 1h twin 8 (bear) | neural | 2.74 | 3.29 | 2.19 | 0.93 | 11.2% | -0.4% | 0.02 | 11.7% | 83% | 0.15 | 48% |
| 13 | past best | neural | 2.88 | 3.07 | 2.69 | 0.87 | 10.6% | -6.7% | -1.48 | 16.9% | 80% | 0.25 | 49% |
| 14 | Alts 1h 42 (chop) | neural | 2.39 | 2.43 | 2.35 | 0.57 | 12.8% | +2.4% | 0.75 | 13.0% | 74% | 0.17 | 46% |
| 15 | Alts 1h 42 (chop) | neural | 2.53 | 2.77 | 2.28 | 0.75 | 11.8% | -7.9% | -2.19 | 15.1% | 78% | 0.24 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.43, 56% positive. Correlation between validation score and test Sharpe: -0.24 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Distance from 7d mean | 1.00 |
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| VIX level | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Volatility regime | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Funding rate | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +12.3% return, Sharpe 3.92, max drawdown 3.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.06·[Buying pressure 1h] +0.28·[max(Elliott leg vs prior same-dir, Halving cycle sin)] +8.26·[(Ichimoku cloud distance - Last 15 min push)] -1.16·[Trend 30d (vol-scaled)] (every 7d) | 1.37 | 69% | +11.2% | 2.56 |
| 2 | +1.28·[BTC 1h move when BTC hash rate 14d change > 0] -1.05·[Volatility of volatility when Open interest 1d change > 0] +0.14·[Implied minus realised vol when RSI > 0] +1.37·[BTC on-chain transactions 7d change] (every 7d) | 1.44 | 26% | -21.1% | -2.71 |
| 3 | +2.25·[max(Nasdaq 5d return, XS rank 1d return)] -13.80·[(Bollinger %B - Trend 30d (vol-scaled))] +0.16·[(Regression projection 14d->3d - Elliott phase cos)] +1.39·[min(VIX level, Donchian position)] (every 7d) | 1.15 | 61% | +35.8% | 5.06 |
| 4 | +2.11·[max(OBV trend, Donchian position)] -19.70·[(Bollinger %B - Trend 30d (vol-scaled))] -1.99·[(ADX trend strength - Fibonacci level gap)] (every 7d) | 1.15 | 57% | +20.8% | 4.95 |
| 5 | +1.03·[min(Hour sin, Coin news mentions 7d)] +1.81·[min(S&P 500 20d return, Fear & Greed level)] +6.08·[max(Trend 30d (vol-scaled), Hour cos)] (every 7d) | 1.16 | 57% | +17.1% | 5.33 |
| 6 | +1.50·[(Trend 30d (vol-scaled) - Relative strength 1d)] -0.60·[Hour sin × Ichimoku tenkan-kijun] -0.61·[Long/short account ratio] (every 7d) | 1.08 | 61% | +32.8% | 4.42 |
| 7 | -0.09·[Return 12h] -1.16·[max(BTC 1d move, Elliott leg extension)] +0.66·[min(Distance from 1d mean, Return 1h)] +2.54·[Trend 30d (vol-scaled)] (every 7d) | 0.90 | 57% | +11.5% | 5.10 |
| 8 | +0.72·[(Halving cycle cos - Funding rate)] -1.00·[min(Volume surprise, Return 1h)] +3.55·[Fear & Greed level] -0.90·[(BTC on-chain transactions 7d change - Return 7d)] (every 7d) | 1.35 | 65% | +20.6% | 5.02 |
| 9 | +1.68·[max(Skewness 7d, Trade size surprise)] -1.23·[Funding 7d avg] +3.23·[Fear & Greed level] +0.63·[(Lag gap vs BTC 4h - Elliott leg extension)] (every 7d) | 1.17 | 76% | +23.8% | 4.24 |
| 10 | -0.82·[(Last 15 min push - DeFi TVL 7d change)] -0.86·[min(Kaufman efficiency, Distance from 7d mean)] +1.76·[max(Hour sin, News tone 24h)] +1.46·[max(Return 7d, DI+ minus DI-)] (every 7d) | 1.11 | 59% | +14.2% | 4.21 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +18.3% return, Sharpe 4.99, max drawdown 4.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +7.71·BTC lead-lag +6.82·Trend-following -3.06·Short-term reversal +2.66·Moving-average trend +2.65·Mean reversion (every 7d) | 4h swing | 1.24 | 59% | +16.2% | 4.74 |
| 2 | +8.86·Trend-following +4.44·Funding carry +4.39·Cascade fade +4.23·BTC lead-lag -2.80·Hour-of-day seasonality (every 7d) | Core 1h twin | 1.11 | 57% | +8.8% | 4.74 |
| 3 | +4.02·Trend-following +1.69·Moving-average trend +1.48·RSI reversion +1.26·Mean reversion -0.39·Breakout (every 7d) | Past best | 1.30 | 65% | +30.1% | 4.98 |
| 4 | +11.00·Trend-following -3.98·Hour-of-day seasonality +3.50·BTC lead-lag +3.43·Funding carry +2.25·Pairs / relative value (every 7d) | Core 1h twin | 1.29 | 61% | +16.6% | 4.75 |
| 5 | +5.15·Trend-following +3.44·Momentum rotation -2.70·Hour-of-day seasonality +1.83·Funding carry +1.36·BTC lead-lag (every 7d) | Majors 4h | 1.08 | 59% | +20.0% | 5.00 |
| 6 | +11.66·Trend-following +4.28·BTC lead-lag +4.25·Funding carry -3.89·Hour-of-day seasonality +3.30·Momentum rotation (every 7d) | Core 1h twin | 1.03 | 50% | +16.2% | 5.00 |
| 7 | +5.83·Trend-following +3.24·RSI reversion -2.38·DCA (buy the dip) +2.12·Breakout -1.50·Grid (every 7d) | Past best | 1.31 | 63% | +13.2% | 5.34 |
| 8 | +9.92·Trend-following -7.86·Moving-average trend +7.02·Momentum rotation +6.05·Funding carry -4.75·Grid (every 7d) | Bot styles | 0.71 | 56% | +25.6% | 5.45 |
| 9 | +6.40·Trend-following +3.33·Short-term reversal +2.67·BTC lead-lag +2.08·Breakout +1.20·Hour-of-day seasonality (every 7d) | 4h swing | 1.22 | 57% | +29.7% | 5.14 |
| 10 | +4.24·Trend-following -3.41·Cascade fade -2.33·Short-term reversal +1.97·BTC lead-lag -1.41·Hour-of-day seasonality (every 7d) | 4h swing twin | 1.05 | 61% | +12.8% | 4.83 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +7.6% | +7.6% | +4.2% | +8.0% |
| Core 1h twin (all 1h) | +1.1% | +1.1% | -7.0% | +2.2% |
| Core 1h triplet (all 1h) | +10.7% | +10.7% | -1.0% | +12.2% |
| Bot styles (all 1h) | +6.4% | +6.3% | -4.1% | +7.6% |
| 4h swing (all 4h) | -0.6% | -0.6% | -4.9% | +0.1% |
| 4h swing twin (all 4h) | +5.3% | +5.3% | -3.4% | +6.4% |
| Majors 1h (majors 1h) | +2.0% | +2.0% | -6.9% | +3.1% |
| Majors 4h (majors 4h) | +7.7% | +7.7% | -2.8% | +9.1% |
| Alts 1h (alts 1h) | -0.7% | -0.7% | -5.5% | +0.1% |
| Alts 4h (alts 4h) | +6.2% | +6.2% | +3.1% | +6.6% |
| Recent year 1h (all 1h recent) | +3.3% | +4.8% | -4.0% | +4.1% |
| Recent year 4h (all 4h recent) | +8.5% | +8.5% | +4.1% | +9.1% |
| Recent majors (majors 1h recent) | -12.9% | -10.4% | -17.2% | -12.0% |
| Recent alts (alts 1h recent) | -2.0% | -1.8% | -8.2% | -1.1% |
| No mirror 1h (all 1h) | +6.2% | +6.9% | -1.6% | +7.2% |
| No mirror 4h (all 4h) | +1.1% | +1.1% | -5.7% | +2.1% |

Species teams on the test window: neural -3.3%; formula +12.3%; style +18.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 89 | +0.69% | 1.22x |
| Implied minus realised vol | low | 22 | -0.67% | 1.86x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 35 | -0.42% | 1.19x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| Stablecoin supply 7d change | high | 33 | +0.31% | 0.66x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 45 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 149 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1093 |
| val drawdown | big losses in practice | 1894 |
| exposure | barely trading | 140 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 486 |
| months won | one lucky month carrying the rest | 1662 |
| up and down markets | only winning in one market direction | 735 |
| deflated Sharpe | best-of-many-tries luck | 2996 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1795 |
| both coin groups | edge on only a few coins | 716 |
| early and late | edge in only one stretch of time | 1175 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2302 |
| beats null | scores luck alone reaches on scrambled history | 1265 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.47 (Sharpe 0.04); Core 1h triplet reached val score -1.82 (Sharpe 0.32); 4h swing twin reached val score -2.16 (Sharpe 0.42); Majors 1h reached val score -1.78 (Sharpe 0.31). **The bar for real genomes: val score above -1.78.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.85 | 3.28 | 3.94 |
| formula | 4.32 | 2.36 | -0.34 |
| style | 3.58 | 1.98 | -0.67 |

## What works with what (ledger after 82 batch(es), older votes fade)

Worked best together: Autocorrelation 3d + Trade size surprise (-0.00); Coin news tone 7d + News: ETF & institutional (-0.00); Kurtosis 7d + Margin longs vs shorts 7d change (-0.01); Binance volume surprise + Elliott phase cos (-0.01); News: Lawsuits & fraud + Trade size surprise (-0.01); Coin Wikipedia attention + Permutation entropy 2d (-0.01).

Did not work: DeFi TVL 7d change + Fear & Greed level (-240.20); BTC 1d move + Trend 30d (vol-scaled) (-219.74); Return 1d + Return 1h (-217.50); Regression projection 3d->1d + Return 1h (-198.44); News tone shift (24h vs 7d) + Return 1d (-182.52); Return 1h + Volatility regime (-175.93).

**Placebo check:** moon-phase inputs rank 7 and 84 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Variance ratio (Hurst proxy), Fibonacci level gap, Regression projection 3d->1d, BTC 1d move, Relative strength 7d, Kurtosis 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 160 | 6.93 | 0.27 |
| 1 | 230 | 8.66 | -2.56 |
| 2 | 140 | 4.23 | 0.43 |
| 3 | 280 | -0.06 | -0.74 |
| 4 | 140 | 7.12 | 0.50 |
| 5 | 690 | 2.75 | -0.82 |
| 6 | 390 | 3.34 | -0.60 |
| 7 | 300 | 3.16 | -1.22 |
| 8 | 210 | 7.51 | 0.62 |
| 9 | 160 | 5.64 | 0.53 |
| 10 | 410 | 2.69 | -0.74 |
| 11 | 630 | 3.03 | -0.48 |
| 12 | 260 | 7.22 | -0.74 |
| 13 | 270 | 3.29 | -2.06 |
| 14 | 200 | 5.71 | 0.26 |
| 15 | 900 | 2.09 | -0.82 |
| 16 | 900 | 4.37 | -0.69 |
| 17 | 890 | 3.29 | -0.86 |
| 18 | 1240 | 3.85 | -0.39 |
| 19 | 270 | 6.96 | 0.53 |
| 20 | 310 | 8.66 | 0.75 |
| 21 | 320 | 8.47 | -2.85 |
| 22 | 320 | 6.18 | 0.81 |
| 23 | 500 | 1.84 | -0.50 |
| 24 | 280 | 7.02 | 0.47 |
| 25 | 470 | 4.00 | -0.93 |
| 26 | 270 | 2.13 | -0.71 |
| 27 | 200 | 2.38 | -1.58 |
| 28 | 170 | 3.25 | -2.43 |
| 29 | 100 | 5.42 | 0.56 |
| 30 | 400 | 7.71 | -0.13 |
| 31 | 400 | 6.73 | -2.87 |
| 32 | 400 | 4.67 | -2.14 |
| 33 | 620 | 2.87 | -0.22 |
| 34 | 400 | 6.24 | -0.01 |
| 35 | 3000 | 5.71 | -0.71 |
| 36 | 2710 | 2.50 | -0.14 |
| 37 | 1060 | 3.73 | -0.86 |
| 38 | 1050 | 8.15 | -0.76 |
| 39 | 1410 | 4.35 | 0.28 |
| 40 | 330 | 7.21 | 0.19 |
| 41 | 340 | 8.90 | -2.43 |
| 42 | 330 | 8.13 | 0.72 |
| 43 | 570 | 0.72 | -1.01 |
| 44 | 290 | 8.68 | 0.42 |
| 45 | 680 | 2.39 | -1.37 |
| 46 | 170 | 4.82 | -1.13 |
| 47 | 160 | 5.55 | -1.47 |
| 48 | 150 | 4.17 | 0.46 |
| 49 | 100 | 5.23 | 0.11 |
| 50 | 400 | 12.82 | -0.41 |
| 51 | 420 | 12.46 | -3.38 |
| 52 | 290 | 9.26 | 0.41 |
| 53 | 480 | 7.16 | -2.45 |
| 54 | 260 | 8.27 | 0.41 |
| 55 | 490 | 2.76 | -0.93 |
| 56 | 260 | 6.57 | -1.25 |
| 57 | 230 | 6.99 | -2.29 |
| 58 | 140 | 7.62 | -3.09 |
| 59 | 170 | 8.13 | -2.24 |
| 60 | 3070 | 6.92 | -2.65 |
| 61 | 3200 | 5.81 | -0.85 |
| 62 | 1070 | 11.31 | 0.44 |
| 63 | 1280 | 12.55 | -2.96 |
| 64 | 1380 | 11.62 | 0.28 |
| 65 | 170 | 8.67 | -2.15 |
| 66 | 660 | 3.86 | -1.12 |
| 67 | 150 | 7.10 | -1.30 |
| 68 | 210 | 14.11 | -0.31 |
| 69 | 100 | 7.49 | 0.33 |
| 70 | 170 | 5.18 | 0.53 |
| 71 | 280 | 7.52 | -2.93 |
| 72 | 340 | 1.45 | -0.85 |
| 73 | 660 | 3.14 | -1.60 |
| 74 | 150 | 5.26 | 0.16 |
| 75 | 130 | 3.87 | -1.88 |
| 76 | 130 | 7.45 | 0.55 |
| 77 | 140 | 2.08 | -1.38 |
| 78 | 580 | 3.68 | -0.90 |
| 79 | 80 | 3.92 | 0.24 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.36). **0 of 106 signals passed** clearly; 17 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Trend 30d (vol-scaled) | buy high, sell low | 0.9 | 1.7 | +90% |
| Regression slope 14d | buy high, sell low | 0.8 | 1.6 | +89% |
| Return 7d | buy high, sell low | 0.7 | 1.8 | +98% |
| Ichimoku cloud distance | buy high, sell low | 0.6 | 1.8 | +102% |
| Market dispersion | buy high, sell low | 2.0 | 0.3 | +20% |
| Hour sin | sell high, buy low | 2.1 | 0.3 | +16% |
| Hour cos | sell high, buy low | 2.1 | 0.3 | +16% |
| VIX level | buy high, sell low | 0.8 | 1.5 | +63% |
| Halving cycle cos | buy high, sell low | 0.4 | 1.5 | +92% |
| Distance from 7d mean | buy high, sell low | 0.3 | 1.5 | +81% |
| Donchian position | buy high, sell low | 0.4 | 1.3 | +71% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.0 | 0.3 | +14% |
| Elliott phase cos | buy high, sell low | 0.7 | 0.5 | +13% |
| Weekday cos | sell high, buy low | 0.6 | 0.6 | +38% |
| BTC implied vol (DVOL) | sell high, buy low | 1.0 | 0.0 | +1% |
| Wikipedia crypto attention | buy high, sell low | 0.3 | 0.5 | +29% |
| Long/short account ratio | buy high, sell low | 0.1 | 0.7 | +6% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.7 | 0.1 | +3% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 6.44 luck checks failed on average, 501 beat the null, 10 passed all, their 40 best by practice score made a median +0.7% on the test (55% positive), best val score 0.75; without: 1200 genomes, 5.7 luck checks failed on average, 683 beat the null, 68 passed all, their 40 best by practice score made a median -6.2% on the test (28% positive), best val score 0.81.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -1.6% median on the test, 418 beat the null; without the data -2.4% median on the test, 502 beat the null.
