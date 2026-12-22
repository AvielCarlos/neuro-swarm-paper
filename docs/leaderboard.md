# Overnight research leaderboard

History 2020-01-03 to 2026-10-23 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-23 to 2026-12-22** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.27.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.9% | 4.45 | 2.6% |
| Buy & hold, all 50 equal weight | -46.4% | -4.91 | 49.9% |
| Buy & hold, BTC | -45.2% | -5.18 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.35 | 2.66 | 2.03 | 0.70 | 10.3% | +11.7% | 3.14 | 6.1% | 70% | -0.06 | 41% |
| 2 | 4h swing twin 29 (crossbred) | neural | 2.42 | 2.84 | 2.00 | 0.78 | 11.7% | +3.8% | 1.32 | 6.2% | 76% | 0.09 | 42% |
| 3 | 4h swing twin 29 (crossbred) | neural | 2.24 | 2.77 | 1.72 | 0.75 | 13.3% | +19.2% | 4.89 | 4.7% | 65% | -0.11 | 47% |
| 4 | 4h swing twin 29 (crossbred) | neural | 2.36 | 2.67 | 2.05 | 0.70 | 12.9% | +9.0% | 3.28 | 7.0% | 76% | 0.04 | 40% |
| 5 | Recent year 4h 55 (formula) | formula | 2.21 | 2.45 | 1.96 | 0.73 | 15.4% | +4.3% | 1.23 | 6.2% | 63% | -0.20 | 31% |
| 6 | Core 1h triplet 14 (crossbred) | neural | 2.20 | 2.33 | 2.08 | 0.51 | 11.8% | +25.2% | 5.51 | 5.2% | 74% | 0.01 | 47% |
| 7 | Core 1h triplet 14 (crossbred) | neural | 2.07 | 2.05 | 2.09 | 0.35 | 13.6% | +6.2% | 1.87 | 8.4% | 76% | 0.03 | 43% |
| 8 | 4h swing twin 29 (crossbred) | neural | 2.10 | 2.40 | 1.81 | 0.55 | 11.7% | +6.5% | 2.16 | 5.0% | 72% | 0.07 | 42% |
| 9 | Core 1h twin 9 (crossbred) | neural | 2.09 | 2.22 | 1.96 | 0.45 | 11.4% | +18.2% | 4.29 | 6.4% | 67% | -0.04 | 43% |
| 10 | past best | neural | 1.95 | 1.80 | 2.10 | 0.23 | 12.5% | +22.1% | 5.22 | 5.9% | 70% | -0.10 | 47% |
| 11 | Core 1h twin 9 (crossbred) | neural | 2.14 | 2.28 | 1.99 | 0.49 | 12.6% | +17.1% | 3.55 | 7.4% | 72% | -0.03 | 46% |
| 12 | past best | neural | 1.93 | 2.13 | 1.73 | 0.40 | 14.3% | +14.0% | 3.26 | 7.1% | 76% | -0.04 | 47% |
| 13 | Core 1h triplet 14 (crossbred) | neural | 1.92 | 1.94 | 1.91 | 0.29 | 13.3% | +0.9% | 0.39 | 8.8% | 76% | 0.13 | 43% |
| 14 | 4h swing 24 (crossbred) | neural | 1.73 | 1.95 | 1.52 | 0.29 | 13.3% | -5.9% | -1.57 | 15.6% | 67% | 0.20 | 46% |
| 15 | Alts 4h 49 (crossbred) | neural | 2.06 | 2.17 | 1.94 | 0.42 | 13.0% | +11.9% | 3.01 | 6.3% | 72% | -0.04 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.48, 63% positive. Correlation between validation score and test Sharpe: -0.01 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| MACD hist | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Daily pivot distance | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Distance from 7d mean | 1.00 |
| Funding 7d avg | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Long/short account ratio | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +6.8% return, Sharpe 2.21, max drawdown 5.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] | 2.21 | 63% | +4.3% | 1.23 |
| 2 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] | 2.24 | 72% | +8.1% | 2.79 |
| 3 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] | 2.01 | 67% | +11.5% | 4.25 |
| 4 | +0.67·[min(OBV trend, ADX trend strength)] +15.69·[(Fear & Greed level - Fear & Greed 7d change)] +1.08·[Skewness 7d when MACD hist > 0] +1.86·[max(Halving cycle sin, XS rank 30d return)] | 1.96 | 67% | +1.4% | 0.49 |
| 5 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] | 1.89 | 63% | +8.6% | 2.72 |
| 6 | +0.16·[S&P 500 20d return] -0.20·[Long/short account ratio] -0.32·[Regression projection 14d->3d] +2.39·[(Fear & Greed level - Fear & Greed 7d change)] | 2.02 | 67% | +12.5% | 2.67 |
| 7 | +0.24·[Skewness 7d when Autocorrelation 3d > 0] +0.48·[Donchian position × US dollar 5d change] -32.06·[(Nasdaq 5d return - Fear & Greed level)] -1.03·[max(Open interest 1d change, VIX level)] | 1.42 | 67% | +19.9% | 4.85 |
| 8 | +1.02·[Moon phase cos (placebo) × Weekday cos] +11.98·[(Fear & Greed level - Fear & Greed 7d change)] +0.14·[min(News tone shift (24h vs 7d), VIX 5d change)] | 2.12 | 70% | +12.7% | 2.80 |
| 9 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] | 2.16 | 69% | +10.7% | 2.62 |
| 10 | +1.00·[min(Volatility of volatility, Fibonacci level gap)] +15.65·[(Fear & Greed level - Fear & Greed 7d change)] +0.93·[Market dispersion when Autocorrelation 3d > 0] +0.53·[min(Market dispersion, VIX level)] | 2.14 | 69% | -0.4% | 0.08 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -4.9% return, Sharpe -5.07, max drawdown 4.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +67.83·Funding carry +1.63·Pairs / relative value +1.46·Cascade fade -1.45·Momentum rotation +1.02·DCA (buy the dip) | Recent year 4h | 1.47 | 46% | -5.5% | -5.57 |
| 2 | +82.87·Funding carry +3.14·Trend-following +2.60·Pairs / relative value -2.22·Momentum rotation -2.04·Moving-average trend | Recent year 4h | 1.74 | 54% | -4.6% | -4.74 |
| 3 | +67.96·Funding carry -6.67·Momentum rotation +3.16·Pairs / relative value -1.13·Moving-average trend +1.10·Short-term reversal | Recent year 4h | 1.73 | 48% | -2.0% | -2.96 |
| 4 | +85.75·Funding carry +4.73·Trend-following +4.67·Cascade fade +2.07·Pairs / relative value -1.79·RSI reversion | Recent year 4h | 1.28 | 54% | -4.1% | -4.63 |
| 5 | +80.14·Funding carry -6.67·Momentum rotation +1.13·Short-term reversal -1.05·Moving-average trend +0.73·Pairs / relative value | Recent year 4h | 1.65 | 48% | -8.2% | -5.02 |
| 6 | +82.87·Funding carry +5.44·Trend-following +4.68·Cascade fade +3.81·Grid +2.08·Pairs / relative value | Recent year 4h | 1.13 | 50% | -3.3% | -3.23 |
| 7 | +68.52·Funding carry +7.99·Trend-following -4.45·Momentum rotation +4.40·Moving-average trend +3.46·Cascade fade | 4h swing twin | 1.07 | 48% | +2.0% | 1.38 |
| 8 | +67.88·Funding carry +7.94·Trend-following -7.05·Momentum rotation +6.64·Moving-average trend +2.22·DCA (buy the dip) | Past best | 1.16 | 44% | +0.5% | 0.46 |
| 9 | +82.67·Funding carry +6.34·Trend-following +2.54·Cascade fade -2.40·Momentum rotation +2.07·Grid | Recent year 4h | 0.96 | 44% | -4.0% | -3.87 |
| 10 | +69.26·Funding carry +8.50·Moving-average trend +8.15·Trend-following -3.80·Momentum rotation +3.64·Cascade fade | Past best | 0.84 | 44% | +3.1% | 1.49 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +11.3% | +11.2% | +5.7% | +12.0% |
| Core 1h twin (all 1h) | +9.5% | +8.8% | +9.9% | +9.3% |
| Core 1h triplet (all 1h) | +10.7% | +10.6% | +10.4% | +11.1% |
| Bot styles (all 1h) | +5.3% | +5.1% | +3.7% | +5.6% |
| 4h swing (all 4h) | +0.3% | -0.8% | -6.1% | +1.3% |
| 4h swing twin (all 4h) | +10.6% | +10.2% | +2.7% | +11.4% |
| Majors 1h (majors 1h) | +10.8% | +10.5% | +8.5% | +11.2% |
| Majors 4h (majors 4h) | +9.2% | +10.3% | +1.3% | +10.0% |
| Alts 1h (alts 1h) | +3.5% | +4.3% | +1.8% | +3.5% |
| Alts 4h (alts 4h) | +10.2% | +9.9% | +6.6% | +10.9% |
| Recent year 1h (all 1h recent) | -1.7% | -1.2% | -3.0% | -1.2% |
| Recent year 4h (all 4h recent) | +8.0% | +9.1% | +8.8% | +7.9% |
| Recent majors (majors 1h recent) | +8.5% | +10.7% | +4.2% | +9.5% |
| Recent alts (alts 1h recent) | +20.8% | +20.4% | +21.4% | +20.7% |
| No mirror 1h (all 1h) | +13.5% | +14.9% | +7.7% | +14.2% |
| No mirror 4h (all 4h) | +10.0% | +11.3% | +2.7% | +10.9% |

