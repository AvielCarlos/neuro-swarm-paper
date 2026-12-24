# Overnight research leaderboard

History 2020-01-05 to 2026-10-25 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-25 to 2026-12-24** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.65.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +7.3% | 2.26 | 5.1% |
| Buy & hold, all 50 equal weight | -39.7% | -3.88 | 47.7% |
| Buy & hold, BTC | -40.7% | -4.36 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 1.59 | 1.76 | 1.43 | 0.21 | 12.4% | +19.8% | 5.01 | 6.1% | 67% | -0.07 | 46% |
| 2 | past best | neural | 1.85 | 2.14 | 1.56 | 0.40 | 15.0% | +9.1% | 2.58 | 5.2% | 70% | 0.05 | 48% |
| 3 | past best | neural | 1.83 | 2.20 | 1.47 | 0.44 | 15.9% | +2.5% | 0.76 | 9.9% | 72% | 0.08 | 48% |
| 4 | past best | neural | 1.61 | 1.93 | 1.28 | 0.29 | 14.4% | -1.1% | -0.18 | 9.7% | 59% | 0.11 | 46% |
| 5 | Bot styles 19 (crossbred) | neural | 1.63 | 1.94 | 1.31 | 0.29 | 16.7% | +5.5% | 1.45 | 8.0% | 69% | -0.01 | 48% |
| 6 | 4h swing 24 (crossbred) | neural | 1.62 | 2.02 | 1.22 | 0.33 | 12.9% | +23.0% | 5.18 | 5.5% | 61% | -0.11 | 48% |
| 7 | past best | neural | 1.79 | 2.03 | 1.55 | 0.34 | 12.7% | +15.3% | 3.61 | 4.8% | 67% | 0.00 | 46% |
| 8 | Bot styles 19 (crossbred) | neural | 1.95 | 2.49 | 1.41 | 0.61 | 12.3% | +7.0% | 2.29 | 5.6% | 70% | -0.04 | 41% |
| 9 | past best | neural | 1.73 | 2.25 | 1.20 | 0.47 | 15.1% | +17.9% | 4.40 | 4.2% | 63% | -0.05 | 48% |
| 10 | Bot styles 19 (crossbred) | neural | 1.57 | 2.02 | 1.13 | 0.33 | 14.3% | +17.4% | 3.96 | 5.9% | 65% | -0.13 | 45% |
| 11 | past best | neural | 1.65 | 2.00 | 1.29 | 0.32 | 14.7% | -3.5% | -0.98 | 12.2% | 70% | 0.20 | 47% |
| 12 | past best | neural | 1.20 | 1.24 | 1.17 | 0.06 | 15.6% | -0.5% | -0.04 | 9.3% | 69% | 0.17 | 47% |
| 13 | Bot styles 19 (crossbred) | neural | 1.69 | 2.13 | 1.26 | 0.39 | 11.6% | +9.3% | 2.25 | 7.4% | 72% | -0.04 | 46% |
| 14 | past best | formula | 2.51 | 2.72 | 2.31 | 0.84 | 15.9% | +14.1% | 4.66 | 3.3% | 72% | -0.22 | 25% |
| 15 | past best | neural | 1.54 | 1.73 | 1.34 | 0.19 | 12.5% | +22.1% | 5.40 | 5.2% | 69% | -0.14 | 43% |

