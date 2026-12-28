# Overnight research leaderboard

History 2020-01-09 to 2026-10-29 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-29 to 2026-12-28** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.18.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.6% | 1.51 | 7.0% |
| Buy & hold, all 50 equal weight | -41.8% | -4.23 | 46.1% |
| Buy & hold, BTC | -40.1% | -4.22 | 48.9% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Recent year 4h 59 (crossbred) | neural | 2.79 | 3.09 | 2.48 | 0.88 | 14.3% | +10.9% | 2.90 | 7.4% | 80% | 0.09 | 46% |
| 2 | Core 1h triplet 14 (crossbred) | neural | 2.74 | 2.99 | 2.49 | 0.85 | 12.1% | -5.1% | -1.01 | 16.7% | 80% | 0.18 | 49% |
| 3 | Recent year 4h 59 (crossbred) | neural | 2.90 | 3.36 | 2.44 | 0.94 | 13.8% | +2.8% | 0.88 | 7.9% | 91% | 0.08 | 49% |
| 4 | past best | neural | 2.40 | 2.24 | 2.55 | 0.46 | 12.3% | +1.9% | 0.65 | 8.8% | 80% | 0.09 | 47% |
| 5 | past best | neural | 2.59 | 3.21 | 1.97 | 0.91 | 9.8% | +1.3% | 0.54 | 7.4% | 81% | 0.09 | 37% |
| 6 | past best | neural | 2.74 | 2.98 | 2.50 | 0.84 | 10.1% | +12.2% | 3.23 | 5.0% | 78% | 0.02 | 48% |
| 7 | past best | neural | 2.65 | 2.88 | 2.42 | 0.80 | 10.5% | +5.0% | 1.43 | 5.6% | 78% | 0.03 | 46% |
| 8 | past best | neural | 2.60 | 2.51 | 2.69 | 0.62 | 12.2% | +3.5% | 1.04 | 13.4% | 72% | 0.17 | 46% |
| 9 | past best | neural | 2.93 | 3.48 | 2.38 | 0.96 | 11.3% | -1.8% | -0.36 | 10.6% | 87% | 0.11 | 49% |
| 10 | past best | neural | 2.55 | 2.65 | 2.46 | 0.69 | 12.9% | -6.7% | -1.83 | 14.7% | 78% | 0.24 | 47% |
| 11 | past best | neural | 2.78 | 3.17 | 2.40 | 0.90 | 13.4% | +1.9% | 0.61 | 11.2% | 80% | 0.15 | 48% |
| 12 | past best | neural | 2.74 | 3.17 | 2.32 | 0.90 | 10.9% | -3.7% | -0.91 | 11.9% | 78% | 0.22 | 48% |
| 13 | Bot styles 19 (crossbred) | neural | 2.88 | 3.17 | 2.60 | 0.90 | 13.2% | +7.5% | 2.18 | 6.1% | 81% | 0.05 | 47% |
| 14 | past best | neural | 2.53 | 2.57 | 2.49 | 0.65 | 11.9% | -1.7% | -0.31 | 12.6% | 81% | 0.17 | 49% |
| 15 | Core 1h twin 9 (crossbred) | neural | 2.82 | 2.67 | 2.96 | 0.70 | 8.4% | +6.8% | 2.00 | 5.3% | 76% | 0.04 | 42% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.39, 55% positive. Correlation between validation score and test Sharpe: -0.30 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Distance from 7d mean | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| 10y yield 5d change | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding carry vs market | 1.00 |
| Volatility regime | 1.00 |
| Wikipedia crypto attention | 1.00 |
| VIX level | 1.00 |
| S&P 500 5d return | 1.00 |
| Daily pivot distance | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Funding rate | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +17.7% return, Sharpe 4.53, max drawdown 4.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.72·[(Halving cycle cos - Funding rate)] -1.00·[min(Volume surprise, Return 1h)] +3.55·[Fear & Greed level] -0.90·[(BTC on-chain transactions 7d change - Return 7d)] (every 7d) | 1.49 | 70% | +17.6% | 4.63 |
| 2 | +1.03·[min(Hour sin, Coin news mentions 7d)] +1.81·[min(S&P 500 20d return, Fear & Greed level)] +6.08·[max(Trend 30d (vol-scaled), Hour cos)] (every 7d) | 1.22 | 65% | +14.2% | 4.51 |
| 3 | -0.39·[XS rank 30d return] -0.33·[(XS rank 1d return - Ichimoku cloud distance)] -0.20·[(MACD hist - Weekday sin)] +3.64·[Trend 30d (vol-scaled)] (every 7d) | 0.86 | 52% | +21.4% | 4.97 |
| 4 | +1.32·[(Margin longs vs shorts 7d change - Return 3d)] -0.84·[Funding 7d avg × XS rank 30d return] +1.75·[OBV trend when Fibonacci level gap > 0] +2.84·[Trend 30d (vol-scaled)] (every 7d) | 0.76 | 57% | +19.8% | 4.71 |
| 5 | -8.53·[(Return 1h - Fear & Greed level)] +0.57·[Fibonacci level gap] -3.43·[max(Halving cycle sin, Kaufman efficiency)] +4.11·[Trend 30d (vol-scaled)] (every 7d) | 1.32 | 72% | +15.2% | 3.30 |
| 6 | -0.06·[min(Return 1d, BTC 1d move)] +1.08·[Fear & Greed level] +0.23·[max(Regression projection 14d->3d, Stablecoin supply 7d change)] -1.61·[VIX level] (every 7d) | 1.52 | 70% | +16.1% | 4.41 |
| 7 | -0.34·[(News: ETF & institutional - Quarter-hour buying pressure 4h)] -1.78·[(Buying pressure 24h - Weekday cos)] +7.50·[Trend 30d (vol-scaled)] -1.76·[Coin Wikipedia attention × Trend 30d (vol-scaled)] (every 7d) | 0.80 | 50% | +17.8% | 4.73 |
| 8 | -2.58·[(Coin news tone 7d - Fear & Greed level)] +6.02·[Spot ETF net flows 5d × News: Lawsuits & fraud] +0.99·[Fear & Greed 7d change] -1.33·[Moon phase sin (placebo) when MACD hist > 0] (every 7d) | 1.37 | 72% | +11.7% | 4.19 |
| 9 | +3.90·[Trend 30d (vol-scaled)] -0.77·[(Volatility of volatility - Daily pivot distance)] +0.32·[Variance ratio (Hurst proxy) × Relative strength 7d] -1.04·[Fibonacci level gap when Hacker News crypto attention > 0] (every 7d) | 0.94 | 54% | +32.7% | 4.97 |
| 10 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.20 | 65% | +14.2% | 5.03 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +17.0% return, Sharpe 4.84, max drawdown 3.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +12.13·Trend-following +2.19·Mean reversion -1.87·Hour-of-day seasonality -1.27·Funding carry -1.18·Short-term reversal (every 7d) | No mirror 1h | 1.09 | 54% | +18.0% | 5.08 |
| 2 | -16.43·Cascade fade +7.93·Funding carry +6.99·RSI reversion +4.77·Hour-of-day seasonality +3.36·Trend-following (every 7d) | Bot styles | 1.01 | 57% | +13.6% | 4.41 |
| 3 | +4.98·Trend-following +1.33·Short-term reversal +1.19·Funding carry -0.93·Hour-of-day seasonality -0.88·Grid (every 7d) | Past best | 0.85 | 54% | +22.8% | 4.80 |
| 4 | +4.24·Trend-following -3.41·Cascade fade -2.33·Short-term reversal +1.97·BTC lead-lag -1.41·Hour-of-day seasonality (every 7d) | Past best | 0.86 | 54% | +13.6% | 4.96 |
| 5 | -7.39·Cascade fade +7.14·Trend-following +5.21·Funding carry +2.80·BTC lead-lag +2.72·Mean reversion (every 7d) | Alts 4h | 0.83 | 54% | +16.5% | 4.31 |
| 6 | +9.23·Trend-following +6.00·Funding carry +3.56·BTC lead-lag +1.60·Breakout +1.11·Short-term reversal (every 3d) | Core 1h twin | 1.04 | 61% | +25.6% | 4.29 |
| 7 | +4.92·Trend-following -3.18·Cascade fade +2.30·BTC lead-lag +1.94·Pairs / relative value -1.38·DCA (buy the dip) (every 7d) | Alts 4h | 1.41 | 76% | +18.7% | 4.60 |
| 8 | +6.62·Trend-following +4.16·Hour-of-day seasonality -3.83·Momentum rotation +3.61·RSI reversion -2.03·Pairs / relative value (every 7d) | Bot styles | 0.74 | 50% | +11.4% | 3.76 |
| 9 | -11.97·Cascade fade +10.33·Funding carry +5.70·RSI reversion -5.41·Breakout -5.15·Mean reversion (every 7d) | Bot styles | 1.03 | 59% | +4.9% | 2.84 |
| 10 | +7.15·Trend-following +2.92·Short-term reversal -2.89·Cascade fade +1.38·RSI reversion +1.26·Hour-of-day seasonality (every 7d) | Alts 4h | 0.86 | 54% | +29.8% | 4.74 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +0.9% | +0.9% | -8.1% | +1.7% |
| Core 1h twin (all 1h) | +5.7% | +5.7% | -8.8% | +7.3% |
| Core 1h triplet (all 1h) | +1.0% | +1.0% | -8.0% | +2.0% |
| Bot styles (all 1h) | -0.6% | -0.6% | -1.0% | -0.6% |
| 4h swing (all 4h) | -4.3% | -4.3% | -10.6% | -3.3% |
| 4h swing twin (all 4h) | -1.5% | -1.5% | -7.2% | -0.5% |
| Majors 1h (majors 1h) | +0.7% | +0.7% | -7.7% | +1.9% |
| Majors 4h (majors 4h) | -2.7% | -2.7% | -13.1% | -1.6% |
| Alts 1h (alts 1h) | -5.7% | -5.7% | -12.6% | -4.6% |
| Alts 4h (alts 4h) | +3.1% | +3.1% | -3.1% | +4.0% |
| Recent year 1h (all 1h recent) | +1.3% | +1.3% | -3.5% | +2.4% |
| Recent year 4h (all 4h recent) | +3.8% | +3.8% | +3.3% | +3.9% |
| Recent majors (majors 1h recent) | +1.5% | +1.5% | -1.8% | +2.2% |
| Recent alts (alts 1h recent) | +5.0% | +5.0% | +0.5% | +5.8% |
| No mirror 1h (all 1h) | -2.5% | -2.1% | -7.1% | -1.6% |
| No mirror 4h (all 4h) | +2.4% | +2.4% | -0.5% | +2.9% |

