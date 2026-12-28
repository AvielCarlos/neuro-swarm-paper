# Overnight research leaderboard

History 2020-01-09 to 2026-10-29 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-29 to 2026-12-28** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.29.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -2.0% | -0.58 | 8.2% |
| Buy & hold, all 50 equal weight | -41.0% | -4.10 | 47.5% |
| Buy & hold, BTC | -39.7% | -4.17 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.70 | 2.96 | 2.43 | 0.84 | 10.9% | +1.2% | 0.44 | 10.4% | 76% | 0.07 | 46% |
| 2 | Recent majors 64 (crossbred) | neural | 3.01 | 3.23 | 2.79 | 0.92 | 13.4% | +1.8% | 0.58 | 10.1% | 83% | 0.10 | 46% |
| 3 | Recent year 1h 54 (crossbred) | neural | 3.01 | 3.45 | 2.57 | 0.96 | 11.4% | -2.4% | -0.60 | 7.9% | 89% | 0.14 | 47% |
| 4 | past best | neural | 2.39 | 2.75 | 2.02 | 0.75 | 14.5% | -3.8% | -0.88 | 13.6% | 69% | 0.26 | 48% |
| 5 | past best | neural | 2.42 | 2.50 | 2.35 | 0.61 | 10.8% | -12.1% | -3.26 | 17.0% | 80% | 0.23 | 48% |
| 6 | past best | neural | 2.91 | 3.19 | 2.63 | 0.90 | 10.6% | -9.8% | -2.56 | 17.4% | 85% | 0.19 | 49% |
| 7 | 4h swing twin 29 (crossbred) | neural | 2.51 | 2.91 | 2.11 | 0.81 | 12.1% | -2.2% | -0.47 | 11.8% | 81% | 0.11 | 49% |
| 8 | Core 1h twin 9 (crossbred) | neural | 2.50 | 2.68 | 2.32 | 0.71 | 10.9% | -7.7% | -2.04 | 13.2% | 80% | 0.22 | 48% |
| 9 | past best | neural | 2.47 | 2.93 | 2.00 | 0.82 | 12.0% | +3.6% | 1.14 | 7.7% | 83% | 0.10 | 48% |
| 10 | Core 1h twin 9 (crossbred) | neural | 2.45 | 2.68 | 2.22 | 0.71 | 10.8% | -1.8% | -0.35 | 11.8% | 80% | 0.07 | 49% |
| 11 | past best | neural | 2.37 | 2.51 | 2.24 | 0.62 | 11.1% | -7.9% | -1.80 | 14.5% | 80% | 0.23 | 48% |
| 12 | Alts 4h 49 (crossbred) | neural | 2.26 | 2.32 | 2.20 | 0.51 | 8.5% | -0.5% | -0.06 | 7.7% | 76% | 0.10 | 42% |
| 13 | No mirror 1h 74 (crossbred) | neural | 2.43 | 2.83 | 2.04 | 0.79 | 11.9% | -9.5% | -2.66 | 13.8% | 76% | 0.19 | 46% |
| 14 | past best | neural | 2.68 | 2.53 | 2.83 | 0.63 | 11.7% | -11.4% | -2.76 | 17.3% | 80% | 0.25 | 48% |
| 15 | past best | neural | 2.27 | 2.64 | 1.89 | 0.69 | 11.6% | -14.4% | -3.33 | 18.7% | 80% | 0.31 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe -0.25, 46% positive. Correlation between validation score and test Sharpe: -0.36 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Volatility regime | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +11.0% return, Sharpe 4.16, max drawdown 4.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +6.81·[Fear & Greed level] +1.88·[(Buying pressure 4h - VIX 5d change)] -1.59·[(News tone 24h - News tone shift (24h vs 7d))] +0.58·[BTC hash rate 14d change × Same-hour seasonality 60d] (every 7d) | 1.36 | 69% | +13.6% | 4.56 |
| 2 | +1.95·[S&P 500 20d return] +4.86·[Fear & Greed level] -18.87·[Return 7d when Volatility of volatility > 0] -0.34·[min(Autocorrelation 3d, Return 1h)] (every 7d) | 1.28 | 57% | +3.9% | 0.95 |
| 3 | -0.06·[min(Return 1d, BTC 1d move)] +1.08·[Fear & Greed level] +0.23·[max(Regression projection 14d->3d, Stablecoin supply 7d change)] -1.61·[VIX level] (every 7d) | 1.48 | 67% | +18.0% | 4.94 |
| 4 | +0.72·[(Halving cycle cos - Funding rate)] -1.00·[min(Volume surprise, Return 1h)] +3.55·[Fear & Greed level] -0.90·[(BTC on-chain transactions 7d change - Return 7d)] (every 7d) | 1.31 | 70% | +19.1% | 4.68 |
| 5 | +0.69·[(DI+ minus DI- - Quarter-hour buying pressure 4h)] -5.53·[Stablecoin supply 7d change × News: Fed & macro] +0.06·[Open interest 1d change when Implied minus realised vol > 0] +0.69·[Coinbase premium shift when BTC hash rate 14d change > 0] (every 7d) | 0.95 | 57% | -0.3% | -0.00 |
| 6 | -1.19·[max(S&P 500 5d return, Relative strength 7d)] +3.16·[Weekday cos × Regression projection 3d->1d] +1.26·[BTC hash rate 14d change when Distance from 7d mean > 0] +1.74·[max(Spot ETF net flows 5d, Donchian position)] (every 7d) | 1.00 | 63% | -0.2% | 0.03 |
| 7 | +1.68·[max(Skewness 7d, Trade size surprise)] -1.23·[Funding 7d avg] +3.23·[Fear & Greed level] +0.63·[(Lag gap vs BTC 4h - Elliott leg extension)] (every 7d) | 1.14 | 63% | +25.9% | 4.44 |
| 8 | -0.47·[min(Distance from 7d mean, Return 3d)] +1.33·[News tone 24h × Weekday sin] +2.65·[Fear & Greed level] +0.15·[(Return 3d - Elliott phase sin)] (every 7d) | 1.36 | 72% | +26.0% | 4.90 |
| 9 | +0.53·[Halving cycle sin] +0.16·[(Relative strength 1d - XS rank 1d return)] +1.61·[Fear & Greed level] +2.53·[Headline volume 24h × Buying pressure 4h] (every 7d) | 1.13 | 57% | +17.4% | 4.96 |
| 10 | +2.36·[min(News tone 24h, RSI)] +1.71·[XS rank 30d return] +1.86·[Moon phase sin (placebo) when BTC on-chain transactions 7d change > 0] +5.64·[Fear & Greed level] (every 7d) | 1.07 | 59% | +13.9% | 4.58 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +15.8% return, Sharpe 4.89, max drawdown 3.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.66·Trend-following +2.87·Pairs / relative value +2.26·Momentum rotation -1.98·Grid -1.60·Moving-average trend (every 7d) | Alts 4h | 0.93 | 52% | +14.3% | 4.96 |
| 2 | +7.05·Trend-following +2.73·Moving-average trend -1.86·Mean reversion -1.73·DCA (buy the dip) +1.16·Cascade fade (every 3d) | Past best | 0.78 | 56% | +15.8% | 4.32 |
| 3 | +8.85·Trend-following +2.76·Mean reversion +1.78·RSI reversion +1.14·Short-term reversal +0.76·Hour-of-day seasonality (every 7d) | Core 1h | 0.71 | 52% | +14.5% | 5.22 |
| 4 | -2.11·Cascade fade +2.04·Trend-following +1.40·Mean reversion +1.05·RSI reversion -0.93·Pairs / relative value (every 7d) | Alts 1h | 0.69 | 59% | +18.5% | 5.29 |
| 5 | +4.53·Trend-following -2.70·Funding carry +2.23·Grid +2.00·Moving-average trend +1.36·Mean reversion (every 7d) | Core 1h twin | 0.75 | 48% | +15.8% | 4.53 |
| 6 | +4.14·Trend-following +3.83·RSI reversion +2.67·BTC lead-lag +1.72·Moving-average trend -1.46·Breakout (every 3d) | Alts 4h | 0.47 | 54% | +18.4% | 4.36 |
| 7 | +2.19·Trend-following +2.03·Breakout +1.66·Mean reversion -1.65·Cascade fade -0.60·DCA (buy the dip) (every 3d) | Bot styles | 0.64 | 56% | +22.4% | 3.81 |
| 8 | +7.16·Trend-following +2.25·Breakout -1.88·Hour-of-day seasonality +1.36·Funding carry -1.28·DCA (buy the dip) (every 7d) | Core 1h | 0.86 | 52% | +25.3% | 4.70 |
| 9 | +6.83·Trend-following +3.33·Mean reversion +3.31·Short-term reversal +1.59·Pairs / relative value -1.02·DCA (buy the dip) (every 7d) | Core 1h | 0.71 | 56% | +26.5% | 5.15 |
| 10 | +3.24·Trend-following +2.09·Momentum rotation +1.49·RSI reversion -1.33·Grid +1.10·Moving-average trend (every 7d) | Bot styles | 0.74 | 46% | +13.6% | 5.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +4.6% | +5.0% | +0.7% | +5.3% |
| Core 1h twin (all 1h) | -5.5% | -4.3% | -14.5% | -4.3% |
| Core 1h triplet (all 1h) | -0.6% | -0.7% | -4.1% | -0.1% |
| Bot styles (all 1h) | -2.1% | -2.1% | -10.4% | -0.7% |
| 4h swing (all 4h) | -4.7% | -4.7% | -7.7% | -4.6% |
| 4h swing twin (all 4h) | -1.4% | -1.4% | -8.0% | -0.5% |
| Majors 1h (majors 1h) | +7.5% | +7.8% | +1.9% | +8.4% |
| Majors 4h (majors 4h) | -4.4% | -4.4% | -5.3% | -4.3% |
| Alts 1h (alts 1h) | -8.7% | -8.7% | -9.3% | -8.6% |
| Alts 4h (alts 4h) | +0.4% | +0.4% | -8.1% | +1.5% |
| Recent year 1h (all 1h recent) | -5.5% | -5.5% | -11.1% | -4.9% |
| Recent year 4h (all 4h recent) | -3.8% | -3.8% | -9.5% | -3.2% |
| Recent majors (majors 1h recent) | -3.5% | -3.2% | -8.5% | -3.2% |
| Recent alts (alts 1h recent) | -2.9% | -2.9% | -5.9% | -2.8% |
| No mirror 1h (all 1h) | -11.8% | -11.9% | -16.3% | -10.9% |
| No mirror 4h (all 4h) | +1.3% | +1.3% | -6.4% | +2.2% |

