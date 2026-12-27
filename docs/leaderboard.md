# Overnight research leaderboard

History 2020-01-07 to 2026-10-27 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-27 to 2026-12-26** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.19.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +8.5% | 2.75 | 4.2% |
| Buy & hold, all 50 equal weight | -39.9% | -3.91 | 47.7% |
| Buy & hold, BTC | -39.1% | -4.08 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 1.98 | 1.92 | 2.03 | 0.28 | 9.3% | +7.8% | 2.77 | 3.9% | 69% | -0.03 | 35% |
| 2 | past best | neural | 1.99 | 1.80 | 2.18 | 0.22 | 16.0% | +16.5% | 4.11 | 5.7% | 78% | -0.07 | 44% |
| 3 | past best | neural | 1.76 | 2.06 | 1.46 | 0.35 | 10.5% | +12.8% | 3.63 | 5.0% | 65% | -0.06 | 41% |
| 4 | 4h swing 24 (crossbred) | neural | 1.91 | 1.94 | 1.89 | 0.29 | 12.0% | +0.1% | 0.15 | 10.1% | 76% | 0.10 | 44% |
| 5 | Core 1h 4 (crossbred) | neural | 1.83 | 1.95 | 1.71 | 0.29 | 11.4% | +4.4% | 1.33 | 5.3% | 70% | 0.04 | 41% |
| 6 | past best | neural | 1.84 | 1.92 | 1.77 | 0.28 | 12.2% | +1.7% | 0.76 | 4.6% | 67% | -0.00 | 38% |
| 7 | Alts 4h 49 (crossbred) | neural | 1.74 | 1.60 | 1.89 | 0.14 | 19.5% | +18.3% | 4.47 | 4.4% | 67% | -0.09 | 46% |
| 8 | Core 1h 4 (crossbred) | neural | 1.74 | 1.88 | 1.59 | 0.26 | 17.1% | +16.9% | 4.00 | 4.8% | 72% | -0.04 | 48% |
| 9 | past best | neural | 1.83 | 1.84 | 1.82 | 0.24 | 17.1% | +10.2% | 2.81 | 5.6% | 74% | -0.02 | 48% |
| 10 | past best | neural | 1.78 | 1.91 | 1.65 | 0.28 | 9.6% | +10.6% | 2.78 | 6.0% | 80% | -0.17 | 44% |
| 11 | 4h swing 24 (crossbred) | neural | 1.59 | 1.61 | 1.57 | 0.15 | 16.5% | -0.3% | 0.02 | 9.1% | 72% | 0.09 | 45% |
| 12 | Core 1h 4 (crossbred) | neural | 1.88 | 1.89 | 1.87 | 0.27 | 10.3% | +6.6% | 2.27 | 4.6% | 72% | -0.02 | 33% |
| 13 | past best | neural | 1.97 | 2.19 | 1.75 | 0.43 | 9.1% | -3.1% | -1.01 | 7.7% | 78% | 0.06 | 37% |
| 14 | past best | neural | 2.05 | 2.37 | 1.74 | 0.54 | 11.0% | -4.4% | -1.57 | 9.4% | 69% | 0.10 | 35% |
| 15 | No mirror 1h 74 (crossbred) | neural | 1.96 | 1.55 | 2.37 | 0.13 | 11.2% | +5.8% | 1.78 | 5.3% | 70% | -0.01 | 45% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.25, 71% positive. Correlation between validation score and test Sharpe: 0.12 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Distance from 7d mean | 1.00 |
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| S&P 500 5d return | 1.00 |
| VIX level | 1.00 |
| Long/short account ratio | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Volatility regime | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.3% return, Sharpe 0.20, max drawdown 5.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.87·[min(Fear & Greed level, S&P 500 5d return)] +1.33·[min(Variance ratio (Hurst proxy), News: Lawsuits & fraud)] +1.64·[Coinbase premium shift] -1.25·[(Return 4h - Quarter-hour buying pressure 4h)] (every 7d) | 1.18 | 61% | +0.8% | 0.34 |
| 2 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.11 | 50% | +13.7% | 4.81 |
| 3 | +2.96·[Open interest 1d change × Quarter-hour buying pressure 4h] +1.09·[max(Regression projection 3d->1d, Stablecoin supply 7d change)] +1.59·[Buying pressure 24h] +1.36·[Coinbase premium shift] (every 7d) | 0.75 | 61% | -14.3% | -3.58 |
| 4 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.48 | 72% | +3.0% | 0.84 |
| 5 | -10.18·[(Return 1h - Regression slope 14d)] +3.23·[Coin news tone 7d × Variance ratio (Hurst proxy)] -1.85·[min(Return 4h, XS rank 1d return)] -6.49·[Return 4h] (every 7d) | 0.65 | 50% | -1.9% | -0.63 |
| 6 | -1.50·[(Return 4h - OBV trend)] +0.05·[min(Market dispersion, Return 3d)] -0.10·[Volume surprise × Return 1h] -9.83·[Return 12h when Halving cycle sin > 0] (every 7d) | 1.32 | 67% | -7.4% | -1.37 |
| 7 | -9.39·[(Return 4h - Return 4h)] +2.00·[Return 3d] -6.00·[Return 4h] -7.54·[Return 12h when Halving cycle sin > 0] (every 7d) | 1.18 | 70% | -0.7% | -0.03 |
| 8 | -0.10·[max(Trend 30d (vol-scaled), Ichimoku cloud distance)] +14.92·[Regression slope 14d] -9.06·[Return 4h] -0.72·[max(Funding rate, ADX trend strength)] (every 7d) | 0.92 | 48% | +0.3% | 0.20 |
| 9 | -3.04·[min(XS rank 1d return, Hour cos)] +14.76·[(Elliott phase cos - Return 4h)] -4.05·[BTC hash rate 14d change × Coinbase premium vs market] +1.26·[max(News: Lawsuits & fraud, DI+ minus DI-)] (every 7d) | 0.67 | 48% | -5.4% | -1.78 |
| 10 | +2.23·[News: ETF & institutional when Elliott leg extension > 0] +13.59·[(Regression projection 3d->1d - Return 1h)] -9.80·[(Return 1h - Elliott phase cos)] -3.46·[(Funding rate - Fear & Greed level)] (every 7d) | 0.45 | 56% | -3.7% | -0.89 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -5.2% return, Sharpe -2.66, max drawdown 7.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +8.76·Funding carry -5.08·Short-term reversal +3.92·Pairs / relative value +3.19·Mean reversion -2.27·Moving-average trend (every 3d) | Recent year 1h | 0.90 | 61% | -9.8% | -3.25 |
| 2 | +6.35·Funding carry -5.16·Short-term reversal +3.78·Mean reversion +3.52·Pairs / relative value -2.45·Moving-average trend (every 3d) | Recent year 1h | 0.98 | 57% | -2.3% | -1.18 |
| 3 | +6.86·Funding carry -6.83·Grid +6.65·Mean reversion -6.21·RSI reversion -5.29·Short-term reversal (every 3d) | Recent year 1h | 0.86 | 54% | -10.4% | -3.27 |
| 4 | +16.11·Funding carry -6.57·Mean reversion +5.61·Cascade fade +4.92·Short-term reversal -4.49·Pairs / relative value (every 7d) | Core 1h twin | 0.80 | 54% | +6.7% | 2.44 |
| 5 | -5.67·Short-term reversal +3.27·Mean reversion +3.03·Hour-of-day seasonality +3.01·Pairs / relative value +2.72·Funding carry (every 3d) | Recent year 1h | 0.44 | 61% | -10.4% | -3.79 |
| 6 | +6.38·Mean reversion +6.17·Funding carry -5.17·Grid -4.84·Short-term reversal -4.68·RSI reversion (every 3d) | Recent year 1h | 0.78 | 54% | -6.1% | -2.75 |
| 7 | +6.29·Funding carry +4.33·Grid -2.27·BTC lead-lag +2.13·Hour-of-day seasonality +1.11·Moving-average trend (every 7d) | Alts 4h | 0.87 | 54% | -1.0% | -1.15 |
| 8 | +7.12·Mean reversion +6.17·Funding carry -6.16·Short-term reversal +5.03·Pairs / relative value -4.11·RSI reversion (every 3d) | Recent year 1h | 0.92 | 61% | -5.0% | -1.97 |
| 9 | +7.76·Mean reversion +6.22·Funding carry -4.67·Grid -4.63·Short-term reversal +4.59·Pairs / relative value (every 3d) | Recent year 1h | 0.75 | 61% | -8.3% | -2.94 |
| 10 | +26.30·Funding carry +1.40·Short-term reversal -1.29·Mean reversion -1.19·BTC lead-lag -0.96·DCA (buy the dip) (every 3d) | 4h swing twin | 0.52 | 48% | +0.1% | 0.17 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +9.3% | +9.3% | +4.8% | +9.9% |
| Core 1h twin (all 1h) | +7.4% | +7.4% | +3.5% | +8.2% |
| Core 1h triplet (all 1h) | +7.5% | +7.5% | +5.2% | +8.0% |
| Bot styles (all 1h) | +6.4% | +6.4% | +3.1% | +6.9% |
| 4h swing (all 4h) | +0.0% | +0.0% | -5.4% | +0.6% |
| 4h swing twin (all 4h) | +2.4% | +2.4% | -1.1% | +2.7% |
| Majors 1h (majors 1h) | +0.8% | +0.8% | -6.1% | +1.5% |
| Majors 4h (majors 4h) | +3.9% | +3.9% | +2.2% | +4.2% |
| Alts 1h (alts 1h) | +7.9% | +8.4% | +5.3% | +8.3% |
| Alts 4h (alts 4h) | +14.5% | +14.5% | +10.3% | +15.2% |
| Recent year 1h (all 1h recent) | -3.9% | -3.9% | -1.8% | -4.1% |
| Recent year 4h (all 4h recent) | +4.0% | +4.0% | +2.8% | +4.1% |
| Recent majors (majors 1h recent) | +0.5% | +0.5% | -6.5% | +1.3% |
| Recent alts (alts 1h recent) | -2.9% | -2.9% | -2.4% | -3.0% |
| No mirror 1h (all 1h) | +7.0% | +7.0% | +4.8% | +7.6% |
| No mirror 4h (all 4h) | +2.5% | +2.5% | +0.4% | +2.7% |

