# Overnight research leaderboard

History 2020-01-03 to 2026-10-23 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-23 to 2026-12-22** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.32.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +11.2% | 3.41 | 5.4% |
| Buy & hold, all 50 equal weight | -45.5% | -4.76 | 49.6% |
| Buy & hold, BTC | -44.6% | -5.07 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.19 | 2.29 | 2.09 | 0.49 | 12.0% | +17.6% | 4.15 | 5.2% | 74% | -0.01 | 47% |
| 2 | Core 1h twin 9 (crossbred) | neural | 2.04 | 2.16 | 1.92 | 0.41 | 13.7% | +15.1% | 3.45 | 6.7% | 76% | -0.07 | 45% |
| 3 | Core 1h triplet 14 (crossbred) | neural | 2.29 | 2.27 | 2.30 | 0.48 | 12.7% | +16.3% | 4.15 | 4.8% | 70% | -0.01 | 46% |
| 4 | past best | neural | 2.32 | 2.73 | 1.91 | 0.73 | 11.4% | +3.0% | 1.07 | 6.2% | 76% | 0.09 | 43% |
| 5 | past best | neural | 2.28 | 2.56 | 2.00 | 0.65 | 10.2% | +11.2% | 3.01 | 5.6% | 72% | -0.06 | 41% |
| 6 | past best | neural | 2.16 | 2.33 | 1.99 | 0.51 | 12.3% | +0.6% | 0.27 | 9.2% | 70% | 0.14 | 46% |
| 7 | Alts 1h 44 (crossbred) | neural | 1.79 | 1.59 | 1.99 | 0.14 | 12.9% | +9.0% | 2.02 | 10.1% | 74% | -0.04 | 47% |
| 8 | Bot styles 19 (crossbred) | neural | 2.15 | 2.17 | 2.13 | 0.42 | 15.5% | +14.1% | 3.29 | 7.1% | 69% | 0.00 | 48% |
| 9 | Bot styles 19 (crossbred) | neural | 2.29 | 2.23 | 2.34 | 0.46 | 10.8% | -1.0% | -0.17 | 13.3% | 74% | 0.16 | 46% |
| 10 | past best | formula | 2.21 | 2.49 | 1.93 | 0.75 | 15.9% | +4.3% | 1.22 | 6.2% | 65% | -0.20 | 31% |
| 11 | Bot styles 19 (crossbred) | neural | 2.25 | 2.23 | 2.27 | 0.45 | 14.9% | -4.2% | -1.04 | 13.9% | 70% | 0.20 | 46% |
| 12 | Bot styles 19 (crossbred) | neural | 2.24 | 2.50 | 1.97 | 0.61 | 15.0% | +15.0% | 3.58 | 6.0% | 76% | -0.02 | 47% |
| 13 | No mirror 1h 74 (crossbred) | neural | 2.13 | 2.34 | 1.91 | 0.52 | 14.7% | +0.5% | 0.26 | 9.3% | 72% | 0.12 | 45% |
| 14 | past best | neural | 2.01 | 2.17 | 1.86 | 0.42 | 11.6% | +16.0% | 3.37 | 7.2% | 69% | -0.02 | 46% |
| 15 | past best | neural | 2.21 | 2.16 | 2.27 | 0.41 | 12.8% | +17.4% | 4.33 | 5.6% | 78% | -0.05 | 38% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.55, 67% positive. Correlation between validation score and test Sharpe: 0.05 (near zero means validation skill did not carry forward).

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
| Trend 30d (vol-scaled) | 1.00 |
| Open interest 1d change | 1.00 |
| Funding rate | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Distance from 7d mean | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.8% return, Sharpe 2.62, max drawdown 3.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] | 2.21 | 65% | +4.3% | 1.22 |
| 2 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] | 2.26 | 72% | +8.2% | 2.82 |
| 3 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] | 2.78 | 78% | +13.8% | 4.60 |
| 4 | +0.67·[min(OBV trend, ADX trend strength)] +15.69·[(Fear & Greed level - Fear & Greed 7d change)] +1.08·[Skewness 7d when MACD hist > 0] +1.86·[max(Halving cycle sin, XS rank 30d return)] | 1.96 | 65% | +1.4% | 0.49 |
| 5 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] | 2.00 | 69% | +11.6% | 4.28 |
| 6 | -1.47·[(Weekday cos - Open interest 1d change)] -0.75·[Halving cycle sin when BTC on-chain transactions 7d change > 0] +10.66·[(Fear & Greed level - Fear & Greed 7d change)] -2.71·[min(News tone 24h, Coin news tone 7d)] | 1.97 | 65% | +4.6% | 1.13 |
| 7 | -0.88·[Halving cycle cos × DI+ minus DI-] -0.26·[max(Permutation entropy 2d, Daily pivot distance)] +20.58·[(Fear & Greed level - Fear & Greed 7d change)] -1.69·[max(Volatility regime, Kaufman efficiency)] | 1.99 | 61% | +11.2% | 3.55 |
| 8 | +0.24·[Skewness 7d when Autocorrelation 3d > 0] +0.48·[Donchian position × US dollar 5d change] -32.06·[(Nasdaq 5d return - Fear & Greed level)] -1.03·[max(Open interest 1d change, VIX level)] | 1.47 | 67% | +19.5% | 4.77 |
| 9 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] | 2.16 | 65% | +10.6% | 2.59 |
| 10 | -0.70·[(DI+ minus DI- - S&P 500 20d return)] +0.64·[min(US dollar 5d change, Stablecoin supply 7d change)] +8.58·[(Fear & Greed level - Fear & Greed 7d change)] -0.87·[max(Ichimoku cloud distance, S&P 500 5d return)] | 2.07 | 72% | +3.0% | 1.04 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +4.4% return, Sharpe 3.67, max drawdown 1.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +78.61·Funding carry +9.92·Trend-following -4.33·Momentum rotation +4.04·Moving-average trend +2.70·RSI reversion | Bot styles | 1.42 | 57% | +5.8% | 4.50 |
| 2 | +79.32·Funding carry +11.66·Trend-following -6.42·Momentum rotation +4.40·Moving-average trend +4.06·Mean reversion | Bot styles | 1.48 | 63% | +4.7% | 3.36 |
| 3 | +76.97·Funding carry +7.67·Trend-following -4.28·Momentum rotation +3.81·Moving-average trend +2.89·RSI reversion | Bot styles | 1.49 | 57% | +3.3% | 3.10 |
| 4 | +68.62·Funding carry +8.21·Trend-following +4.35·Moving-average trend +2.70·Cascade fade +2.61·RSI reversion | Past best | 1.50 | 59% | +4.6% | 4.56 |
| 5 | +68.87·Funding carry +7.83·Trend-following +4.52·Moving-average trend -2.54·Momentum rotation -1.43·DCA (buy the dip) | Bot styles | 1.31 | 59% | +3.8% | 2.63 |
| 6 | +83.56·Funding carry +6.90·Trend-following +3.32·Cascade fade +3.09·RSI reversion +2.37·Moving-average trend | Bot styles | 1.22 | 52% | +3.8% | 2.69 |
| 7 | +69.19·Funding carry -4.64·Momentum rotation +4.40·Moving-average trend +2.82·Trend-following +0.79·RSI reversion | Past best | 1.49 | 56% | +5.8% | 4.04 |
| 8 | +80.08·Funding carry +5.79·Trend-following +1.91·Cascade fade +1.13·Mean reversion +1.02·BTC lead-lag | No mirror 1h | 1.47 | 57% | +5.5% | 5.22 |
| 9 | +68.52·Funding carry +7.99·Trend-following -4.45·Momentum rotation +4.40·Moving-average trend +3.46·Cascade fade | Past best | 1.12 | 56% | +5.3% | 3.87 |
| 10 | +80.01·Funding carry -4.74·Momentum rotation +4.36·Moving-average trend +2.63·Trend-following +0.98·RSI reversion | Past best | 1.63 | 52% | +3.4% | 3.17 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +7.6% | +7.5% | +5.8% | +7.7% |
| Core 1h twin (all 1h) | +11.7% | +12.2% | +6.1% | +12.1% |
| Core 1h triplet (all 1h) | +7.1% | +8.9% | +3.4% | +8.0% |
| Bot styles (all 1h) | +3.0% | +4.3% | +2.3% | +2.9% |
| 4h swing (all 4h) | +10.1% | +11.4% | +13.2% | +9.4% |
| 4h swing twin (all 4h) | +9.9% | +11.8% | +9.0% | +10.2% |
| Majors 1h (majors 1h) | +14.8% | +14.5% | +11.2% | +15.2% |
| Majors 4h (majors 4h) | +3.8% | +4.7% | +4.2% | +3.7% |
| Alts 1h (alts 1h) | +6.9% | +6.9% | +2.3% | +7.1% |
| Alts 4h (alts 4h) | +15.2% | +16.4% | +19.6% | +14.6% |
| Recent year 1h (all 1h recent) | +5.9% | +5.3% | +5.6% | +5.0% |
| Recent year 4h (all 4h recent) | +5.0% | +8.3% | +6.8% | +5.1% |
| Recent majors (majors 1h recent) | -4.1% | -3.5% | -7.9% | -3.7% |
| Recent alts (alts 1h recent) | +12.5% | +14.2% | +11.9% | +12.6% |
| No mirror 1h (all 1h) | +11.0% | +11.8% | +3.1% | +12.0% |
| No mirror 4h (all 4h) | +6.6% | +7.6% | +3.4% | +7.0% |