Species teams on the test window: neural -2.0%; formula +11.0%; style +15.8%.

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

3180 genomes scored this batch. 140 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1376 |
| val drawdown | big losses in practice | 1975 |
| exposure | barely trading | 198 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 818 |
| months won | one lucky month carrying the rest | 1740 |
| up and down markets | only winning in one market direction | 806 |
| deflated Sharpe | best-of-many-tries luck | 2993 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1801 |
| both coin groups | edge on only a few coins | 805 |
| early and late | edge in only one stretch of time | 1292 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2374 |
| beats null | scores luck alone reaches on scrambled history | 2033 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.41 (Sharpe 0.61); Core 1h triplet reached val score -1.71 (Sharpe 0.45); 4h swing twin reached val score -2.03 (Sharpe -0.26); Majors 1h reached val score -1.01 (Sharpe 0.76). **The bar for real genomes: val score above -1.01.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.99 | 3.77 | 3.49 |
| formula | 2.94 | 2.10 | 0.86 |
| style | 3.33 | 1.36 | -0.60 |

## What works with what (ledger after 80 batch(es), older votes fade)

Worked best together: Permutation entropy 2d + Trade size surprise (-0.00); Autocorrelation 3d + Trade size surprise (-0.00); Coin news tone 7d + News: ETF & institutional (-0.00); Kurtosis 7d + Margin longs vs shorts 7d change (-0.01); Coinbase premium shift + Fear & Greed 7d change (-0.01); Binance volume surprise + Elliott phase cos (-0.01).

