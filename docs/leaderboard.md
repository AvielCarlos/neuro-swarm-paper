# Overnight research leaderboard

History 2020-01-09 to 2026-10-29 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-29 to 2026-12-28** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.30.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -1.9% | -0.54 | 8.3% |
| Buy & hold, all 50 equal weight | -40.5% | -4.02 | 47.5% |
| Buy & hold, BTC | -39.6% | -4.16 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4h swing twin 29 (crossbred) | neural | 2.55 | 2.93 | 2.17 | 0.82 | 10.2% | +0.2% | 0.16 | 6.2% | 81% | 0.05 | 44% |
| 2 | past best | neural | 2.63 | 2.90 | 2.37 | 0.81 | 12.4% | -1.5% | -0.33 | 10.8% | 85% | 0.12 | 48% |
| 3 | 4h swing twin 29 (crossbred) | neural | 2.67 | 2.68 | 2.67 | 0.71 | 13.3% | -7.0% | -1.75 | 14.3% | 81% | 0.22 | 47% |
| 4 | past best | neural | 2.75 | 3.18 | 2.32 | 0.91 | 11.0% | -0.0% | 0.10 | 9.4% | 87% | 0.11 | 48% |
| 5 | Core 1h twin 9 (crossbred) | neural | 2.75 | 2.85 | 2.65 | 0.79 | 8.6% | -2.3% | -0.87 | 7.2% | 78% | 0.09 | 33% |
| 6 | Recent year 4h 59 (crossbred) | neural | 2.51 | 2.54 | 2.49 | 0.63 | 11.6% | +2.8% | 0.90 | 10.0% | 78% | 0.08 | 46% |
| 7 | past best | neural | 2.66 | 2.62 | 2.69 | 0.68 | 12.5% | -4.6% | -1.30 | 11.2% | 83% | 0.14 | 49% |
| 8 | past best | neural | 2.66 | 2.89 | 2.43 | 0.81 | 11.6% | -6.0% | -1.44 | 12.9% | 87% | 0.17 | 48% |
| 9 | past best | neural | 2.51 | 2.79 | 2.23 | 0.76 | 11.2% | -14.4% | -3.56 | 20.0% | 85% | 0.22 | 47% |
| 10 | Alts 4h 48 (bear) | neural | 2.74 | 2.91 | 2.57 | 0.82 | 11.6% | -3.7% | -0.83 | 11.7% | 87% | 0.15 | 49% |
| 11 | past best | neural | 2.79 | 2.79 | 2.78 | 0.76 | 10.5% | -3.2% | -0.76 | 10.0% | 80% | 0.16 | 47% |
| 12 | past best | neural | 2.79 | 3.02 | 2.56 | 0.85 | 11.5% | -10.4% | -2.71 | 17.4% | 85% | 0.20 | 49% |
| 13 | past best | neural | 2.59 | 3.01 | 2.16 | 0.85 | 11.5% | -5.8% | -1.83 | 11.0% | 89% | 0.15 | 46% |
| 14 | 4h swing twin 29 (crossbred) | neural | 2.71 | 2.75 | 2.66 | 0.75 | 11.2% | -2.8% | -0.72 | 9.9% | 81% | 0.13 | 46% |
| 15 | past best | neural | 3.06 | 2.91 | 3.21 | 0.82 | 12.1% | -0.4% | -0.01 | 7.0% | 81% | 0.09 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe -0.48, 42% positive. Correlation between validation score and test Sharpe: -0.37 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| Distance from 7d mean | 1.00 |
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Long/short account ratio | 1.00 |
| S&P 500 5d return | 1.00 |
| VIX level | 1.00 |
| XS rank 1d return | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +10.0% return, Sharpe 4.38, max drawdown 3.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +6.81·[Fear & Greed level] +1.88·[(Buying pressure 4h - VIX 5d change)] -1.59·[(News tone 24h - News tone shift (24h vs 7d))] +0.58·[BTC hash rate 14d change × Same-hour seasonality 60d] (every 7d) | 1.40 | 70% | +12.7% | 4.17 |
| 2 | +1.95·[S&P 500 20d return] +4.86·[Fear & Greed level] -18.87·[Return 7d when Volatility of volatility > 0] -0.34·[min(Autocorrelation 3d, Return 1h)] (every 7d) | 1.24 | 61% | +0.1% | 0.15 |
| 3 | +0.72·[(Halving cycle cos - Funding rate)] -1.00·[min(Volume surprise, Return 1h)] +3.55·[Fear & Greed level] -0.90·[(BTC on-chain transactions 7d change - Return 7d)] (every 7d) | 1.38 | 70% | +18.9% | 4.60 |
| 4 | -0.71·[(Funding rate - Nasdaq 5d return)] +2.20·[Volatility regime × Buying pressure 4h] -0.25·[min(BTC implied vol (DVOL), News: Regulation)] +2.35·[BTC on-chain transactions 7d change] (every 7d) | 0.89 | 57% | +7.5% | 2.76 |
| 5 | -6.13·[News: Adoption & partnerships × Trend 30d (vol-scaled)] -0.08·[Elliott leg extension × VIX 5d change] +1.17·[max(Distance from 7d mean, Return 7d)] -0.06·[min(Permutation entropy 2d, Weekday cos)] (every 7d) | 0.60 | 50% | +8.6% | 2.89 |
| 6 | -0.06·[min(Return 1d, BTC 1d move)] +1.08·[Fear & Greed level] +0.23·[max(Regression projection 14d->3d, Stablecoin supply 7d change)] -1.61·[VIX level] (every 7d) | 1.49 | 67% | +17.7% | 4.86 |
| 7 | +2.14·[News tone 24h] -4.15·[max(Variance ratio (Hurst proxy), Coin Wikipedia attention)] +1.36·[Ichimoku cloud distance] +1.49·[min(Elliott phase sin, VIX 5d change)] (every 7d) | 0.95 | 61% | +8.1% | 3.13 |
| 8 | +1.68·[max(Skewness 7d, Trade size surprise)] -1.23·[Funding 7d avg] +3.23·[Fear & Greed level] +0.63·[(Lag gap vs BTC 4h - Elliott leg extension)] (every 7d) | 1.22 | 67% | +26.9% | 4.52 |
| 9 | +2.36·[min(News tone 24h, RSI)] +1.71·[XS rank 30d return] +1.86·[Moon phase sin (placebo) when BTC on-chain transactions 7d change > 0] +5.64·[Fear & Greed level] (every 7d) | 1.16 | 63% | +13.8% | 4.70 |
| 10 | -0.47·[min(Distance from 7d mean, Return 3d)] +1.33·[News tone 24h × Weekday sin] +2.65·[Fear & Greed level] +0.15·[(Return 3d - Elliott phase sin)] (every 7d) | 1.41 | 70% | +25.2% | 4.66 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +4.5% return, Sharpe 1.37, max drawdown 10.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +13.17·Hour-of-day seasonality +11.48·Trend-following -9.45·RSI reversion +7.07·Funding carry -4.12·Short-term reversal (every 3d) | Majors 4h | 1.08 | 65% | +0.6% | 0.28 |
| 2 | -11.18·RSI reversion +11.01·Trend-following +10.95·Hour-of-day seasonality +8.10·Funding carry -4.08·DCA (buy the dip) (every 3d) | Majors 4h | 0.97 | 69% | +4.1% | 1.33 |
| 3 | +3.80·Funding carry +3.23·Hour-of-day seasonality +2.71·Trend-following -2.49·RSI reversion -2.32·Short-term reversal (every 3d) | Majors 1h | 0.97 | 57% | +11.8% | 2.64 |
| 4 | +4.18·Funding carry -2.71·Grid -2.25·RSI reversion +2.14·Trend-following +2.12·Momentum rotation (every 3d) | Majors 1h | 0.55 | 46% | +5.2% | 1.22 |
| 5 | +13.12·Hour-of-day seasonality +9.35·Trend-following -8.91·RSI reversion +5.92·Cascade fade +5.19·Moving-average trend (every 3d) | Majors 4h | 0.79 | 46% | -0.0% | 0.07 |
| 6 | +15.52·Funding carry +5.14·Trend-following +5.04·Hour-of-day seasonality +2.66·BTC lead-lag -2.66·Cascade fade (every 3d) | Majors 4h | 0.73 | 65% | +2.3% | 0.66 |
| 7 | +7.11·Hour-of-day seasonality +6.66·Trend-following -4.93·RSI reversion +4.17·Moving-average trend +4.07·Funding carry (every 3d) | Majors 4h | 0.97 | 67% | +0.6% | 0.28 |
| 8 | +3.71·Moving-average trend +2.99·Hour-of-day seasonality +2.92·Trend-following +2.55·Mean reversion -1.67·RSI reversion (every 3d) | Majors 1h | 0.95 | 57% | +3.7% | 1.51 |
| 9 | +9.37·Hour-of-day seasonality -7.40·RSI reversion +6.89·Trend-following +3.86·Moving-average trend +2.77·Funding carry (every 3d) | Majors 4h | 1.06 | 74% | -0.7% | -0.26 |
| 10 | +6.57·Funding carry +5.24·Trend-following +4.09·Hour-of-day seasonality -2.85·Short-term reversal -2.83·RSI reversion (every 3d) | Majors 1h | 0.72 | 48% | +4.4% | 1.66 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -2.8% | -2.8% | -11.5% | -1.8% |
| Core 1h twin (all 1h) | -5.9% | -5.5% | -5.5% | -5.7% |
| Core 1h triplet (all 1h) | -2.2% | -2.2% | -7.1% | -1.3% |
| Bot styles (all 1h) | -6.7% | -6.8% | -9.8% | -6.0% |
| 4h swing (all 4h) | -8.8% | -8.8% | -10.6% | -8.7% |
| 4h swing twin (all 4h) | -3.2% | -3.2% | -6.1% | -2.7% |
| Majors 1h (majors 1h) | -2.5% | -2.2% | -8.4% | -1.9% |
| Majors 4h (majors 4h) | -8.4% | -8.4% | -10.9% | -8.1% |
| Alts 1h (alts 1h) | +2.7% | +3.4% | -3.0% | +3.4% |
| Alts 4h (alts 4h) | +1.1% | +1.1% | -1.8% | +1.5% |
| Recent year 1h (all 1h recent) | -0.2% | -0.2% | -7.9% | +0.3% |
| Recent year 4h (all 4h recent) | -1.9% | -1.9% | -7.4% | -1.3% |
| Recent majors (majors 1h recent) | -10.2% | -9.8% | -17.0% | -9.4% |
| Recent alts (alts 1h recent) | -13.7% | -13.7% | -16.3% | -13.1% |
| No mirror 1h (all 1h) | +5.0% | +5.0% | -3.3% | +5.7% |
| No mirror 4h (all 4h) | -7.5% | -7.5% | -9.8% | -7.2% |

