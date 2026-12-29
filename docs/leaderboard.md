# Overnight research leaderboard

History 2020-01-10 to 2026-10-30 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-30 to 2026-12-29** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.25.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -2.5% | -0.72 | 9.8% |
| Buy & hold, all 50 equal weight | -35.8% | -3.48 | 45.1% |
| Buy & hold, BTC | -36.6% | -3.74 | 48.8% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4h swing 22 (chop) | neural | 2.58 | 2.74 | 2.43 | 0.74 | 13.1% | -11.0% | -2.52 | 18.7% | 85% | 0.29 | 47% |
| 2 | 4h swing 22 (chop) | neural | 2.67 | 2.78 | 2.56 | 0.76 | 11.5% | -4.2% | -1.01 | 10.9% | 89% | 0.25 | 48% |
| 3 | 4h swing 22 (chop) | neural | 2.63 | 2.81 | 2.46 | 0.77 | 10.6% | -9.8% | -2.60 | 15.0% | 85% | 0.23 | 49% |
| 4 | 4h swing 22 (chop) | neural | 2.37 | 2.50 | 2.24 | 0.61 | 11.3% | -12.9% | -3.34 | 17.5% | 83% | 0.30 | 47% |
| 5 | past best | neural | 2.92 | 3.09 | 2.75 | 0.88 | 12.2% | -8.9% | -2.29 | 17.5% | 85% | 0.20 | 49% |
| 6 | Core 1h triplet 14 (crossbred) | neural | 2.47 | 2.66 | 2.28 | 0.70 | 9.9% | +7.2% | 2.20 | 4.9% | 81% | 0.02 | 46% |
| 7 | 4h swing 22 (chop) | neural | 2.34 | 2.34 | 2.34 | 0.52 | 12.5% | -12.4% | -3.05 | 17.8% | 78% | 0.27 | 48% |
| 8 | 4h swing 22 (chop) | neural | 2.71 | 2.87 | 2.55 | 0.80 | 11.9% | -9.6% | -2.28 | 15.2% | 81% | 0.22 | 49% |
| 9 | Alts 1h 42 (chop) | neural | 2.70 | 2.89 | 2.50 | 0.81 | 14.3% | -2.0% | -0.46 | 11.7% | 80% | 0.13 | 49% |
| 10 | Alts 1h 42 (chop) | neural | 2.49 | 2.72 | 2.26 | 0.73 | 14.2% | -9.2% | -2.30 | 15.2% | 67% | 0.20 | 49% |
| 11 | past best | neural | 2.77 | 3.21 | 2.33 | 0.91 | 11.5% | -3.6% | -0.93 | 9.3% | 85% | 0.13 | 48% |
| 12 | No mirror 4h 79 (crossbred) | neural | 2.68 | 3.23 | 2.13 | 0.92 | 16.4% | +4.2% | 1.26 | 6.0% | 80% | -0.01 | 48% |
| 13 | 4h swing twin 29 (crossbred) | neural | 2.23 | 2.40 | 2.05 | 0.56 | 13.9% | +3.6% | 1.07 | 6.8% | 83% | 0.05 | 49% |
| 14 | Bot styles 19 (crossbred) | neural | 2.72 | 2.78 | 2.66 | 0.76 | 12.4% | -3.2% | -0.76 | 12.4% | 83% | 0.09 | 48% |
| 15 | Bot styles 19 (crossbred) | neural | 2.81 | 2.94 | 2.67 | 0.83 | 14.3% | +2.4% | 0.78 | 8.5% | 83% | 0.10 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe -0.17, 47% positive. Correlation between validation score and test Sharpe: -0.52 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| Distance from 7d mean | 1.00 |
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| VIX level | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Long/short account ratio | 1.00 |
| Skewness 7d | 1.00 |
| Daily pivot distance | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| XS rank 1d return | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +19.0% return, Sharpe 3.74, max drawdown 5.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.27·[(Daily pivot distance - Cascade shock (decaying))] +2.98·[(Donchian position - Volatility of volatility)] +3.81·[Market dispersion × Trend 30d (vol-scaled)] +1.75·[max(Coinbase premium shift, DeFi TVL 7d change)] (every 7d) | 1.19 | 61% | +27.1% | 3.63 |
| 2 | +2.06·[Regression projection 14d->3d when Fibonacci level gap > 0] +3.82·[Trend 30d (vol-scaled)] +2.16·[max(Weekday cos, Trend 30d (vol-scaled))] +3.05·[Weekday sin × News tone shift (24h vs 7d)] (every 7d) | 1.19 | 61% | +15.2% | 3.55 |
| 3 | +1.32·[(Margin longs vs shorts 7d change - Return 3d)] -0.84·[Funding 7d avg × XS rank 30d return] +1.75·[OBV trend when Fibonacci level gap > 0] +2.84·[Trend 30d (vol-scaled)] (every 7d) | 0.82 | 56% | +16.9% | 3.87 |
| 4 | +0.87·[Buying pressure 1h] +4.29·[Trend 30d (vol-scaled)] +0.92·[min(Donchian position, BTC buying pressure 4h)] +0.89·[min(Elliott leg vs prior same-dir, MACD hist)] (every 7d) | 1.10 | 67% | +27.3% | 3.89 |
| 5 | +2.47·[News tone 24h when Regression slope 14d > 0] +0.33·[Distance from 1d mean] +2.76·[Trend 30d (vol-scaled)] +3.22·[Return 4h when Return 7d > 0] (every 7d) | 0.82 | 63% | +8.8% | 3.20 |
| 6 | +4.20·[Fear & Greed level] +3.19·[News tone shift (24h vs 7d)] +5.76·[Trend 30d (vol-scaled)] +0.48·[Trade size surprise when BTC hash rate 14d change > 0] (every 7d) | 1.13 | 59% | +20.2% | 3.92 |
| 7 | +4.26·[Fibonacci level gap] +0.07·[(BTC buying pressure 4h - VIX 5d change)] -0.58·[S&P 500 20d return] +2.92·[Trend 30d (vol-scaled)] (every 7d) | 0.79 | 59% | +16.1% | 3.86 |
| 8 | +1.94·[Options skew 25d × Variance ratio (Hurst proxy)] +1.06·[(Fear & Greed level - Autocorrelation 3d)] +0.82·[max(DeFi TVL 7d change, DeFi TVL 7d change)] -0.22·[Elliott phase cos × Long/short account ratio] (every 7d) | 1.18 | 67% | +26.3% | 3.94 |
| 9 | +1.41·[DI+ minus DI- × News tone 24h] +2.29·[min(Long/short account ratio, Last 15 min push)] +3.01·[News tone 24h] +1.46·[Permutation entropy 2d × Buying pressure 4h] (every 7d) | 0.58 | 50% | +3.2% | 0.98 |
| 10 | +3.90·[Trend 30d (vol-scaled)] -0.77·[(Volatility of volatility - Daily pivot distance)] +0.32·[Variance ratio (Hurst proxy) × Relative strength 7d] -1.04·[Fibonacci level gap when Hacker News crypto attention > 0] (every 7d) | 1.16 | 65% | +27.5% | 4.20 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +18.8% return, Sharpe 4.02, max drawdown 5.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -6.44·Cascade fade -6.08·Momentum rotation +5.79·Trend-following -4.56·Hour-of-day seasonality +3.77·Funding carry (every 7d) | Past best | 1.25 | 76% | +13.6% | 3.37 |
| 2 | +6.41·Moving-average trend +5.61·Trend-following -3.99·Hour-of-day seasonality -3.45·Momentum rotation +0.80·RSI reversion (every 7d) | Past best | 1.08 | 57% | +22.1% | 3.80 |
| 3 | +9.16·Trend-following -4.97·Momentum rotation -3.26·Cascade fade -2.54·Hour-of-day seasonality -1.55·Grid (every 7d) | Past best | 1.26 | 72% | +13.8% | 4.10 |
| 4 | +5.41·Trend-following +1.69·Pairs / relative value +1.64·Funding carry -1.10·Cascade fade +0.72·Breakout (every 7d) | Majors 1h | 1.06 | 61% | +17.2% | 4.09 |
| 5 | +4.76·Trend-following -4.00·Breakout -3.44·Momentum rotation +2.52·Moving-average trend -2.41·Cascade fade (every 7d) | Past best | 1.32 | 69% | +27.2% | 4.38 |
| 6 | +5.24·Trend-following +3.38·Moving-average trend +3.03·Funding carry +2.39·Pairs / relative value +1.80·Short-term reversal (every 7d) | 4h swing | 1.03 | 65% | +24.2% | 3.93 |
| 7 | +4.23·Trend-following +3.17·Funding carry +2.13·Breakout +1.27·Short-term reversal -1.10·Cascade fade (every 7d) | Bot styles | 0.99 | 57% | +22.3% | 3.90 |
| 8 | +5.33·Trend-following -4.99·Momentum rotation +2.30·Mean reversion -1.94·Hour-of-day seasonality -1.60·Cascade fade (every 7d) | Past best | 0.88 | 65% | +24.3% | 4.55 |
| 9 | +6.86·Trend-following +5.98·Funding carry +3.07·Short-term reversal -2.43·RSI reversion -2.09·Grid (every 7d) | Past best | 0.91 | 54% | +12.2% | 3.94 |
| 10 | +10.77·Funding carry +8.91·Trend-following -5.66·Cascade fade +3.79·Moving-average trend -3.76·Hour-of-day seasonality (every 7d) | Past best | 1.04 | 65% | +20.0% | 4.28 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -5.1% | -5.1% | -10.3% | -4.3% |
| Core 1h twin (all 1h) | -3.6% | -4.2% | -7.9% | -3.3% |
| Core 1h triplet (all 1h) | +6.8% | +6.8% | -2.3% | +8.1% |
| Bot styles (all 1h) | -0.8% | -1.1% | -7.6% | +0.0% |
| 4h swing (all 4h) | -8.3% | -8.3% | -16.5% | -7.3% |
| 4h swing twin (all 4h) | -0.8% | -0.8% | -3.0% | -0.4% |
| Majors 1h (majors 1h) | -6.3% | -6.5% | -10.4% | -6.1% |
| Majors 4h (majors 4h) | -5.1% | -5.1% | -11.5% | -4.5% |
| Alts 1h (alts 1h) | -4.8% | -4.8% | -11.4% | -3.8% |
| Alts 4h (alts 4h) | -3.7% | -3.7% | -8.2% | -3.1% |
| Recent year 1h (all 1h recent) | -7.4% | -7.4% | -9.2% | -7.0% |
| Recent year 4h (all 4h recent) | +1.1% | +1.1% | -1.9% | +1.6% |
| Recent majors (majors 1h recent) | -0.4% | -1.2% | -7.4% | +0.3% |
| Recent alts (alts 1h recent) | -3.0% | -3.1% | -8.8% | -1.9% |
| No mirror 1h (all 1h) | -0.5% | -0.7% | -10.3% | +0.8% |
| No mirror 4h (all 4h) | -0.6% | -0.6% | -8.7% | +0.4% |