Species teams on the test window: neural +8.5%; formula +0.3%; style -5.2%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 89 | +0.69% | 1.23x |
| Implied minus realised vol | low | 22 | -0.67% | 1.86x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 35 | -0.42% | 1.19x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| Stablecoin supply 7d change | high | 33 | +0.31% | 0.65x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1519 |
| val drawdown | big losses in practice | 2354 |
| exposure | barely trading | 146 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 659 |
| months won | one lucky month carrying the rest | 1871 |
| up and down markets | only winning in one market direction | 960 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2375 |
| both coin groups | edge on only a few coins | 934 |
| early and late | edge in only one stretch of time | 1355 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3156 |
| beats null | scores luck alone reaches on scrambled history | 2762 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.59 (Sharpe 0.37); Core 1h triplet reached val score -1.06 (Sharpe 0.96); 4h swing twin reached val score -2.44 (Sharpe 0.59); Majors 1h reached val score -2.21 (Sharpe 0.20). **The bar for real genomes: val score above -1.06.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.35 | 3.12 | 2.12 |
| formula | 3.53 | 1.04 | 0.84 |
| style | 3.03 | 0.50 | 0.85 |

## What works with what (ledger after 69 batch(es), older votes fade)

Worked best together: Coin Wikipedia attention + Moon phase sin (placebo) (-0.00); Permutation entropy 2d + Trade size surprise (-0.01); Halving cycle cos + Last 15 min push (-0.01); BTC buying pressure 4h + US dollar 5d change (-0.01); Moon phase cos (placebo) + Spot ETF net flows 5d (-0.02); Autocorrelation 3d + Trade size surprise (-0.02).