Species teams on the test window: neural +11.2%; formula +7.8%; style +4.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 89 | +0.68% | 1.22x |
| Implied minus realised vol | low | 22 | -0.67% | 1.87x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 35 | -0.42% | 1.19x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News: Lawsuits & fraud | high | 158 | +0.32% | 0.98x |
| Headline volume 24h | low | 5 | +0.29% | 0.80x |
| Stablecoin supply 7d change | high | 33 | +0.29% | 0.65x |
| News: ETF & institutional | high | 173 | +0.20% | 0.96x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 45 | +0.18% | 0.74x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 1 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1286 |
| val drawdown | big losses in practice | 1884 |
| exposure | barely trading | 871 |
| months won | one lucky month carrying the rest | 1965 |
| up and down markets | only winning in one market direction | 1356 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 348 |
| t-stat | returns not clearly above zero | 2313 |
| both coin groups | edge on only a few coins | 1214 |
| early and late | edge in only one stretch of time | 1899 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3171 |
| beats null | scores luck alone reaches on scrambled history | 1752 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -3.03 (Sharpe -0.04); Core 1h triplet reached val score -3.36 (Sharpe -0.29); 4h swing twin reached val score -2.83 (Sharpe -0.01); Majors 1h reached val score -2.77 (Sharpe -0.00). **The bar for real genomes: val score above -2.77.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.49 | 2.52 | 3.19 |
| formula | 3.35 | 3.11 | 1.53 |
| style | 3.43 | 1.62 | -0.47 |

