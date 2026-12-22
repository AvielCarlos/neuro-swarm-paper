# Overnight research leaderboard

History 2020-01-03 to 2026-10-23 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-23 to 2026-12-22** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.43.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +13.4% | 3.46 | 6.4% |
| Buy & hold, all 50 equal weight | -45.7% | -4.78 | 49.5% |
| Buy & hold, BTC | -44.4% | -5.03 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.19 | 2.63 | 1.75 | 0.68 | 10.8% | +17.4% | 3.72 | 7.2% | 72% | -0.06 | 45% |
| 2 | Core 1h triplet 14 (crossbred) | neural | 2.26 | 2.39 | 2.13 | 0.55 | 12.8% | +11.3% | 2.62 | 8.2% | 78% | -0.05 | 46% |
| 3 | Core 1h 4 (crossbred) | neural | 2.22 | 2.08 | 2.36 | 0.37 | 14.5% | +22.2% | 4.85 | 6.4% | 78% | -0.07 | 47% |
| 4 | past best | neural | 2.22 | 2.50 | 1.94 | 0.61 | 10.2% | +10.9% | 2.99 | 5.6% | 72% | -0.05 | 41% |
| 5 | past best | neural | 2.24 | 2.32 | 2.16 | 0.51 | 13.3% | +15.4% | 3.97 | 4.8% | 74% | -0.00 | 46% |
| 6 | past best | neural | 1.70 | 1.57 | 1.84 | 0.13 | 12.9% | +9.7% | 2.13 | 10.1% | 74% | -0.05 | 48% |
| 7 | past best | neural | 2.22 | 2.77 | 1.67 | 0.75 | 11.2% | +3.7% | 1.31 | 5.9% | 74% | 0.08 | 43% |
| 8 | Core 1h 4 (crossbred) | neural | 2.04 | 2.13 | 1.96 | 0.39 | 12.3% | +16.5% | 3.66 | 6.4% | 78% | -0.02 | 46% |
| 9 | past best | neural | 1.96 | 2.05 | 1.87 | 0.35 | 12.2% | +18.9% | 4.40 | 5.2% | 74% | -0.01 | 47% |
| 10 | Majors 4h 39 (crossbred) | neural | 2.19 | 2.02 | 2.36 | 0.34 | 14.1% | +6.7% | 2.26 | 6.5% | 81% | -0.00 | 47% |
| 11 | Bot styles 19 (crossbred) | neural | 2.23 | 2.48 | 1.98 | 0.60 | 13.2% | +9.3% | 2.65 | 6.1% | 78% | -0.02 | 43% |
| 12 | Core 1h 4 (crossbred) | neural | 2.14 | 2.40 | 1.88 | 0.55 | 13.0% | +21.3% | 4.41 | 6.9% | 72% | -0.13 | 45% |
| 13 | Core 1h 4 (crossbred) | neural | 2.08 | 2.20 | 1.96 | 0.44 | 11.2% | +22.3% | 5.37 | 4.6% | 78% | -0.06 | 44% |
| 14 | Core 1h triplet 14 (crossbred) | neural | 2.06 | 2.07 | 2.05 | 0.36 | 13.7% | +6.4% | 2.13 | 6.6% | 74% | 0.06 | 46% |
| 15 | Core 1h 4 (crossbred) | neural | 2.12 | 2.37 | 1.87 | 0.54 | 12.1% | +24.1% | 5.21 | 5.5% | 80% | -0.08 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.89, 58% positive. Correlation between validation score and test Sharpe: -0.01 (near zero means validation skill did not carry forward).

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
| 10y yield 5d change | 1.00 |
| Daily pivot distance | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Open interest 1d change | 1.00 |
| Funding 7d avg | 1.00 |
| Funding rate | 1.00 |
| Fear & Greed 7d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.3% return, Sharpe 2.46, max drawdown 4.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] | 2.10 | 72% | +4.5% | 1.27 |
| 2 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] | 2.16 | 72% | +8.4% | 2.88 |
| 3 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] | 2.74 | 78% | +14.0% | 4.66 |
| 4 | +0.67·[min(OBV trend, ADX trend strength)] +15.69·[(Fear & Greed level - Fear & Greed 7d change)] +1.08·[Skewness 7d when MACD hist > 0] +1.86·[max(Halving cycle sin, XS rank 30d return)] | 1.86 | 63% | +1.7% | 0.54 |
| 5 | +1.02·[Moon phase cos (placebo) × Weekday cos] +11.98·[(Fear & Greed level - Fear & Greed 7d change)] +0.14·[min(News tone shift (24h vs 7d), VIX 5d change)] | 2.01 | 72% | +13.0% | 2.86 |
| 6 | -1.47·[(Weekday cos - Open interest 1d change)] -0.75·[Halving cycle sin when BTC on-chain transactions 7d change > 0] +10.66·[(Fear & Greed level - Fear & Greed 7d change)] -2.71·[min(News tone 24h, Coin news tone 7d)] | 1.88 | 65% | +4.9% | 1.18 |
| 7 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] | 1.90 | 67% | +11.7% | 4.34 |
| 8 | -0.70·[(DI+ minus DI- - S&P 500 20d return)] +0.64·[min(US dollar 5d change, Stablecoin supply 7d change)] +8.58·[(Fear & Greed level - Fear & Greed 7d change)] -0.87·[max(Ichimoku cloud distance, S&P 500 5d return)] | 1.93 | 70% | +3.1% | 1.07 |
| 9 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] | 2.04 | 67% | +10.8% | 2.64 |
| 10 | -0.88·[Halving cycle cos × DI+ minus DI-] -0.26·[max(Permutation entropy 2d, Daily pivot distance)] +20.58·[(Fear & Greed level - Fear & Greed 7d change)] -1.69·[max(Volatility regime, Kaufman efficiency)] | 1.88 | 59% | +11.4% | 3.60 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +3.9% return, Sharpe 4.09, max drawdown 1.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +84.63·Funding carry +8.42·Trend-following +4.45·Moving-average trend -3.38·Momentum rotation +1.38·Mean reversion | 4h swing twin | 1.66 | 59% | +5.0% | 4.06 |
| 2 | +82.81·Funding carry +10.62·Trend-following +6.24·Moving-average trend +4.58·Cascade fade -3.29·DCA (buy the dip) | 4h swing twin | 1.41 | 57% | +4.4% | 3.45 |
| 3 | +68.65·Funding carry -6.61·Momentum rotation +4.78·Grid -2.36·Moving-average trend +2.27·Pairs / relative value | Recent year 4h | 1.88 | 57% | +1.7% | 2.28 |
| 4 | +84.09·Funding carry +8.23·Trend-following -4.90·Momentum rotation +4.24·Cascade fade +3.33·Moving-average trend | No mirror 1h | 1.59 | 57% | +4.5% | 4.52 |
| 5 | +76.62·Funding carry +10.01·Moving-average trend +8.24·Trend-following +7.89·Mean reversion +4.54·Cascade fade | No mirror 1h | 1.68 | 59% | +3.8% | 3.88 |
| 6 | +80.05·Funding carry +9.42·Trend-following -5.92·Momentum rotation +4.85·Moving-average trend +3.34·RSI reversion | Core 1h twin | 1.47 | 56% | +4.8% | 3.58 |
| 7 | +79.20·Funding carry +8.15·Moving-average trend +7.49·Trend-following -3.97·DCA (buy the dip) +2.78·Mean reversion | No mirror 1h | 1.29 | 52% | +4.1% | 3.48 |
| 8 | +94.40·Funding carry +13.02·Moving-average trend +10.78·Mean reversion +6.27·Trend-following -3.73·RSI reversion | No mirror 1h | 1.24 | 56% | +4.3% | 3.37 |
| 9 | +82.72·Funding carry +10.78·Trend-following +5.26·Moving-average trend -4.10·Momentum rotation +3.70·RSI reversion | Bot styles | 1.31 | 52% | +7.5% | 4.26 |
| 10 | +84.25·Funding carry +9.27·Mean reversion +8.38·Moving-average trend +7.59·Trend-following +4.45·Grid | No mirror 1h | 1.17 | 50% | +5.9% | 4.58 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +20.0% | +20.2% | +19.1% | +20.1% |
| Core 1h twin (all 1h) | +4.7% | +4.7% | +2.8% | +5.0% |
| Core 1h triplet (all 1h) | +6.8% | +6.9% | +9.9% | +6.3% |
| Bot styles (all 1h) | +11.9% | +13.0% | +13.0% | +11.8% |
| 4h swing (all 4h) | -6.0% | -5.6% | -7.5% | -5.8% |
| 4h swing twin (all 4h) | +15.0% | +15.6% | +17.3% | +14.9% |
| Majors 1h (majors 1h) | +10.3% | +9.8% | +7.0% | +10.8% |
| Majors 4h (majors 4h) | +9.9% | +9.1% | +9.6% | +10.4% |
| Alts 1h (alts 1h) | -2.9% | -1.7% | -7.9% | -2.4% |
| Alts 4h (alts 4h) | +11.6% | +11.3% | +14.2% | +11.9% |
| Recent year 1h (all 1h recent) | +7.4% | +7.3% | +4.5% | +7.8% |
| Recent year 4h (all 4h recent) | +8.6% | +8.5% | +11.2% | +8.5% |
| Recent majors (majors 1h recent) | +1.2% | +2.9% | +4.8% | +0.7% |
| Recent alts (alts 1h recent) | +9.8% | +9.7% | +10.9% | +10.0% |
| No mirror 1h (all 1h) | -6.4% | -5.4% | -5.0% | -6.4% |
| No mirror 4h (all 4h) | +4.3% | +4.8% | -1.6% | +5.2% |