Species teams on the test window: neural -2.5%; formula +19.0%; style +18.8%.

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
| Stablecoin supply 7d change | high | 32 | +0.31% | 0.66x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 0.99x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 45 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 46 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 934 |
| val drawdown | big losses in practice | 2207 |
| exposure | barely trading | 150 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 515 |
| months won | one lucky month carrying the rest | 1484 |
| up and down markets | only winning in one market direction | 606 |
| deflated Sharpe | best-of-many-tries luck | 3105 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1795 |
| both coin groups | edge on only a few coins | 563 |
| early and late | edge in only one stretch of time | 1081 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2492 |
| beats null | scores luck alone reaches on scrambled history | 2000 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.16 (Sharpe 0.26); Core 1h triplet reached val score -1.63 (Sharpe 0.84); 4h swing twin reached val score -1.77 (Sharpe 0.90); Majors 1h reached val score -1.09 (Sharpe 1.41). **The bar for real genomes: val score above -1.09.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.09 | 3.03 | 3.53 |
| formula | 2.94 | 1.34 | -0.37 |
| style | 2.47 | 1.51 | 0.21 |

## What works with what (ledger after 85 batch(es), older votes fade)

Worked best together: Autocorrelation 3d + Trade size surprise (-0.00); Coin news tone 7d + News: ETF & institutional (-0.00); Binance volume surprise + Elliott phase cos (-0.01); Daily pivot distance + Spot ETF net flows 5d (-0.01); Quarter-hour buying pressure 4h + RSI (-0.01); Last 15 min push + Return 3d (-0.01).

