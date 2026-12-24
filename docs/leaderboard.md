# Overnight research leaderboard

History 2020-01-05 to 2026-10-25 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-25 to 2026-12-24** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.67.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +5.6% | 1.71 | 10.8% |
| Buy & hold, all 50 equal weight | -41.0% | -4.07 | 47.7% |
| Buy & hold, BTC | -41.7% | -4.51 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 1.94 | 2.32 | 1.57 | 0.51 | 14.8% | +11.0% | 3.14 | 4.8% | 74% | 0.03 | 48% |
| 2 | Core 1h 4 (crossbred) | neural | 1.92 | 2.23 | 1.61 | 0.45 | 12.4% | +5.9% | 1.72 | 6.4% | 70% | 0.04 | 47% |
| 3 | No mirror 1h 74 (crossbred) | neural | 1.77 | 1.95 | 1.60 | 0.30 | 12.2% | +21.1% | 5.36 | 6.1% | 72% | -0.09 | 46% |
| 4 | No mirror 1h 74 (crossbred) | neural | 1.23 | 1.53 | 0.93 | 0.12 | 11.7% | +24.3% | 5.61 | 4.7% | 61% | -0.08 | 47% |
| 5 | Alts 1h 42 (chop) | neural | 1.87 | 2.66 | 1.08 | 0.70 | 13.1% | +7.0% | 2.07 | 5.0% | 76% | 0.07 | 47% |
| 6 | No mirror 1h 74 (crossbred) | neural | 1.62 | 1.81 | 1.44 | 0.23 | 13.0% | +21.8% | 5.31 | 5.7% | 72% | -0.13 | 43% |
| 7 | past best | neural | 1.57 | 2.00 | 1.15 | 0.32 | 15.0% | -1.3% | -0.23 | 9.6% | 70% | 0.11 | 46% |
| 8 | past best | neural | 1.82 | 2.33 | 1.31 | 0.51 | 15.1% | +18.6% | 4.52 | 4.1% | 67% | -0.06 | 48% |
| 9 | No mirror 4h 79 (crossbred) | neural | 1.52 | 1.79 | 1.26 | 0.22 | 15.7% | +2.1% | 0.75 | 8.0% | 74% | 0.11 | 46% |
| 10 | past best | neural | 1.82 | 2.40 | 1.25 | 0.55 | 13.6% | +6.1% | 1.87 | 6.3% | 69% | 0.02 | 40% |
| 11 | past best | neural | 1.75 | 2.30 | 1.21 | 0.50 | 13.3% | +1.0% | 0.38 | 11.6% | 69% | 0.07 | 47% |
| 12 | Majors 4h 36 (style) | style | 1.23 | 1.57 | 0.90 | 0.20 | 18.2% | +5.8% | 3.61 | 1.8% | 69% | -0.12 | 31% |
| 13 | past best | neural | 1.73 | 2.01 | 1.45 | 0.33 | 16.2% | +2.6% | 0.91 | 9.2% | 69% | 0.11 | 46% |
| 14 | Core 1h 2 (chop) | neural | 1.50 | 1.87 | 1.12 | 0.26 | 13.3% | +6.7% | 1.94 | 7.7% | 72% | 0.02 | 47% |
| 15 | 4h swing twin 29 (crossbred) | neural | 1.53 | 2.10 | 0.97 | 0.38 | 13.8% | +14.0% | 3.61 | 5.0% | 67% | -0.03 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 2.05, 73% positive. Correlation between validation score and test Sharpe: 0.26 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| S&P 500 5d return | 1.00 |
| Fear & Greed 7d change | 1.00 |
| XS rank 1d return | 1.00 |
| 10y yield 5d change | 1.00 |
| VIX level | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Long/short account ratio | 1.00 |
| Daily pivot distance | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +6.3% return, Sharpe 2.40, max drawdown 3.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.49 | 76% | +14.2% | 4.71 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.87 | 74% | +3.2% | 0.91 |
| 3 | +3.89·[Return 12h] +2.25·[(Return 1h - Elliott phase sin)] +2.68·[min(BTC 1h move, OBV trend)] +1.83·[Ichimoku tenkan-kijun when News: ETF & institutional > 0] (every 7d) | 0.55 | 65% | -0.7% | -0.75 |
| 4 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.72 | 67% | +9.6% | 3.25 |
| 5 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.73 | 67% | +5.1% | 1.43 |
| 6 | +3.69·[(Return 12h - 10y yield 5d change)] +0.40·[(Donchian position - Ichimoku tenkan-kijun)] +1.17·[Bollinger %B × DI+ minus DI-] -0.46·[Ichimoku cloud distance] (every 7d) | 1.50 | 69% | +1.4% | 0.41 |
| 7 | -0.65·[Halving cycle cos × Weekday sin] -0.76·[(BTC implied vol (DVOL) - MACD hist)] +13.26·[(Fear & Greed level - Fear & Greed 7d change)] +0.38·[S&P 500 5d return × Long/short account ratio] (every bar) | 1.62 | 67% | +13.0% | 2.70 |
| 8 | +11.13·[(Stablecoin supply 7d change - Regression projection 3d->1d)] +0.44·[Regression slope 14d] -0.10·[min(Hour cos, VIX level)] +4.10·[Distance from 1d mean when News tone 24h > 0] (every 7d) | 1.67 | 59% | +6.3% | 2.73 |
| 9 | +0.67·[min(OBV trend, ADX trend strength)] +15.69·[(Fear & Greed level - Fear & Greed 7d change)] +1.08·[Skewness 7d when MACD hist > 0] +1.86·[max(Halving cycle sin, XS rank 30d return)] (every bar) | 1.46 | 59% | +2.4% | 0.73 |
| 10 | -1.76·[Autocorrelation 3d when Long/short account ratio > 0] +0.55·[(Long/short account ratio - XS rank 1d return)] -1.23·[S&P 500 20d return × DeFi TVL 7d change] +3.71·[Stablecoin supply 7d change] (every 7d) | 1.18 | 65% | +8.9% | 2.77 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +5.8% return, Sharpe 4.17, max drawdown 1.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +82.25·Funding carry +12.21·Trend-following -9.31·Hour-of-day seasonality -4.53·RSI reversion +3.79·Grid (every 7d) | Majors 4h | 1.23 | 69% | +5.8% | 3.61 |
| 2 | +80.97·Funding carry -9.99·Hour-of-day seasonality +9.53·Trend-following -3.28·Momentum rotation +2.59·Grid (every 7d) | Majors 4h | 1.30 | 70% | +4.1% | 3.02 |
| 3 | +68.20·Funding carry +7.19·Trend-following -4.74·Momentum rotation +4.64·Moving-average trend +3.20·Mean reversion (every bar) | Past best | 0.99 | 50% | +4.8% | 4.30 |
| 4 | +80.29·Funding carry -5.39·RSI reversion -4.57·Mean reversion -3.96·Hour-of-day seasonality -2.62·Short-term reversal (every 7d) | Majors 4h | 1.21 | 63% | +7.2% | 3.78 |
| 5 | +1.46·BTC lead-lag -1.28·Mean reversion +1.23·Grid +1.09·Trend-following -0.99·Short-term reversal (every 7d) | Core 1h | 1.60 | 70% | +6.4% | 2.61 |
| 6 | +84.01·Funding carry +4.75·Moving-average trend +3.90·Trend-following -2.68·Momentum rotation +1.57·Cascade fade (every bar) | Past best | 1.11 | 56% | +1.3% | 1.60 |
| 7 | +79.94·Funding carry +5.12·Trend-following +4.89·Moving-average trend -2.71·Momentum rotation +2.61·Cascade fade (every bar) | Past best | 1.01 | 56% | +4.6% | 4.01 |
| 8 | +84.09·Funding carry +8.23·Trend-following -4.90·Momentum rotation +4.24·Cascade fade +3.33·Moving-average trend (every bar) | Past best | 0.93 | 54% | +4.4% | 4.82 |
| 9 | +83.39·Funding carry +4.51·Moving-average trend +4.00·Trend-following -2.19·Momentum rotation +1.64·Pairs / relative value (every bar) | Past best | 0.78 | 48% | +1.9% | 2.12 |
| 10 | +83.53·Funding carry +6.58·Trend-following +4.41·Moving-average trend -3.37·Momentum rotation +2.85·Cascade fade (every bar) | Past best | 1.19 | 54% | +3.4% | 4.03 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +8.5% | +8.6% | +5.0% | +9.1% |
| Core 1h twin (all 1h) | +3.2% | +3.8% | -1.6% | +3.7% |
| Core 1h triplet (all 1h) | +9.1% | +8.9% | +6.4% | +9.3% |
| Bot styles (all 1h) | +11.3% | +11.9% | +8.0% | +11.7% |
| 4h swing (all 4h) | +8.7% | +8.7% | +8.7% | +8.8% |
| 4h swing twin (all 4h) | +10.9% | +10.9% | +7.4% | +11.6% |
| Majors 1h (majors 1h) | +3.8% | +4.1% | +5.1% | +3.8% |
| Majors 4h (majors 4h) | +5.7% | +5.7% | +12.3% | +4.8% |
| Alts 1h (alts 1h) | +11.9% | +13.2% | +9.9% | +11.9% |
| Alts 4h (alts 4h) | +11.6% | +11.6% | +4.4% | +12.6% |
| Recent year 1h (all 1h recent) | +16.7% | +17.0% | +16.3% | +16.5% |
| Recent year 4h (all 4h recent) | +11.6% | +11.6% | +9.8% | +11.6% |
| Recent majors (majors 1h recent) | +11.0% | +10.8% | +10.5% | +11.2% |
| Recent alts (alts 1h recent) | +24.1% | +23.6% | +31.3% | +23.8% |
| No mirror 1h (all 1h) | +22.4% | +23.3% | +21.6% | +22.9% |
| No mirror 4h (all 4h) | -2.0% | -2.0% | -7.1% | -1.2% |

