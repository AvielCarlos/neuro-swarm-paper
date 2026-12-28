# Overnight research leaderboard

History 2020-01-08 to 2026-10-28 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-28 to 2026-12-27** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.25.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.6% | 0.30 | 7.8% |
| Buy & hold, all 50 equal weight | -41.1% | -4.09 | 47.6% |
| Buy & hold, BTC | -38.9% | -4.05 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4h swing twin 29 (crossbred) | neural | 2.69 | 2.67 | 2.71 | 0.70 | 12.5% | -9.5% | -2.40 | 15.2% | 78% | 0.13 | 49% |
| 2 | 4h swing 24 (crossbred) | neural | 2.41 | 2.63 | 2.19 | 0.69 | 13.1% | -0.7% | -0.08 | 10.8% | 85% | 0.09 | 47% |
| 3 | Majors 1h 34 (crossbred) | neural | 2.16 | 2.41 | 1.91 | 0.56 | 16.6% | -6.2% | -1.60 | 14.4% | 80% | 0.13 | 45% |
| 4 | past best | neural | 2.15 | 2.45 | 1.84 | 0.58 | 11.9% | -2.7% | -0.78 | 9.5% | 76% | 0.11 | 42% |
| 5 | Core 1h triplet 12 (bull) | neural | 2.57 | 2.72 | 2.43 | 0.73 | 16.6% | -6.3% | -1.57 | 15.3% | 76% | 0.20 | 43% |
| 6 | past best | neural | 2.50 | 2.56 | 2.43 | 0.65 | 14.7% | +0.1% | 0.13 | 8.6% | 85% | 0.05 | 49% |
| 7 | past best | neural | 2.41 | 2.55 | 2.27 | 0.64 | 15.4% | +2.0% | 0.70 | 7.4% | 81% | 0.08 | 48% |
| 8 | past best | neural | 2.51 | 2.82 | 2.19 | 0.78 | 13.2% | -9.1% | -1.92 | 17.7% | 81% | 0.23 | 48% |
| 9 | past best | neural | 2.42 | 2.73 | 2.10 | 0.74 | 16.4% | -5.2% | -1.38 | 13.2% | 80% | 0.17 | 49% |
| 10 | past best | neural | 2.81 | 2.94 | 2.68 | 0.83 | 14.5% | -1.2% | -0.19 | 11.1% | 83% | 0.12 | 49% |
| 11 | Alts 1h 42 (chop) | neural | 2.65 | 2.83 | 2.48 | 0.78 | 17.5% | -8.4% | -2.14 | 17.3% | 83% | 0.19 | 49% |
| 12 | Alts 1h 42 (chop) | neural | 2.58 | 2.52 | 2.64 | 0.63 | 12.7% | -4.7% | -1.12 | 15.1% | 80% | 0.12 | 46% |
| 13 | past best | neural | 2.59 | 2.70 | 2.48 | 0.72 | 14.6% | -7.7% | -2.01 | 14.5% | 83% | 0.17 | 45% |
| 14 | past best | neural | 2.40 | 2.71 | 2.09 | 0.73 | 13.9% | -7.3% | -1.94 | 14.7% | 70% | 0.14 | 48% |
| 15 | Alts 4h 49 (crossbred) | neural | 2.23 | 2.23 | 2.23 | 0.45 | 12.6% | -0.7% | -0.10 | 8.6% | 78% | 0.03 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe -0.14, 49% positive. Correlation between validation score and test Sharpe: -0.19 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Long/short account ratio | 1.00 |
| Volatility regime | 1.00 |
| Regression slope 3d | 1.00 |
| Daily pivot distance | 1.00 |
| XS rank 1d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding rate | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -3.0% return, Sharpe -1.72, max drawdown 4.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +3.15·[BTC 1d move] +1.82·[Distance from 1d mean] -2.06·[BTC 1h move] +2.28·[Coin news tone 7d × Lag gap vs BTC 4h] (every 7d) | 1.62 | 74% | -20.7% | -4.51 |
| 2 | +3.84·[(Fear & Greed level - Fear & Greed 7d change)] +2.29·[Ichimoku cloud distance] +1.31·[min(Trend 30d (vol-scaled), Fibonacci level gap)] +1.43·[(Nasdaq 5d return - Regression projection 3d->1d)] (every 7d) | 1.07 | 63% | +13.9% | 4.45 |
| 3 | +4.29·[(Stablecoin supply 7d change - BTC 1h move)] +6.62·[RSI when Permutation entropy 2d > 0] +0.91·[Return 7d when VIX 5d change > 0] +0.11·[DI+ minus DI- × BTC buying pressure 4h] (every 7d) | 1.42 | 67% | -9.3% | -2.98 |
| 4 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.47 | 70% | +2.7% | 0.78 |
| 5 | +0.90·[Permutation entropy 2d] +1.36·[min(Weekday cos, News tone 24h)] +9.14·[(RSI - Regression projection 3d->1d)] +2.59·[(Hour cos - US dollar 5d change)] (every 7d) | 1.42 | 67% | -0.9% | -0.24 |
| 6 | +6.81·[Fear & Greed level] +1.88·[(Buying pressure 4h - VIX 5d change)] -1.59·[(News tone 24h - News tone shift (24h vs 7d))] +0.58·[BTC hash rate 14d change × Same-hour seasonality 60d] (every 7d) | 1.17 | 65% | +12.2% | 3.88 |
| 7 | -0.06·[min(Return 1d, BTC 1d move)] +1.08·[Fear & Greed level] +0.23·[max(Regression projection 14d->3d, Stablecoin supply 7d change)] -1.61·[VIX level] (every 7d) | 1.25 | 57% | +19.6% | 4.65 |
| 8 | +0.72·[(Halving cycle cos - Funding rate)] -1.00·[min(Volume surprise, Return 1h)] +3.55·[Fear & Greed level] -0.90·[(BTC on-chain transactions 7d change - Return 7d)] (every 7d) | 1.19 | 63% | +17.4% | 4.19 |
| 9 | +0.84·[Daily pivot distance when BTC on-chain transactions 7d change > 0] +1.68·[Stablecoin supply 7d change] +4.03·[DeFi TVL 7d change] +0.79·[Market dispersion × Funding rate] (every 7d) | 0.68 | 65% | +17.8% | 5.73 |
| 10 | -1.25·[Relative strength 7d] +0.13·[min(Volatility regime, Return 7d)] -0.89·[min(Return 3d, BTC 1h move)] +1.80·[Funding 7d avg] (every 7d) | 0.78 | 54% | -13.3% | -3.90 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +2.0% return, Sharpe 1.61, max drawdown 2.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +46.98·Funding carry -2.45·Mean reversion +1.46·Short-term reversal -1.17·Momentum rotation +0.98·Pairs / relative value (every 3d) | 4h swing twin | 1.39 | 70% | +3.5% | 1.88 |
| 2 | +46.44·Funding carry +2.00·Moving-average trend -1.92·DCA (buy the dip) +1.84·Grid -0.94·Breakout (every 1d) | 4h swing twin | 0.40 | 50% | +1.9% | 1.42 |
| 3 | +54.47·Funding carry -1.24·Momentum rotation -1.12·Breakout +0.90·Pairs / relative value -0.84·RSI reversion (every 3d) | Core 1h triplet | 1.05 | 65% | +0.5% | 0.54 |
| 4 | +10.00·Funding carry +4.23·Moving-average trend -2.61·Grid -2.44·Short-term reversal +2.09·Mean reversion (every 1d) | Past best | 0.10 | 46% | +1.3% | 0.74 |
| 5 | +28.65·Funding carry +7.24·Moving-average trend -1.66·Trend-following +1.25·Breakout -0.89·Momentum rotation (every 1d) | Past best | 0.65 | 61% | +2.5% | 1.65 |
| 6 | +47.16·Funding carry +4.32·BTC lead-lag +4.17·Moving-average trend -2.80·Grid -1.97·Cascade fade (every 1d) | Bot styles | 0.35 | 56% | +3.6% | 1.61 |
| 7 | +9.77·Trend-following +4.56·Moving-average trend +4.02·Funding carry -3.55·Hour-of-day seasonality -1.42·RSI reversion (every 7d) | Core 1h | 0.69 | 52% | +24.0% | 4.87 |
| 8 | -2.59·BTC lead-lag +1.56·Pairs / relative value +1.40·Short-term reversal +1.26·Momentum rotation +0.93·Moving-average trend (every 3d) | Bot styles | 0.46 | 52% | -15.5% | -5.96 |
| 9 | +5.44·Trend-following +2.85·Funding carry +2.03·Moving-average trend +1.90·RSI reversion -1.55·Mean reversion (every 3d) | Bot styles | 0.49 | 48% | +22.6% | 4.23 |
| 10 | +8.02·Trend-following +4.42·Funding carry +3.89·Short-term reversal +3.09·Moving-average trend -1.62·RSI reversion (every 3d) | Core 1h | 0.58 | 56% | +14.1% | 4.49 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -5.1% | -5.4% | -12.3% | -4.1% |
| Core 1h twin (all 1h) | +1.9% | +1.9% | -4.1% | +2.6% |
| Core 1h triplet (all 1h) | +1.8% | +1.8% | -0.4% | +2.1% |
| Bot styles (all 1h) | +4.0% | +4.0% | +3.4% | +4.0% |
| 4h swing (all 4h) | -4.6% | -4.6% | -7.3% | -4.6% |
| 4h swing twin (all 4h) | -5.4% | -5.4% | -6.0% | -5.2% |
| Majors 1h (majors 1h) | -12.1% | -12.1% | -13.3% | -11.8% |
| Majors 4h (majors 4h) | -15.6% | -15.6% | -15.7% | -16.0% |
| Alts 1h (alts 1h) | -3.7% | -3.8% | -9.1% | -3.1% |
| Alts 4h (alts 4h) | +4.6% | +4.6% | -2.0% | +5.6% |
| Recent year 1h (all 1h recent) | -3.2% | -3.2% | -6.0% | -2.5% |
| Recent year 4h (all 4h recent) | -9.2% | -9.2% | -10.3% | -9.1% |
| Recent majors (majors 1h recent) | -11.6% | -11.6% | -7.1% | -11.9% |
| Recent alts (alts 1h recent) | -0.1% | -0.4% | -6.9% | -0.0% |
| No mirror 1h (all 1h) | -1.1% | -1.1% | -0.6% | -1.3% |
| No mirror 4h (all 4h) | +1.3% | +1.3% | +0.7% | +1.3% |

