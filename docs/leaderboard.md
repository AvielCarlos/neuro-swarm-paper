# Overnight research leaderboard

History 2020-01-05 to 2026-10-25 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-25 to 2026-12-24** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.50.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -3.6% | -0.93 | 12.2% |
| Buy & hold, all 50 equal weight | -38.9% | -3.76 | 47.7% |
| Buy & hold, BTC | -39.0% | -4.08 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.21 | 2.41 | 2.00 | 0.56 | 14.1% | +10.0% | 2.69 | 5.5% | 83% | -0.04 | 46% |
| 2 | Core 1h twin 9 (crossbred) | neural | 2.28 | 2.59 | 1.97 | 0.66 | 9.7% | -1.0% | -0.19 | 8.1% | 78% | 0.05 | 47% |
| 3 | Core 1h twin 9 (crossbred) | neural | 2.35 | 2.44 | 2.26 | 0.58 | 11.8% | +9.4% | 2.34 | 5.3% | 81% | -0.06 | 46% |
| 4 | past best | neural | 2.21 | 2.38 | 2.04 | 0.55 | 13.3% | -12.0% | -2.81 | 17.2% | 74% | 0.23 | 48% |
| 5 | Bot styles 19 (crossbred) | neural | 2.25 | 2.53 | 1.97 | 0.63 | 12.8% | -0.9% | -0.15 | 9.2% | 81% | 0.02 | 43% |
| 6 | past best | neural | 2.29 | 2.78 | 1.81 | 0.76 | 14.9% | +10.6% | 2.44 | 6.9% | 81% | -0.15 | 47% |
| 7 | Core 1h twin 9 (crossbred) | neural | 2.28 | 2.42 | 2.14 | 0.57 | 14.2% | +7.5% | 1.75 | 6.4% | 72% | -0.07 | 48% |
| 8 | 4h swing twin 29 (crossbred) | neural | 2.13 | 2.57 | 1.69 | 0.65 | 16.6% | +1.8% | 0.54 | 12.1% | 76% | -0.03 | 49% |
| 9 | past best | neural | 2.44 | 2.65 | 2.22 | 0.69 | 14.9% | +0.4% | 0.23 | 9.1% | 85% | 0.14 | 48% |
| 10 | past best | neural | 2.31 | 2.24 | 2.37 | 0.46 | 14.0% | -15.6% | -3.31 | 19.8% | 78% | 0.27 | 48% |
| 11 | past best | neural | 2.20 | 2.68 | 1.72 | 0.71 | 10.7% | -4.4% | -0.92 | 11.4% | 80% | 0.15 | 45% |
| 12 | Core 1h twin 9 (crossbred) | neural | 1.97 | 2.35 | 1.58 | 0.53 | 14.2% | +8.8% | 2.06 | 5.7% | 81% | -0.08 | 47% |
| 13 | Bot styles 19 (crossbred) | neural | 1.88 | 2.10 | 1.66 | 0.38 | 12.2% | +8.7% | 2.09 | 6.0% | 78% | 0.00 | 47% |
| 14 | Bot styles 19 (crossbred) | neural | 2.08 | 2.60 | 1.56 | 0.67 | 12.6% | +10.0% | 2.42 | 8.4% | 80% | -0.06 | 49% |
| 15 | past best | neural | 2.26 | 2.69 | 1.84 | 0.71 | 15.7% | +10.2% | 2.51 | 5.1% | 80% | -0.05 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.73, 61% positive. Correlation between validation score and test Sharpe: -0.11 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Fear & Greed 7d change | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Long/short account ratio | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| S&P 500 5d return | 1.00 |
| XS rank 1d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| VIX level | 1.00 |
| Distance from 7d mean | 1.00 |
| Regression slope 3d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +6.7% return, Sharpe 2.83, max drawdown 3.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.30 | 83% | +13.7% | 4.54 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.82 | 80% | +2.5% | 0.74 |
| 3 | +2.93·[(Correlation to BTC 7d - Market dispersion)] +1.95·[DI+ minus DI-] +2.14·[Daily pivot distance] -0.41·[min(Open interest 1d change, Fear & Greed level)] (every 7d) | 0.72 | 50% | +3.3% | 1.92 |
| 4 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.48 | 72% | +9.3% | 3.16 |
| 5 | +3.19·[min(Fibonacci level gap, Wikipedia crypto attention)] +2.36·[DI+ minus DI-] +1.89·[Funding 7d avg when Wikipedia crypto attention > 0] -0.10·[BTC buying pressure 4h] (every 7d) | 0.84 | 63% | +4.0% | 2.13 |
| 6 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.58 | 72% | +4.7% | 1.31 |
| 7 | +1.02·[Moon phase cos (placebo) × Weekday cos] +11.98·[(Fear & Greed level - Fear & Greed 7d change)] +0.14·[min(News tone shift (24h vs 7d), VIX 5d change)] (every bar) | 1.47 | 67% | +13.3% | 2.91 |
| 8 | -5.70·[Nasdaq 5d return × Hour cos] -2.00·[Kaufman efficiency when Elliott leg extension > 0] -0.79·[Nasdaq 5d return × ADX trend strength] -12.91·[(Fear & Greed 7d change - News tone 24h)] (every 7d) | 1.58 | 76% | -5.0% | -0.79 |
| 9 | +7.84·[MACD hist] -0.44·[DeFi TVL 7d change] +3.36·[max(Elliott phase cos, Buying pressure 24h)] -0.29·[(Wikipedia crypto attention - Same-hour seasonality 60d)] (every 7d) | 0.74 | 59% | -1.6% | -1.89 |
| 10 | +0.67·[min(OBV trend, ADX trend strength)] +15.69·[(Fear & Greed level - Fear & Greed 7d change)] +1.08·[Skewness 7d when MACD hist > 0] +1.86·[max(Halving cycle sin, XS rank 30d return)] (every bar) | 1.28 | 61% | +1.8% | 0.59 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.8% return, Sharpe 0.45, max drawdown 3.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +9.95·Momentum rotation +8.15·Pairs / relative value -7.04·Moving-average trend +5.27·Trend-following +4.08·Grid (every 7d) | Majors 1h | 1.30 | 65% | -3.3% | -1.54 |
| 2 | -12.15·BTC lead-lag +10.48·Funding carry -5.72·Short-term reversal -3.71·RSI reversion +2.39·Cascade fade (every 7d) | Core 1h twin | 1.73 | 59% | +3.2% | 1.57 |
| 3 | -16.22·BTC lead-lag +8.54·Pairs / relative value -5.43·Short-term reversal +4.80·Trend-following -2.73·Hour-of-day seasonality (every 7d) | 4h swing twin | 1.59 | 70% | +10.1% | 3.44 |
| 4 | +5.19·Cascade fade -4.88·Grid -4.14·Short-term reversal -3.93·BTC lead-lag +3.50·Pairs / relative value (every 7d) | Bot styles | 1.98 | 70% | -2.2% | -1.21 |
| 5 | +12.45·Momentum rotation -10.96·BTC lead-lag +10.74·Funding carry -5.17·Moving-average trend +3.00·Mean reversion (every 7d) | Core 1h twin | 1.61 | 59% | -5.0% | -1.43 |
| 6 | +10.68·Pairs / relative value +10.68·Funding carry +9.42·Breakout +9.30·Cascade fade +7.93·Momentum rotation (every 7d) | Majors 1h | 1.70 | 57% | +5.6% | 2.59 |
| 7 | -7.19·BTC lead-lag +4.29·Momentum rotation -3.29·Short-term reversal +2.80·Trend-following -1.60·Breakout (every 7d) | Alts 4h | 1.75 | 65% | +2.9% | 1.07 |
| 8 | +4.21·Cascade fade -3.19·BTC lead-lag -2.44·Short-term reversal +1.84·Momentum rotation +1.49·Hour-of-day seasonality (every 7d) | Bot styles | 1.83 | 61% | -3.7% | -1.87 |
| 9 | -4.44·Short-term reversal -3.80·BTC lead-lag +3.72·Breakout +2.92·Mean reversion +2.83·Momentum rotation (every 7d) | Core 1h | 1.89 | 76% | -7.3% | -3.73 |
| 10 | +3.13·Cascade fade +2.93·Momentum rotation -2.83·BTC lead-lag -2.53·Short-term reversal -1.44·RSI reversion (every 7d) | Bot styles | 1.89 | 63% | -3.0% | -2.53 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -6.0% | -5.4% | -7.4% | -5.7% |
| Core 1h twin (all 1h) | +5.3% | +5.0% | -0.4% | +6.1% |
| Core 1h triplet (all 1h) | +6.9% | +6.7% | +7.0% | +7.1% |
| Bot styles (all 1h) | +5.9% | +5.5% | +3.7% | +6.3% |
| 4h swing (all 4h) | -1.8% | -1.8% | -0.8% | -2.0% |
| 4h swing twin (all 4h) | -2.9% | -2.9% | -5.7% | -2.6% |
| Majors 1h (majors 1h) | -2.0% | -0.2% | -4.2% | -1.6% |
| Majors 4h (majors 4h) | -3.7% | -3.7% | -8.6% | -2.8% |
| Alts 1h (alts 1h) | +8.8% | +10.5% | +4.8% | +9.1% |
| Alts 4h (alts 4h) | +2.2% | +2.2% | +0.6% | +2.5% |
| Recent year 1h (all 1h recent) | -1.5% | -0.9% | -4.8% | -1.0% |
| Recent year 4h (all 4h recent) | +3.4% | +3.4% | +7.5% | +2.8% |
| Recent majors (majors 1h recent) | +6.5% | +7.0% | +3.0% | +7.2% |
| Recent alts (alts 1h recent) | +2.2% | +2.2% | +0.6% | +2.5% |
| No mirror 1h (all 1h) | +11.7% | +11.3% | +4.8% | +12.6% |
| No mirror 4h (all 4h) | -4.6% | -4.6% | -8.0% | -4.1% |