## What works with what (ledger after 44 batch(es), older votes fade)

Worked best together: Lag gap vs BTC 4h + XS rank 30d return (+0.00); Daily pivot distance + Spot ETF net flows 5d (-0.00); Buying pressure 1h + Elliott phase sin (-0.00); Buying pressure vs market 24h + Implied minus realised vol (-0.00); Coin Wikipedia attention + Distance from 1d mean (-0.00); Coin news tone 7d + XS rank 1d return (-0.00).

Did not work: 10y yield 5d change + US dollar 5d change (-2616.13); 10y yield 5d change + Wikipedia crypto attention (-2080.69); Fear & Greed level + S&P 500 20d return (-1982.17); 10y yield 5d change + Fear & Greed level (-1632.65); 10y yield 5d change + Moon phase sin (placebo) (-1401.58); Fear & Greed 7d change + Fear & Greed level (-1178.98).

**Placebo check:** moon-phase inputs rank 5 and 73 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 4h, Volume surprise, Variance ratio (Hurst proxy), BTC 1d move, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 470 | 9.59 | -0.89 |
| 1 | 480 | 4.93 | -4.26 |
| 2 | 470 | 9.26 | -0.54 |
| 3 | 720 | -0.16 | -2.51 |
| 4 | 400 | 6.28 | -0.36 |
| 5 | 1370 | -0.51 | -2.48 |
| 6 | 300 | 0.33 | -1.72 |
| 7 | 290 | 1.94 | -2.46 |
| 8 | 290 | 7.64 | -1.19 |
| 9 | 190 | 4.82 | 0.20 |
| 10 | 300 | -0.86 | -2.56 |
| 11 | 1170 | 4.17 | -2.33 |
| 12 | 280 | 9.81 | -0.94 |
| 13 | 290 | -3.66 | -3.36 |
| 14 | 180 | 6.94 | 0.16 |
| 15 | 380 | -0.62 | -2.47 |
| 16 | 380 | 0.84 | -1.07 |
| 17 | 380 | 0.98 | -2.77 |
| 18 | 1540 | -0.36 | -2.58 |
| 19 | 180 | 1.82 | -0.03 |
| 20 | 310 | 7.79 | -1.05 |
| 21 | 450 | 7.61 | -4.35 |
| 22 | 330 | 6.98 | -0.32 |
| 23 | 500 | 0.63 | -2.06 |
| 24 | 280 | 4.81 | -0.28 |
| 25 | 1600 | 0.94 | -2.36 |
| 26 | 850 | 0.52 | -0.78 |
| 27 | 580 | 1.37 | -2.71 |
| 28 | 570 | 0.54 | -2.80 |
| 29 | 410 | 8.57 | -0.63 |
| 30 | 1370 | 10.85 | -2.42 |
| 31 | 1650 | 7.99 | -4.80 |
| 32 | 1440 | 7.63 | -2.44 |
| 33 | 3020 | -0.48 | -1.66 |
| 34 | 2130 | 3.48 | -0.14 |
| 35 | 7250 | 0.85 | -2.06 |
| 36 | 5230 | 1.84 | -0.39 |
| 37 | 2270 | 4.27 | -1.37 |
| 38 | 2260 | 12.93 | -1.35 |
| 39 | 2950 | 7.71 | -1.41 |
| 40 | 410 | 9.32 | -1.69 |
| 41 | 570 | 4.42 | -4.35 |
| 42 | 440 | 8.10 | -0.60 |
| 43 | 650 | 0.07 | -2.51 |
| 44 | 410 | 7.69 | -0.07 |
| 45 | 1430 | 0.63 | -2.32 |
| 46 | 350 | 3.76 | -1.17 |
| 47 | 330 | 0.10 | -2.31 |
| 48 | 330 | 9.64 | -2.85 |
| 49 | 210 | 5.66 | -0.44 |
| 50 | 770 | 18.72 | -1.49 |
| 51 | 930 | 22.67 | -4.87 |
| 52 | 660 | 15.18 | -2.93 |
| 53 | 1000 | 4.45 | -2.22 |
| 54 | 570 | 16.03 | -0.84 |
| 55 | 1330 | 0.50 | -2.39 |
| 56 | 310 | 1.83 | -1.11 |
| 57 | 300 | 8.47 | -2.60 |
| 58 | 300 | 9.15 | -3.13 |
| 59 | 190 | 12.26 | -0.24 |
| 60 | 3440 | 3.26 | -1.08 |
| 61 | 4660 | 6.97 | -1.35 |
| 62 | 1830 | 14.35 | -1.89 |
| 63 | 2080 | 13.22 | -5.28 |
| 64 | 2090 | 17.02 | -2.61 |
| 65 | 930 | 2.76 | -2.63 |
| 66 | 1460 | 8.27 | -1.03 |
| 67 | 600 | 3.17 | -2.73 |
| 68 | 710 | 19.20 | -1.20 |
| 69 | 440 | 12.54 | -0.48 |
| 70 | 290 | 10.20 | -0.83 |
| 71 | 290 | 4.32 | -4.36 |
| 72 | 310 | -0.70 | -1.29 |
| 73 | 1200 | -1.74 | -1.15 |
| 74 | 190 | 4.90 | -0.11 |
| 75 | 570 | -0.19 | -2.50 |
| 76 | 570 | 8.38 | -0.71 |
| 77 | 890 | -0.99 | -2.67 |
| 78 | 1490 | 4.95 | -1.63 |
| 79 | 410 | 5.24 | -0.39 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.45). **0 of 106 signals passed** clearly; 17 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| 10y yield 5d change | sell high, buy low | 2.3 | 0.7 | +35% |
| Hour sin | buy high, sell low | 2.1 | 0.9 | +53% |
| Hour cos | sell high, buy low | 2.1 | 0.9 | +53% |
| Market dispersion | buy high, sell low | 2.0 | 0.8 | +48% |
| Return 7d | buy high, sell low | 0.6 | 2.1 | +113% |
| Halving cycle cos | buy high, sell low | 1.6 | 0.7 | +41% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.4 | 0.7 | +39% |
| Elliott phase cos | buy high, sell low | 1.4 | 0.7 | +17% |
| Ichimoku cloud distance | buy high, sell low | 0.3 | 1.7 | +88% |
| Stablecoin supply 7d change | buy high, sell low | 0.8 | 1.1 | +69% |
| Donchian position | buy high, sell low | 1.0 | 0.8 | +43% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.5 | 1.2 | +64% |
| Distance from 7d mean | buy high, sell low | 0.8 | 0.9 | +45% |
| VIX level | buy high, sell low | 0.4 | 1.2 | +58% |
| News: Fed & macro | sell high, buy low | 0.1 | 0.9 | +58% |
| Funding carry vs market | buy high, sell low | 0.2 | 0.7 | +8% |
| Funding carry vs market | buy high, sell low vs other coins | 0.2 | 0.7 | +8% |
| Funding 7d avg | buy high, sell low vs other coins | 0.2 | 0.7 | +8% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.44 luck checks failed on average, 481 beat the null, 0 passed all, their 40 best by practice score made a median +6.5% on the test (75% positive), best val score -0.34; without: 1200 genomes, 8.22 luck checks failed on average, 241 beat the null, 0 passed all, their 40 best by practice score made a median +5.5% on the test (70% positive), best val score -0.83.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +5.5% median on the test, 248 beat the null; without the data +8.3% median on the test, 186 beat the null.
