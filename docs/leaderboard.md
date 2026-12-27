# Overnight research leaderboard

History 2020-01-08 to 2026-10-28 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-28 to 2026-12-27** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.20.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +6.4% | 2.47 | 4.0% |
| Buy & hold, all 50 equal weight | -40.5% | -4.00 | 47.7% |
| Buy & hold, BTC | -39.2% | -4.10 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 1.87 | 2.00 | 1.75 | 0.32 | 9.5% | +9.4% | 3.24 | 4.3% | 72% | 0.02 | 39% |
| 2 | past best | neural | 1.66 | 1.88 | 1.44 | 0.26 | 11.0% | +6.3% | 2.15 | 4.2% | 69% | -0.01 | 39% |
| 3 | past best | neural | 1.62 | 1.80 | 1.45 | 0.23 | 14.2% | +4.9% | 1.68 | 5.9% | 78% | 0.03 | 40% |
| 4 | past best | neural | 1.49 | 1.58 | 1.40 | 0.14 | 12.2% | +9.2% | 2.74 | 6.2% | 67% | -0.05 | 43% |
| 5 | past best | neural | 1.60 | 1.44 | 1.76 | 0.10 | 11.5% | +0.8% | 0.33 | 10.3% | 76% | 0.02 | 40% |
| 6 | past best | neural | 1.59 | 1.47 | 1.70 | 0.11 | 12.8% | +9.3% | 2.43 | 5.6% | 72% | -0.18 | 44% |
| 7 | Core 1h 4 (crossbred) | neural | 1.65 | 1.61 | 1.69 | 0.15 | 14.7% | +14.5% | 3.73 | 5.1% | 70% | -0.03 | 49% |
| 8 | Bot styles 17 (style) | style | 1.14 | 1.09 | 1.19 | 0.06 | 12.0% | -5.2% | -3.36 | 6.1% | 65% | 0.09 | 55% |
| 9 | past best | neural | 1.62 | 1.77 | 1.48 | 0.21 | 13.7% | +8.9% | 3.36 | 3.6% | 70% | -0.03 | 39% |
| 10 | past best | neural | 1.73 | 1.59 | 1.86 | 0.14 | 12.2% | -2.3% | -0.55 | 10.7% | 74% | 0.11 | 45% |
| 11 | Core 1h 4 (crossbred) | neural | 1.55 | 1.85 | 1.25 | 0.24 | 13.1% | +10.7% | 2.92 | 4.6% | 69% | 0.01 | 47% |
| 12 | Core 1h triplet 14 (crossbred) | neural | 1.81 | 1.64 | 1.99 | 0.16 | 16.1% | +13.0% | 3.22 | 5.0% | 72% | -0.02 | 48% |
| 13 | past best | neural | 1.56 | 1.43 | 1.69 | 0.10 | 11.9% | +6.1% | 2.18 | 4.8% | 67% | -0.02 | 33% |
| 14 | Core 1h 4 (crossbred) | neural | 1.45 | 1.58 | 1.31 | 0.14 | 12.8% | +0.1% | 0.14 | 12.2% | 65% | 0.13 | 49% |
| 15 | Core 1h triplet 10 (style) | style | 1.17 | 1.04 | 1.30 | 0.05 | 17.4% | -3.4% | -2.92 | 3.6% | 52% | 0.07 | 34% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.19, 68% positive. Correlation between validation score and test Sharpe: 0.14 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Distance from 7d mean | 1.00 |
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| VIX level | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Long/short account ratio | 1.00 |
| Funding rate | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Volatility regime | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +17.4% return, Sharpe 4.34, max drawdown 5.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.17·[(News tone 24h - MACD hist)] +1.18·[Regression projection 14d->3d × Weekday cos] -25.21·[Funding carry vs market] -2.91·[Distance from 7d mean when Relative strength 7d > 0] (every 7d) | 1.01 | 59% | -2.2% | -1.19 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.46 | 70% | +3.0% | 0.84 |
| 3 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 0.98 | 56% | +18.9% | 5.32 |
| 4 | -0.37·[min(Elliott leg vs prior same-dir, S&P 500 20d return)] +3.04·[Stablecoin supply 7d change] -0.61·[VIX level] (every 3d) | 0.54 | 48% | +60.5% | 4.55 |
| 5 | +4.56·[Stablecoin supply 7d change] +2.18·[(Stablecoin supply 7d change - Coin news tone 7d)] -0.18·[(Bollinger %B - Correlation to BTC 7d)] +1.50·[DeFi TVL 7d change when Autocorrelation 3d > 0] (every 7d) | 1.13 | 61% | +12.7% | 4.83 |
| 6 | +0.13·[Weekday sin when Margin longs vs shorts 7d change > 0] +2.05·[(Stablecoin supply 7d change - Buying pressure 1h)] +1.28·[News: Regulation when Binance volume surprise > 0] -3.40·[(VIX level - Coinbase premium vs market)] (every 7d) | 0.59 | 43% | +14.6% | 2.90 |
| 7 | +0.65·[Regression slope 14d when Wikipedia crypto attention > 0] -3.77·[Relative strength 1d] +0.69·[Weekday sin × US dollar 5d change] +2.09·[(Stablecoin supply 7d change - Margin longs vs shorts 7d change)] (every 7d) | 0.78 | 52% | +12.1% | 4.70 |
| 8 | -1.03·[(S&P 500 5d return - Wikipedia attention 7d change)] +2.74·[Margin longs vs shorts 7d change when Ichimoku cloud distance > 0] -9.13·[Return 1d] -2.09·[Relative strength 7d when Halving cycle sin > 0] (every 7d) | 0.86 | 57% | -4.4% | -1.91 |
| 9 | +0.90·[Return 12h] +1.46·[(Regression projection 14d->3d - Nasdaq 5d return)] -24.31·[Funding carry vs market] -3.93·[Distance from 7d mean] (every 7d) | 1.29 | 56% | -0.4% | -0.05 |
| 10 | -0.59·[Weekday sin × Coinbase premium vs market] +1.04·[Weekday cos × XS rank 30d return] -2.51·[News: Adoption & partnerships × Last 15 min push] -0.47·[max(Funding rate, BTC 1h move)] (every 7d) | 0.37 | 54% | +21.6% | 3.96 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -3.5% return, Sharpe -3.35, max drawdown 4.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +5.46·Funding carry -2.31·Hour-of-day seasonality +2.12·Grid +1.08·Momentum rotation -0.82·Trend-following (every 7d) | Bot styles | 1.14 | 65% | -5.2% | -3.36 |
| 2 | +24.55·Funding carry +4.11·Cascade fade -3.54·Moving-average trend +3.47·DCA (buy the dip) -2.79·Pairs / relative value (every 7d) | Core 1h triplet | 1.17 | 52% | -3.4% | -2.92 |
| 3 | +8.96·Funding carry +4.16·Grid +2.46·Short-term reversal -2.22·Breakout -2.18·Hour-of-day seasonality (every 7d) | Bot styles | 1.11 | 54% | -2.7% | -2.84 |
| 4 | +9.59·Funding carry +3.19·Grid -2.72·Breakout -2.03·Moving-average trend +1.84·Pairs / relative value (every 7d) | Bot styles | 1.21 | 57% | +0.2% | 0.34 |
| 5 | -7.28·Hour-of-day seasonality +5.48·Funding carry -2.79·Breakout -2.40·Moving-average trend -2.03·Pairs / relative value (every 3d) | No mirror 4h | 1.03 | 59% | -6.7% | -3.12 |
| 6 | +11.17·Funding carry +8.58·Grid +5.67·Trend-following +3.98·Mean reversion +3.71·Momentum rotation (every 7d) | Bot styles | 0.90 | 52% | +6.9% | 3.87 |
| 7 | +12.36·Funding carry +8.18·Grid +6.28·Trend-following -5.52·Breakout +3.34·Cascade fade (every 7d) | Bot styles | 1.06 | 56% | +4.3% | 2.73 |
| 8 | +11.95·Funding carry +8.02·Grid +7.06·Trend-following -4.80·Breakout +3.35·Momentum rotation (every 7d) | Bot styles | 0.92 | 50% | +9.1% | 4.24 |
| 9 | +5.69·Funding carry +2.39·Trend-following -2.35·Hour-of-day seasonality +2.08·Short-term reversal +1.86·RSI reversion (every 7d) | No mirror 4h | 0.85 | 56% | -0.3% | -0.33 |
| 10 | +24.24·Funding carry -3.92·Hour-of-day seasonality +3.29·Momentum rotation +2.44·DCA (buy the dip) +2.07·Cascade fade (every 3d) | Core 1h triplet | 0.93 | 61% | +2.2% | 1.41 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +8.4% | +8.4% | +1.4% | +9.7% |
| Core 1h twin (all 1h) | +8.9% | +8.9% | +10.3% | +8.8% |
| Core 1h triplet (all 1h) | +7.0% | +7.0% | +6.3% | +7.1% |
| Bot styles (all 1h) | -2.6% | -2.6% | -0.3% | -2.9% |
| 4h swing (all 4h) | +6.2% | +6.2% | +3.7% | +6.7% |
| 4h swing twin (all 4h) | +9.6% | +9.6% | +6.8% | +10.1% |
| Majors 1h (majors 1h) | -0.9% | -0.4% | -3.2% | -0.9% |
| Majors 4h (majors 4h) | +10.6% | +10.6% | +6.7% | +11.2% |
| Alts 1h (alts 1h) | +7.2% | +7.4% | +2.5% | +7.7% |
| Alts 4h (alts 4h) | -5.5% | -5.5% | -7.4% | -5.4% |
| Recent year 1h (all 1h recent) | -0.4% | -0.4% | -2.6% | +0.9% |
| Recent year 4h (all 4h recent) | -0.1% | -0.1% | -2.0% | +0.1% |
| Recent majors (majors 1h recent) | +1.2% | +1.6% | +1.9% | +0.8% |
| Recent alts (alts 1h recent) | -1.9% | -1.9% | -4.7% | -1.3% |
| No mirror 1h (all 1h) | +11.5% | +11.5% | +7.5% | +12.0% |
| No mirror 4h (all 4h) | -2.0% | -2.0% | -8.7% | -1.3% |

