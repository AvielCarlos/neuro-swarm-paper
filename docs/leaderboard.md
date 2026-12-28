# Overnight research leaderboard

History 2020-01-09 to 2026-10-29 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-29 to 2026-12-28** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.29.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -3.1% | -0.81 | 12.2% |
| Buy & hold, all 50 equal weight | -41.0% | -4.08 | 47.5% |
| Buy & hold, BTC | -39.3% | -4.10 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.47 | 2.28 | 2.66 | 0.48 | 11.6% | -4.9% | -1.34 | 11.4% | 81% | 0.12 | 46% |
| 2 | past best | neural | 2.90 | 3.06 | 2.74 | 0.87 | 13.1% | -6.5% | -1.56 | 17.4% | 85% | 0.17 | 49% |
| 3 | Core 1h 4 (crossbred) | neural | 2.61 | 2.98 | 2.23 | 0.84 | 11.8% | -5.2% | -1.32 | 13.6% | 78% | 0.23 | 48% |
| 4 | past best | neural | 2.70 | 2.72 | 2.67 | 0.73 | 14.3% | -5.2% | -1.24 | 12.7% | 80% | 0.17 | 48% |
| 5 | past best | neural | 2.10 | 2.62 | 1.57 | 0.68 | 10.5% | +0.4% | 0.24 | 8.4% | 81% | 0.13 | 42% |
| 6 | past best | neural | 2.82 | 3.01 | 2.63 | 0.86 | 14.3% | -0.3% | 0.05 | 9.4% | 83% | 0.12 | 49% |
| 7 | Core 1h 4 (crossbred) | neural | 2.34 | 2.09 | 2.58 | 0.37 | 14.8% | -8.5% | -2.11 | 15.6% | 76% | 0.20 | 48% |
| 8 | Core 1h twin 8 (bear) | neural | 2.30 | 2.47 | 2.13 | 0.59 | 11.6% | +13.1% | 3.31 | 5.5% | 78% | -0.06 | 49% |
| 9 | past best | neural | 2.15 | 2.63 | 1.67 | 0.68 | 11.3% | +5.2% | 1.66 | 7.1% | 85% | -0.02 | 47% |
| 10 | past best | neural | 2.81 | 2.99 | 2.63 | 0.85 | 11.1% | -7.8% | -1.95 | 15.1% | 80% | 0.12 | 49% |
| 11 | Core 1h 4 (crossbred) | neural | 2.58 | 2.93 | 2.23 | 0.82 | 12.8% | +2.9% | 0.89 | 9.9% | 85% | 0.06 | 48% |
| 12 | past best | neural | 2.26 | 2.18 | 2.35 | 0.42 | 11.9% | -7.6% | -2.08 | 16.5% | 76% | 0.20 | 45% |
| 13 | Core 1h 4 (crossbred) | neural | 2.49 | 2.69 | 2.29 | 0.71 | 12.1% | +3.3% | 0.96 | 7.5% | 83% | 0.06 | 48% |
| 14 | Core 1h 4 (crossbred) | neural | 2.61 | 2.65 | 2.56 | 0.70 | 10.8% | -5.9% | -1.28 | 14.6% | 81% | 0.22 | 48% |
| 15 | past best | neural | 2.87 | 3.07 | 2.68 | 0.87 | 12.7% | +3.9% | 1.13 | 9.6% | 85% | 0.05 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe -0.01, 50% positive. Correlation between validation score and test Sharpe: -0.29 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Distance from 7d mean | 1.00 |
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Daily pivot distance | 1.00 |
| Volatility regime | 1.00 |
| S&P 500 5d return | 1.00 |
| Long/short account ratio | 1.00 |
| Funding rate | 1.00 |
| VIX level | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +16.9% return, Sharpe 4.74, max drawdown 4.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +6.81·[Fear & Greed level] +1.88·[(Buying pressure 4h - VIX 5d change)] -1.59·[(News tone 24h - News tone shift (24h vs 7d))] +0.58·[BTC hash rate 14d change × Same-hour seasonality 60d] (every 7d) | 1.26 | 63% | +11.5% | 3.75 |
| 2 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 0.82 | 56% | +17.3% | 4.91 |
| 3 | +2.36·[min(News tone 24h, RSI)] +1.71·[XS rank 30d return] +1.86·[Moon phase sin (placebo) when BTC on-chain transactions 7d change > 0] +5.64·[Fear & Greed level] (every 7d) | 1.20 | 63% | +12.9% | 4.51 |
| 4 | -0.06·[min(Return 1d, BTC 1d move)] +1.08·[Fear & Greed level] +0.23·[max(Regression projection 14d->3d, Stablecoin supply 7d change)] -1.61·[VIX level] (every 7d) | 1.35 | 61% | +17.2% | 4.39 |
| 5 | -0.47·[min(Distance from 7d mean, Return 3d)] +1.33·[News tone 24h × Weekday sin] +2.65·[Fear & Greed level] +0.15·[(Return 3d - Elliott phase sin)] (every 7d) | 1.43 | 69% | +25.5% | 4.52 |
| 6 | -0.58·[BTC on-chain transactions 7d change × Correlation to BTC 7d] +2.04·[Fear & Greed level] -0.98·[S&P 500 20d return when Long/short account ratio > 0] -0.79·[MACD hist when Regression projection 3d->1d > 0] (every 7d) | 1.29 | 67% | +11.1% | 5.01 |
| 7 | -6.13·[News: Adoption & partnerships × Trend 30d (vol-scaled)] -0.08·[Elliott leg extension × VIX 5d change] +1.17·[max(Distance from 7d mean, Return 7d)] -0.06·[min(Permutation entropy 2d, Weekday cos)] (every 7d) | 0.54 | 48% | +12.7% | 4.03 |
| 8 | +0.72·[(Halving cycle cos - Funding rate)] -1.00·[min(Volume surprise, Return 1h)] +3.55·[Fear & Greed level] -0.90·[(BTC on-chain transactions 7d change - Return 7d)] (every 7d) | 1.24 | 65% | +18.3% | 4.46 |
| 9 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.42 | 69% | +3.5% | 0.97 |
| 10 | -9.81·[DI+ minus DI- × Weekday sin] -1.81·[max(Elliott leg vs prior same-dir, Correlation to BTC 7d)] -1.71·[max(Relative strength 7d, Elliott leg vs prior same-dir)] -0.47·[(News tone 24h - DI+ minus DI-)] (every 3d) | 0.94 | 59% | +0.7% | 0.44 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +2.1% return, Sharpe 1.86, max drawdown 2.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +7.29·Mean reversion -6.16·RSI reversion +4.27·Cascade fade +3.90·Trend-following -3.69·Hour-of-day seasonality (every 7d) | Past best | 0.82 | 52% | +7.7% | 3.75 |
| 2 | +3.92·Funding carry -2.66·Cascade fade +1.84·Grid +1.61·Moving-average trend -1.50·BTC lead-lag (every 7d) | Bot styles | 0.39 | 48% | +5.5% | 4.09 |
| 3 | +46.09·Funding carry +3.31·Mean reversion +2.63·Cascade fade +1.54·Breakout +1.38·Trend-following (every 1d) | Core 1h twin | 0.87 | 59% | +0.4% | 0.30 |
| 4 | +19.35·Funding carry -11.72·Cascade fade -5.38·Hour-of-day seasonality -1.95·Mean reversion +1.66·Short-term reversal (every 3d) | Bot styles | 0.43 | 57% | -3.2% | -2.00 |
| 5 | +54.47·Funding carry -1.24·Momentum rotation -1.12·Breakout +0.90·Pairs / relative value -0.84·RSI reversion (every 3d) | Past best | 0.76 | 57% | -0.3% | -0.29 |
| 6 | +47.05·Funding carry +1.96·Breakout +1.82·Mean reversion -1.40·DCA (buy the dip) +1.34·BTC lead-lag (every 1d) | Core 1h twin | 0.66 | 50% | +0.2% | 0.25 |
| 7 | +10.00·Funding carry +4.23·Moving-average trend -2.61·Grid -2.44·Short-term reversal +2.09·Mean reversion (every 1d) | Past best | 0.11 | 41% | +0.3% | 0.20 |
| 8 | +17.04·Funding carry -3.40·Cascade fade -2.46·Momentum rotation -2.22·Pairs / relative value -1.98·Moving-average trend (every 7d) | No mirror 4h | 0.85 | 46% | +1.6% | 1.86 |
| 9 | +45.90·Funding carry +1.14·Pairs / relative value +0.98·Short-term reversal -0.86·Cascade fade +0.63·Moving-average trend (every 7d) | 4h swing twin | 0.79 | 46% | +1.4% | 1.64 |
| 10 | +4.40·Momentum rotation +3.18·Funding carry +2.38·Trend-following -2.09·Grid -1.63·Hour-of-day seasonality (every 7d) | Core 1h | 0.12 | 41% | +9.3% | 4.74 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -3.6% | -3.3% | -7.6% | -3.1% |
| Core 1h twin (all 1h) | +3.6% | +4.2% | -1.0% | +4.6% |
| Core 1h triplet (all 1h) | +11.8% | +13.3% | +6.9% | +12.6% |
| Bot styles (all 1h) | -2.8% | -2.4% | -6.3% | -2.2% |
| 4h swing (all 4h) | +4.0% | +4.0% | -2.8% | +4.8% |
| 4h swing twin (all 4h) | -1.1% | -1.1% | -6.3% | -0.8% |
| Majors 1h (majors 1h) | -5.0% | -3.4% | -11.7% | -4.3% |
| Majors 4h (majors 4h) | -3.9% | -3.9% | -9.6% | -2.8% |
| Alts 1h (alts 1h) | -3.1% | -2.5% | -12.5% | -1.8% |
| Alts 4h (alts 4h) | -3.2% | -3.2% | -3.8% | -3.2% |
| Recent year 1h (all 1h recent) | +1.3% | +1.3% | -4.4% | +2.2% |
| Recent year 4h (all 4h recent) | +17.7% | +17.7% | +16.5% | +17.7% |
| Recent majors (majors 1h recent) | -9.0% | -9.0% | -14.5% | -8.2% |
| Recent alts (alts 1h recent) | +1.8% | +3.1% | -4.4% | +2.7% |
| No mirror 1h (all 1h) | -1.3% | -1.1% | -6.7% | -0.8% |
| No mirror 4h (all 4h) | +1.9% | +1.9% | -1.1% | +2.6% |

