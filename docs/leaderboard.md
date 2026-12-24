# Overnight research leaderboard

History 2020-01-05 to 2026-10-25 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-25 to 2026-12-24** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.59.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -1.6% | -0.49 | 8.1% |
| Buy & hold, all 50 equal weight | -39.6% | -3.86 | 47.7% |
| Buy & hold, BTC | -39.6% | -4.17 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.05 | 2.49 | 1.60 | 0.61 | 10.7% | -3.1% | -0.60 | 11.5% | 74% | 0.14 | 45% |
| 2 | Alts 1h 44 (crossbred) | neural | 1.97 | 2.28 | 1.65 | 0.48 | 11.5% | -3.1% | -0.75 | 9.9% | 72% | 0.13 | 47% |
| 3 | past best | neural | 1.93 | 1.90 | 1.95 | 0.27 | 12.1% | -10.0% | -2.38 | 16.4% | 70% | 0.24 | 47% |
| 4 | past best | neural | 1.89 | 2.05 | 1.72 | 0.35 | 11.4% | +12.8% | 3.22 | 5.5% | 70% | -0.03 | 49% |
| 5 | past best | neural | 2.23 | 2.66 | 1.80 | 0.70 | 15.8% | +10.8% | 2.65 | 5.1% | 78% | -0.05 | 48% |
| 6 | Core 1h 2 (chop) | neural | 2.21 | 2.21 | 2.21 | 0.44 | 13.3% | -15.3% | -3.24 | 19.9% | 74% | 0.28 | 48% |
| 7 | past best | neural | 1.93 | 1.92 | 1.94 | 0.28 | 12.2% | -8.6% | -2.23 | 15.8% | 67% | 0.18 | 46% |
| 8 | Core 1h twin 9 (crossbred) | neural | 1.96 | 2.52 | 1.40 | 0.62 | 15.3% | +6.9% | 1.83 | 7.2% | 80% | -0.00 | 48% |
| 9 | past best | neural | 1.96 | 2.27 | 1.65 | 0.48 | 13.7% | -3.0% | -0.75 | 9.7% | 74% | 0.07 | 47% |
| 10 | Alts 4h 49 (crossbred) | neural | 1.97 | 2.00 | 1.93 | 0.32 | 11.2% | +1.9% | 0.64 | 6.1% | 72% | 0.11 | 41% |
| 11 | Core 1h triplet 14 (crossbred) | neural | 2.04 | 2.15 | 1.93 | 0.41 | 14.0% | +10.6% | 2.82 | 5.5% | 78% | -0.05 | 46% |
| 12 | past best | neural | 1.86 | 2.15 | 1.57 | 0.41 | 13.4% | +4.6% | 1.22 | 7.0% | 78% | 0.05 | 48% |
| 13 | Recent year 1h 54 (crossbred) | neural | 1.67 | 1.79 | 1.55 | 0.22 | 15.0% | -5.2% | -1.29 | 14.2% | 69% | 0.22 | 47% |
| 14 | past best | neural | 1.92 | 2.04 | 1.81 | 0.34 | 12.0% | +2.5% | 0.73 | 7.6% | 74% | 0.05 | 46% |
| 15 | Core 1h twin 9 (crossbred) | neural | 2.09 | 2.21 | 1.98 | 0.44 | 13.2% | +2.7% | 0.87 | 8.1% | 78% | 0.05 | 46% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.35, 55% positive. Correlation between validation score and test Sharpe: -0.17 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| S&P 500 5d return | 1.00 |
| Long/short account ratio | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Daily pivot distance | 1.00 |
| XS rank 1d return | 1.00 |
| Funding rate | 1.00 |
| BTC hash rate 14d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +3.8% return, Sharpe 1.93, max drawdown 2.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.36 | 85% | +13.7% | 4.56 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.79 | 78% | +2.7% | 0.77 |
| 3 | -1.61·[(Return 4h - MACD hist)] +0.46·[Correlation to BTC 7d] +1.26·[(Return 12h - Fear & Greed level)] -14.24·[(10y yield 5d change - US dollar 5d change)] (every 7d) | 1.27 | 67% | -9.5% | -2.94 |
| 4 | +0.85·[Buying pressure 4h] +0.83·[Coinbase premium vs market] +9.47·[(Funding 7d avg - 10y yield 5d change)] +0.40·[max(Halving cycle cos, Relative strength 7d)] (every 3d) | 0.86 | 54% | +2.8% | 0.95 |
| 5 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.48 | 69% | +9.3% | 3.16 |
| 6 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.56 | 69% | +4.7% | 1.33 |
| 7 | -0.65·[Halving cycle cos × Weekday sin] -0.76·[(BTC implied vol (DVOL) - MACD hist)] +13.26·[(Fear & Greed level - Fear & Greed 7d change)] +0.38·[S&P 500 5d return × Long/short account ratio] (every bar) | 1.41 | 63% | +12.2% | 2.53 |
| 8 | +1.02·[Moon phase cos (placebo) × Weekday cos] +11.98·[(Fear & Greed level - Fear & Greed 7d change)] +0.14·[min(News tone shift (24h vs 7d), VIX 5d change)] (every bar) | 1.48 | 65% | +13.3% | 2.93 |
| 9 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.33 | 65% | +8.7% | 2.75 |
| 10 | -0.88·[Halving cycle cos × DI+ minus DI-] -0.26·[max(Permutation entropy 2d, Daily pivot distance)] +20.58·[(Fear & Greed level - Fear & Greed 7d change)] -1.69·[max(Volatility regime, Kaufman efficiency)] (every bar) | 1.42 | 69% | +11.7% | 3.72 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +5.8% return, Sharpe 3.18, max drawdown 2.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.92·Short-term reversal +2.87·Trend-following -2.28·Moving-average trend +2.26·Mean reversion +2.07·Funding carry (every 7d) | Past best | 1.61 | 59% | +8.8% | 3.23 |
| 2 | +9.30·Breakout -8.83·Grid +6.84·Funding carry +6.55·RSI reversion -6.53·Moving-average trend (every 7d) | Past best | 1.46 | 63% | +5.7% | 4.22 |
| 3 | -28.78·Grid -18.99·Moving-average trend +14.19·Momentum rotation +9.94·RSI reversion +9.61·Trend-following (every 7d) | 4h swing twin | 1.23 | 57% | +8.0% | 3.18 |
| 4 | -27.23·Grid -19.54·Moving-average trend +13.59·Momentum rotation -9.11·BTC lead-lag +8.18·RSI reversion (every 7d) | Past best | 1.17 | 59% | +2.5% | 1.99 |
| 5 | -27.89·Grid -21.96·Moving-average trend +13.94·Momentum rotation +13.66·RSI reversion -11.61·BTC lead-lag (every 7d) | Past best | 1.40 | 65% | +3.0% | 1.61 |
| 6 | -5.00·RSI reversion +4.52·Moving-average trend +4.25·Hour-of-day seasonality +1.23·DCA (buy the dip) -1.12·Grid (every 7d) | Bot styles | 0.00 | 46% | -2.1% | -1.57 |
| 7 | +14.98·RSI reversion +10.24·Pairs / relative value -9.26·Moving-average trend -9.04·Grid +6.94·Breakout (every 7d) | Past best | 1.03 | 61% | +5.0% | 1.66 |
| 8 | +17.44·RSI reversion +9.54·Trend-following +8.78·Breakout +5.22·Cascade fade -5.03·Funding carry (every 7d) | Core 1h triplet | 0.29 | 54% | +2.0% | 1.42 |
| 9 | -21.78·Moving-average trend -18.00·Grid -15.48·BTC lead-lag +13.63·Momentum rotation -10.50·Short-term reversal (every 7d) | Past best | 1.40 | 63% | +0.9% | 0.66 |
| 10 | -21.78·Moving-average trend -18.00·Grid -15.37·BTC lead-lag +13.62·Momentum rotation -10.39·Short-term reversal (every 7d) | Past best | 1.40 | 63% | +0.9% | 0.64 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -11.6% | -9.1% | -15.9% | -11.2% |
| Core 1h twin (all 1h) | +4.4% | +4.5% | -1.9% | +5.4% |
| Core 1h triplet (all 1h) | +10.8% | +10.3% | +6.7% | +11.2% |
| Bot styles (all 1h) | +5.0% | +5.0% | -1.7% | +5.8% |
| 4h swing (all 4h) | -2.3% | -2.3% | -6.5% | -1.8% |
| 4h swing twin (all 4h) | -0.2% | -0.2% | -4.6% | +0.4% |
| Majors 1h (majors 1h) | -5.1% | -3.6% | -12.6% | -4.3% |
| Majors 4h (majors 4h) | +7.3% | +7.3% | +10.2% | +7.3% |
| Alts 1h (alts 1h) | -6.3% | -4.5% | -10.5% | -5.5% |
| Alts 4h (alts 4h) | +9.4% | +9.4% | +7.6% | +9.8% |
| Recent year 1h (all 1h recent) | -3.0% | -3.5% | -0.8% | -3.0% |
| Recent year 4h (all 4h recent) | -2.3% | -2.3% | -1.5% | -2.2% |
| Recent majors (majors 1h recent) | +10.7% | +10.4% | +11.4% | +10.6% |
| Recent alts (alts 1h recent) | +4.1% | +4.1% | +5.2% | +4.1% |
| No mirror 1h (all 1h) | +2.3% | +2.4% | -1.4% | +2.8% |
| No mirror 4h (all 4h) | -6.6% | -6.6% | -7.6% | -6.4% |