Species teams on the test window: neural +4.6%; formula +17.7%; style +17.0%.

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

3180 genomes scored this batch. 148 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1219 |
| val drawdown | big losses in practice | 1947 |
| exposure | barely trading | 135 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 591 |
| months won | one lucky month carrying the rest | 1655 |
| up and down markets | only winning in one market direction | 738 |
| deflated Sharpe | best-of-many-tries luck | 2976 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1789 |
| both coin groups | edge on only a few coins | 759 |
| early and late | edge in only one stretch of time | 1321 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2249 |
| beats null | scores luck alone reaches on scrambled history | 1819 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.21 (Sharpe 0.54); Core 1h triplet reached val score -1.57 (Sharpe 0.28); 4h swing twin reached val score -1.31 (Sharpe 0.86); Majors 1h reached val score -1.95 (Sharpe 0.50). **The bar for real genomes: val score above -1.31.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.78 | 3.16 | 3.68 |
| formula | 2.69 | 1.65 | 0.00 |
| style | 3.04 | 1.63 | -0.50 |

## What works with what (ledger after 83 batch(es), older votes fade)

Worked best together: Autocorrelation 3d + Trade size surprise (-0.00); Coin news tone 7d + News: ETF & institutional (-0.00); Binance volume surprise + Elliott phase cos (-0.01); Coin Wikipedia attention + Permutation entropy 2d (-0.01); Daily pivot distance + Spot ETF net flows 5d (-0.01); Quarter-hour buying pressure 4h + RSI (-0.01).

