# Overnight research leaderboard

History 2020-01-07 to 2026-10-27 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-27 to 2026-12-26** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.22.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.5% | 1.24 | 6.6% |
| Buy & hold, all 50 equal weight | -38.2% | -3.67 | 47.7% |
| Buy & hold, BTC | -37.7% | -3.89 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.10 | 2.17 | 2.02 | 0.42 | 12.0% | +2.8% | 0.83 | 7.6% | 72% | 0.03 | 47% |
| 2 | 4h swing 22 (chop) | neural | 2.30 | 2.45 | 2.15 | 0.59 | 11.4% | +9.3% | 2.46 | 5.5% | 78% | -0.09 | 48% |
| 3 | 4h swing 22 (chop) | neural | 1.84 | 1.62 | 2.07 | 0.15 | 11.2% | +1.6% | 0.65 | 5.0% | 74% | 0.07 | 37% |
| 4 | Alts 1h 44 (crossbred) | neural | 1.98 | 2.52 | 1.44 | 0.63 | 14.5% | -6.5% | -1.78 | 8.1% | 74% | 0.12 | 46% |
| 5 | past best | neural | 2.00 | 2.19 | 1.80 | 0.43 | 9.7% | -1.1% | -0.24 | 6.9% | 67% | 0.00 | 36% |
| 6 | Majors 1h 30 (bull) | neural | 2.09 | 2.06 | 2.13 | 0.35 | 10.8% | -2.9% | -0.79 | 7.6% | 83% | 0.04 | 40% |
| 7 | No mirror 1h 74 (crossbred) | neural | 2.27 | 2.84 | 1.70 | 0.79 | 7.7% | +7.4% | 2.71 | 4.3% | 87% | -0.06 | 35% |
| 8 | Alts 1h 44 (crossbred) | neural | 2.07 | 2.30 | 1.85 | 0.49 | 13.6% | -2.6% | -0.52 | 7.2% | 78% | 0.03 | 46% |
| 9 | past best | neural | 2.00 | 2.33 | 1.66 | 0.51 | 13.6% | +11.5% | 3.07 | 5.4% | 74% | -0.11 | 42% |
| 10 | No mirror 4h 76 (chop) | neural | 2.10 | 2.59 | 1.61 | 0.66 | 13.8% | +4.1% | 1.24 | 4.9% | 81% | 0.05 | 47% |
| 11 | Bot styles 19 (crossbred) | neural | 2.33 | 2.46 | 2.20 | 0.59 | 12.1% | +1.1% | 0.39 | 7.2% | 80% | 0.01 | 46% |
| 12 | past best | neural | 2.11 | 2.29 | 1.94 | 0.49 | 14.2% | +3.4% | 0.88 | 6.6% | 76% | 0.03 | 47% |
| 13 | No mirror 1h 74 (crossbred) | neural | 2.04 | 2.14 | 1.94 | 0.40 | 13.2% | +4.8% | 1.46 | 6.4% | 78% | -0.05 | 45% |
| 14 | Alts 1h 42 (chop) | neural | 2.29 | 2.56 | 2.02 | 0.64 | 14.1% | +0.9% | 0.35 | 7.2% | 83% | 0.03 | 47% |
| 15 | past best | neural | 2.17 | 2.50 | 1.84 | 0.61 | 18.6% | +7.4% | 1.44 | 8.6% | 78% | -0.03 | 61% |