Species teams on the test window: neural +6.4%; formula +17.4%; style -3.5%.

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
| val Sharpe | weak practice score | 1363 |
| val drawdown | big losses in practice | 2375 |
| exposure | barely trading | 178 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 672 |
| months won | one lucky month carrying the rest | 1859 |
| up and down markets | only winning in one market direction | 856 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2701 |
| both coin groups | edge on only a few coins | 925 |
| early and late | edge in only one stretch of time | 1451 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3179 |
| beats null | scores luck alone reaches on scrambled history | 2747 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.57 (Sharpe -0.36); Core 1h triplet reached val score -1.45 (Sharpe 0.91); 4h swing twin reached val score -1.58 (Sharpe 0.56); Majors 1h reached val score -2.17 (Sharpe -0.21). **The bar for real genomes: val score above -1.45.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.04 | 2.31 | 2.44 |
| formula | 3.31 | 0.53 | 0.36 |
| style | 1.19 | 1.35 | 1.46 |

## What works with what (ledger after 71 batch(es), older votes fade)

Worked best together: Coin Wikipedia attention + Moon phase sin (placebo) (-0.00); Permutation entropy 2d + Trade size surprise (-0.01); BTC buying pressure 4h + US dollar 5d change (-0.01); Moon phase cos (placebo) + Spot ETF net flows 5d (-0.01); Autocorrelation 3d + Trade size surprise (-0.02); Coin news tone 7d + News: ETF & institutional (-0.02).