Across all 1940 hall-of-fame genomes: median test Sharpe 2.17, 73% positive. Correlation between validation score and test Sharpe: 0.12 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Funding carry vs market | 1.00 |
| Daily pivot distance | 1.00 |
| Coin news tone 7d | 1.00 |
| 10y yield 5d change | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Fear & Greed 7d change | 1.00 |
| XS rank 1d return | 1.00 |
| Long/short account ratio | 1.00 |
| Skewness 7d | 1.00 |
| VIX level | 1.00 |
| Regression slope 3d | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.5% return, Sharpe 3.43, max drawdown 2.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.51 | 72% | +14.1% | 4.66 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.86 | 70% | +3.1% | 0.87 |
| 3 | +1.58·[Funding 7d avg] +1.89·[S&P 500 20d return] +0.74·[min(Donchian position, MACD hist)] +5.08·[(News tone 24h - Quarter-hour buying pressure 4h)] (every 7d) | 0.83 | 56% | +8.2% | 2.52 |
| 4 | +5.96·[Stablecoin supply 7d change] +5.46·[Regression slope 3d × News: Hacks & exploits] -1.29·[max(Relative strength 1d, Volatility regime)] -0.20·[Last 15 min push] (every 7d) | 1.06 | 56% | +6.3% | 3.15 |
| 5 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.62 | 67% | +9.7% | 3.27 |
| 6 | -0.65·[Halving cycle cos × Weekday sin] -0.76·[(BTC implied vol (DVOL) - MACD hist)] +13.26·[(Fear & Greed level - Fear & Greed 7d change)] +0.38·[S&P 500 5d return × Long/short account ratio] (every bar) | 1.54 | 65% | +12.8% | 2.65 |
| 7 | +1.00·[min(Volatility of volatility, Fibonacci level gap)] +15.65·[(Fear & Greed level - Fear & Greed 7d change)] +0.93·[Market dispersion when Autocorrelation 3d > 0] +0.53·[min(Market dispersion, VIX level)] (every bar) | 1.57 | 59% | +0.6% | 0.28 |
| 8 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.64 | 65% | +5.1% | 1.42 |
| 9 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.44 | 59% | +9.1% | 2.86 |
| 10 | +0.67·[min(OBV trend, ADX trend strength)] +15.69·[(Fear & Greed level - Fear & Greed 7d change)] +1.08·[Skewness 7d when MACD hist > 0] +1.86·[max(Halving cycle sin, XS rank 30d return)] (every bar) | 1.37 | 59% | +2.4% | 0.73 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +2.8% return, Sharpe 2.52, max drawdown 1.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +79.66·Funding carry -2.37·BTC lead-lag -1.61·Pairs / relative value +1.41·Trend-following +1.39·Grid (every 7d) | No mirror 1h | 1.41 | 61% | +2.8% | 2.12 |
| 2 | +77.58·Funding carry -3.45·Short-term reversal +2.50·Mean reversion +2.47·Trend-following -2.03·Momentum rotation (every 7d) | No mirror 1h | 1.03 | 56% | +6.9% | 2.75 |
| 3 | +82.23·Funding carry +2.79·BTC lead-lag +2.64·Pairs / relative value +2.26·Mean reversion +1.85·Moving-average trend (every 3d) | Core 1h triplet | 0.90 | 56% | -1.2% | -1.21 |
| 4 | +82.87·Funding carry +3.14·Trend-following +2.60·Pairs / relative value -2.22·Momentum rotation -2.04·Moving-average trend (every bar) | Past best | 1.12 | 46% | +2.1% | 2.50 |
| 5 | +82.70·Funding carry +6.78·Trend-following -6.20·Momentum rotation +4.15·Moving-average trend +4.05·Cascade fade (every bar) | Past best | 0.87 | 46% | +3.6% | 4.21 |
| 6 | +67.86·Funding carry +3.54·Trend-following +3.33·Mean reversion +2.73·Cascade fade +1.70·BTC lead-lag (every 7d) | Core 1h triplet | 0.73 | 52% | +2.7% | 2.11 |
| 7 | +77.99·Funding carry -3.36·Short-term reversal -2.51·Hour-of-day seasonality -1.95·Grid +1.93·Mean reversion (every 7d) | No mirror 1h | 1.05 | 57% | +2.7% | 2.56 |
| 8 | +84.82·Funding carry +5.74·Trend-following +4.92·Cascade fade +3.39·Moving-average trend +1.49·Mean reversion (every 4h) | Bot styles | 0.50 | 48% | +4.3% | 4.43 |
| 9 | +77.84·Funding carry +3.62·Moving-average trend +2.20·Mean reversion -1.28·Short-term reversal -1.16·Breakout (every 7d) | No mirror 1h | 0.97 | 56% | +2.8% | 2.08 |
| 10 | +82.33·Funding carry -6.47·Momentum rotation +3.78·Grid +1.38·Pairs / relative value +0.94·Cascade fade (every 1d) | Recent majors | 1.30 | 54% | +1.2% | 1.56 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +4.9% | +4.7% | +3.3% | +4.9% |
| Core 1h twin (all 1h) | +12.2% | +12.8% | +10.1% | +12.6% |
| Core 1h triplet (all 1h) | +7.6% | +9.2% | +4.9% | +8.2% |
| Bot styles (all 1h) | +10.0% | +12.2% | +7.4% | +9.9% |
| 4h swing (all 4h) | +14.1% | +14.1% | +14.7% | +14.1% |
| 4h swing twin (all 4h) | +3.3% | +3.3% | -4.4% | +4.0% |
| Majors 1h (majors 1h) | +9.0% | +10.5% | +6.7% | +9.0% |
| Majors 4h (majors 4h) | +14.1% | +14.1% | +9.8% | +14.6% |
| Alts 1h (alts 1h) | +9.7% | +9.8% | +2.1% | +10.8% |
| Alts 4h (alts 4h) | +10.9% | +10.9% | +10.9% | +11.1% |
| Recent year 1h (all 1h recent) | +4.3% | +5.0% | +5.2% | +4.0% |
| Recent year 4h (all 4h recent) | +9.1% | +9.1% | +9.1% | +9.9% |
| Recent majors (majors 1h recent) | +2.7% | +3.3% | +1.5% | +2.6% |
| Recent alts (alts 1h recent) | +3.8% | +6.1% | +0.6% | +4.2% |
| No mirror 1h (all 1h) | +10.8% | +11.5% | +33.0% | +9.2% |
| No mirror 4h (all 4h) | +6.0% | +6.0% | +8.8% | +6.3% |