Species teams on the test window: neural -3.6%; formula +6.7%; style +0.8%.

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

3180 genomes scored this batch. 2 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1017 |
| val drawdown | big losses in practice | 2007 |
| exposure | barely trading | 193 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 420 |
| months won | one lucky month carrying the rest | 1387 |
| up and down markets | only winning in one market direction | 660 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1835 |
| both coin groups | edge on only a few coins | 703 |
| early and late | edge in only one stretch of time | 1064 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3060 |
| beats null | scores luck alone reaches on scrambled history | 1801 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.52 (Sharpe 0.10); Core 1h triplet reached val score -1.74 (Sharpe 1.04); 4h swing twin reached val score -1.74 (Sharpe 0.73); Majors 1h reached val score -1.60 (Sharpe 0.18). **The bar for real genomes: val score above -1.60.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.86 | 4.12 | 3.67 |
| formula | 2.59 | 1.89 | 2.36 |
| style | 2.51 | 2.80 | 1.70 |

## What works with what (ledger after 53 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Kurtosis 7d + News: Hacks & exploits (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Coin Wikipedia attention + Spot ETF net flows 5d (-0.01); Last 15 min push + News: Lawsuits & fraud (-0.01); Coin news tone 7d + Volatility regime (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1848.28); 10y yield 5d change + US dollar 5d change (-780.89); Fear & Greed level + S&P 500 20d return (-681.08); 10y yield 5d change + Fear & Greed level (-543.88); Fear & Greed level + Nasdaq 5d return (-528.29); 10y yield 5d change + Wikipedia crypto attention (-514.17).