Across all 1939 hall-of-fame genomes: median test Sharpe 1.00, 69% positive. Correlation between validation score and test Sharpe: -0.02 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| VIX level | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Long/short account ratio | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Daily pivot distance | 1.00 |
| Funding rate | 1.00 |
| Volatility regime | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.6% return, Sharpe 3.29, max drawdown 3.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.03 | 81% | +13.4% | 4.46 |
| 2 | +0.34·[News tone 24h] +1.75·[max(10y yield 5d change, MACD hist)] +0.99·[(Autocorrelation 3d - BTC hash rate 14d change)] -2.01·[(Return 7d - Stablecoin supply 7d change)] (every 7d) | 1.26 | 59% | -2.5% | -1.08 |
| 3 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 0.92 | 57% | +15.6% | 4.44 |
| 4 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.72 | 80% | +2.3% | 0.68 |
| 5 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.28 | 67% | +8.6% | 2.71 |
| 6 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.55 | 76% | +4.6% | 1.31 |
| 7 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.47 | 70% | +9.5% | 3.24 |
| 8 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] (every bar) | 1.57 | 70% | +10.3% | 2.47 |
| 9 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] (every bar) | 1.37 | 69% | +13.0% | 4.77 |
| 10 | +6.70·[Trend 30d (vol-scaled)] -4.35·[(Return 7d - Open interest 1d change)] +0.11·[Wikipedia crypto attention when Autocorrelation 3d > 0] -2.34·[BTC 1d move × News: Lawsuits & fraud] (every 7d) | 0.93 | 59% | +12.0% | 3.29 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.9% return, Sharpe 0.65, max drawdown 4.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +11.63·Funding carry +8.00·Momentum rotation +4.39·BTC lead-lag -3.31·Short-term reversal +2.43·Mean reversion (every 3d) | Bot styles | 0.71 | 46% | -0.2% | -0.18 |
| 2 | +7.67·Funding carry +3.66·Momentum rotation +3.41·BTC lead-lag -3.25·Breakout +1.54·Short-term reversal (every 3d) | 4h swing twin | 1.43 | 63% | +0.8% | 0.56 |
| 3 | +9.46·Funding carry +2.92·BTC lead-lag -2.03·Grid +1.01·Mean reversion +0.71·Trend-following (every 3d) | 4h swing twin | 1.58 | 61% | +3.5% | 1.45 |
| 4 | +11.83·Funding carry -3.84·Hour-of-day seasonality +2.14·BTC lead-lag -2.07·Pairs / relative value +1.59·RSI reversion (every 3d) | 4h swing twin | 1.94 | 70% | -0.0% | 0.03 |
| 5 | +3.86·Funding carry -3.31·Grid +2.74·BTC lead-lag +1.26·Cascade fade +1.20·Mean reversion (every 3d) | Bot styles | 1.20 | 54% | -0.3% | -0.09 |
| 6 | +4.99·Grid +4.17·Momentum rotation +3.92·Trend-following +3.38·BTC lead-lag +2.83·RSI reversion (every 7d) | 4h swing twin | 0.38 | 48% | +3.6% | 2.40 |
| 7 | +10.36·Funding carry +4.59·BTC lead-lag +2.37·Trend-following +2.36·DCA (buy the dip) -2.27·Short-term reversal (every 3d) | No mirror 4h | 1.08 | 56% | -3.3% | -1.50 |
| 8 | +8.47·Funding carry -2.41·Hour-of-day seasonality +1.67·BTC lead-lag +1.50·RSI reversion -1.36·Breakout (every 3d) | 4h swing twin | 1.56 | 61% | -1.4% | -0.75 |
| 9 | +4.12·Grid +1.63·Breakout +1.37·Mean reversion +1.28·Funding carry +1.11·Trend-following (every 7d) | Alts 4h | 0.84 | 54% | +11.7% | 4.15 |
| 10 | +2.12·Grid -1.67·Moving-average trend +1.20·Trend-following +1.00·Mean reversion +0.85·Funding carry (every 7d) | Alts 1h | 0.82 | 59% | +1.6% | 0.85 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +2.1% | +2.1% | -1.2% | +2.6% |
| Core 1h twin (all 1h) | +1.3% | +0.8% | +0.4% | +1.5% |
| Core 1h triplet (all 1h) | +2.9% | +2.4% | +3.9% | +2.8% |
| Bot styles (all 1h) | -0.9% | -1.0% | -2.9% | -0.7% |
| 4h swing (all 4h) | +4.9% | +4.9% | +4.1% | +4.9% |
| 4h swing twin (all 4h) | +12.2% | +12.2% | +7.5% | +12.7% |
| Majors 1h (majors 1h) | +1.5% | +1.5% | -3.9% | +2.3% |
| Majors 4h (majors 4h) | -4.8% | -4.8% | -9.1% | -4.2% |
| Alts 1h (alts 1h) | -2.7% | -2.7% | -1.8% | -2.5% |
| Alts 4h (alts 4h) | +5.2% | +5.2% | +4.5% | +5.6% |
| Recent year 1h (all 1h recent) | -4.8% | -4.8% | -8.0% | -3.8% |
| Recent year 4h (all 4h recent) | +7.1% | +7.1% | +7.8% | +6.9% |
| Recent majors (majors 1h recent) | -3.9% | -3.8% | -4.8% | -3.7% |
| Recent alts (alts 1h recent) | +8.4% | +8.3% | +8.9% | +8.1% |
| No mirror 1h (all 1h) | +6.3% | +7.3% | +3.9% | +6.8% |
| No mirror 4h (all 4h) | -1.7% | -1.7% | -2.5% | -1.7% |