Did not work: Regression projection 3d->1d + Return 1h (-1140.90); Fear & Greed 7d change + Fear & Greed level (-593.71); Regression slope 3d + Return 4h (-431.62); DeFi TVL 7d change + Fear & Greed level (-316.10); Regression slope 14d + Return 4h (-293.17); Return 1d + Volatility of volatility (-269.20).

**Placebo check:** moon-phase inputs rank 14 and 81 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Ichimoku tenkan-kijun, BTC 1d move, Correlation to BTC 7d, News: ETF & institutional, Relative strength 7d, Kurtosis 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 160 | 6.12 | -1.45 |
| 1 | 250 | 8.08 | -3.16 |
| 2 | 200 | 5.90 | -1.01 |
| 3 | 320 | 2.09 | -1.07 |
| 4 | 180 | 4.08 | -0.47 |
| 5 | 570 | 3.74 | -1.22 |
| 6 | 370 | 0.22 | -1.27 |
| 7 | 240 | 1.54 | -1.74 |
| 8 | 230 | 8.40 | -0.87 |
| 9 | 170 | 4.68 | -0.94 |
| 10 | 630 | 5.29 | -0.58 |
| 11 | 830 | 2.79 | -1.82 |
| 12 | 380 | 9.17 | -2.49 |
| 13 | 390 | 3.29 | -1.45 |
| 14 | 270 | 6.08 | -0.55 |
| 15 | 600 | 2.54 | -1.15 |
| 16 | 600 | 0.83 | -0.94 |
| 17 | 590 | 5.77 | -0.48 |
| 18 | 950 | 5.50 | -1.56 |
| 19 | 190 | 7.68 | -0.73 |
| 20 | 160 | 8.80 | -0.79 |
| 21 | 250 | 7.89 | -2.88 |
| 22 | 170 | 7.02 | -0.85 |
| 23 | 320 | 2.44 | -1.88 |
| 24 | 160 | 8.33 | -0.63 |
| 25 | 810 | 3.88 | -1.13 |
| 26 | 600 | 1.67 | -1.16 |
| 27 | 380 | 4.13 | -1.00 |
| 28 | 380 | 3.49 | -1.61 |
| 29 | 280 | 2.35 | -0.92 |
| 30 | 400 | 7.45 | -1.88 |
| 31 | 400 | 8.34 | -3.19 |
| 32 | 410 | 6.21 | -1.98 |
| 33 | 630 | 2.22 | -1.14 |
| 34 | 400 | 5.44 | -0.84 |
| 35 | 2150 | 3.67 | -1.53 |
| 36 | 740 | 7.38 | -0.94 |
| 37 | 470 | 4.90 | -1.48 |
| 38 | 460 | 8.46 | -1.45 |
| 39 | 400 | 6.64 | -1.56 |
| 40 | 130 | 7.41 | -0.84 |
| 41 | 140 | 8.53 | -2.52 |
| 42 | 130 | 4.83 | -1.08 |
| 43 | 150 | 3.45 | -0.83 |
| 44 | 100 | 4.22 | -0.85 |
| 45 | 570 | 3.89 | -1.75 |
| 46 | 310 | 2.49 | -1.61 |
| 47 | 270 | 5.37 | -1.81 |
| 48 | 170 | 7.99 | -0.92 |
| 49 | 120 | 7.15 | -0.81 |
| 50 | 170 | 14.39 | -1.37 |
| 51 | 170 | 14.75 | -4.08 |
| 52 | 120 | 10.20 | -1.08 |
| 53 | 130 | 8.23 | -1.63 |
| 54 | 90 | 9.61 | -0.75 |
| 55 | 620 | 1.88 | -1.67 |
| 56 | 420 | 6.02 | -1.01 |
| 57 | 280 | 7.21 | -2.48 |
| 58 | 280 | 8.52 | -2.75 |
| 59 | 200 | 7.87 | -0.83 |
| 60 | 2890 | 4.94 | -2.30 |
| 61 | 3100 | 5.55 | -1.46 |
| 62 | 1040 | 11.29 | -1.95 |
| 63 | 1570 | 12.41 | -3.22 |
| 64 | 1330 | 13.00 | -2.15 |
| 65 | 290 | 7.30 | -1.36 |
| 66 | 520 | 3.46 | -0.96 |
| 67 | 250 | 7.05 | -1.51 |
| 68 | 230 | 13.59 | -1.75 |
| 69 | 140 | 9.54 | -1.24 |
| 70 | 260 | 6.10 | -0.87 |
| 71 | 280 | 5.72 | -2.78 |
| 72 | 420 | 2.20 | -0.93 |
| 73 | 660 | 1.35 | -1.43 |
| 74 | 190 | 6.83 | -0.59 |
| 75 | 370 | 1.83 | -1.92 |
| 76 | 360 | 7.71 | -1.45 |
| 77 | 580 | 2.98 | -0.73 |
| 78 | 780 | 4.11 | -1.67 |
| 79 | 270 | 4.91 | -0.72 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.19). **0 of 106 signals passed** clearly; 19 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| 10y yield 5d change | sell high, buy low | 3.3 | 0.1 | +3% |
| Halving cycle cos | buy high, sell low | 1.0 | 1.5 | +93% |
| Hour sin | buy high, sell low | 1.8 | 0.5 | +31% |
| Hour cos | buy high, sell low | 1.8 | 0.5 | +31% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.3 | 0.9 | +48% |
| Market dispersion | buy high, sell low | 1.7 | 0.3 | +21% |
| Regression slope 14d | buy high, sell low | 0.3 | 1.6 | +89% |
| Return 7d | buy high, sell low | 0.1 | 1.6 | +91% |
| Ichimoku cloud distance | buy high, sell low | 0.3 | 1.2 | +64% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.6 | +33% |
| Elliott phase cos | buy high, sell low | 0.7 | 0.4 | +11% |
| Margin longs vs shorts 7d change | sell high, buy low | 0.4 | 0.7 | +43% |
| Fear & Greed level | buy high, sell low | 0.1 | 0.9 | +59% |
| Distance from 7d mean | buy high, sell low | 0.5 | 0.4 | +23% |
| Donchian position | buy high, sell low | 0.3 | 0.6 | +29% |
| Wikipedia crypto attention | buy high, sell low | 0.1 | 0.6 | +35% |
| Long/short account ratio | sell high, buy low | 0.5 | 0.2 | +2% |
| Implied minus realised vol | sell high, buy low | 0.3 | 0.3 | +8% |
| Weekday cos | sell high, buy low | 0.1 | 0.2 | +13% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.28 luck checks failed on average, 59 beat the null, 0 passed all, their 40 best by practice score made a median +4.3% on the test (72% positive), best val score -0.85; without: 1200 genomes, 7.55 luck checks failed on average, 76 beat the null, 0 passed all, their 40 best by practice score made a median +3.0% on the test (72% positive), best val score -0.48.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +3.2% median on the test, 45 beat the null; without the data +2.3% median on the test, 80 beat the null.