Species teams on the test window: neural +5.6%; formula +6.3%; style +5.8%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 88 | +0.69% | 1.23x |
| Implied minus realised vol | low | 22 | -0.67% | 1.87x |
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

3180 genomes scored this batch. 1 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1376 |
| val drawdown | big losses in practice | 2345 |
| exposure | barely trading | 252 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 399 |
| months won | one lucky month carrying the rest | 1976 |
| up and down markets | only winning in one market direction | 808 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2353 |
| both coin groups | edge on only a few coins | 749 |
| early and late | edge in only one stretch of time | 1185 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3143 |
| beats null | scores luck alone reaches on scrambled history | 2944 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.05 (Sharpe 0.11); Core 1h triplet reached val score -1.81 (Sharpe 0.50); 4h swing twin reached val score -1.28 (Sharpe 0.78); Majors 1h reached val score -1.79 (Sharpe 0.10). **The bar for real genomes: val score above -1.28.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.81 | 3.53 | 3.28 |
| formula | 3.74 | 2.13 | 2.05 |
| style | 5.12 | 1.98 | 0.12 |

## What works with what (ledger after 47 batch(es), older votes fade)

Worked best together: Lag gap vs BTC 4h + XS rank 30d return (+0.00); Buying pressure 1h + Elliott phase sin (-0.00); Buying pressure vs market 24h + Implied minus realised vol (-0.00); Coin Wikipedia attention + Distance from 1d mean (-0.00); Coin news tone 7d + XS rank 1d return (-0.00); Kurtosis 7d + News: Hacks & exploits (-0.00).