**Placebo check:** moon-phase inputs rank 9 and 80 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: BTC 1d move, Ichimoku tenkan-kijun, Regression projection 3d->1d, Variance ratio (Hurst proxy), ADX trend strength, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 160 | 4.64 | -1.20 |
| 1 | 240 | 6.42 | -3.00 |
| 2 | 160 | 5.50 | -0.10 |
| 3 | 310 | 2.14 | -0.45 |
| 4 | 160 | 4.35 | -0.28 |
| 5 | 520 | 2.78 | -0.82 |
| 6 | 280 | 3.79 | -0.33 |
| 7 | 240 | 3.83 | -1.68 |
| 8 | 170 | 8.30 | -0.72 |
| 9 | 120 | 3.60 | 0.41 |
| 10 | 600 | 5.08 | -0.88 |
| 11 | 790 | 2.63 | -1.28 |
| 12 | 360 | 9.02 | -0.84 |
| 13 | 380 | 3.51 | -1.74 |
| 14 | 270 | 5.19 | -0.05 |
| 15 | 190 | 6.34 | -0.43 |
| 16 | 190 | -0.88 | -0.62 |
| 17 | 190 | 0.22 | -0.36 |
| 18 | 820 | 4.57 | -1.20 |
| 19 | 90 | 5.38 | 0.29 |
| 20 | 160 | 6.77 | -1.07 |
| 21 | 250 | 5.78 | -2.54 |
| 22 | 160 | 3.68 | 0.07 |
| 23 | 310 | -1.87 | -0.74 |
| 24 | 150 | 4.58 | -0.01 |
| 25 | 620 | 4.78 | -1.24 |
| 26 | 150 | -0.18 | -0.35 |
| 27 | 140 | 3.56 | -1.89 |
| 28 | 140 | 4.64 | -1.83 |
| 29 | 90 | 6.23 | 0.28 |
| 30 | 620 | 6.85 | -1.69 |
| 31 | 790 | 6.20 | -2.94 |
| 32 | 770 | 4.21 | -1.58 |
| 33 | 1570 | 2.09 | -0.58 |
| 34 | 980 | 5.06 | -0.10 |
| 35 | 2120 | 3.56 | -1.32 |
| 36 | 740 | 2.33 | -0.57 |
| 37 | 470 | 3.67 | -1.68 |
| 38 | 470 | 7.29 | -1.24 |
| 39 | 400 | 6.78 | -0.90 |
| 40 | 140 | 6.00 | -0.56 |
| 41 | 140 | 7.69 | -2.94 |
| 42 | 140 | 5.32 | -0.01 |
| 43 | 150 | 4.93 | -1.18 |
| 44 | 100 | 4.00 | 0.02 |
| 45 | 900 | -0.03 | -1.29 |
| 46 | 680 | 4.21 | -0.54 |
| 47 | 400 | 6.46 | -1.77 |
| 48 | 400 | 8.43 | -1.23 |
| 49 | 310 | 4.92 | -0.28 |
| 50 | 170 | 12.65 | -1.11 |
| 51 | 170 | 12.92 | -3.49 |
| 52 | 120 | 10.03 | -0.03 |
| 53 | 130 | 5.64 | -2.21 |
| 54 | 90 | 7.10 | -0.18 |
| 55 | 620 | 2.79 | -1.25 |
| 56 | 150 | 7.13 | -1.58 |
| 57 | 140 | 5.67 | -2.26 |
| 58 | 140 | 7.77 | -2.72 |
| 59 | 90 | 7.12 | -2.00 |
| 60 | 2080 | 7.33 | -0.85 |
| 61 | 2940 | 6.87 | -3.49 |
| 62 | 830 | 10.87 | -0.68 |
| 63 | 1290 | 13.45 | -3.66 |
| 64 | 890 | 10.70 | -0.66 |
| 65 | 400 | 7.78 | -2.01 |
| 66 | 760 | 3.64 | -0.87 |
| 67 | 340 | 6.64 | -1.92 |
| 68 | 310 | 16.38 | -1.17 |
| 69 | 260 | 7.06 | -2.50 |
| 70 | 180 | 8.27 | -0.10 |
| 71 | 260 | 7.34 | -3.05 |
| 72 | 320 | 0.51 | -0.47 |
| 73 | 580 | 2.26 | -1.80 |
| 74 | 130 | 5.75 | -0.11 |
| 75 | 290 | 2.48 | -1.88 |
| 76 | 220 | 5.56 | -0.17 |
| 77 | 360 | 3.78 | -0.65 |
| 78 | 620 | 3.03 | -1.13 |
| 79 | 150 | 2.07 | -0.34 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.73). **0 of 106 signals passed** clearly; 17 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Return 7d | buy high, sell low | 0.5 | 2.1 | +110% |
| Hour sin | sell high, buy low | 1.4 | 1.1 | +68% |
| Hour cos | buy high, sell low | 1.4 | 1.1 | +68% |
| Market dispersion | buy high, sell low | 1.4 | 1.0 | +58% |
| Distance from 7d mean | buy high, sell low | 1.1 | 1.2 | +60% |
| Ichimoku cloud distance | buy high, sell low | 0.6 | 1.7 | +88% |
| Donchian position | buy high, sell low | 1.0 | 1.1 | +57% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.3 | 0.8 | +41% |
| Halving cycle cos | buy high, sell low | 0.5 | 1.6 | +93% |
| Same-hour seasonality 60d | buy high, sell low | 0.6 | 1.1 | +52% |
| Wikipedia crypto attention | buy high, sell low | 0.1 | 1.5 | +90% |
| Regression slope 14d | buy high, sell low | 0.2 | 1.4 | +72% |
| VIX level | buy high, sell low | 0.5 | 1.0 | +46% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.0 | 0.5 | +28% |
| Hacker News crypto attention | buy high, sell low | 0.5 | 0.8 | +45% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 1.0 | 0.3 | +5% |
| Elliott phase cos | buy high, sell low | 0.2 | 0.9 | +20% |
| Weekday cos | sell high, buy low | 0.1 | 1.0 | +59% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 5.11 luck checks failed on average, 615 beat the null, 0 passed all, their 40 best by practice score made a median -6.0% on the test (30% positive), best val score 0.07; without: 1200 genomes, 6.92 luck checks failed on average, 181 beat the null, 0 passed all, their 40 best by practice score made a median -0.6% on the test (45% positive), best val score -0.1.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -2.8% median on the test, 314 beat the null; without the data -4.1% median on the test, 194 beat the null.
