# Overnight research leaderboard

History 2020-01-03 to 2026-10-23 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-23 to 2026-12-22** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.26.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +11.6% | 4.63 | 3.2% |
| Buy & hold, all 50 equal weight | -45.3% | -4.73 | 49.6% |
| Buy & hold, BTC | -44.4% | -5.05 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.42 | 2.69 | 2.16 | 0.71 | 10.4% | +11.6% | 3.14 | 5.6% | 72% | -0.06 | 41% |
| 2 | past best | neural | 2.37 | 2.78 | 1.96 | 0.76 | 11.5% | +2.8% | 1.01 | 6.2% | 76% | 0.09 | 42% |
| 3 | Core 1h twin 9 (crossbred) | neural | 2.20 | 2.47 | 1.94 | 0.60 | 14.8% | +18.0% | 4.16 | 5.2% | 74% | -0.01 | 47% |
| 4 | past best | formula | 2.28 | 2.55 | 2.01 | 0.77 | 15.9% | +4.2% | 1.20 | 6.2% | 63% | -0.20 | 31% |
| 5 | past best | neural | 2.14 | 2.26 | 2.03 | 0.47 | 18.0% | +19.8% | 5.26 | 5.3% | 74% | -0.10 | 46% |
| 6 | past best | neural | 2.13 | 2.25 | 2.02 | 0.46 | 12.7% | +8.9% | 3.25 | 7.3% | 69% | 0.03 | 40% |
| 7 | No mirror 4h 79 (crossbred) | neural | 2.22 | 2.01 | 2.43 | 0.33 | 12.1% | +17.4% | 4.32 | 5.7% | 78% | -0.05 | 38% |
| 8 | past best | neural | 1.96 | 2.25 | 1.67 | 0.47 | 10.5% | +10.9% | 3.32 | 5.2% | 72% | 0.05 | 36% |
| 9 | No mirror 1h 74 (crossbred) | neural | 2.48 | 2.73 | 2.24 | 0.73 | 13.1% | +17.7% | 4.73 | 5.6% | 78% | -0.11 | 44% |
| 10 | past best | neural | 2.00 | 2.06 | 1.94 | 0.35 | 11.4% | +17.5% | 4.15 | 6.4% | 67% | -0.04 | 43% |
| 11 | 4h swing twin 29 (crossbred) | neural | 2.26 | 2.25 | 2.27 | 0.46 | 14.5% | +18.2% | 4.14 | 6.6% | 72% | -0.09 | 47% |
| 12 | No mirror 1h 74 (crossbred) | neural | 2.18 | 2.50 | 1.85 | 0.61 | 8.8% | +12.7% | 4.36 | 3.8% | 69% | -0.15 | 32% |
| 13 | past best | neural | 2.00 | 1.70 | 2.29 | 0.19 | 12.5% | +22.1% | 5.17 | 5.0% | 72% | -0.10 | 47% |
| 14 | No mirror 4h 79 (crossbred) | neural | 2.23 | 2.35 | 2.11 | 0.53 | 13.4% | +14.4% | 3.20 | 7.2% | 72% | -0.02 | 48% |
| 15 | Core 1h 2 (chop) | neural | 2.25 | 2.40 | 2.10 | 0.55 | 14.9% | +13.7% | 3.58 | 4.1% | 72% | -0.04 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.80, 68% positive. Correlation between validation score and test Sharpe: 0.24 (near zero means validation skill did not carry forward).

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
| S&P 500 5d return | 1.00 |
| MACD hist | 1.00 |
| 10y yield 5d change | 1.00 |
| Long/short account ratio | 1.00 |
| Daily pivot distance | 1.00 |
| Regression slope 3d | 1.00 |
| Funding 7d avg | 1.00 |
| Funding rate | 1.00 |
| Fear & Greed 7d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.7% return, Sharpe 2.59, max drawdown 3.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] | 2.28 | 63% | +4.2% | 1.20 |
| 2 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] | 2.34 | 72% | +8.1% | 2.79 |
| 3 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] | 2.85 | 80% | +13.7% | 4.56 |
| 4 | +0.67·[min(OBV trend, ADX trend strength)] +15.69·[(Fear & Greed level - Fear & Greed 7d change)] +1.08·[Skewness 7d when MACD hist > 0] +1.86·[max(Halving cycle sin, XS rank 30d return)] | 2.03 | 67% | +1.3% | 0.46 |
| 5 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] | 2.07 | 69% | +11.5% | 4.26 |
| 6 | +0.24·[Skewness 7d when Autocorrelation 3d > 0] +0.48·[Donchian position × US dollar 5d change] -32.06·[(Nasdaq 5d return - Fear & Greed level)] -1.03·[max(Open interest 1d change, VIX level)] | 1.54 | 65% | +19.4% | 4.74 |
| 7 | -0.88·[Halving cycle cos × DI+ minus DI-] -0.26·[max(Permutation entropy 2d, Daily pivot distance)] +20.58·[(Fear & Greed level - Fear & Greed 7d change)] -1.69·[max(Volatility regime, Kaufman efficiency)] | 2.07 | 63% | +11.1% | 3.52 |
| 8 | -1.47·[(Weekday cos - Open interest 1d change)] -0.75·[Halving cycle sin when BTC on-chain transactions 7d change > 0] +10.66·[(Fear & Greed level - Fear & Greed 7d change)] -2.71·[min(News tone 24h, Coin news tone 7d)] | 2.04 | 67% | +4.5% | 1.11 |
| 9 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] | 1.95 | 61% | +8.5% | 2.68 |
| 10 | +0.16·[S&P 500 20d return] -0.20·[Long/short account ratio] -0.32·[Regression projection 14d->3d] +2.39·[(Fear & Greed level - Fear & Greed 7d change)] | 2.09 | 67% | +12.1% | 2.59 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +3.2% return, Sharpe 3.17, max drawdown 1.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +82.87·Funding carry +3.14·Trend-following +2.60·Pairs / relative value -2.22·Momentum rotation -2.04·Moving-average trend | Past best | 1.78 | 59% | +0.0% | 0.04 |
| 2 | +68.62·Funding carry +8.21·Trend-following +4.35·Moving-average trend +2.70·Cascade fade +2.61·RSI reversion | Core 1h twin | 1.50 | 57% | +4.6% | 4.46 |
| 3 | +80.01·Funding carry -4.74·Momentum rotation +4.36·Moving-average trend +2.63·Trend-following +0.98·RSI reversion | Core 1h twin | 1.71 | 56% | +3.1% | 2.80 |
| 4 | +77.23·Funding carry +7.21·Trend-following +4.98·Moving-average trend -3.30·Momentum rotation +2.08·Pairs / relative value | No mirror 1h | 1.22 | 52% | +3.0% | 2.71 |
| 5 | +69.42·Funding carry +8.65·Trend-following +4.51·Moving-average trend -4.24·Momentum rotation +2.81·Cascade fade | Core 1h twin | 1.69 | 56% | +5.1% | 3.92 |
| 6 | +69.19·Funding carry -4.64·Momentum rotation +4.40·Moving-average trend +2.82·Trend-following +0.79·RSI reversion | Core 1h twin | 1.54 | 52% | +4.3% | 3.04 |
| 7 | +68.52·Funding carry +7.99·Trend-following -4.45·Momentum rotation +4.40·Moving-average trend +3.46·Cascade fade | Past best | 1.13 | 52% | +4.9% | 3.60 |
| 8 | +80.93·Funding carry +7.21·Trend-following -3.46·Momentum rotation +2.56·Pairs / relative value -0.68·Hour-of-day seasonality | No mirror 1h | 1.68 | 63% | +4.1% | 3.56 |
| 9 | +80.14·Funding carry -6.67·Momentum rotation +1.13·Short-term reversal -1.05·Moving-average trend +0.73·Pairs / relative value | Past best | 1.65 | 52% | -1.8% | -1.24 |
| 10 | +67.96·Funding carry -6.67·Momentum rotation +3.16·Pairs / relative value -1.13·Moving-average trend +1.10·Short-term reversal | Past best | 1.80 | 52% | +2.5% | 3.91 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +11.9% | +11.6% | +8.9% | +12.7% |
| Core 1h twin (all 1h) | +16.0% | +15.7% | +15.0% | +16.2% |
| Core 1h triplet (all 1h) | +16.8% | +15.1% | +14.9% | +17.2% |
| Bot styles (all 1h) | +17.4% | +17.5% | +21.2% | +16.8% |
| 4h swing (all 4h) | +13.5% | +13.5% | +12.7% | +13.9% |
| 4h swing twin (all 4h) | +15.4% | +15.1% | +13.4% | +15.4% |
| Majors 1h (majors 1h) | -0.6% | -0.8% | -2.8% | -0.3% |
| Majors 4h (majors 4h) | +2.5% | +3.1% | -0.2% | +2.8% |
| Alts 1h (alts 1h) | -0.5% | -1.7% | -2.5% | -0.4% |
| Alts 4h (alts 4h) | +2.0% | +2.5% | +0.5% | +2.2% |
| Recent year 1h (all 1h recent) | +5.2% | +5.5% | +6.3% | +4.9% |
| Recent year 4h (all 4h recent) | +8.9% | +9.0% | +8.1% | +9.0% |
| Recent majors (majors 1h recent) | +8.3% | +9.0% | +3.7% | +8.7% |
| Recent alts (alts 1h recent) | +15.7% | +13.7% | +17.2% | +15.4% |
| No mirror 1h (all 1h) | +16.5% | +15.6% | +13.7% | +16.9% |
| No mirror 4h (all 4h) | +13.6% | +12.5% | +13.7% | +13.6% |