Species teams on the test window: neural +7.3%; formula +8.5%; style +2.8%.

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

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1772 |
| val drawdown | big losses in practice | 2332 |
| exposure | barely trading | 198 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 872 |
| months won | one lucky month carrying the rest | 2349 |
| up and down markets | only winning in one market direction | 1258 |
| deflated Sharpe | best-of-many-tries luck | 3179 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2496 |
| both coin groups | edge on only a few coins | 1085 |
| early and late | edge in only one stretch of time | 1668 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3143 |
| beats null | scores luck alone reaches on scrambled history | 3079 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.74 (Sharpe 0.75); Core 1h triplet reached val score -1.47 (Sharpe 1.02); 4h swing twin reached val score -2.22 (Sharpe 0.13); Majors 1h reached val score -1.12 (Sharpe 0.72). **The bar for real genomes: val score above -1.12.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.91 | 2.77 | 2.65 |
| formula | 4.01 | 1.85 | 2.21 |
| style | 4.58 | 2.11 | -0.51 |

## What works with what (ledger after 48 batch(es), older votes fade)

Worked best together: Lag gap vs BTC 4h + XS rank 30d return (+0.00); Buying pressure 1h + Elliott phase sin (-0.00); Coin news tone 7d + XS rank 1d return (-0.00); Kurtosis 7d + News: Hacks & exploits (-0.00); Open interest 1d change + Return 4h (-0.00); Same-hour seasonality 60d + Variance ratio (Hurst proxy) (-0.00).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1746.91); 10y yield 5d change + US dollar 5d change (-1650.39); Fear & Greed level + S&P 500 20d return (-1501.86); 10y yield 5d change + Fear & Greed level (-1191.94); Fear & Greed level + Nasdaq 5d return (-1175.39); 10y yield 5d change + Wikipedia crypto attention (-1158.81).

