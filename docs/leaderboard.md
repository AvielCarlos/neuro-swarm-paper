# Overnight research leaderboard

History 2020-01-05 to 2026-10-25 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-25 to 2026-12-24** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.64.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.5% | 1.46 | 5.4% |
| Buy & hold, all 50 equal weight | -38.6% | -3.72 | 47.7% |
| Buy & hold, BTC | -39.9% | -4.24 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Core 1h 2 (chop) | neural | 2.01 | 2.43 | 1.60 | 0.57 | 12.9% | +11.5% | 2.68 | 7.2% | 69% | -0.06 | 48% |
| 2 | Alts 1h 42 (chop) | neural | 1.81 | 1.96 | 1.66 | 0.30 | 10.1% | -7.4% | -1.91 | 13.2% | 78% | 0.21 | 46% |
| 3 | Alts 1h 42 (chop) | neural | 1.98 | 2.26 | 1.70 | 0.47 | 16.1% | +10.2% | 2.52 | 5.1% | 81% | -0.05 | 48% |
| 4 | past best | neural | 1.94 | 2.30 | 1.59 | 0.49 | 14.7% | +1.8% | 0.58 | 10.0% | 74% | 0.06 | 48% |
| 5 | past best | neural | 1.72 | 2.07 | 1.37 | 0.36 | 18.1% | +4.9% | 1.31 | 7.7% | 72% | -0.01 | 48% |
| 6 | Alts 1h 42 (chop) | neural | 1.65 | 1.89 | 1.40 | 0.27 | 12.3% | +2.3% | 0.72 | 7.4% | 70% | 0.08 | 48% |
| 7 | past best | neural | 1.80 | 2.12 | 1.48 | 0.39 | 15.1% | +7.6% | 2.15 | 5.5% | 74% | 0.05 | 48% |
| 8 | Alts 1h 42 (chop) | neural | 2.07 | 2.78 | 1.36 | 0.76 | 9.9% | -6.7% | -2.01 | 11.4% | 74% | 0.17 | 42% |
| 9 | Alts 1h 42 (chop) | neural | 1.82 | 2.26 | 1.39 | 0.47 | 12.6% | -2.6% | -0.57 | 11.3% | 70% | 0.10 | 47% |
| 10 | Alts 1h 42 (chop) | neural | 2.10 | 2.52 | 1.68 | 0.63 | 13.0% | -0.5% | 0.01 | 10.0% | 72% | 0.14 | 48% |
| 11 | Alts 1h 42 (chop) | neural | 1.47 | 1.82 | 1.13 | 0.23 | 13.4% | +4.3% | 1.14 | 7.0% | 63% | 0.04 | 48% |
| 12 | past best | neural | 1.69 | 2.16 | 1.22 | 0.41 | 14.6% | +17.3% | 4.36 | 4.2% | 65% | -0.05 | 48% |
| 13 | Core 1h 2 (chop) | neural | 1.57 | 1.86 | 1.29 | 0.25 | 14.9% | +12.7% | 2.89 | 6.3% | 72% | 0.05 | 48% |
| 14 | Majors 4h 39 (crossbred) | neural | 1.20 | 1.49 | 0.92 | 0.11 | 15.8% | -11.9% | -3.76 | 14.5% | 63% | 0.13 | 48% |
| 15 | Alts 1h 42 (chop) | neural | 1.69 | 2.14 | 1.25 | 0.40 | 13.6% | -13.4% | -3.19 | 18.0% | 69% | 0.26 | 48% |