Species teams on the test window: neural +0.6%; formula -3.0%; style +2.0%.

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

3180 genomes scored this batch. 14 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1489 |
| val drawdown | big losses in practice | 2298 |
| exposure | barely trading | 170 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 900 |
| months won | one lucky month carrying the rest | 1705 |
| up and down markets | only winning in one market direction | 987 |
| deflated Sharpe | best-of-many-tries luck | 3162 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1955 |
| both coin groups | edge on only a few coins | 927 |
| early and late | edge in only one stretch of time | 1393 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2922 |
| beats null | scores luck alone reaches on scrambled history | 2166 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.45 (Sharpe 0.44); Core 1h triplet reached val score -2.04 (Sharpe 0.06); 4h swing twin reached val score -1.53 (Sharpe 0.88); Majors 1h reached val score -1.70 (Sharpe 0.95). **The bar for real genomes: val score above -1.45.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.01 | 4.09 | 3.08 |
| formula | 4.19 | 4.10 | 0.68 |
| style | 2.38 | 1.56 | 0.23 |

## What works with what (ledger after 76 batch(es), older votes fade)

Worked best together: Permutation entropy 2d + Trade size surprise (-0.00); Autocorrelation 3d + Trade size surprise (-0.01); Coin news tone 7d + News: ETF & institutional (-0.01); Hour sin + Last 15 min push (-0.01); Kurtosis 7d + Margin longs vs shorts 7d change (-0.02); Coinbase premium shift + Fear & Greed 7d change (-0.02).