Species teams on the test window: neural +12.4%; formula +7.7%; style +3.2%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 86 | +0.70% | 1.25x |
| Implied minus realised vol | low | 22 | -0.67% | 1.87x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 34 | -0.42% | 1.23x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News: Lawsuits & fraud | high | 154 | +0.32% | 1.01x |
| Headline volume 24h | low | 5 | +0.29% | 0.80x |
| Stablecoin supply 7d change | high | 33 | +0.29% | 0.65x |
| News: ETF & institutional | high | 167 | +0.19% | 0.98x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 45 | +0.18% | 0.74x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1222 |
| val drawdown | big losses in practice | 2020 |
| exposure | barely trading | 877 |
| months won | one lucky month carrying the rest | 1959 |
| up and down markets | only winning in one market direction | 1460 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 374 |
| t-stat | returns not clearly above zero | 2342 |
| both coin groups | edge on only a few coins | 1274 |
| early and late | edge in only one stretch of time | 1946 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3173 |
| beats null | scores luck alone reaches on scrambled history | 2468 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -3.21 (Sharpe -0.51); Core 1h triplet reached val score -2.87 (Sharpe 0.36); 4h swing twin reached val score -1.87 (Sharpe -0.18); Majors 1h reached val score -2.31 (Sharpe 0.13). **The bar for real genomes: val score above -1.87.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.54 | 2.32 | 1.96 |
| formula | 3.83 | 3.21 | 1.09 |
| style | 4.10 | 1.74 | -0.73 |