Species teams on the test window: neural +13.4%; formula +8.3%; style +3.9%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 88 | +0.69% | 1.24x |
| Implied minus realised vol | low | 22 | -0.67% | 1.87x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 35 | -0.42% | 1.19x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News: Lawsuits & fraud | high | 156 | +0.32% | 1.00x |
| Headline volume 24h | low | 5 | +0.29% | 0.80x |
| Stablecoin supply 7d change | high | 33 | +0.29% | 0.65x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 2 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1158 |
| val drawdown | big losses in practice | 1971 |
| exposure | barely trading | 827 |
| months won | one lucky month carrying the rest | 1900 |
| up and down markets | only winning in one market direction | 1397 |
| deflated Sharpe | best-of-many-tries luck | 3176 |
| enough trades | too few bets to judge | 329 |
| t-stat | returns not clearly above zero | 2235 |
| both coin groups | edge on only a few coins | 1321 |
| early and late | edge in only one stretch of time | 1841 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3170 |
| beats null | scores luck alone reaches on scrambled history | 2869 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.21 (Sharpe 0.17); Core 1h triplet reached val score -2.91 (Sharpe 0.25); 4h swing twin reached val score -2.70 (Sharpe -0.18); Majors 1h reached val score -0.92 (Sharpe 1.23). **The bar for real genomes: val score above -0.92.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.72 | 2.93 | 3.29 |
| formula | 3.21 | 2.93 | 1.66 |
| style | 4.51 | 2.33 | -0.20 |