Species teams on the test window: neural +13.8%; formula +6.8%; style -4.9%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 8 | +1.21% | 0.74x |
| Headline volume 24h | high | 80 | +0.73% | 1.34x |
| Implied minus realised vol | low | 22 | -0.67% | 1.87x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone 24h | low | 6 | +0.49% | 1.14x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News tone shift (24h vs 7d) | low | 32 | -0.40% | 1.29x |
| News: Lawsuits & fraud | high | 144 | +0.36% | 1.06x |
| Headline volume 24h | low | 6 | +0.34% | 0.76x |
| Stablecoin supply 7d change | high | 33 | +0.29% | 0.65x |
| News: ETF & institutional | high | 159 | +0.17% | 1.01x |
| Hacker News crypto attention | low | 107 | -0.15% | 0.92x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1266 |
| val drawdown | big losses in practice | 2175 |
| exposure | barely trading | 809 |
| months won | one lucky month carrying the rest | 2039 |
| up and down markets | only winning in one market direction | 1529 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 412 |
| t-stat | returns not clearly above zero | 2552 |
| both coin groups | edge on only a few coins | 1449 |
| early and late | edge in only one stretch of time | 2000 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3174 |
| beats null | scores luck alone reaches on scrambled history | 2554 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.92 (Sharpe -0.09); Core 1h triplet reached val score -2.11 (Sharpe 0.54); 4h swing twin reached val score -2.33 (Sharpe 0.79); Majors 1h reached val score -3.04 (Sharpe 0.01). **The bar for real genomes: val score above -1.92.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 5.17 | 2.76 | 1.80 |
| formula | 4.06 | 3.10 | 0.54 |
| style | 4.79 | 2.30 | -1.38 |