Species teams on the test window: neural +4.5%; formula +7.6%; style +0.9%.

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
| Stablecoin supply 7d change | high | 33 | +0.31% | 0.65x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 2 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1556 |
| val drawdown | big losses in practice | 1984 |
| exposure | barely trading | 267 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 718 |
| months won | one lucky month carrying the rest | 1799 |
| up and down markets | only winning in one market direction | 1108 |
| deflated Sharpe | best-of-many-tries luck | 3177 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2146 |
| both coin groups | edge on only a few coins | 1053 |
| early and late | edge in only one stretch of time | 1415 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3086 |
| beats null | scores luck alone reaches on scrambled history | 2479 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.16 (Sharpe -0.11); Core 1h triplet reached val score -1.41 (Sharpe 0.98); 4h swing twin reached val score -1.54 (Sharpe 0.88); Majors 1h reached val score -1.13 (Sharpe 0.93). **The bar for real genomes: val score above -1.13.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.97 | 5.19 | 2.86 |
| formula | 3.47 | 1.82 | 1.87 |
| style | 2.69 | 1.91 | 1.36 |

## What works with what (ledger after 62 batch(es), older votes fade)

Worked best together: Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Last 15 min push + News: Lawsuits & fraud (-0.00); Coin Wikipedia attention + S&P 500 5d return (-0.00); News: Hacks & exploits + Quarter-hour buying pressure 4h (-0.01); Binance volume surprise + Volume surprise (-0.01); Coin Wikipedia attention + Elliott phase sin (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1175.30); DeFi TVL 7d change + Fear & Greed level (-249.16); 10y yield 5d change + US dollar 5d change (-212.21); Relative strength 7d + Return 1d (-200.60); 10y yield 5d change + Return 4h (-187.54); Buying pressure 1h + Nasdaq 5d return (-179.56).