Did not work: DeFi TVL 7d change + Fear & Greed level (-207.90); Ichimoku cloud distance + Ichimoku tenkan-kijun (-185.17); Return 1d + Return 1h (-167.16); Bollinger %B + Trend 30d (vol-scaled) (-159.67); BTC 1d move + Trend 30d (vol-scaled) (-154.11); Bollinger %B + Quarter-hour buying pressure 4h (-151.23).

**Placebo check:** moon-phase inputs rank 6 and 84 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Spot ETF net flows 5d, Fibonacci level gap, Kurtosis 7d, Variance ratio (Hurst proxy), Relative strength 7d, News: ETF & institutional.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 160 | 7.25 | 0.45 |
| 1 | 250 | 9.63 | -2.99 |
| 2 | 170 | 6.30 | 0.44 |
| 3 | 310 | 2.26 | -1.09 |
| 4 | 160 | 6.90 | 0.40 |
| 5 | 530 | 2.55 | -1.13 |
| 6 | 290 | 7.01 | -1.10 |
| 7 | 250 | 5.84 | -1.39 |
| 8 | 170 | 8.79 | -0.42 |
| 9 | 110 | 4.88 | 0.61 |
| 10 | 610 | 1.37 | -0.89 |
| 11 | 810 | 6.23 | -1.20 |
| 12 | 370 | 6.44 | 0.07 |
| 13 | 390 | 2.48 | -1.72 |
| 14 | 270 | 5.11 | 0.85 |
| 15 | 200 | 5.57 | -0.86 |
| 16 | 190 | 5.36 | -1.00 |
| 17 | 190 | 4.47 | -1.01 |
| 18 | 820 | 3.44 | -1.21 |
| 19 | 90 | 5.72 | 0.73 |
| 20 | 130 | 8.05 | 0.08 |
| 21 | 130 | 9.07 | -2.86 |
| 22 | 130 | 4.49 | 0.94 |
| 23 | 130 | 1.06 | -0.85 |
| 24 | 90 | 6.61 | 0.56 |
| 25 | 550 | 2.92 | -1.11 |
| 26 | 300 | 0.47 | -1.34 |
| 27 | 260 | 7.40 | -1.80 |
| 28 | 240 | 3.29 | -1.85 |
| 29 | 130 | 1.44 | 0.74 |
| 30 | 820 | 7.52 | -0.10 |
| 31 | 870 | 7.40 | -2.66 |
| 32 | 870 | 4.23 | -0.40 |
| 33 | 2290 | 6.43 | -0.25 |
| 34 | 1400 | 7.56 | 0.48 |
| 35 | 1850 | 2.09 | -0.42 |
| 36 | 1350 | 5.28 | -0.12 |
| 37 | 650 | 1.42 | -1.01 |
| 38 | 560 | 8.06 | -0.22 |
| 39 | 570 | 3.90 | -0.08 |
| 40 | 320 | 7.47 | -0.06 |
| 41 | 330 | 7.95 | -3.15 |
| 42 | 320 | 7.32 | 0.64 |
| 43 | 530 | 1.70 | -1.02 |
| 44 | 280 | 6.07 | 0.28 |
| 45 | 490 | 3.91 | -1.12 |
| 46 | 270 | 2.51 | -0.99 |
| 47 | 200 | 3.58 | -1.73 |
| 48 | 150 | 5.94 | -0.22 |
| 49 | 110 | 5.96 | 0.38 |
| 50 | 480 | 20.78 | -0.73 |
| 51 | 500 | 21.82 | -4.56 |
| 52 | 300 | 9.73 | 0.42 |
| 53 | 470 | 7.60 | -2.45 |
| 54 | 270 | 11.75 | -0.08 |
| 55 | 650 | 5.26 | -1.76 |
| 56 | 420 | 5.80 | -1.34 |
| 57 | 270 | 7.46 | -2.36 |
| 58 | 270 | 9.24 | -2.04 |
| 59 | 200 | 9.46 | 0.32 |
| 60 | 2820 | 8.10 | -0.85 |
| 61 | 3100 | 6.80 | -1.17 |
| 62 | 1030 | 11.60 | 0.09 |
| 63 | 1380 | 14.62 | -3.64 |
| 64 | 1300 | 11.71 | -0.69 |
| 65 | 650 | 7.64 | -2.19 |
| 66 | 880 | 4.95 | -1.77 |
| 67 | 410 | 7.01 | -2.22 |
| 68 | 620 | 18.83 | -1.13 |
| 69 | 310 | 10.90 | 0.08 |
| 70 | 260 | 7.98 | 0.09 |
| 71 | 270 | 7.81 | -3.24 |
| 72 | 420 | 0.15 | -1.10 |
| 73 | 650 | 2.08 | -1.32 |
| 74 | 200 | 6.24 | 0.30 |
| 75 | 140 | 5.34 | -1.67 |
| 76 | 140 | 6.13 | 0.60 |
| 77 | 150 | 2.60 | -1.07 |
| 78 | 620 | 1.88 | -1.20 |
| 79 | 90 | 5.83 | 0.75 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.38). **0 of 106 signals passed** clearly; 14 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Long/short account ratio | sell high, buy low | 1.4 | 1.7 | +17% |
| Hour cos | buy high, sell low | 2.1 | 0.2 | +12% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.0 | 1.2 | +66% |
| Market dispersion | buy high, sell low | 2.0 | 0.1 | +8% |
| Halving cycle cos | buy high, sell low | 0.4 | 1.6 | +104% |
| VIX level | buy high, sell low | 0.5 | 1.4 | +64% |
| Regression slope 14d | buy high, sell low | 0.3 | 1.6 | +88% |
| Return 1h | sell high, buy low | 0.9 | 0.7 | +38% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.9 | 0.4 | +23% |
| Implied minus realised vol | sell high, buy low | 1.3 | 0.0 | +1% |
| Elliott phase cos | buy high, sell low | 0.9 | 0.2 | +5% |
| BTC 1h move | sell high, buy low | 0.9 | 0.2 | +11% |
| BTC implied vol (DVOL) | sell high, buy low | 0.7 | 0.1 | +4% |
| Wikipedia crypto attention | buy high, sell low | 0.3 | 0.3 | +18% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 6.0 luck checks failed on average, 275 beat the null, 19 passed all, their 40 best by practice score made a median -9.0% on the test (7% positive), best val score 0.94; without: 1200 genomes, 6.58 luck checks failed on average, 239 beat the null, 1 passed all, their 40 best by practice score made a median -5.8% on the test (20% positive), best val score 0.45.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -5.1% median on the test, 298 beat the null; without the data -5.8% median on the test, 306 beat the null.