Species teams on the test window: neural -3.1%; formula +16.9%; style +2.1%.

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

3180 genomes scored this batch. 50 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1622 |
| val drawdown | big losses in practice | 1977 |
| exposure | barely trading | 235 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 849 |
| months won | one lucky month carrying the rest | 1784 |
| up and down markets | only winning in one market direction | 1170 |
| deflated Sharpe | best-of-many-tries luck | 3118 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1927 |
| both coin groups | edge on only a few coins | 986 |
| early and late | edge in only one stretch of time | 1457 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2680 |
| beats null | scores luck alone reaches on scrambled history | 2027 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.43 (Sharpe -0.09); Core 1h triplet reached val score -1.87 (Sharpe 0.18); 4h swing twin reached val score -2.30 (Sharpe 0.09); Majors 1h reached val score -1.64 (Sharpe 0.80). **The bar for real genomes: val score above -1.64.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.86 | 2.96 | 3.27 |
| formula | 2.74 | 2.51 | 0.37 |
| style | 2.71 | 0.79 | 0.13 |

## What works with what (ledger after 77 batch(es), older votes fade)

Worked best together: Permutation entropy 2d + Trade size surprise (-0.00); Autocorrelation 3d + Trade size surprise (-0.01); Coin news tone 7d + News: ETF & institutional (-0.01); Hour sin + Last 15 min push (-0.01); Kurtosis 7d + Margin longs vs shorts 7d change (-0.01); Coinbase premium shift + Fear & Greed 7d change (-0.02).

