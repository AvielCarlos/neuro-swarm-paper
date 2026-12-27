# Overnight research leaderboard

History 2020-01-08 to 2026-10-28 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-28 to 2026-12-27** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.35.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.8% | 0.39 | 5.6% |
| Buy & hold, all 50 equal weight | -39.4% | -3.84 | 47.7% |
| Buy & hold, BTC | -37.9% | -3.91 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | No mirror 1h 74 (crossbred) | neural | 2.46 | 2.75 | 2.17 | 0.75 | 7.9% | +14.8% | 4.27 | 4.4% | 74% | -0.05 | 45% |
| 2 | 4h swing 20 (bull) | neural | 2.08 | 1.93 | 2.24 | 0.29 | 15.2% | -13.1% | -3.21 | 18.4% | 80% | 0.23 | 48% |
| 3 | Recent year 1h 54 (crossbred) | neural | 2.08 | 2.16 | 1.99 | 0.41 | 13.0% | -8.8% | -2.30 | 18.4% | 74% | 0.18 | 46% |
| 4 | Core 1h twin 9 (crossbred) | neural | 1.99 | 2.04 | 1.95 | 0.35 | 16.1% | +3.7% | 1.10 | 7.4% | 83% | 0.08 | 47% |
| 5 | past best | neural | 1.90 | 1.93 | 1.87 | 0.29 | 9.7% | +7.9% | 2.16 | 5.4% | 74% | -0.16 | 44% |
| 6 | Core 1h twin 9 (crossbred) | neural | 1.75 | 1.87 | 1.63 | 0.26 | 12.4% | +9.8% | 2.94 | 4.8% | 70% | 0.02 | 43% |
| 7 | Alts 1h 42 (chop) | neural | 2.30 | 2.72 | 1.88 | 0.73 | 15.4% | -2.8% | -0.66 | 9.8% | 76% | 0.16 | 48% |
| 8 | Core 1h twin 9 (crossbred) | neural | 2.02 | 2.57 | 1.48 | 0.65 | 12.3% | +12.9% | 3.60 | 4.8% | 80% | -0.03 | 44% |
| 9 | past best | neural | 2.00 | 2.05 | 1.95 | 0.35 | 11.8% | +10.3% | 2.71 | 4.8% | 74% | -0.01 | 48% |
| 10 | past best | neural | 1.66 | 1.60 | 1.73 | 0.14 | 10.3% | -3.8% | -1.06 | 12.5% | 59% | 0.14 | 44% |
| 11 | past best | neural | 2.00 | 2.14 | 1.86 | 0.40 | 11.7% | -4.9% | -1.15 | 12.6% | 76% | 0.13 | 48% |
| 12 | past best | neural | 1.70 | 1.73 | 1.67 | 0.19 | 9.7% | +11.1% | 3.72 | 4.1% | 70% | -0.04 | 38% |
| 13 | past best | neural | 1.99 | 2.36 | 1.63 | 0.53 | 13.9% | +5.9% | 1.69 | 8.1% | 81% | 0.00 | 49% |
| 14 | past best | neural | 1.89 | 1.95 | 1.83 | 0.30 | 16.9% | -5.7% | -1.41 | 13.6% | 70% | 0.14 | 47% |
| 15 | Recent year 4h 59 (crossbred) | neural | 1.93 | 1.91 | 1.95 | 0.28 | 11.9% | +6.2% | 1.81 | 6.8% | 69% | 0.01 | 45% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.68, 59% positive. Correlation between validation score and test Sharpe: -0.09 (near zero means validation skill did not carry forward).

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
| VIX level | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| S&P 500 5d return | 1.00 |
| Long/short account ratio | 1.00 |
| Funding rate | 1.00 |
| Regression slope 3d | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +14.3% return, Sharpe 4.30, max drawdown 4.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.42·[Coinbase premium shift] +1.06·[(BTC on-chain transactions 7d change - News: Fed & macro)] +1.91·[(Fear & Greed level - XS rank 30d return)] -2.91·[(Ichimoku tenkan-kijun - Stablecoin supply 7d change)] (every 7d) | 1.19 | 69% | +5.5% | 1.77 |
| 2 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.06 | 56% | +17.8% | 5.38 |
| 3 | -0.88·[max(Implied minus realised vol, Funding 7d avg)] +8.36·[Stablecoin supply 7d change] +3.78·[(Elliott phase cos - OBV trend)] +2.80·[BTC 1d move] (every 7d) | 0.91 | 54% | +16.4% | 3.57 |
| 4 | +1.00·[min(Return 1h, BTC 1d move)] -1.01·[Halving cycle cos × Return 7d] -0.43·[RSI × Fear & Greed level] +1.32·[(Fear & Greed level - Regression slope 3d)] (every 7d) | 1.18 | 70% | +12.9% | 3.04 |
| 5 | +0.84·[Daily pivot distance when BTC on-chain transactions 7d change > 0] +1.68·[Stablecoin supply 7d change] +4.03·[DeFi TVL 7d change] +0.79·[Market dispersion × Funding rate] (every 7d) | 0.62 | 61% | +18.0% | 5.41 |
| 6 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.47 | 72% | +3.0% | 0.85 |
| 7 | +0.34·[News: Hacks & exploits when ADX trend strength > 0] +0.29·[(Relative strength 1d - Ichimoku cloud distance)] +1.58·[(Return 4h - Distance from 7d mean)] +1.18·[MACD hist × Volatility regime] (every 7d) | 0.72 | 59% | -7.6% | -6.64 |
| 8 | +2.62·[Stablecoin supply 7d change] -0.45·[Ichimoku tenkan-kijun] +3.24·[Return 4h] +0.43·[max(News: Adoption & partnerships, Volume surprise)] (every 7d) | 0.81 | 50% | -1.8% | -1.34 |
| 9 | +1.06·[min(Return 4h, Stablecoin supply 7d change)] +0.29·[(DI+ minus DI- - Correlation to BTC 7d)] +1.35·[min(Distance from 1d mean, Return 1h)] -0.42·[max(Regression projection 3d->1d, Hacker News crypto attention)] (every 7d) | 1.13 | 57% | -12.2% | -2.53 |
| 10 | +6.81·[Fear & Greed level] +1.88·[(Buying pressure 4h - VIX 5d change)] -1.59·[(News tone 24h - News tone shift (24h vs 7d))] +0.58·[BTC hash rate 14d change × Same-hour seasonality 60d] (every 7d) | 1.23 | 63% | +13.3% | 4.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +10.0% return, Sharpe 4.55, max drawdown 1.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +32.60·Funding carry +5.66·Grid -2.28·Short-term reversal -1.97·Mean reversion -1.60·BTC lead-lag (every 7d) | Past best | 1.42 | 63% | +1.2% | 1.22 |
| 2 | +3.52·Trend-following -1.84·RSI reversion -1.59·Cascade fade -1.51·Short-term reversal +1.49·Mean reversion (every 7d) | No mirror 4h | 0.73 | 50% | +13.6% | 4.72 |
| 3 | +4.98·Funding carry -4.11·Hour-of-day seasonality +2.57·Trend-following -2.17·Pairs / relative value +1.52·BTC lead-lag (every 3d) | Core 1h | 0.25 | 46% | +10.7% | 4.54 |
| 4 | +10.23·Funding carry +4.14·Mean reversion +3.55·Moving-average trend -3.10·RSI reversion -3.10·Grid (every 3d) | Alts 1h | 0.50 | 41% | +14.5% | 3.76 |
| 5 | +4.55·Momentum rotation +2.65·Trend-following -2.39·Cascade fade +2.17·Mean reversion +2.11·Pairs / relative value (every 7d) | No mirror 4h | 0.64 | 46% | +9.7% | 4.90 |
| 6 | +11.71·Grid +6.70·Trend-following -1.25·Mean reversion -1.10·DCA (buy the dip) -0.93·Hour-of-day seasonality (every 7d) | Core 1h triplet | 0.55 | 46% | +15.1% | 4.06 |
| 7 | +5.05·Funding carry +4.15·Pairs / relative value +1.76·Short-term reversal +1.50·DCA (buy the dip) +1.10·Trend-following (every 7d) | Bot styles | 1.00 | 54% | +2.3% | 1.97 |
| 8 | +43.42·Funding carry -5.23·Hour-of-day seasonality +4.07·Moving-average trend +3.86·Grid +3.30·RSI reversion (every 7d) | Core 1h triplet | 0.40 | 50% | +0.5% | 0.59 |
| 9 | +29.17·Funding carry +12.39·Grid -2.50·RSI reversion +2.25·Trend-following +2.07·Moving-average trend (every 7d) | 4h swing twin | 0.69 | 46% | -0.6% | -0.88 |
| 10 | +10.00·Funding carry +4.23·Moving-average trend -2.61·Grid -2.44·Short-term reversal +2.09·Mean reversion (every 1d) | Bot styles | 0.27 | 41% | -2.0% | -1.10 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +3.9% | +5.5% | -3.2% | +4.6% |
| Core 1h twin (all 1h) | +8.8% | +9.0% | +0.7% | +9.7% |
| Core 1h triplet (all 1h) | +2.4% | +4.6% | -4.8% | +3.4% |
| Bot styles (all 1h) | +6.5% | +6.5% | +2.3% | +7.0% |
| 4h swing (all 4h) | -2.5% | -2.5% | -10.4% | -1.6% |
| 4h swing twin (all 4h) | +8.5% | +8.5% | +4.2% | +8.8% |
| Majors 1h (majors 1h) | +2.0% | +4.5% | +1.9% | +2.6% |
| Majors 4h (majors 4h) | -1.1% | -1.1% | -6.5% | -0.1% |
| Alts 1h (alts 1h) | -5.2% | -4.7% | -8.7% | -4.7% |
| Alts 4h (alts 4h) | -6.4% | -6.4% | -10.9% | -6.0% |
| Recent year 1h (all 1h recent) | -4.0% | -4.0% | -8.8% | -3.2% |
| Recent year 4h (all 4h recent) | +1.5% | +1.5% | -5.8% | +2.2% |
| Recent majors (majors 1h recent) | -2.7% | -2.7% | -6.9% | -2.1% |
| Recent alts (alts 1h recent) | +1.6% | +2.2% | +0.6% | +1.6% |
| No mirror 1h (all 1h) | +4.7% | +5.9% | +0.1% | +5.2% |
| No mirror 4h (all 4h) | +13.3% | +13.3% | +6.1% | +14.6% |