Species teams on the test window: neural -1.9%; formula +10.0%; style +4.5%.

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

3180 genomes scored this batch. 82 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1420 |
| val drawdown | big losses in practice | 2041 |
| exposure | barely trading | 179 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 708 |
| months won | one lucky month carrying the rest | 1707 |
| up and down markets | only winning in one market direction | 916 |
| deflated Sharpe | best-of-many-tries luck | 3085 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1819 |
| both coin groups | edge on only a few coins | 859 |
| early and late | edge in only one stretch of time | 1346 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2518 |
| beats null | scores luck alone reaches on scrambled history | 2141 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.39 (Sharpe 0.47); Core 1h triplet reached val score -1.82 (Sharpe -0.01); 4h swing twin reached val score -1.82 (Sharpe 0.48); Majors 1h reached val score -0.96 (Sharpe 0.94). **The bar for real genomes: val score above -0.96.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.39 | 4.16 | 2.98 |
| formula | 3.27 | 2.52 | 0.69 |
| style | 3.39 | 0.69 | 0.06 |

## What works with what (ledger after 79 batch(es), older votes fade)

Worked best together: Permutation entropy 2d + Trade size surprise (-0.00); Autocorrelation 3d + Trade size surprise (-0.00); Coin news tone 7d + News: ETF & institutional (-0.00); Hour sin + Last 15 min push (-0.01); Kurtosis 7d + Margin longs vs shorts 7d change (-0.01); Coinbase premium shift + Fear & Greed 7d change (-0.01).