## What works with what (ledger after 42 batch(es), older votes fade)

Worked best together: S&P 500 5d return + XS rank 1d return (+0.80); Funding carry vs market + S&P 500 5d return (+0.59); Coin news tone 7d + S&P 500 5d return (+0.15); Coin news mentions 7d + S&P 500 5d return (+0.06); Lag gap vs BTC 4h + XS rank 30d return (+0.00); Daily pivot distance + Spot ETF net flows 5d (-0.00).

Did not work: 10y yield 5d change + US dollar 5d change (-3183.35); 10y yield 5d change + Wikipedia crypto attention (-2739.74); 10y yield 5d change + Moon phase sin (placebo) (-1742.08); Fear & Greed level + S&P 500 20d return (-1647.37); 10y yield 5d change + Fear & Greed 7d change (-1536.73); 10y yield 5d change + Fear & Greed level (-1478.50).

**Placebo check:** moon-phase inputs rank 4 and 75 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: VIX 5d change, Variance ratio (Hurst proxy), Correlation to BTC 7d, Regression projection 3d->1d, BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 260 | 8.71 | -2.37 |
| 1 | 260 | 5.43 | -4.36 |
| 2 | 260 | 6.37 | -1.82 |
| 3 | 270 | -0.68 | -2.31 |
| 4 | 180 | 5.79 | -0.67 |
| 5 | 1680 | 0.24 | -2.33 |
| 6 | 760 | -2.90 | -2.48 |
| 7 | 610 | 1.61 | -2.55 |
| 8 | 470 | 9.54 | -1.74 |
| 9 | 360 | 7.32 | -0.23 |
| 10 | 310 | 1.12 | -2.45 |
| 11 | 1270 | 1.89 | -2.40 |
| 12 | 290 | 10.68 | -1.44 |
| 13 | 290 | -4.87 | -2.11 |
| 14 | 190 | 4.87 | -0.13 |
| 15 | 1230 | 1.19 | -2.64 |
| 16 | 1230 | -2.90 | -2.39 |
| 17 | 1220 | -2.90 | -2.73 |
| 18 | 2290 | -0.14 | -2.27 |
| 19 | 380 | 3.62 | -0.83 |
| 20 | 270 | 10.52 | -2.02 |
| 21 | 270 | 6.92 | -4.47 |
| 22 | 270 | 8.18 | -1.00 |
| 23 | 280 | -0.60 | -1.77 |
| 24 | 190 | 3.96 | -0.34 |
| 25 | 1310 | 1.99 | -1.73 |
| 26 | 310 | 1.61 | -0.91 |
| 27 | 300 | -2.90 | -2.39 |
| 28 | 300 | 4.32 | -2.31 |
| 29 | 190 | 7.48 | 0.16 |
| 30 | 1490 | 10.73 | -1.97 |
| 31 | 1480 | 6.31 | -4.55 |
| 32 | 1470 | 7.12 | -1.66 |
| 33 | 2780 | 3.15 | -1.62 |
| 34 | 2070 | 6.91 | -0.82 |
| 35 | 4320 | 1.47 | -1.04 |
| 36 | 1460 | 1.16 | -0.38 |
| 37 | 970 | -2.90 | -2.56 |
| 38 | 970 | 9.75 | -2.30 |
| 39 | 870 | 8.21 | -1.21 |
| 40 | 390 | 10.03 | -2.50 |
| 41 | 510 | 7.97 | -4.27 |
| 42 | 430 | 7.49 | -1.50 |
| 43 | 560 | -1.01 | -2.24 |
| 44 | 390 | 6.86 | -0.56 |
| 45 | 1680 | -0.19 | -2.37 |
| 46 | 810 | 0.80 | -2.78 |
| 47 | 710 | 1.72 | -2.61 |
| 48 | 480 | 10.89 | -2.96 |
| 49 | 420 | 5.54 | -0.31 |
| 50 | 300 | 18.57 | -2.80 |
| 51 | 450 | 22.61 | -4.92 |
| 52 | 260 | 15.05 | -2.60 |
| 53 | 270 | 7.44 | -2.50 |
| 54 | 190 | 11.68 | -2.71 |
| 55 | 1320 | 3.85 | -0.20 |
| 56 | 320 | 2.45 | -0.89 |
| 57 | 300 | 4.13 | -3.04 |
| 58 | 300 | 9.07 | -2.45 |
| 59 | 190 | 11.39 | -1.21 |
| 60 | 3500 | 4.15 | -3.02 |
| 61 | 4770 | 6.79 | -2.23 |
| 62 | 1820 | 16.26 | -1.69 |
| 63 | 2080 | 9.41 | -5.02 |
| 64 | 2090 | 17.37 | -2.45 |
| 65 | 800 | 2.89 | -2.72 |
| 66 | 1640 | 4.32 | -1.01 |
| 67 | 690 | 2.00 | -2.69 |
| 68 | 550 | 19.93 | -2.51 |
| 69 | 340 | 12.17 | -1.97 |
| 70 | 450 | 8.95 | -2.33 |
| 71 | 640 | 3.92 | -4.30 |
| 72 | 830 | 0.65 | -2.49 |
| 73 | 1480 | -0.90 | -2.36 |
| 74 | 370 | 5.75 | -0.76 |
| 75 | 640 | -0.22 | -2.59 |
| 76 | 460 | 6.32 | -0.79 |
| 77 | 800 | -0.74 | -2.55 |
| 78 | 1700 | 2.80 | -1.16 |
| 79 | 360 | 3.68 | -0.57 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.22). **0 of 106 signals passed** clearly; 19 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| 10y yield 5d change | sell high, buy low | 2.7 | 0.9 | +43% |
| Hour sin | buy high, sell low | 2.3 | 0.9 | +57% |
| Market dispersion | buy high, sell low | 1.8 | 0.8 | +46% |
| Return 7d | buy high, sell low | 0.3 | 2.0 | +108% |
| Halving cycle cos | buy high, sell low | 1.5 | 0.7 | +43% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.6 | 0.6 | +31% |
| Stablecoin supply 7d change | buy high, sell low | 1.1 | 1.0 | +62% |
| Elliott phase cos | buy high, sell low | 1.3 | 0.7 | +17% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 1.8 | +98% |
| Distance from 7d mean | buy high, sell low | 0.5 | 1.3 | +69% |
| Donchian position | buy high, sell low | 0.3 | 1.3 | +70% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.1 | 1.5 | +81% |
| BTC implied vol (DVOL) | sell high, buy low | 0.6 | 1.0 | +28% |
| Hour cos | buy high, sell low | 1.3 | 0.2 | +0% |
| VIX level | buy high, sell low | 0.3 | 1.2 | +59% |
| News tone shift (24h vs 7d) | buy high, sell low | 0.1 | 1.2 | +68% |
| Return 3d | buy high, sell low | 0.1 | 0.9 | +49% |
| Donchian position | buy high, sell low vs other coins | 0.2 | 0.5 | +11% |
| Funding 7d avg | sell high, buy low | 0.5 | 0.1 | +2% |
| US dollar 5d change | sell high, buy low | 0.1 | 0.4 | +20% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it): with: 1200 genomes, 8.04 luck checks failed on average, 127 beat the null, 0 passed all, their 40 best by practice score made a median +10.3% on the test (85% positive), best val score -0.09; without: 1200 genomes, 8.67 luck checks failed on average, 15 beat the null, 0 passed all, their 40 best by practice score made a median +4.7% on the test (80% positive), best val score -1.13.