Across all 1939 hall-of-fame genomes: median test Sharpe 1.58, 72% positive. Correlation between validation score and test Sharpe: 0.17 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Funding carry vs market | 1.00 |
| 10y yield 5d change | 1.00 |
| Long/short account ratio | 1.00 |
| S&P 500 5d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Daily pivot distance | 1.00 |
| Skewness 7d | 1.00 |
| Regression slope 3d | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| XS rank 1d return | 1.00 |
| VIX level | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +12.4% return, Sharpe 3.50, max drawdown 4.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.44 | 74% | +14.0% | 4.65 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.83 | 72% | +3.1% | 0.87 |
| 3 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.59 | 67% | +9.9% | 3.33 |
| 4 | -0.65·[Halving cycle cos × Weekday sin] -0.76·[(BTC implied vol (DVOL) - MACD hist)] +13.26·[(Fear & Greed level - Fear & Greed 7d change)] +0.38·[S&P 500 5d return × Long/short account ratio] (every bar) | 1.53 | 70% | +12.8% | 2.65 |
| 5 | -0.20·[max(Halving cycle sin, Hour cos)] +17.19·[Stablecoin supply 7d change] +3.54·[Return 7d] -1.25·[News: Lawsuits & fraud × S&P 500 5d return] (every 12h) | 0.96 | 54% | +21.9% | 4.21 |
| 6 | +0.26·[BTC buying pressure 4h when Funding rate > 0] +0.39·[Bollinger %B when Hour sin > 0] +6.18·[Return 12h × Moon phase cos (placebo)] +4.76·[(Nasdaq 5d return - 10y yield 5d change)] (every 7d) | 1.00 | 63% | +3.1% | 0.81 |
| 7 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.43 | 59% | +9.2% | 2.89 |
| 8 | +0.42·[Return 3d × OBV trend] +7.67·[Stablecoin supply 7d change] -0.74·[min(Return 1d, DeFi TVL 7d change)] -0.49·[max(Return 1h, News: Adoption & partnerships)] (every 7d) | 1.07 | 61% | +19.5% | 5.26 |
| 9 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.64 | 65% | +5.2% | 1.45 |
| 10 | -0.88·[Halving cycle cos × DI+ minus DI-] -0.26·[max(Permutation entropy 2d, Daily pivot distance)] +20.58·[(Fear & Greed level - Fear & Greed 7d change)] -1.69·[max(Volatility regime, Kaufman efficiency)] (every bar) | 1.51 | 63% | +12.3% | 3.88 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +11.3% return, Sharpe 3.58, max drawdown 4.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -1.78·Short-term reversal +1.44·Trend-following +1.29·Funding carry +1.14·Grid -1.12·BTC lead-lag (every 7d) | Alts 4h | 1.23 | 65% | +11.0% | 2.95 |
| 2 | +9.30·Breakout -8.83·Grid +6.84·Funding carry +6.55·RSI reversion -6.53·Moving-average trend (every 7d) | Core 1h | 1.13 | 59% | +6.9% | 3.74 |
| 3 | -9.68·Short-term reversal -9.31·Grid +5.83·RSI reversion +5.18·Breakout -4.99·Hour-of-day seasonality (every 7d) | Core 1h | 1.10 | 61% | +8.5% | 3.40 |
| 4 | -9.72·Short-term reversal -6.86·Hour-of-day seasonality +5.65·Funding carry +5.33·RSI reversion +4.97·Trend-following (every 7d) | Core 1h twin | 1.37 | 67% | +21.0% | 3.69 |
| 5 | -3.50·BTC lead-lag +1.61·Trend-following -1.30·RSI reversion +1.13·Breakout -0.88·Pairs / relative value (every 7d) | Core 1h triplet | 1.12 | 67% | +8.3% | 2.47 |
| 6 | -9.91·Short-term reversal +7.14·Funding carry -4.41·Hour-of-day seasonality +3.96·Trend-following -3.84·Grid (every 7d) | Core 1h twin | 1.41 | 72% | +16.8% | 3.49 |
| 7 | +2.49·Pairs / relative value +1.56·Funding carry +1.12·Trend-following -1.08·Moving-average trend -1.00·RSI reversion (every 7d) | 4h swing twin | 0.64 | 54% | +5.9% | 2.07 |
| 8 | -11.12·Short-term reversal -6.98·Hour-of-day seasonality +5.75·Funding carry -5.64·Cascade fade +4.40·Mean reversion (every 7d) | No mirror 4h | 1.17 | 50% | +8.7% | 3.25 |
| 9 | +9.52·Breakout -8.30·Grid +6.16·RSI reversion -5.69·Moving-average trend +5.38·Pairs / relative value (every 7d) | Core 1h | 0.72 | 48% | +8.7% | 3.85 |
| 10 | -10.58·Short-term reversal +7.49·Funding carry -5.76·Hour-of-day seasonality +5.40·RSI reversion +3.93·Breakout (every 7d) | Core 1h twin | 0.86 | 63% | +16.9% | 3.44 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +12.1% | +11.3% | +8.5% | +12.9% |
| Core 1h twin (all 1h) | +18.6% | +19.1% | +16.1% | +19.0% |
| Core 1h triplet (all 1h) | +2.8% | +3.5% | -0.1% | +3.5% |
| Bot styles (all 1h) | +15.1% | +15.4% | +16.0% | +15.0% |
| 4h swing (all 4h) | +0.2% | +0.2% | -1.1% | +0.7% |
| 4h swing twin (all 4h) | +12.3% | +12.3% | +12.6% | +12.7% |
| Majors 1h (majors 1h) | -1.9% | -2.5% | -1.3% | -2.0% |
| Majors 4h (majors 4h) | -7.8% | -7.8% | -7.0% | -8.2% |
| Alts 1h (alts 1h) | +1.7% | +2.0% | -0.0% | +2.0% |
| Alts 4h (alts 4h) | +2.6% | +2.6% | -4.0% | +3.7% |
| Recent year 1h (all 1h recent) | +9.8% | +9.4% | +8.6% | +10.2% |
| Recent year 4h (all 4h recent) | -1.2% | -1.2% | +0.0% | -1.3% |
| Recent majors (majors 1h recent) | -1.0% | -0.3% | -0.1% | -1.1% |
| Recent alts (alts 1h recent) | +11.0% | +11.6% | +6.2% | +11.6% |
| No mirror 1h (all 1h) | +21.6% | +21.4% | +18.7% | +22.3% |
| No mirror 4h (all 4h) | +10.7% | +10.7% | +10.5% | +10.4% |