Species teams on the test window: neural -1.6%; formula +3.8%; style +5.8%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 88 | +0.69% | 1.23x |
| Implied minus realised vol | low | 22 | -0.67% | 1.86x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 35 | -0.42% | 1.19x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Stablecoin supply 7d change | high | 33 | +0.30% | 0.65x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 3 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1727 |
| val drawdown | big losses in practice | 2129 |
| exposure | barely trading | 225 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 790 |
| months won | one lucky month carrying the rest | 2029 |
| up and down markets | only winning in one market direction | 1351 |
| deflated Sharpe | best-of-many-tries luck | 3177 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2289 |
| both coin groups | edge on only a few coins | 1300 |
| early and late | edge in only one stretch of time | 1699 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3078 |
| beats null | scores luck alone reaches on scrambled history | 2560 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.87 (Sharpe -0.36); Core 1h triplet reached val score -2.42 (Sharpe 0.37); 4h swing twin reached val score -2.29 (Sharpe -0.36); Majors 1h reached val score -1.15 (Sharpe 0.78). **The bar for real genomes: val score above -1.15.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.88 | 4.12 | 3.17 |
| formula | 3.15 | 2.44 | 2.51 |
| style | 3.87 | 2.26 | 0.16 |

## What works with what (ledger after 52 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Kurtosis 7d + News: Hacks & exploits (-0.00); Same-hour seasonality 60d + Variance ratio (Hurst proxy) (-0.00); Elliott leg vs prior same-dir + Hacker News crypto attention (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.01); Coin Wikipedia attention + Volume surprise (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1847.77); 10y yield 5d change + US dollar 5d change (-873.56); Fear & Greed level + S&P 500 20d return (-801.27); 10y yield 5d change + Fear & Greed level (-639.86); Fear & Greed level + Nasdaq 5d return (-621.52); 10y yield 5d change + Wikipedia crypto attention (-604.91).