**Placebo check:** moon-phase inputs rank 5 and 77 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Variance ratio (Hurst proxy), Fibonacci level gap, Ichimoku tenkan-kijun, BTC 1d move, Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 220 | 7.95 | -0.19 |
| 1 | 230 | 10.69 | -2.47 |
| 2 | 230 | 8.07 | -0.22 |
| 3 | 360 | 4.23 | -1.91 |
| 4 | 200 | 4.13 | -0.27 |
| 5 | 620 | 4.76 | -1.48 |
| 6 | 150 | 4.25 | -1.81 |
| 7 | 140 | 1.87 | -1.77 |
| 8 | 140 | 8.76 | 0.07 |
| 9 | 90 | 4.38 | -0.27 |
| 10 | 660 | 4.50 | -1.26 |
| 11 | 860 | 2.70 | -1.83 |
| 12 | 380 | 8.13 | -0.85 |
| 13 | 400 | 1.73 | -1.41 |
| 14 | 290 | 2.48 | 0.03 |
| 15 | 570 | 4.80 | -1.16 |
| 16 | 570 | 2.09 | -0.98 |
| 17 | 560 | 3.88 | -1.36 |
| 18 | 1140 | 0.78 | -1.63 |
| 19 | 170 | 6.94 | 0.13 |
| 20 | 150 | 9.05 | -0.19 |
| 21 | 230 | 6.68 | -2.70 |
| 22 | 170 | 5.82 | 0.41 |
| 23 | 280 | 0.95 | -1.47 |
| 24 | 160 | 9.19 | 0.02 |
| 25 | 850 | 0.81 | -1.61 |
| 26 | 640 | 2.63 | -1.00 |
| 27 | 400 | 1.89 | -2.11 |
| 28 | 400 | -1.66 | -1.54 |
| 29 | 290 | 3.52 | -0.29 |
| 30 | 400 | 7.19 | -0.56 |
| 31 | 400 | 6.75 | -3.00 |
| 32 | 400 | 5.34 | -0.91 |
| 33 | 620 | 2.03 | -1.14 |
| 34 | 400 | 5.57 | -0.26 |
| 35 | 1920 | 2.57 | -1.27 |
| 36 | 1400 | 4.48 | -0.35 |
| 37 | 740 | 1.86 | -0.94 |
| 38 | 650 | 9.48 | -1.09 |
| 39 | 810 | 3.11 | -2.00 |
| 40 | 140 | 8.69 | -0.51 |
| 41 | 190 | 7.99 | -2.81 |
| 42 | 150 | 8.73 | 0.17 |
| 43 | 250 | 1.76 | -1.22 |
| 44 | 130 | 4.89 | 0.07 |
| 45 | 710 | 3.29 | -1.50 |
| 46 | 460 | 3.22 | -1.40 |
| 47 | 300 | 3.81 | -1.46 |
| 48 | 290 | 6.34 | -0.50 |
| 49 | 210 | 2.80 | 0.04 |
| 50 | 290 | 15.79 | -0.87 |
| 51 | 310 | 19.05 | -3.20 |
| 52 | 220 | 9.71 | 0.07 |
| 53 | 360 | 6.96 | -1.73 |
| 54 | 200 | 10.41 | -0.64 |
| 55 | 610 | 2.68 | -1.79 |
| 56 | 150 | 5.81 | -2.17 |
| 57 | 140 | 8.12 | -1.78 |
| 58 | 140 | 6.34 | -2.16 |
| 59 | 90 | 8.03 | -2.74 |
| 60 | 1850 | 6.81 | -0.08 |
| 61 | 2440 | 4.16 | -1.51 |
| 62 | 830 | 12.10 | -1.13 |
| 63 | 980 | 12.69 | -3.33 |
| 64 | 940 | 10.33 | -1.21 |
| 65 | 680 | 7.53 | -1.69 |
| 66 | 840 | 2.45 | -1.66 |
| 67 | 410 | 7.12 | -2.52 |
| 68 | 530 | 17.96 | -0.07 |
| 69 | 290 | 8.77 | -0.06 |
| 70 | 240 | 6.96 | -0.09 |
| 71 | 310 | 6.92 | -2.71 |
| 72 | 390 | 1.96 | -1.35 |
| 73 | 720 | 1.33 | -1.61 |
| 74 | 190 | 5.36 | 0.22 |
| 75 | 380 | 2.39 | -1.87 |
| 76 | 380 | 5.11 | 0.14 |
| 77 | 620 | 1.04 | -1.20 |
| 78 | 820 | 1.99 | -1.55 |
| 79 | 270 | 5.25 | -0.12 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.2). **0 of 106 signals passed** clearly; 19 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Long/short account ratio | sell high, buy low | 1.5 | 1.9 | +16% |
| Hour cos | buy high, sell low | 1.9 | 0.7 | +44% |
| Market dispersion | buy high, sell low | 1.9 | 0.6 | +38% |
| Halving cycle cos | buy high, sell low | 0.6 | 1.3 | +81% |
| BTC 1h move | sell high, buy low | 1.0 | 0.8 | +53% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.3 | 0.4 | +24% |
| VIX level | buy high, sell low | 0.2 | 1.4 | +65% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.1 | 0.5 | +25% |
| Return 1h | sell high, buy low | 0.1 | 1.3 | +68% |
| Return 7d | buy high, sell low | 0.1 | 1.2 | +69% |
| Elliott phase cos | buy high, sell low | 0.6 | 0.6 | +14% |
| Implied minus realised vol | sell high, buy low | 1.0 | 0.0 | +1% |
| VIX 5d change | buy high, sell low | 0.2 | 0.6 | +26% |
| Funding 7d avg | sell high, buy low | 0.3 | 0.5 | +15% |
| Distance from 7d mean | buy high, sell low | 0.4 | 0.2 | +10% |
| Nasdaq 5d return | sell high, buy low | 0.4 | 0.1 | +5% |
| Donchian position | buy high, sell low | 0.3 | 0.1 | +6% |
| Margin longs vs shorts 7d change | sell high, buy low | 0.1 | 0.3 | +18% |
| Skewness 7d | buy high, sell low | 0.1 | 0.3 | +14% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.55 luck checks failed on average, 46 beat the null, 0 passed all, their 40 best by practice score made a median -0.5% on the test (45% positive), best val score 0.23; without: 1200 genomes, 7.19 luck checks failed on average, 173 beat the null, 1 passed all, their 40 best by practice score made a median +2.4% on the test (70% positive), best val score 0.41.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +0.2% median on the test, 216 beat the null; without the data +3.3% median on the test, 210 beat the null.