Did not work: 10y yield 5d change + US dollar 5d change (-1941.64); Fear & Greed level + S&P 500 20d return (-1766.89); Fear & Greed 7d change + Fear & Greed level (-1725.11); 10y yield 5d change + Fear & Greed level (-1369.45); 10y yield 5d change + Wikipedia crypto attention (-1363.31); Fear & Greed level + Nasdaq 5d return (-1354.92).

**Placebo check:** moon-phase inputs rank 5 and 82 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 4h, Variance ratio (Hurst proxy), News: ETF & institutional, ADX trend strength, BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 180 | 8.54 | -2.14 |
| 1 | 250 | 7.41 | -3.38 |
| 2 | 190 | 6.18 | -0.54 |
| 3 | 330 | 2.51 | -0.84 |
| 4 | 170 | 6.15 | -0.29 |
| 5 | 620 | 3.96 | -1.04 |
| 6 | 150 | 2.54 | -1.56 |
| 7 | 140 | 5.33 | -1.87 |
| 8 | 140 | 4.41 | -1.83 |
| 9 | 90 | 6.78 | -0.85 |
| 10 | 390 | 3.51 | -1.38 |
| 11 | 690 | 2.29 | -1.09 |
| 12 | 200 | 6.59 | -1.49 |
| 13 | 310 | 3.10 | -2.05 |
| 14 | 170 | 7.72 | -0.61 |
| 15 | 550 | 3.75 | -1.79 |
| 16 | 550 | 1.95 | -1.27 |
| 17 | 550 | 0.14 | -1.53 |
| 18 | 1100 | 2.27 | -1.29 |
| 19 | 160 | 7.38 | -1.03 |
| 20 | 170 | 8.46 | -1.53 |
| 21 | 250 | 8.32 | -3.48 |
| 22 | 190 | 8.29 | -1.34 |
| 23 | 320 | 3.50 | -1.90 |
| 24 | 170 | 5.94 | -1.13 |
| 25 | 800 | 6.77 | -1.40 |
| 26 | 610 | 4.21 | -1.31 |
| 27 | 380 | 5.47 | -1.65 |
| 28 | 380 | 1.35 | -1.28 |
| 29 | 280 | 2.84 | -0.59 |
| 30 | 390 | 9.67 | -1.52 |
| 31 | 400 | 8.61 | -2.79 |
| 32 | 410 | 2.74 | -2.11 |
| 33 | 620 | 6.58 | -0.93 |
| 34 | 410 | 6.21 | -1.38 |
| 35 | 2710 | 6.11 | -0.87 |
| 36 | 1940 | 2.04 | -0.78 |
| 37 | 980 | 3.48 | -0.61 |
| 38 | 790 | 9.15 | -2.28 |
| 39 | 1090 | 5.25 | -0.94 |
| 40 | 150 | 9.21 | -1.35 |
| 41 | 220 | 8.42 | -3.63 |
| 42 | 140 | 6.01 | -0.43 |
| 43 | 260 | 2.39 | -1.98 |
| 44 | 130 | 5.55 | -0.45 |
| 45 | 820 | 2.81 | -1.21 |
| 46 | 630 | 3.32 | -1.50 |
| 47 | 390 | 2.39 | -1.70 |
| 48 | 390 | 5.93 | -1.70 |
| 49 | 290 | 4.85 | -0.89 |
| 50 | 410 | 18.51 | -2.62 |
| 51 | 440 | 13.62 | -3.51 |
| 52 | 310 | 11.76 | -0.86 |
| 53 | 520 | 4.77 | -2.43 |
| 54 | 270 | 9.14 | -1.23 |
| 55 | 610 | 3.52 | -1.63 |
| 56 | 150 | 4.96 | -2.11 |
| 57 | 140 | 7.38 | -1.74 |
| 58 | 140 | 6.99 | -2.05 |
| 59 | 90 | 7.78 | -2.31 |
| 60 | 1850 | 5.15 | -1.96 |
| 61 | 2710 | 2.79 | -1.05 |
| 62 | 800 | 8.69 | -1.71 |
| 63 | 1210 | 10.48 | -3.16 |
| 64 | 970 | 11.20 | -2.59 |
| 65 | 170 | 6.09 | -3.04 |
| 66 | 670 | 5.68 | -1.38 |
| 67 | 150 | 7.07 | -2.35 |
| 68 | 200 | 13.80 | -2.28 |
| 69 | 100 | 7.04 | -1.14 |
| 70 | 200 | 5.75 | -1.55 |
| 71 | 300 | 5.70 | -3.08 |
| 72 | 380 | 0.83 | -1.38 |
| 73 | 690 | 2.26 | -1.29 |
| 74 | 170 | 4.65 | -0.33 |
| 75 | 250 | 3.07 | -1.74 |
| 76 | 170 | 3.49 | -0.66 |
| 77 | 300 | 1.68 | -1.44 |
| 78 | 540 | 3.67 | -1.30 |
| 79 | 110 | 3.48 | -0.50 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.36). **0 of 106 signals passed** clearly; 15 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour sin | buy high, sell low | 1.8 | 0.8 | +53% |
| Hour cos | buy high, sell low | 1.8 | 0.8 | +53% |
| Same-hour seasonality 60d | sell high, buy low | 1.3 | 1.3 | +62% |
| Market dispersion | buy high, sell low | 1.8 | 0.6 | +40% |
| Halving cycle cos | buy high, sell low | 1.1 | 1.3 | +80% |
| Stablecoin supply 7d change | buy high, sell low | 0.4 | 1.5 | +93% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.3 | 0.5 | +30% |
| Long/short account ratio | sell high, buy low | 1.0 | 0.7 | +5% |
| Regression slope 14d | buy high, sell low | 0.1 | 1.5 | +83% |
| Elliott phase cos | buy high, sell low | 0.8 | 0.7 | +18% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.9 | 0.5 | +26% |
| Implied minus realised vol | sell high, buy low | 0.3 | 0.4 | +13% |
| XS rank 30d return | buy high, sell low | 0.6 | 0.1 | +2% |
| XS rank 30d return | buy high, sell low vs other coins | 0.6 | 0.1 | +2% |
| BTC implied vol (DVOL) | sell high, buy low | 0.6 | 0.1 | +1% |
| Distance from 7d mean | buy high, sell low | 0.2 | 0.4 | +23% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 6.97 luck checks failed on average, 34 beat the null, 1 passed all, their 40 best by practice score made a median +5.2% on the test (60% positive), best val score -0.43; without: 1200 genomes, 7.46 luck checks failed on average, 2 beat the null, 0 passed all, their 40 best by practice score made a median +3.8% on the test (78% positive), best val score -1.09.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +4.9% median on the test, 40 beat the null; without the data +2.8% median on the test, 2 beat the null.