Did not work: Return 1d + Return 1h (-278.71); Regression projection 3d->1d + Return 1h (-274.16); DeFi TVL 7d change + Fear & Greed level (-268.85); BTC 1d move + Trend 30d (vol-scaled) (-198.24); Return 1h + VIX 5d change (-190.37); BTC 1d move + Volatility of volatility (-176.51).

**Placebo check:** moon-phase inputs rank 6 and 84 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Fibonacci level gap, Variance ratio (Hurst proxy), News: ETF & institutional, Regression projection 3d->1d, Relative strength 7d, BTC 1d move.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 160 | 7.76 | 0.18 |
| 1 | 250 | 8.53 | -2.94 |
| 2 | 160 | 7.45 | 0.34 |
| 3 | 310 | 0.72 | -1.21 |
| 4 | 150 | 5.71 | 0.37 |
| 5 | 460 | 3.40 | -1.68 |
| 6 | 270 | 3.00 | -1.25 |
| 7 | 200 | 3.91 | -1.55 |
| 8 | 130 | 8.44 | 0.30 |
| 9 | 110 | 4.19 | 0.66 |
| 10 | 290 | 3.41 | -1.44 |
| 11 | 500 | 3.62 | -1.71 |
| 12 | 140 | 8.56 | -0.08 |
| 13 | 240 | 3.24 | -1.88 |
| 14 | 100 | 4.84 | 0.37 |
| 15 | 200 | 0.68 | -1.27 |
| 16 | 200 | 3.79 | -1.78 |
| 17 | 200 | 1.08 | -1.85 |
| 18 | 830 | 6.65 | -1.27 |
| 19 | 90 | 3.12 | 0.47 |
| 20 | 310 | 7.71 | 0.11 |
| 21 | 320 | 7.82 | -2.83 |
| 22 | 320 | 8.78 | 0.10 |
| 23 | 510 | 3.11 | -1.62 |
| 24 | 280 | 6.44 | 0.46 |
| 25 | 680 | 2.59 | -1.33 |
| 26 | 340 | 4.81 | -1.48 |
| 27 | 290 | 2.89 | -1.59 |
| 28 | 210 | 2.68 | -2.31 |
| 29 | 140 | 4.94 | 0.68 |
| 30 | 490 | 8.74 | -0.46 |
| 31 | 560 | 3.71 | -3.02 |
| 32 | 560 | 1.21 | -1.24 |
| 33 | 1160 | 7.70 | -0.93 |
| 34 | 610 | 5.89 | -0.02 |
| 35 | 3200 | 2.96 | -1.18 |
| 36 | 3010 | 0.01 | -0.89 |
| 37 | 1150 | 3.11 | -1.53 |
| 38 | 1150 | 8.71 | -0.30 |
| 39 | 1510 | 6.02 | 0.43 |
| 40 | 130 | 8.47 | 0.14 |
| 41 | 210 | 8.56 | -2.69 |
| 42 | 140 | 3.34 | 0.10 |
| 43 | 250 | -0.14 | -1.47 |
| 44 | 120 | 4.33 | 0.24 |
| 45 | 900 | 4.72 | -1.29 |
| 46 | 700 | 2.49 | -1.29 |
| 47 | 420 | 2.43 | -1.74 |
| 48 | 410 | 8.83 | 0.20 |
| 49 | 320 | 5.23 | 0.64 |
| 50 | 160 | 13.98 | -0.26 |
| 51 | 250 | 14.45 | -3.53 |
| 52 | 120 | 9.44 | 0.04 |
| 53 | 210 | 5.97 | -2.05 |
| 54 | 120 | 7.96 | 0.80 |
| 55 | 680 | 4.12 | -2.22 |
| 56 | 380 | 6.97 | -2.01 |
| 57 | 300 | 9.48 | -2.69 |
| 58 | 200 | 8.78 | -3.12 |
| 59 | 150 | 8.66 | 0.44 |
| 60 | 710 | 8.28 | -1.57 |
| 61 | 2070 | 2.48 | -1.31 |
| 62 | 460 | 10.28 | -0.24 |
| 63 | 610 | 10.53 | -2.85 |
| 64 | 390 | 10.41 | -0.08 |
| 65 | 690 | 6.17 | -1.78 |
| 66 | 860 | 6.13 | -1.51 |
| 67 | 410 | 6.79 | -2.34 |
| 68 | 530 | 12.55 | -0.16 |
| 69 | 310 | 9.51 | 0.57 |
| 70 | 380 | 8.55 | 0.38 |
| 71 | 390 | 5.60 | -3.01 |
| 72 | 610 | 1.95 | -1.72 |
| 73 | 820 | 2.88 | -1.16 |
| 74 | 280 | 4.28 | 0.61 |
| 75 | 380 | 5.40 | -1.80 |
| 76 | 370 | 6.35 | 0.47 |
| 77 | 610 | 1.00 | -1.54 |
| 78 | 810 | 0.85 | -1.71 |
| 79 | 280 | 4.84 | 0.44 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 20 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Regression slope 14d | buy high, sell low | 0.6 | 1.9 | +105% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.7 | 1.7 | +91% |
| Hour sin | buy high, sell low | 2.1 | 0.2 | +15% |
| Hour cos | sell high, buy low | 2.1 | 0.2 | +15% |
| Return 7d | buy high, sell low | 0.2 | 2.1 | +115% |
| Halving cycle cos | buy high, sell low | 0.5 | 1.7 | +106% |
| Ichimoku cloud distance | buy high, sell low | 0.6 | 1.5 | +81% |
| Market dispersion | buy high, sell low | 2.0 | 0.0 | +2% |
| VIX level | buy high, sell low | 0.6 | 1.4 | +66% |
| BTC 1h move | sell high, buy low | 0.6 | 1.1 | +68% |
| Distance from 7d mean | buy high, sell low | 0.5 | 1.1 | +62% |
| Donchian position | buy high, sell low | 0.2 | 1.2 | +63% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.9 | 0.4 | +23% |
| Elliott phase cos | buy high, sell low | 0.7 | 0.6 | +15% |
| Return 3d | buy high, sell low | 0.4 | 0.8 | +46% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.8 | 0.3 | +6% |
| Weekday sin | sell high, buy low | 0.8 | 0.3 | +20% |
| Weekday cos | sell high, buy low | 0.3 | 0.6 | +38% |
| Elliott leg vs prior same-dir | buy high, sell low | 0.1 | 0.8 | +32% |
| Wikipedia crypto attention | buy high, sell low | 0.1 | 0.6 | +37% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.07 luck checks failed on average, 232 beat the null, 9 passed all, their 40 best by practice score made a median -8.1% on the test (23% positive), best val score 0.41; without: 1200 genomes, 6.72 luck checks failed on average, 244 beat the null, 40 passed all, their 40 best by practice score made a median -1.5% on the test (40% positive), best val score 0.47.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -5.8% median on the test, 236 beat the null; without the data -2.1% median on the test, 198 beat the null.