Did not work: Fear & Greed 7d change + Fear & Greed level (-793.62); Regression projection 3d->1d + Return 1h (-676.42); Lag gap vs BTC 4h + Return 1h (-297.55); DeFi TVL 7d change + Fear & Greed level (-269.57); Regression projection 3d->1d + XS rank 30d return (-236.85); MACD hist + Return 7d (-228.61).

**Placebo check:** moon-phase inputs rank 14 and 71 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Wikipedia attention 7d change, Ichimoku tenkan-kijun, Regression projection 3d->1d, Relative strength 7d, News: ETF & institutional, Kurtosis 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 200 | 7.82 | -0.72 |
| 1 | 210 | 6.12 | -3.04 |
| 2 | 210 | 7.97 | -0.35 |
| 3 | 330 | 0.53 | -1.95 |
| 4 | 180 | 5.05 | -0.18 |
| 5 | 810 | 3.58 | -0.89 |
| 6 | 610 | 3.34 | -1.11 |
| 7 | 390 | 2.04 | -1.49 |
| 8 | 370 | 7.71 | -0.81 |
| 9 | 270 | 4.37 | -0.66 |
| 10 | 410 | 2.06 | -1.87 |
| 11 | 640 | 5.87 | -1.40 |
| 12 | 260 | 5.18 | -1.13 |
| 13 | 270 | 2.32 | -1.06 |
| 14 | 190 | 4.05 | -0.48 |
| 15 | 620 | 2.04 | -1.48 |
| 16 | 620 | 3.93 | -1.64 |
| 17 | 610 | 2.14 | -1.97 |
| 18 | 1130 | 6.22 | -1.74 |
| 19 | 180 | 7.17 | -0.49 |
| 20 | 170 | 5.32 | -1.04 |
| 21 | 250 | 8.85 | -2.80 |
| 22 | 180 | 7.17 | -0.61 |
| 23 | 320 | 3.23 | -1.78 |
| 24 | 170 | 4.79 | -0.17 |
| 25 | 720 | 3.95 | -0.78 |
| 26 | 390 | 0.28 | -1.19 |
| 27 | 300 | 4.41 | -1.46 |
| 28 | 280 | 4.41 | -2.44 |
| 29 | 170 | 3.36 | -0.72 |
| 30 | 620 | 9.93 | -1.46 |
| 31 | 650 | 10.07 | -2.88 |
| 32 | 650 | 5.68 | -2.00 |
| 33 | 1360 | 4.42 | -0.84 |
| 34 | 910 | 4.43 | -1.45 |
| 35 | 2900 | 4.61 | -1.18 |
| 36 | 2630 | 5.25 | -1.29 |
| 37 | 1040 | 4.11 | -1.47 |
| 38 | 1030 | 8.68 | -1.24 |
| 39 | 1340 | 7.54 | -1.02 |
| 40 | 230 | 5.88 | -0.95 |
| 41 | 250 | 9.17 | -2.42 |
| 42 | 240 | 6.10 | -0.77 |
| 43 | 390 | 2.92 | -1.71 |
| 44 | 210 | 6.23 | -0.33 |
| 45 | 850 | 2.09 | -1.60 |
| 46 | 660 | 3.02 | -1.21 |
| 47 | 400 | 2.02 | -1.36 |
| 48 | 400 | 8.93 | -1.02 |
| 49 | 300 | 5.80 | -0.09 |
| 50 | 200 | 13.31 | -1.63 |
| 51 | 270 | 14.56 | -3.54 |
| 52 | 130 | 10.27 | -0.54 |
| 53 | 230 | 5.07 | -0.70 |
| 54 | 140 | 9.20 | -1.23 |
| 55 | 630 | 6.87 | -0.97 |
| 56 | 150 | 7.55 | -3.27 |
| 57 | 150 | 5.03 | -1.95 |
| 58 | 150 | 6.23 | -2.58 |
| 59 | 90 | 7.97 | -0.39 |
| 60 | 1940 | 7.28 | -2.23 |
| 61 | 2440 | 3.71 | -1.16 |
| 62 | 850 | 10.31 | -1.40 |
| 63 | 990 | 10.75 | -3.14 |
| 64 | 990 | 9.45 | -2.18 |
| 65 | 400 | 7.68 | -2.71 |
| 66 | 730 | 5.45 | -1.21 |
| 67 | 350 | 8.34 | -2.13 |
| 68 | 300 | 16.87 | -1.34 |
| 69 | 250 | 7.96 | -2.28 |
| 70 | 250 | 8.55 | -0.60 |
| 71 | 270 | 5.84 | -2.90 |
| 72 | 410 | 2.69 | -1.63 |
| 73 | 640 | 0.71 | -1.41 |
| 74 | 190 | 4.35 | -0.29 |
| 75 | 300 | 2.57 | -1.50 |
| 76 | 210 | 6.58 | -0.41 |
| 77 | 380 | 2.32 | -1.57 |
| 78 | 700 | 1.52 | -1.65 |
| 79 | 180 | 5.62 | -0.56 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 27 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Return 7d | buy high, sell low | 0.7 | 2.2 | +116% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.7 | 1.3 | +63% |
| Ichimoku cloud distance | buy high, sell low | 0.7 | 1.8 | +93% |
| Halving cycle cos | buy high, sell low | 0.9 | 1.6 | +96% |
| Same-hour seasonality 60d | buy high, sell low | 1.4 | 1.0 | +46% |
| Regression slope 14d | buy high, sell low | 0.5 | 1.8 | +91% |
| Hour sin | sell high, buy low | 1.9 | 0.2 | +15% |
| Hour cos | buy high, sell low | 1.9 | 0.2 | +15% |
| Distance from 7d mean | buy high, sell low | 1.0 | 1.1 | +56% |
| Donchian position | buy high, sell low | 0.9 | 1.1 | +59% |
| Market dispersion | buy high, sell low | 1.7 | 0.2 | +14% |
| VIX level | buy high, sell low | 0.3 | 1.5 | +67% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 1.2 | 0.4 | +7% |
| Wikipedia crypto attention | buy high, sell low | 0.3 | 1.2 | +73% |
| Fear & Greed level | buy high, sell low | 0.1 | 1.2 | +71% |
| Hacker News crypto attention | buy high, sell low | 0.8 | 0.4 | +25% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.1 | 0.1 | +3% |
| XS rank 30d return | buy high, sell low | 1.0 | 0.1 | +2% |
| XS rank 30d return | buy high, sell low vs other coins | 1.0 | 0.1 | +2% |
| Implied minus realised vol | sell high, buy low | 0.6 | 0.3 | +8% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.37 luck checks failed on average, 70 beat the null, 0 passed all, their 40 best by practice score made a median -1.9% on the test (38% positive), best val score -0.35; without: 1200 genomes, 7.65 luck checks failed on average, 15 beat the null, 0 passed all, their 40 best by practice score made a median +5.3% on the test (80% positive), best val score -0.6.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +0.9% median on the test, 158 beat the null; without the data +5.8% median on the test, 246 beat the null.