Did not work: Ichimoku cloud distance + Ichimoku tenkan-kijun (-255.31); DeFi TVL 7d change + Fear & Greed level (-240.68); Bollinger %B + Trend 30d (vol-scaled) (-206.35); BTC 1d move + Trend 30d (vol-scaled) (-197.46); Return 1d + Return 1h (-191.16); Regression projection 3d->1d + Return 1h (-178.06).

**Placebo check:** moon-phase inputs rank 5 and 82 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression projection 3d->1d, Variance ratio (Hurst proxy), Fibonacci level gap, BTC 1d move, Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 8.47 | 0.18 |
| 1 | 130 | 6.29 | -2.60 |
| 2 | 120 | 4.88 | 0.57 |
| 3 | 130 | 3.58 | -1.18 |
| 4 | 90 | 2.66 | 0.58 |
| 5 | 680 | 7.09 | -1.57 |
| 6 | 380 | 0.38 | -0.97 |
| 7 | 300 | 4.20 | -1.89 |
| 8 | 210 | 8.16 | 0.02 |
| 9 | 160 | 4.76 | 0.70 |
| 10 | 150 | 2.25 | -1.16 |
| 11 | 610 | 4.98 | -1.18 |
| 12 | 140 | 6.64 | 0.25 |
| 13 | 140 | 4.93 | -1.64 |
| 14 | 90 | 5.69 | 0.82 |
| 15 | 930 | 2.01 | -0.80 |
| 16 | 930 | 2.13 | -1.09 |
| 17 | 930 | 3.93 | -0.99 |
| 18 | 1270 | 3.72 | -1.26 |
| 19 | 270 | 9.27 | 0.71 |
| 20 | 140 | 7.27 | 0.25 |
| 21 | 200 | 9.32 | -2.63 |
| 22 | 140 | 7.06 | 0.42 |
| 23 | 230 | 0.24 | -1.20 |
| 24 | 110 | 5.29 | 0.67 |
| 25 | 640 | 3.10 | -1.29 |
| 26 | 420 | 2.36 | -1.02 |
| 27 | 270 | 5.94 | -1.69 |
| 28 | 270 | 1.07 | -1.41 |
| 29 | 200 | 5.79 | 0.62 |
| 30 | 400 | 11.02 | -1.11 |
| 31 | 400 | 9.45 | -2.70 |
| 32 | 400 | 2.80 | -2.24 |
| 33 | 630 | 5.13 | -0.72 |
| 34 | 400 | 6.60 | 0.28 |
| 35 | 3110 | 1.50 | -0.62 |
| 36 | 2790 | 4.47 | -0.21 |
| 37 | 1090 | 4.07 | -0.91 |
| 38 | 1070 | 6.96 | -0.90 |
| 39 | 1370 | 2.20 | -0.06 |
| 40 | 160 | 7.79 | -0.08 |
| 41 | 270 | 7.55 | -2.07 |
| 42 | 200 | 6.35 | 0.49 |
| 43 | 310 | 1.17 | -1.27 |
| 44 | 180 | 6.82 | 0.45 |
| 45 | 570 | 1.41 | -1.01 |
| 46 | 300 | 3.93 | -1.08 |
| 47 | 260 | 4.22 | -1.72 |
| 48 | 180 | 5.60 | -0.16 |
| 49 | 140 | 6.29 | 0.29 |
| 50 | 190 | 13.53 | 0.12 |
| 51 | 330 | 17.71 | -3.95 |
| 52 | 160 | 9.58 | 0.24 |
| 53 | 310 | 6.94 | -3.02 |
| 54 | 150 | 9.27 | 0.26 |
| 55 | 760 | 4.96 | -1.63 |
| 56 | 580 | 5.93 | -1.09 |
| 57 | 370 | 7.53 | -2.13 |
| 58 | 370 | 10.02 | -3.06 |
| 59 | 270 | 9.95 | 0.88 |
| 60 | 750 | 6.65 | -1.75 |
| 61 | 2170 | 4.16 | -1.58 |
| 62 | 460 | 10.11 | -0.41 |
| 63 | 540 | 11.12 | -3.19 |
| 64 | 400 | 10.96 | -0.38 |
| 65 | 300 | 5.93 | -1.80 |
| 66 | 530 | 6.39 | -1.71 |
| 67 | 260 | 4.89 | -1.81 |
| 68 | 220 | 13.99 | 0.24 |
| 69 | 120 | 8.98 | 0.63 |
| 70 | 140 | 4.94 | 0.24 |
| 71 | 150 | 7.08 | -2.49 |
| 72 | 150 | 3.18 | -0.57 |
| 73 | 660 | 2.11 | -1.33 |
| 74 | 90 | 5.46 | 0.26 |
| 75 | 380 | 3.21 | -1.58 |
| 76 | 380 | 7.15 | 0.70 |
| 77 | 610 | 2.86 | -1.22 |
| 78 | 800 | 1.21 | -1.30 |
| 79 | 280 | 5.94 | 0.55 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.32). **0 of 106 signals passed** clearly; 16 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Trend 30d (vol-scaled) | buy high, sell low | 1.1 | 1.5 | +86% |
| Market dispersion | buy high, sell low | 2.2 | 0.1 | +4% |
| Regression slope 14d | buy high, sell low | 0.9 | 1.4 | +79% |
| Hour sin | sell high, buy low | 2.1 | 0.1 | +4% |
| VIX level | buy high, sell low | 0.9 | 1.1 | +49% |
| Halving cycle cos | buy high, sell low | 0.4 | 1.5 | +96% |
| Return 7d | buy high, sell low | 0.2 | 1.3 | +74% |
| Ichimoku cloud distance | buy high, sell low | 0.3 | 1.2 | +72% |
| Same-hour seasonality 60d | buy high, sell low | 1.0 | 0.4 | +16% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.9 | 0.3 | +7% |
| Weekday cos | sell high, buy low | 0.7 | 0.6 | +37% |
| Elliott phase cos | buy high, sell low | 0.8 | 0.3 | +9% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.9 | 0.2 | +10% |
| Wikipedia crypto attention | buy high, sell low | 0.5 | 0.4 | +28% |
| Distance from 7d mean | buy high, sell low | 0.3 | 0.5 | +31% |
| Donchian position | buy high, sell low | 0.3 | 0.4 | +25% |
| Hacker News crypto attention | buy high, sell low | 0.5 | 0.0 | +1% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 6.2 luck checks failed on average, 345 beat the null, 41 passed all, their 40 best by practice score made a median -2.3% on the test (28% positive), best val score 0.7; without: 1200 genomes, 6.94 luck checks failed on average, 315 beat the null, 10 passed all, their 40 best by practice score made a median +0.2% on the test (50% positive), best val score 0.25.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -0.8% median on the test, 423 beat the null; without the data -3.0% median on the test, 499 beat the null.