Species teams on the test window: neural +0.8%; formula +14.3%; style +10.0%.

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
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Stablecoin supply 7d change | high | 33 | +0.31% | 0.66x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 45 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1475 |
| val drawdown | big losses in practice | 2294 |
| exposure | barely trading | 139 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 719 |
| months won | one lucky month carrying the rest | 1835 |
| up and down markets | only winning in one market direction | 946 |
| deflated Sharpe | best-of-many-tries luck | 3179 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2141 |
| both coin groups | edge on only a few coins | 896 |
| early and late | edge in only one stretch of time | 1341 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3142 |
| beats null | scores luck alone reaches on scrambled history | 2431 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.35 (Sharpe -0.08); Core 1h triplet reached val score -2.04 (Sharpe 0.08); 4h swing twin reached val score -1.68 (Sharpe 0.43); Majors 1h reached val score -1.25 (Sharpe 1.05). **The bar for real genomes: val score above -1.25.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.28 | 2.03 | 2.86 |
| formula | 4.04 | 2.32 | -0.04 |
| style | 2.63 | 2.51 | -0.21 |

## What works with what (ledger after 74 batch(es), older votes fade)

Worked best together: Permutation entropy 2d + Trade size surprise (-0.00); BTC buying pressure 4h + US dollar 5d change (-0.01); Moon phase cos (placebo) + Spot ETF net flows 5d (-0.01); Autocorrelation 3d + Trade size surprise (-0.01); Coin news tone 7d + News: ETF & institutional (-0.01); Hour sin + Last 15 min push (-0.01).