Did not work: Regression projection 3d->1d + Return 1h (-435.57); DeFi TVL 7d change + Fear & Greed level (-306.56); Funding carry vs market + Volatility of volatility (-257.95); Fear & Greed 7d change + Fear & Greed level (-248.08); Relative strength 7d + Return 1h (-248.01); Regression slope 3d + Return 4h (-184.92).

**Placebo check:** moon-phase inputs rank 6 and 84 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Variance ratio (Hurst proxy), Fibonacci level gap, BTC 1d move, Relative strength 7d, News: ETF & institutional, Kurtosis 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 220 | 5.49 | -0.33 |
| 1 | 230 | 8.71 | -2.82 |
| 2 | 230 | 8.27 | 0.36 |
| 3 | 350 | 2.26 | -1.67 |
| 4 | 190 | 6.36 | 0.56 |
| 5 | 620 | 2.71 | -1.52 |
| 6 | 150 | 3.32 | -1.36 |
| 7 | 140 | 2.52 | -2.00 |
| 8 | 140 | 7.58 | 0.48 |
| 9 | 90 | 7.52 | 0.19 |
| 10 | 590 | 2.13 | -1.68 |
| 11 | 780 | 3.72 | -1.51 |
| 12 | 350 | 7.93 | 0.08 |
| 13 | 370 | 5.53 | -1.93 |
| 14 | 260 | 3.29 | 0.37 |
| 15 | 620 | 3.29 | -1.74 |
| 16 | 610 | 2.87 | -1.99 |
| 17 | 610 | 3.84 | -1.21 |
| 18 | 960 | 1.14 | -1.28 |
| 19 | 190 | 6.04 | 0.43 |
| 20 | 160 | 6.01 | -0.15 |
| 21 | 230 | 8.18 | -2.76 |
| 22 | 140 | 7.02 | 0.15 |
| 23 | 280 | 5.27 | -1.91 |
| 24 | 150 | 6.15 | 0.29 |
| 25 | 630 | 2.82 | -1.53 |
| 26 | 390 | 1.68 | -1.66 |
| 27 | 260 | 3.92 | -2.00 |
| 28 | 270 | 4.34 | -2.30 |
| 29 | 190 | 4.32 | 0.32 |
| 30 | 400 | 6.98 | -0.72 |
| 31 | 400 | 6.81 | -2.67 |
| 32 | 400 | 1.82 | -0.98 |
| 33 | 620 | 8.92 | -1.10 |
| 34 | 400 | 4.06 | -0.32 |
| 35 | 2280 | 4.04 | -1.22 |
| 36 | 1780 | 1.32 | -0.74 |
| 37 | 880 | 5.76 | -1.12 |
| 38 | 740 | 8.67 | -0.56 |
| 39 | 770 | 5.37 | 0.05 |
| 40 | 230 | 10.22 | -1.04 |
| 41 | 250 | 7.48 | -2.93 |
| 42 | 230 | 8.38 | 0.01 |
| 43 | 390 | 4.73 | -1.25 |
| 44 | 210 | 7.16 | 0.16 |
| 45 | 680 | 2.23 | -1.36 |
| 46 | 170 | -0.36 | -1.89 |
| 47 | 160 | 5.63 | -1.93 |
| 48 | 160 | 8.61 | 0.10 |
| 49 | 100 | 7.89 | 0.20 |
| 50 | 230 | 13.85 | -0.61 |
| 51 | 280 | 15.42 | -3.00 |
| 52 | 180 | 10.67 | -0.13 |
| 53 | 320 | 6.16 | -2.36 |
| 54 | 170 | 9.03 | 0.38 |
| 55 | 580 | 6.43 | -1.86 |
| 56 | 310 | 6.41 | -2.77 |
| 57 | 260 | 9.50 | -3.00 |
| 58 | 150 | 4.63 | -2.43 |
| 59 | 200 | 7.88 | -2.75 |
| 60 | 740 | 6.86 | -2.29 |
| 61 | 2180 | 3.94 | -1.57 |
| 62 | 460 | 10.01 | 0.12 |
| 63 | 540 | 11.64 | -2.63 |
| 64 | 400 | 7.87 | 0.49 |
| 65 | 170 | 4.27 | -2.98 |
| 66 | 660 | 3.97 | -1.22 |
| 67 | 150 | 7.27 | -2.07 |
| 68 | 210 | 12.78 | -0.79 |
| 69 | 100 | 7.14 | 0.11 |
| 70 | 140 | 6.47 | -0.66 |
| 71 | 150 | 7.48 | -3.15 |
| 72 | 150 | 1.39 | -2.30 |
| 73 | 620 | 1.23 | -1.24 |
| 74 | 90 | 4.00 | -0.08 |
| 75 | 380 | 4.04 | -1.76 |
| 76 | 370 | 5.50 | 0.06 |
| 77 | 580 | 0.30 | -1.58 |
| 78 | 800 | 1.60 | -1.45 |
| 79 | 270 | 2.33 | 0.20 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.4). **0 of 106 signals passed** clearly; 13 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Long/short account ratio | sell high, buy low | 1.3 | 1.6 | +14% |
| Hour cos | buy high, sell low | 1.9 | 0.3 | +19% |
| Regression slope 14d | buy high, sell low | 0.4 | 1.7 | +94% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.9 | 1.3 | +68% |
| Market dispersion | buy high, sell low | 1.8 | 0.2 | +15% |
| Halving cycle cos | buy high, sell low | 0.7 | 1.4 | +91% |
| Return 1h | sell high, buy low | 0.5 | 1.1 | +58% |
| Return 7d | buy high, sell low | 0.1 | 1.4 | +81% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.1 | 0.5 | +27% |
| BTC 1h move | sell high, buy low | 0.7 | 0.6 | +39% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 1.1 | +60% |
| Elliott phase cos | buy high, sell low | 0.6 | 0.5 | +12% |
| Wikipedia crypto attention | buy high, sell low | 0.4 | 0.5 | +34% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.39 luck checks failed on average, 269 beat the null, 14 passed all, their 40 best by practice score made a median -5.6% on the test (28% positive), best val score 0.36; without: 1200 genomes, 7.39 luck checks failed on average, 222 beat the null, 0 passed all, their 40 best by practice score made a median -2.5% on the test (42% positive), best val score 0.48.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -3.5% median on the test, 204 beat the null; without the data -2.5% median on the test, 230 beat the null.