## What works with what (ledger after 45 batch(es), older votes fade)

Worked best together: Lag gap vs BTC 4h + XS rank 30d return (+0.00); Buying pressure 1h + Elliott phase sin (-0.00); Buying pressure vs market 24h + Implied minus realised vol (-0.00); Coin Wikipedia attention + Distance from 1d mean (-0.00); Coin news tone 7d + XS rank 1d return (-0.00); Lag gap vs BTC 4h + News: Regulation (-0.00).

Did not work: 10y yield 5d change + US dollar 5d change (-2561.69); 10y yield 5d change + Wikipedia crypto attention (-1830.04); Fear & Greed level + S&P 500 20d return (-1778.95); 10y yield 5d change + Fear & Greed level (-1485.50); Fear & Greed 7d change + Fear & Greed level (-1278.01); 10y yield 5d change + Moon phase sin (placebo) (-1199.30).

**Placebo check:** moon-phase inputs rank 5 and 74 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Volume surprise, Return 4h, Variance ratio (Hurst proxy), BTC 1d move, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 270 | 9.93 | -1.35 |
| 1 | 270 | 5.72 | -4.38 |
| 2 | 270 | 5.53 | -0.63 |
| 3 | 280 | -0.36 | -2.76 |
| 4 | 190 | 5.57 | 0.19 |
| 5 | 1400 | 0.24 | -2.38 |
| 6 | 300 | -1.22 | -0.74 |
| 7 | 290 | 0.78 | -2.44 |
| 8 | 290 | 8.47 | -3.14 |
| 9 | 180 | 3.84 | -0.26 |
| 10 | 830 | 0.01 | -1.26 |
| 11 | 1300 | -1.71 | -2.47 |
| 12 | 550 | 8.23 | -2.21 |
| 13 | 560 | -2.90 | -2.91 |
| 14 | 400 | 5.69 | 0.27 |
| 15 | 1210 | -2.90 | -1.77 |
| 16 | 1210 | 0.15 | -0.78 |
| 17 | 1210 | -2.73 | -2.43 |
| 18 | 2220 | -0.22 | -2.22 |
| 19 | 340 | 3.75 | 0.01 |
| 20 | 290 | 8.78 | -1.19 |
| 21 | 370 | 6.83 | -4.38 |
| 22 | 280 | 9.13 | -0.87 |
| 23 | 500 | -0.85 | -2.08 |
| 24 | 250 | 4.53 | -0.44 |
| 25 | 1320 | 0.49 | -1.90 |
| 26 | 310 | 1.40 | -0.63 |
| 27 | 300 | -2.90 | -3.00 |
| 28 | 290 | 1.65 | -2.57 |
| 29 | 190 | 2.44 | -0.20 |
| 30 | 1190 | 10.40 | -2.26 |
| 31 | 1490 | 6.65 | -4.56 |
| 32 | 1170 | 8.27 | -1.99 |
| 33 | 2580 | 0.95 | -2.33 |
| 34 | 1610 | 7.30 | -0.80 |
| 35 | 6870 | -1.30 | -2.15 |
| 36 | 3850 | 3.57 | -0.74 |
| 37 | 2110 | -2.90 | -2.59 |
| 38 | 1710 | 11.04 | -1.79 |
| 39 | 1960 | 8.94 | -0.73 |
| 40 | 720 | 10.73 | -1.06 |
| 41 | 720 | 7.00 | -4.35 |
| 42 | 730 | 10.34 | -0.18 |
| 43 | 1180 | 2.44 | -2.41 |
| 44 | 630 | 6.45 | -0.27 |
| 45 | 1130 | 0.58 | -2.31 |
| 46 | 630 | 2.73 | -1.26 |
| 47 | 470 | -1.50 | -2.58 |
| 48 | 350 | 7.58 | -2.34 |
| 49 | 290 | 1.49 | -0.45 |
| 50 | 410 | 18.20 | -1.68 |
| 51 | 890 | 24.49 | -4.84 |
| 52 | 380 | 15.39 | -1.81 |
| 53 | 650 | 7.27 | -2.35 |
| 54 | 370 | 12.07 | -0.37 |
| 55 | 1400 | 0.97 | -2.22 |
| 56 | 880 | 4.56 | -0.72 |
| 57 | 580 | 8.12 | -2.84 |
| 58 | 590 | 10.00 | -2.77 |
| 59 | 420 | 12.65 | -0.22 |
| 60 | 4790 | 4.65 | -2.27 |
| 61 | 5650 | 3.94 | -0.93 |
| 62 | 2150 | 14.53 | -1.83 |
| 63 | 2480 | 15.89 | -4.84 |
| 64 | 2770 | 15.36 | -1.43 |
| 65 | 1290 | 1.52 | -2.75 |
| 66 | 1820 | 5.92 | -0.73 |
| 67 | 820 | -2.17 | -2.39 |
| 68 | 970 | 20.23 | -1.39 |
| 69 | 600 | 12.80 | -0.37 |
| 70 | 560 | 11.16 | -1.78 |
| 71 | 560 | 4.66 | -4.33 |
| 72 | 870 | -0.06 | -0.71 |
| 73 | 1310 | 0.83 | -2.11 |
| 74 | 400 | 6.84 | -0.54 |
| 75 | 290 | -0.37 | -2.76 |
| 76 | 300 | 6.05 | -1.35 |
| 77 | 310 | 1.01 | -2.81 |
| 78 | 1310 | 4.71 | -1.72 |
| 79 | 190 | 5.24 | -0.85 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.74). **0 of 106 signals passed** clearly; 16 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Return 7d | buy high, sell low | 0.7 | 2.7 | +141% |
| 10y yield 5d change | sell high, buy low | 2.5 | 0.7 | +31% |
| Hour sin | sell high, buy low | 2.2 | 0.8 | +48% |
| Hour cos | sell high, buy low | 2.2 | 0.8 | +48% |
| Market dispersion | buy high, sell low | 1.9 | 0.9 | +52% |
| Same-hour seasonality 60d | buy high, sell low | 1.1 | 1.7 | +75% |
| Ichimoku cloud distance | buy high, sell low | 0.2 | 2.4 | +123% |
| Distance from 7d mean | buy high, sell low | 0.6 | 1.9 | +97% |
| Halving cycle cos | buy high, sell low | 1.7 | 0.8 | +45% |
| Donchian position | buy high, sell low | 0.7 | 1.7 | +82% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.7 | 1.4 | +68% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.4 | 0.7 | +37% |
| Elliott phase cos | buy high, sell low | 1.2 | 0.5 | +12% |
| VIX level | buy high, sell low | 0.4 | 1.4 | +59% |
| Stablecoin supply 7d change | buy high, sell low | 0.5 | 1.1 | +64% |
| Weekday cos | sell high, buy low | 0.1 | 1.3 | +73% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 8.4 luck checks failed on average, 2 beat the null, 0 passed all, their 40 best by practice score made a median -0.6% on the test (47% positive), best val score -0.79; without: 1200 genomes, 7.82 luck checks failed on average, 23 beat the null, 0 passed all, their 40 best by practice score made a median +4.7% on the test (88% positive), best val score -0.49.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +2.9% median on the test, 242 beat the null; without the data +5.1% median on the test, 132 beat the null.