**Placebo check:** moon-phase inputs rank 7 and 83 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Ichimoku tenkan-kijun, BTC 1d move, Variance ratio (Hurst proxy), Regression projection 3d->1d, ADX trend strength, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 210 | 8.02 | -1.23 |
| 1 | 230 | 5.72 | -2.64 |
| 2 | 220 | 8.64 | 0.23 |
| 3 | 360 | 1.65 | -1.82 |
| 4 | 190 | 7.21 | -0.38 |
| 5 | 620 | 1.38 | -1.70 |
| 6 | 150 | 1.78 | -1.74 |
| 7 | 140 | 3.92 | -1.57 |
| 8 | 140 | 5.29 | -1.42 |
| 9 | 90 | 3.14 | 0.13 |
| 10 | 330 | 2.56 | -1.50 |
| 11 | 620 | 2.42 | -1.52 |
| 12 | 180 | 6.62 | -0.09 |
| 13 | 260 | 2.78 | -2.42 |
| 14 | 140 | 3.00 | 0.10 |
| 15 | 200 | 2.29 | -1.46 |
| 16 | 200 | 2.15 | -1.75 |
| 17 | 200 | 0.70 | -2.19 |
| 18 | 870 | 3.18 | -1.58 |
| 19 | 90 | 1.80 | -0.69 |
| 20 | 130 | 5.43 | -1.39 |
| 21 | 130 | 7.78 | -3.29 |
| 22 | 130 | 6.39 | -0.05 |
| 23 | 130 | 2.32 | -1.69 |
| 24 | 90 | 0.82 | -0.39 |
| 25 | 640 | 1.31 | -1.75 |
| 26 | 150 | 0.38 | -1.28 |
| 27 | 140 | 2.59 | -2.22 |
| 28 | 140 | 1.07 | -2.37 |
| 29 | 90 | 3.90 | -0.80 |
| 30 | 660 | 8.28 | -1.67 |
| 31 | 700 | 7.92 | -3.16 |
| 32 | 700 | 5.46 | -0.74 |
| 33 | 1520 | 0.90 | -1.27 |
| 34 | 950 | 8.12 | -0.53 |
| 35 | 2140 | 3.25 | -0.96 |
| 36 | 740 | 3.06 | -1.08 |
| 37 | 460 | 3.17 | -1.65 |
| 38 | 460 | 10.49 | -0.70 |
| 39 | 400 | 6.08 | -0.82 |
| 40 | 120 | 7.27 | -0.56 |
| 41 | 180 | 7.65 | -2.49 |
| 42 | 130 | 6.70 | -0.29 |
| 43 | 230 | 1.03 | -1.81 |
| 44 | 110 | 7.12 | 0.35 |
| 45 | 700 | 3.10 | -1.75 |
| 46 | 460 | 1.62 | -1.87 |
| 47 | 290 | 3.12 | -1.75 |
| 48 | 290 | 8.40 | -1.19 |
| 49 | 210 | 5.20 | -0.07 |
| 50 | 180 | 14.32 | -0.60 |
| 51 | 270 | 14.41 | -4.12 |
| 52 | 120 | 8.30 | 0.06 |
| 53 | 240 | 4.99 | -3.15 |
| 54 | 110 | 7.51 | 0.08 |
| 55 | 620 | 3.02 | -2.82 |
| 56 | 150 | 5.20 | -2.79 |
| 57 | 140 | 6.43 | -1.39 |
| 58 | 140 | 6.87 | -3.37 |
| 59 | 90 | 6.68 | -2.20 |
| 60 | 2780 | 7.42 | -2.20 |
| 61 | 3320 | 8.24 | -3.14 |
| 62 | 1030 | 11.60 | -0.98 |
| 63 | 1210 | 13.26 | -3.27 |
| 64 | 1350 | 11.52 | -1.87 |
| 65 | 300 | 5.19 | -2.20 |
| 66 | 570 | 5.25 | -0.81 |
| 67 | 260 | 8.59 | -3.02 |
| 68 | 210 | 16.46 | -1.88 |
| 69 | 190 | 8.32 | -3.34 |
| 70 | 140 | 7.84 | -0.21 |
| 71 | 140 | 5.98 | -3.25 |
| 72 | 150 | 0.23 | -1.80 |
| 73 | 620 | 1.07 | -1.84 |
| 74 | 90 | 5.02 | -0.21 |
| 75 | 200 | 4.68 | -2.11 |
| 76 | 140 | 5.56 | -0.25 |
| 77 | 270 | 2.46 | -2.15 |
| 78 | 460 | 1.83 | -1.76 |
| 79 | 110 | 2.91 | -0.23 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.41). **0 of 106 signals passed** clearly; 18 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Implied minus realised vol | sell high, buy low | 1.8 | 1.3 | +33% |
| Market dispersion | buy high, sell low | 1.4 | 1.2 | +76% |
| Hour sin | sell high, buy low | 1.4 | 1.1 | +72% |
| Halving cycle cos | buy high, sell low | 0.6 | 1.4 | +87% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.1 | 0.8 | +46% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.8 | +46% |
| Return 7d | buy high, sell low | 0.0 | 1.5 | +83% |
| Regression slope 14d | buy high, sell low | 0.1 | 1.3 | +74% |
| VIX level | buy high, sell low | 0.3 | 1.1 | +51% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 1.0 | 0.3 | +7% |
| Elliott phase cos | buy high, sell low | 0.3 | 1.0 | +26% |
| Same-hour seasonality 60d | buy high, sell low | 1.0 | 0.1 | +6% |
| Wikipedia crypto attention | buy high, sell low | 0.2 | 0.9 | +58% |
| Distance from 7d mean | buy high, sell low | 0.2 | 0.8 | +47% |
| XS rank 30d return | buy high, sell low | 0.8 | 0.1 | +3% |
| XS rank 30d return | buy high, sell low vs other coins | 0.8 | 0.1 | +3% |
| BTC implied vol (DVOL) | sell high, buy low | 0.3 | 0.6 | +15% |
| Donchian position | buy high, sell low | 0.1 | 0.8 | +41% |
| Funding 7d avg | sell high, buy low | 0.5 | 0.4 | +11% |
| Hour cos | sell high, buy low | 0.4 | 0.5 | +0% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 8.32 luck checks failed on average, 14 beat the null, 0 passed all, their 40 best by practice score made a median +0.3% on the test (50% positive), best val score -0.21; without: 1200 genomes, 7.65 luck checks failed on average, 206 beat the null, 1 passed all, their 40 best by practice score made a median -7.6% on the test (17% positive), best val score 0.23.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -2.4% median on the test, 110 beat the null; without the data -2.5% median on the test, 114 beat the null.