Did not work: Regression projection 3d->1d + Return 1h (-512.44); DeFi TVL 7d change + Fear & Greed level (-327.50); Funding carry vs market + Volatility of volatility (-303.47); Fear & Greed 7d change + Fear & Greed level (-272.34); Regression slope 3d + Return 4h (-197.85); Regression slope 14d + Return 4h (-173.37).

**Placebo check:** moon-phase inputs rank 18 and 84 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Wikipedia attention 7d change, BTC 1d move, Regression projection 3d->1d, News: ETF & institutional, Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 310 | 8.81 | -0.61 |
| 1 | 320 | 7.83 | -2.36 |
| 2 | 300 | 9.02 | 0.03 |
| 3 | 490 | 1.83 | -1.46 |
| 4 | 270 | 4.48 | -0.21 |
| 5 | 520 | 1.08 | -1.23 |
| 6 | 290 | 2.70 | -1.64 |
| 7 | 240 | 4.16 | -1.63 |
| 8 | 150 | 5.81 | -0.15 |
| 9 | 120 | 6.92 | 0.03 |
| 10 | 600 | 0.68 | -1.30 |
| 11 | 790 | 4.43 | -0.92 |
| 12 | 360 | 8.29 | 0.32 |
| 13 | 370 | 3.55 | -2.04 |
| 14 | 270 | 5.87 | -0.08 |
| 15 | 620 | 4.87 | -1.47 |
| 16 | 620 | 1.54 | -1.46 |
| 17 | 610 | 2.08 | -1.54 |
| 18 | 1120 | 2.26 | -1.31 |
| 19 | 160 | 7.30 | -0.08 |
| 20 | 310 | 6.69 | -0.75 |
| 21 | 310 | 6.41 | -2.48 |
| 22 | 310 | 7.70 | -0.14 |
| 23 | 480 | 0.49 | -1.58 |
| 24 | 270 | 5.90 | 0.38 |
| 25 | 690 | 2.59 | -1.58 |
| 26 | 340 | 0.15 | -1.18 |
| 27 | 280 | 2.74 | -1.69 |
| 28 | 210 | 6.02 | -1.57 |
| 29 | 150 | 3.35 | 0.55 |
| 30 | 660 | 7.40 | -0.48 |
| 31 | 700 | 9.16 | -2.29 |
| 32 | 690 | 3.08 | -0.73 |
| 33 | 1480 | 6.34 | -0.82 |
| 34 | 990 | 5.84 | 0.55 |
| 35 | 2140 | 2.36 | -0.76 |
| 36 | 740 | 2.26 | -0.75 |
| 37 | 470 | 4.51 | -1.15 |
| 38 | 470 | 7.29 | -1.85 |
| 39 | 400 | 0.64 | -0.99 |
| 40 | 230 | 6.31 | -0.25 |
| 41 | 250 | 8.87 | -2.31 |
| 42 | 240 | 7.40 | 0.23 |
| 43 | 390 | 2.83 | -1.68 |
| 44 | 210 | 5.62 | -0.06 |
| 45 | 510 | 3.62 | -1.32 |
| 46 | 290 | 2.21 | -1.57 |
| 47 | 220 | 3.17 | -1.86 |
| 48 | 160 | 7.66 | -0.97 |
| 49 | 120 | 4.59 | 0.19 |
| 50 | 290 | 14.97 | -0.92 |
| 51 | 260 | 10.27 | -1.44 |
| 52 | 220 | 10.99 | -0.26 |
| 53 | 360 | 6.24 | -3.36 |
| 54 | 190 | 8.77 | -0.20 |
| 55 | 770 | 5.25 | -2.08 |
| 56 | 600 | 4.93 | -3.01 |
| 57 | 380 | 7.24 | -3.05 |
| 58 | 380 | 8.42 | -1.45 |
| 59 | 270 | 7.46 | 0.16 |
| 60 | 1930 | 8.92 | -1.30 |
| 61 | 2560 | 7.58 | -1.78 |
| 62 | 890 | 10.97 | -0.61 |
| 63 | 1130 | 13.85 | -3.27 |
| 64 | 1020 | 10.88 | -1.11 |
| 65 | 440 | 8.03 | -2.65 |
| 66 | 680 | 3.81 | -1.69 |
| 67 | 280 | 7.62 | -3.14 |
| 68 | 370 | 13.17 | -0.72 |
| 69 | 210 | 10.12 | -0.41 |
| 70 | 140 | 5.48 | -0.82 |
| 71 | 140 | 5.56 | -2.96 |
| 72 | 150 | 1.67 | -1.62 |
| 73 | 610 | 2.35 | -1.39 |
| 74 | 90 | 2.29 | -0.72 |
| 75 | 230 | 2.69 | -1.79 |
| 76 | 230 | 5.67 | -0.20 |
| 77 | 350 | 3.05 | -1.76 |
| 78 | 540 | 4.27 | -0.90 |
| 79 | 150 | 4.02 | 0.15 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.33). **0 of 106 signals passed** clearly; 21 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Trend 30d (vol-scaled) | buy high, sell low | 1.3 | 1.7 | +89% |
| Return 7d | buy high, sell low | 1.2 | 1.8 | +94% |
| Ichimoku cloud distance | buy high, sell low | 0.9 | 1.6 | +89% |
| 10y yield 5d change | sell high, buy low | 2.3 | 0.2 | +11% |
| Regression slope 14d | buy high, sell low | 0.8 | 1.6 | +82% |
| Halving cycle cos | buy high, sell low | 0.8 | 1.5 | +93% |
| Market dispersion | buy high, sell low | 2.0 | 0.3 | +19% |
| Hour sin | sell high, buy low | 1.9 | 0.2 | +10% |
| Hour cos | buy high, sell low | 1.9 | 0.2 | +10% |
| Donchian position | buy high, sell low | 0.9 | 1.0 | +52% |
| VIX level | buy high, sell low | 0.1 | 1.8 | +81% |
| Distance from 7d mean | buy high, sell low | 0.8 | 0.9 | +48% |
| Weekday cos | sell high, buy low | 0.6 | 1.1 | +65% |
| Wikipedia crypto attention | buy high, sell low | 0.6 | 1.1 | +64% |
| Elliott leg vs prior same-dir | buy high, sell low | 0.1 | 1.4 | +55% |
| Fear & Greed level | buy high, sell low | 0.1 | 1.3 | +81% |
| Long/short account ratio | buy high, sell low | 0.4 | 0.8 | +7% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.7 | 0.5 | +10% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.9 | 0.2 | +10% |
| Elliott phase cos | buy high, sell low | 0.4 | 0.3 | +8% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.39 luck checks failed on average, 139 beat the null, 0 passed all, their 40 best by practice score made a median -1.3% on the test (42% positive), best val score -0.15; without: 1200 genomes, 7.42 luck checks failed on average, 238 beat the null, 8 passed all, their 40 best by practice score made a median -2.5% on the test (33% positive), best val score 0.32.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -3.5% median on the test, 208 beat the null; without the data -0.7% median on the test, 222 beat the null.