Did not work: Regression projection 3d->1d + Return 1h (-702.26); Funding carry vs market + Volatility of volatility (-416.23); DeFi TVL 7d change + Fear & Greed level (-400.47); Fear & Greed 7d change + Fear & Greed level (-367.26); Regression slope 3d + Return 4h (-265.07); Regression slope 14d + Return 4h (-218.13).

**Placebo check:** moon-phase inputs rank 6 and 77 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Fibonacci level gap, BTC 1d move, Relative strength 7d, News: ETF & institutional, Kurtosis 7d, Variance ratio (Hurst proxy).

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 170 | 8.10 | -0.96 |
| 1 | 240 | 5.74 | -2.82 |
| 2 | 170 | 5.72 | -0.29 |
| 3 | 300 | 3.08 | -1.27 |
| 4 | 170 | 4.77 | -0.64 |
| 5 | 620 | 3.93 | -1.23 |
| 6 | 150 | 1.73 | -2.06 |
| 7 | 140 | 1.55 | -1.80 |
| 8 | 140 | 7.90 | -0.20 |
| 9 | 90 | 4.18 | 0.05 |
| 10 | 470 | 5.10 | -1.36 |
| 11 | 650 | 1.69 | -1.63 |
| 12 | 290 | 10.13 | -0.73 |
| 13 | 310 | 2.75 | -2.42 |
| 14 | 210 | 5.82 | -0.41 |
| 15 | 630 | 1.87 | -1.72 |
| 16 | 640 | 1.58 | -1.67 |
| 17 | 630 | 6.54 | -1.41 |
| 18 | 980 | 2.18 | -1.74 |
| 19 | 200 | 5.29 | -0.46 |
| 20 | 230 | 8.18 | 0.15 |
| 21 | 230 | 8.68 | -2.95 |
| 22 | 230 | 5.90 | -0.18 |
| 23 | 360 | 7.14 | -1.57 |
| 24 | 200 | 5.70 | -0.38 |
| 25 | 640 | 4.28 | -1.42 |
| 26 | 410 | 5.30 | -1.46 |
| 27 | 260 | 4.60 | -1.26 |
| 28 | 270 | 1.64 | -1.68 |
| 29 | 200 | 7.83 | -0.60 |
| 30 | 630 | 9.84 | -1.08 |
| 31 | 760 | 10.08 | -2.96 |
| 32 | 730 | 5.09 | -0.89 |
| 33 | 1500 | 2.47 | -0.76 |
| 34 | 910 | 5.00 | -0.76 |
| 35 | 2120 | 5.50 | -1.18 |
| 36 | 730 | 6.23 | -0.83 |
| 37 | 470 | 3.58 | -1.59 |
| 38 | 460 | 7.29 | -1.41 |
| 39 | 400 | 6.76 | -0.53 |
| 40 | 320 | 9.53 | -1.14 |
| 41 | 330 | 7.70 | -3.11 |
| 42 | 320 | 7.67 | -0.13 |
| 43 | 550 | 5.09 | -1.49 |
| 44 | 290 | 7.60 | -0.55 |
| 45 | 760 | 1.36 | -1.10 |
| 46 | 400 | 4.45 | -1.87 |
| 47 | 340 | 4.97 | -0.70 |
| 48 | 220 | 5.15 | -0.95 |
| 49 | 220 | 5.87 | -0.24 |
| 50 | 290 | 13.86 | -0.98 |
| 51 | 310 | 16.10 | -3.74 |
| 52 | 220 | 10.35 | -0.65 |
| 53 | 360 | 6.98 | -3.68 |
| 54 | 190 | 8.71 | 0.06 |
| 55 | 500 | 2.62 | -1.46 |
| 56 | 280 | 5.78 | -2.89 |
| 57 | 240 | 7.38 | -2.35 |
| 58 | 200 | 9.19 | -2.58 |
| 59 | 120 | 8.20 | -0.17 |
| 60 | 730 | 6.68 | -2.88 |
| 61 | 2130 | 6.99 | -2.27 |
| 62 | 460 | 10.98 | -1.45 |
| 63 | 730 | 13.36 | -3.69 |
| 64 | 390 | 11.37 | -1.77 |
| 65 | 160 | 5.78 | -3.49 |
| 66 | 670 | 4.54 | -1.93 |
| 67 | 160 | 5.35 | -2.18 |
| 68 | 210 | 10.01 | -0.84 |
| 69 | 100 | 9.02 | -0.55 |
| 70 | 230 | 7.60 | -0.41 |
| 71 | 310 | 6.96 | -2.68 |
| 72 | 390 | -0.29 | -1.73 |
| 73 | 720 | 2.82 | -1.04 |
| 74 | 160 | 5.04 | 0.22 |
| 75 | 300 | 3.99 | -1.62 |
| 76 | 220 | 6.40 | -0.51 |
| 77 | 380 | 2.43 | -1.16 |
| 78 | 690 | 0.82 | -1.53 |
| 79 | 190 | 4.79 | -0.42 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.52). **0 of 106 signals passed** clearly; 14 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Trend 30d (vol-scaled) | buy high, sell low | 1.1 | 1.4 | +71% |
| Return 7d | buy high, sell low | 0.6 | 1.9 | +102% |
| Halving cycle cos | buy high, sell low | 0.9 | 1.6 | +94% |
| Market dispersion | buy high, sell low | 1.8 | 0.5 | +32% |
| Regression slope 14d | buy high, sell low | 0.6 | 1.7 | +90% |
| Hour sin | sell high, buy low | 1.8 | 0.5 | +27% |
| Hour cos | sell high, buy low | 1.8 | 0.5 | +27% |
| Ichimoku cloud distance | buy high, sell low | 0.4 | 1.9 | +103% |
| Weekday cos | sell high, buy low | 0.9 | 1.0 | +61% |
| VIX level | buy high, sell low | 0.3 | 1.6 | +67% |
| Donchian position | buy high, sell low | 0.1 | 1.4 | +73% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.0 | 0.5 | +25% |
| Wikipedia crypto attention | buy high, sell low | 0.3 | 0.8 | +45% |
| Elliott phase cos | buy high, sell low | 0.3 | 0.6 | +15% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.6 luck checks failed on average, 48 beat the null, 0 passed all, their 40 best by practice score made a median -4.1% on the test (33% positive), best val score 0.15; without: 1200 genomes, 7.29 luck checks failed on average, 154 beat the null, 0 passed all, their 40 best by practice score made a median -3.6% on the test (35% positive), best val score 0.01.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -2.5% median on the test, 98 beat the null; without the data -2.5% median on the test, 98 beat the null.