Species teams on the test window: neural +4.5%; formula +12.4%; style +11.3%.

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

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1548 |
| val drawdown | big losses in practice | 2174 |
| exposure | barely trading | 203 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 744 |
| months won | one lucky month carrying the rest | 2249 |
| up and down markets | only winning in one market direction | 1073 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2361 |
| both coin groups | edge on only a few coins | 968 |
| early and late | edge in only one stretch of time | 1531 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3151 |
| beats null | scores luck alone reaches on scrambled history | 2611 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.05 (Sharpe 0.35); Core 1h triplet reached val score -1.92 (Sharpe 0.42); 4h swing twin reached val score -1.62 (Sharpe 0.78); Majors 1h reached val score -1.99 (Sharpe 0.30). **The bar for real genomes: val score above -1.62.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.75 | 2.76 | 2.49 |
| formula | 4.05 | 1.57 | 1.44 |
| style | 3.08 | 1.39 | 1.13 |

## What works with what (ledger after 49 batch(es), older votes fade)

Worked best together: Lag gap vs BTC 4h + XS rank 30d return (+0.00); Buying pressure 1h + Elliott phase sin (-0.00); Coin news tone 7d + XS rank 1d return (-0.00); Kurtosis 7d + News: Hacks & exploits (-0.00); Same-hour seasonality 60d + Variance ratio (Hurst proxy) (-0.00); Elliott leg vs prior same-dir + Hacker News crypto attention (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1772.63); 10y yield 5d change + US dollar 5d change (-1402.83); Fear & Greed level + S&P 500 20d return (-1276.58); 10y yield 5d change + Fear & Greed level (-1041.90); Fear & Greed level + Nasdaq 5d return (-999.08); 10y yield 5d change + Wikipedia crypto attention (-984.99).