**Placebo check:** moon-phase inputs rank 16 and 83 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: VIX 5d change, Ichimoku tenkan-kijun, Variance ratio (Hurst proxy), ADX trend strength, BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 9.90 | -1.52 |
| 1 | 130 | 8.03 | -3.46 |
| 2 | 120 | 4.79 | -0.85 |
| 3 | 130 | -0.54 | -1.75 |
| 4 | 90 | 4.25 | -0.66 |
| 5 | 610 | 3.23 | -1.68 |
| 6 | 150 | -0.66 | -1.48 |
| 7 | 140 | 3.11 | -2.53 |
| 8 | 140 | 3.47 | -1.66 |
| 9 | 90 | 4.04 | -1.20 |
| 10 | 370 | -0.31 | -1.18 |
| 11 | 570 | 2.10 | -1.40 |
| 12 | 230 | 10.03 | -2.46 |
| 13 | 240 | 3.52 | -1.47 |
| 14 | 170 | 2.93 | -0.67 |
| 15 | 200 | 0.09 | -2.32 |
| 16 | 200 | 1.43 | -1.26 |
| 17 | 190 | -0.53 | -2.14 |
| 18 | 830 | 2.76 | -0.86 |
| 19 | 90 | 5.21 | -0.45 |
| 20 | 130 | 6.15 | -2.96 |
| 21 | 130 | 8.00 | -3.32 |
| 22 | 130 | 5.85 | -0.98 |
| 23 | 140 | 1.54 | -2.15 |
| 24 | 90 | 6.10 | -0.46 |
| 25 | 510 | 4.00 | -1.54 |
| 26 | 270 | 3.55 | -2.10 |
| 27 | 240 | 2.22 | -1.94 |
| 28 | 210 | 4.34 | -2.30 |
| 29 | 150 | 2.28 | -1.79 |
| 30 | 390 | 11.27 | -2.56 |
| 31 | 400 | 8.32 | -3.44 |
| 32 | 400 | 5.09 | -0.72 |
| 33 | 630 | 3.29 | -0.89 |
| 34 | 390 | 6.73 | -1.22 |
| 35 | 2250 | 3.96 | -1.59 |
| 36 | 740 | 3.25 | -1.06 |
| 37 | 490 | 3.98 | -2.20 |
| 38 | 490 | 5.72 | -1.58 |
| 39 | 430 | 6.94 | -1.07 |
| 40 | 230 | 6.24 | -1.40 |
| 41 | 250 | 7.32 | -3.18 |
| 42 | 230 | 5.57 | -0.94 |
| 43 | 390 | 4.28 | -2.22 |
| 44 | 210 | 7.54 | -0.71 |
| 45 | 890 | 2.69 | -1.35 |
| 46 | 670 | 0.42 | -1.59 |
| 47 | 410 | 2.04 | -1.97 |
| 48 | 400 | 9.55 | -1.47 |
| 49 | 300 | 5.89 | -1.31 |
| 50 | 410 | 16.25 | -1.90 |
| 51 | 430 | 15.35 | -3.71 |
| 52 | 300 | 11.47 | -1.54 |
| 53 | 490 | 5.24 | -1.81 |
| 54 | 270 | 8.23 | -1.79 |
| 55 | 610 | 4.51 | -1.72 |
| 56 | 150 | 5.41 | -2.39 |
| 57 | 140 | 7.43 | -2.29 |
| 58 | 140 | 8.97 | -2.54 |
| 59 | 90 | 7.46 | -2.31 |
| 60 | 730 | 8.13 | -2.18 |
| 61 | 2140 | 7.37 | -1.81 |
| 62 | 450 | 9.54 | -1.75 |
| 63 | 620 | 21.76 | -3.26 |
| 64 | 390 | 10.14 | -1.49 |
| 65 | 390 | 4.62 | -1.85 |
| 66 | 720 | 4.78 | -1.98 |
| 67 | 340 | 7.97 | -2.68 |
| 68 | 300 | 17.62 | -1.70 |
| 69 | 170 | 10.17 | -1.20 |
| 70 | 190 | 4.57 | -1.37 |
| 71 | 300 | 4.47 | -2.67 |
| 72 | 370 | 1.34 | -0.86 |
| 73 | 690 | 0.91 | -1.58 |
| 74 | 160 | 5.24 | -1.09 |
| 75 | 300 | 3.30 | -2.01 |
| 76 | 210 | 5.74 | -1.11 |
| 77 | 380 | 0.67 | -1.72 |
| 78 | 690 | 3.30 | -1.52 |
| 79 | 190 | 3.24 | -0.89 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.01). **0 of 106 signals passed** clearly; 16 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour sin | buy high, sell low | 1.7 | 1.0 | +55% |
| Hour cos | sell high, buy low | 1.7 | 1.0 | +55% |
| Halving cycle cos | buy high, sell low | 0.8 | 1.5 | +85% |
| Ichimoku cloud distance | buy high, sell low | 0.3 | 2.0 | +101% |
| Market dispersion | buy high, sell low | 1.5 | 0.8 | +46% |
| Donchian position | buy high, sell low | 0.4 | 1.8 | +87% |
| Distance from 7d mean | buy high, sell low | 0.7 | 1.5 | +77% |
| Elliott phase cos | buy high, sell low | 0.7 | 1.4 | +34% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.7 | 1.3 | +64% |
| Stablecoin supply 7d change | buy high, sell low | 0.4 | 1.6 | +89% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.0 | 0.8 | +44% |
| Return 3d | buy high, sell low | 0.3 | 1.2 | +61% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.7 | 0.2 | +4% |
| BTC implied vol (DVOL) | sell high, buy low | 0.4 | 0.4 | +11% |
| XS rank 30d return | buy high, sell low | 0.4 | 0.3 | +5% |
| XS rank 30d return | buy high, sell low vs other coins | 0.4 | 0.3 | +5% |
| US dollar 5d change | sell high, buy low | 0.3 | 0.4 | +17% |
| Elliott leg vs prior same-dir | buy high, sell low | 0.0 | 0.2 | +8% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 8.54 luck checks failed on average, 1 beat the null, 0 passed all, their 40 best by practice score made a median +7.5% on the test (88% positive), best val score -0.86; without: 1200 genomes, 7.71 luck checks failed on average, 9 beat the null, 0 passed all, their 40 best by practice score made a median +2.8% on the test (57% positive), best val score -0.72.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +6.3% median on the test, 18 beat the null; without the data +3.3% median on the test, 6 beat the null.