Did not work: Regression projection 3d->1d + Return 1h (-322.55); DeFi TVL 7d change + Fear & Greed level (-283.40); Funding carry vs market + Volatility of volatility (-207.33); Fear & Greed 7d change + Fear & Greed level (-187.74); BTC 1d move + Volatility of volatility (-183.40); Relative strength 7d + Return 1h (-179.19).

**Placebo check:** moon-phase inputs rank 8 and 89 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: BTC on-chain transactions 7d change, BTC 1d move, Regression projection 3d->1d, News: ETF & institutional, Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 3.26 | 0.05 |
| 1 | 130 | 6.33 | -3.33 |
| 2 | 120 | 4.99 | 0.27 |
| 3 | 130 | 0.50 | -1.51 |
| 4 | 90 | 4.93 | -0.05 |
| 5 | 610 | 2.54 | -1.74 |
| 6 | 150 | 3.98 | -1.41 |
| 7 | 140 | 3.88 | -1.56 |
| 8 | 140 | 4.13 | -0.06 |
| 9 | 90 | 7.35 | 0.68 |
| 10 | 580 | 5.06 | -1.65 |
| 11 | 770 | 1.32 | -1.58 |
| 12 | 360 | 7.38 | 0.20 |
| 13 | 370 | 3.11 | -1.82 |
| 14 | 270 | 2.69 | 0.43 |
| 15 | 610 | 2.27 | -1.25 |
| 16 | 610 | 6.92 | -1.67 |
| 17 | 610 | 6.18 | -1.15 |
| 18 | 950 | 3.79 | -1.78 |
| 19 | 190 | 5.33 | 0.47 |
| 20 | 220 | 8.46 | -0.61 |
| 21 | 230 | 6.46 | -2.94 |
| 22 | 230 | 8.17 | 0.02 |
| 23 | 350 | 0.50 | -0.99 |
| 24 | 200 | 5.53 | 0.35 |
| 25 | 620 | 4.45 | -1.49 |
| 26 | 150 | 1.25 | -1.87 |
| 27 | 140 | 5.76 | -2.04 |
| 28 | 140 | 3.48 | -1.82 |
| 29 | 90 | 5.81 | 0.74 |
| 30 | 820 | 8.86 | -0.28 |
| 31 | 860 | 6.69 | -2.76 |
| 32 | 880 | 6.72 | -1.56 |
| 33 | 2240 | 0.86 | -0.57 |
| 34 | 1330 | 5.89 | -0.09 |
| 35 | 1820 | 3.53 | -1.41 |
| 36 | 1350 | 2.82 | -0.40 |
| 37 | 650 | 3.91 | -1.62 |
| 38 | 560 | 9.88 | -1.56 |
| 39 | 580 | 4.09 | -0.01 |
| 40 | 240 | 8.75 | 0.01 |
| 41 | 250 | 8.24 | -2.54 |
| 42 | 240 | 7.17 | 0.16 |
| 43 | 390 | 4.22 | -0.85 |
| 44 | 210 | 8.21 | 0.50 |
| 45 | 560 | 3.14 | -1.38 |
| 46 | 290 | 3.52 | -0.99 |
| 47 | 250 | 4.83 | -1.54 |
| 48 | 160 | 5.25 | 0.49 |
| 49 | 130 | 3.59 | 0.34 |
| 50 | 170 | 14.21 | -0.37 |
| 51 | 270 | 11.84 | -2.98 |
| 52 | 110 | 7.36 | 0.48 |
| 53 | 250 | 6.86 | -2.49 |
| 54 | 120 | 10.54 | 0.41 |
| 55 | 790 | 4.10 | -1.40 |
| 56 | 610 | 7.56 | -2.37 |
| 57 | 390 | 7.10 | -2.39 |
| 58 | 380 | 5.83 | -2.50 |
| 59 | 280 | 9.21 | 0.68 |
| 60 | 1970 | 9.61 | -1.71 |
| 61 | 2760 | 2.73 | -1.17 |
| 62 | 830 | 9.06 | -0.73 |
| 63 | 1260 | 11.96 | -3.03 |
| 64 | 870 | 10.60 | -0.44 |
| 65 | 390 | 7.13 | -2.04 |
| 66 | 720 | 6.10 | -1.57 |
| 67 | 340 | 8.66 | -2.60 |
| 68 | 290 | 14.35 | -0.63 |
| 69 | 180 | 7.65 | 0.42 |
| 70 | 200 | 7.98 | -0.11 |
| 71 | 290 | 5.82 | -3.17 |
| 72 | 370 | 1.63 | -1.28 |
| 73 | 680 | 4.08 | -1.31 |
| 74 | 170 | 7.27 | 0.16 |
| 75 | 370 | 3.65 | -1.96 |
| 76 | 370 | 7.05 | 0.12 |
| 77 | 600 | 1.28 | -1.08 |
| 78 | 790 | 3.09 | -1.58 |
| 79 | 270 | 3.94 | 0.28 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.29). **0 of 106 signals passed** clearly; 18 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| 10y yield 5d change | sell high, buy low | 2.8 | 0.1 | +7% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.9 | 1.6 | +88% |
| Regression slope 14d | buy high, sell low | 0.5 | 1.8 | +102% |
| Hour sin | buy high, sell low | 2.0 | 0.2 | +15% |
| Hour cos | buy high, sell low | 2.0 | 0.2 | +15% |
| Halving cycle cos | buy high, sell low | 0.5 | 1.6 | +104% |
| Return 7d | buy high, sell low | 0.4 | 1.7 | +95% |
| Ichimoku cloud distance | buy high, sell low | 0.7 | 1.3 | +72% |
| Market dispersion | buy high, sell low | 1.7 | 0.1 | +5% |
| VIX level | buy high, sell low | 0.3 | 1.3 | +67% |
| Distance from 7d mean | buy high, sell low | 0.8 | 0.7 | +40% |
| Elliott phase cos | buy high, sell low | 0.7 | 0.7 | +19% |
| Wikipedia crypto attention | buy high, sell low | 0.6 | 0.7 | +47% |
| Donchian position | buy high, sell low | 0.5 | 0.8 | +43% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.7 | 0.5 | +31% |
| Return 3d | buy high, sell low | 0.5 | 0.6 | +33% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.6 | 0.1 | +2% |
| Weekday cos | sell high, buy low | 0.1 | 0.5 | +31% |
| XS rank 30d return | buy high, sell low | 0.5 | 0.0 | +0% |
| XS rank 30d return | buy high, sell low vs other coins | 0.5 | 0.0 | +0% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 6.91 luck checks failed on average, 239 beat the null, 15 passed all, their 40 best by practice score made a median -3.5% on the test (30% positive), best val score 0.48; without: 1200 genomes, 7.25 luck checks failed on average, 152 beat the null, 1 passed all, their 40 best by practice score made a median -2.6% on the test (38% positive), best val score 0.59.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -3.6% median on the test, 190 beat the null; without the data -1.6% median on the test, 198 beat the null.