**Placebo check:** moon-phase inputs rank 13 and 72 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: VIX 5d change, Ichimoku tenkan-kijun, Variance ratio (Hurst proxy), ADX trend strength, BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 300 | 8.02 | -1.50 |
| 1 | 310 | 8.09 | -3.28 |
| 2 | 310 | 6.57 | 0.16 |
| 3 | 500 | 2.83 | -1.11 |
| 4 | 260 | 5.96 | -0.59 |
| 5 | 770 | 2.12 | -1.39 |
| 6 | 580 | 1.15 | -1.15 |
| 7 | 370 | 5.36 | -1.47 |
| 8 | 360 | 8.93 | -1.48 |
| 9 | 270 | 5.68 | -1.03 |
| 10 | 150 | 2.22 | -1.30 |
| 11 | 610 | 3.43 | -1.18 |
| 12 | 140 | 6.66 | -1.43 |
| 13 | 140 | 3.64 | -1.92 |
| 14 | 90 | 4.20 | -0.85 |
| 15 | 200 | 1.16 | -1.90 |
| 16 | 190 | 3.11 | -2.07 |
| 17 | 190 | 1.98 | -1.54 |
| 18 | 830 | 2.23 | -1.09 |
| 19 | 90 | 7.05 | -0.73 |
| 20 | 220 | 6.28 | -1.55 |
| 21 | 220 | 9.71 | -3.24 |
| 22 | 220 | 6.43 | -0.75 |
| 23 | 340 | 3.29 | -1.82 |
| 24 | 200 | 4.45 | -0.94 |
| 25 | 600 | 1.79 | -1.19 |
| 26 | 340 | 3.07 | -1.33 |
| 27 | 280 | 0.26 | -2.08 |
| 28 | 210 | 4.77 | -1.62 |
| 29 | 150 | 6.73 | -0.71 |
| 30 | 390 | 9.41 | -1.70 |
| 31 | 400 | 8.96 | -3.12 |
| 32 | 410 | 5.56 | -1.41 |
| 33 | 630 | 4.42 | -0.86 |
| 34 | 400 | 3.96 | -1.22 |
| 35 | 2710 | 2.59 | -0.95 |
| 36 | 2010 | 5.07 | -1.22 |
| 37 | 1010 | 3.72 | -1.34 |
| 38 | 790 | 8.75 | -1.91 |
| 39 | 1020 | 5.66 | -0.46 |
| 40 | 340 | 6.93 | -1.91 |
| 41 | 350 | 8.28 | -3.28 |
| 42 | 340 | 6.57 | -0.36 |
| 43 | 580 | -0.05 | -1.60 |
| 44 | 290 | 5.84 | -0.52 |
| 45 | 870 | 1.37 | -1.66 |
| 46 | 670 | 1.32 | -0.60 |
| 47 | 410 | 2.86 | -1.71 |
| 48 | 400 | 4.55 | -2.31 |
| 49 | 300 | 3.24 | -0.54 |
| 50 | 290 | 15.88 | -1.58 |
| 51 | 310 | 13.75 | -3.08 |
| 52 | 220 | 9.06 | -0.96 |
| 53 | 350 | 7.14 | -2.63 |
| 54 | 190 | 9.61 | -1.27 |
| 55 | 590 | 5.40 | -0.98 |
| 56 | 350 | 7.74 | -2.08 |
| 57 | 280 | 7.39 | -2.52 |
| 58 | 190 | 8.57 | -2.79 |
| 59 | 210 | 6.99 | -2.90 |
| 60 | 2740 | 6.56 | -2.93 |
| 61 | 3010 | 3.24 | -1.24 |
| 62 | 1030 | 10.49 | -1.17 |
| 63 | 1350 | 19.26 | -3.78 |
| 64 | 1330 | 10.76 | -2.58 |
| 65 | 160 | 8.07 | -2.90 |
| 66 | 640 | 5.52 | -1.65 |
| 67 | 150 | 6.98 | -2.42 |
| 68 | 200 | 12.46 | -1.60 |
| 69 | 100 | 9.01 | -1.28 |
| 70 | 260 | 9.34 | -1.72 |
| 71 | 280 | 6.93 | -2.74 |
| 72 | 420 | 0.32 | -1.57 |
| 73 | 650 | 0.82 | -1.95 |
| 74 | 190 | 5.72 | -1.02 |
| 75 | 370 | 0.55 | -2.16 |
| 76 | 370 | 7.22 | -1.40 |
| 77 | 610 | -0.34 | -1.37 |
| 78 | 820 | 2.17 | -1.92 |
| 79 | 270 | 4.00 | -0.64 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.31). **0 of 106 signals passed** clearly; 19 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour sin | buy high, sell low | 1.5 | 1.0 | +62% |
| Hour cos | sell high, buy low | 1.5 | 1.0 | +62% |
| Market dispersion | buy high, sell low | 1.4 | 0.9 | +57% |
| Halving cycle cos | buy high, sell low | 0.9 | 1.3 | +80% |
| Elliott phase cos | buy high, sell low | 0.6 | 1.3 | +35% |
| Stablecoin supply 7d change | buy high, sell low | 0.2 | 1.6 | +99% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 1.6 | +85% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.8 | 0.9 | +46% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.9 | +54% |
| Donchian position | buy high, sell low | 0.4 | 1.2 | +62% |
| Distance from 7d mean | buy high, sell low | 0.4 | 1.0 | +53% |
| VIX level | buy high, sell low | 0.0 | 1.2 | +58% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.8 | 0.2 | +3% |
| Weekday sin | sell high, buy low | 0.0 | 0.9 | +51% |
| Fear & Greed level | buy high, sell low | 0.0 | 0.8 | +48% |
| BTC 1d move | sell high, buy low | 0.6 | 0.2 | +13% |
| Same-hour seasonality 60d | buy high, sell low vs other coins | 0.2 | 0.6 | +9% |
| Funding 7d avg | sell high, buy low | 0.2 | 0.5 | +15% |
| S&P 500 20d return | sell high, buy low | 0.1 | 0.5 | +26% |
| XS rank 30d return | buy high, sell low | 0.6 | 0.1 | +1% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.08 luck checks failed on average, 141 beat the null, 0 passed all, their 40 best by practice score made a median -4.5% on the test (35% positive), best val score 0.16; without: 1200 genomes, 8.23 luck checks failed on average, 17 beat the null, 0 passed all, their 40 best by practice score made a median +5.4% on the test (70% positive), best val score -1.09.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +1.5% median on the test, 71 beat the null; without the data +4.1% median on the test, 13 beat the null.