## What works with what (ledger after 43 batch(es), older votes fade)

Worked best together: S&P 500 5d return + XS rank 1d return (+0.68); Lag gap vs BTC 4h + XS rank 30d return (+0.00); Daily pivot distance + Spot ETF net flows 5d (-0.00); Buying pressure 1h + Elliott phase sin (-0.00); Buying pressure vs market 24h + Implied minus realised vol (-0.00); Coin Wikipedia attention + Distance from 1d mean (-0.00).

Did not work: 10y yield 5d change + US dollar 5d change (-3050.45); 10y yield 5d change + Wikipedia crypto attention (-2330.17); Fear & Greed level + S&P 500 20d return (-1720.10); 10y yield 5d change + Fear & Greed level (-1529.56); 10y yield 5d change + Moon phase sin (placebo) (-1484.56); 10y yield 5d change + Fear & Greed 7d change (-1312.57).

**Placebo check:** moon-phase inputs rank 4 and 75 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: VIX 5d change, Correlation to BTC 7d, Variance ratio (Hurst proxy), Regression projection 3d->1d, BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 260 | 8.88 | -1.20 |
| 1 | 260 | 4.84 | -4.37 |
| 2 | 260 | 6.81 | -0.25 |
| 3 | 280 | -2.21 | -2.43 |
| 4 | 190 | 5.21 | -0.35 |
| 5 | 1100 | 0.06 | -2.41 |
| 6 | 560 | -2.47 | -1.15 |
| 7 | 520 | -2.90 | -3.00 |
| 8 | 330 | 9.15 | -1.46 |
| 9 | 290 | 4.21 | -0.00 |
| 10 | 570 | 1.25 | -1.58 |
| 11 | 930 | -0.22 | -2.28 |
| 12 | 300 | 9.70 | -1.15 |
| 13 | 410 | -2.90 | -2.87 |
| 14 | 250 | 6.02 | -0.27 |
| 15 | 910 | 0.34 | -2.43 |
| 16 | 900 | 0.36 | -2.16 |
| 17 | 890 | -0.02 | -2.69 |
| 18 | 1790 | -2.90 | -2.07 |
| 19 | 270 | 7.69 | -0.72 |
| 20 | 490 | 11.33 | -1.92 |
| 21 | 490 | 6.90 | -4.36 |
| 22 | 480 | 9.24 | -0.80 |
| 23 | 750 | 2.37 | -2.46 |
| 24 | 410 | 4.67 | -0.48 |
| 25 | 1150 | 0.03 | -2.13 |
| 26 | 590 | 0.39 | -0.95 |
| 27 | 510 | 1.45 | -2.70 |
| 28 | 320 | 5.01 | -1.84 |
| 29 | 280 | 4.21 | -0.20 |
| 30 | 1730 | 8.99 | -2.66 |
| 31 | 1730 | 8.27 | -3.95 |
| 32 | 1720 | 4.43 | -1.59 |
| 33 | 3730 | 1.98 | -1.90 |
| 34 | 2720 | 5.16 | -0.30 |
| 35 | 6460 | 0.47 | -2.12 |
| 36 | 5270 | 1.38 | -0.05 |
| 37 | 2310 | -2.90 | -2.91 |
| 38 | 2290 | 11.64 | -2.10 |
| 39 | 3040 | 4.94 | -0.96 |
| 40 | 430 | 10.69 | -2.62 |
| 41 | 570 | 5.80 | -4.27 |
| 42 | 420 | 9.75 | -0.19 |
| 43 | 660 | 0.57 | -2.38 |
| 44 | 380 | 6.37 | -0.08 |
| 45 | 1890 | -1.11 | -2.18 |
| 46 | 1420 | 4.14 | -1.38 |
| 47 | 860 | -0.50 | -2.21 |
| 48 | 850 | 10.49 | -1.99 |
| 49 | 630 | 9.19 | -0.22 |
| 50 | 750 | 19.42 | -2.13 |
| 51 | 1110 | 24.71 | -5.11 |
| 52 | 640 | 15.81 | -2.93 |
| 53 | 970 | 6.21 | -2.43 |
| 54 | 550 | 13.64 | -0.50 |
| 55 | 1840 | 2.16 | -0.59 |
| 56 | 1270 | 5.43 | -1.49 |
| 57 | 810 | 6.67 | -3.51 |
| 58 | 820 | 11.93 | -2.77 |
| 59 | 590 | 14.71 | -1.86 |
| 60 | 3490 | 4.57 | -1.54 |
| 61 | 4730 | 5.55 | -1.81 |
| 62 | 1820 | 15.53 | -2.46 |
| 63 | 2070 | 18.22 | -5.07 |
| 64 | 2090 | 14.87 | -2.82 |
| 65 | 910 | 4.56 | -2.34 |
| 66 | 1490 | 1.09 | -0.36 |
| 67 | 600 | -3.13 | -2.23 |
| 68 | 700 | 19.36 | -2.63 |
| 69 | 430 | 13.42 | -1.03 |
| 70 | 300 | 9.40 | -1.59 |
| 71 | 290 | 4.67 | -4.38 |
| 72 | 310 | -0.85 | -1.23 |
| 73 | 1200 | 0.22 | -2.51 |
| 74 | 190 | 6.01 | -0.20 |
| 75 | 300 | 1.26 | -2.85 |
| 76 | 300 | 5.87 | -0.57 |
| 77 | 320 | 1.73 | -2.86 |
| 78 | 1380 | 1.59 | -1.19 |
| 79 | 190 | 5.87 | -0.05 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.49). **0 of 106 signals passed** clearly; 17 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| 10y yield 5d change | sell high, buy low | 2.6 | 0.7 | +34% |
| Hour sin | buy high, sell low | 2.2 | 0.9 | +54% |
| Hour cos | sell high, buy low | 2.2 | 0.9 | +54% |
| Market dispersion | buy high, sell low | 1.8 | 1.0 | +59% |
| Return 7d | buy high, sell low | 0.2 | 2.4 | +128% |
| Stablecoin supply 7d change | buy high, sell low | 1.2 | 1.4 | +81% |
| Ichimoku cloud distance | buy high, sell low | 0.3 | 1.9 | +101% |
| Halving cycle cos | buy high, sell low | 1.6 | 0.7 | +42% |
| Elliott phase cos | buy high, sell low | 1.3 | 0.8 | +19% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.4 | 0.6 | +35% |
| Donchian position | buy high, sell low | 0.6 | 1.3 | +70% |
| Distance from 7d mean | buy high, sell low | 0.6 | 1.2 | +67% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.3 | 1.4 | +71% |
| VIX level | buy high, sell low | 0.3 | 1.1 | +54% |
| BTC implied vol (DVOL) | sell high, buy low | 0.3 | 0.7 | +18% |
| Binance volume surprise | buy high, sell low | 0.2 | 0.8 | +34% |
| Weekday cos | sell high, buy low | 0.1 | 0.8 | +50% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it): with: 1200 genomes, 8.58 luck checks failed on average, 14 beat the null, 0 passed all, their 40 best by practice score made a median +4.6% on the test (75% positive), best val score -1.2; without: 1200 genomes, 7.85 luck checks failed on average, 131 beat the null, 0 passed all, their 40 best by practice score made a median +11.0% on the test (95% positive), best val score -0.25.
