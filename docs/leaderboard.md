# Overnight research leaderboard

History 2020-01-06 to 2026-10-26 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-26 to 2026-12-25** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.45.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.7% | 1.16 | 5.5% |
| Buy & hold, all 50 equal weight | -38.3% | -3.68 | 47.7% |
| Buy & hold, BTC | -38.4% | -3.99 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.07 | 2.59 | 1.55 | 0.67 | 14.9% | +9.9% | 2.65 | 5.3% | 78% | -0.05 | 43% |
| 2 | Recent year 1h 54 (crossbred) | neural | 2.12 | 2.29 | 1.95 | 0.49 | 11.7% | -3.2% | -0.76 | 8.5% | 76% | 0.08 | 42% |
| 3 | past best | neural | 1.89 | 1.99 | 1.80 | 0.32 | 14.2% | +6.1% | 1.65 | 6.0% | 72% | -0.03 | 45% |
| 4 | past best | neural | 2.17 | 1.91 | 2.44 | 0.28 | 13.5% | +5.0% | 1.31 | 6.2% | 83% | 0.08 | 45% |
| 5 | past best | neural | 1.98 | 2.40 | 1.56 | 0.56 | 12.9% | -0.9% | -0.10 | 8.2% | 72% | 0.03 | 46% |
| 6 | Core 1h twin 9 (crossbred) | neural | 2.22 | 2.48 | 1.96 | 0.60 | 14.5% | +8.4% | 2.06 | 7.2% | 83% | -0.06 | 48% |
| 7 | past best | neural | 2.23 | 2.21 | 2.25 | 0.44 | 12.0% | +8.8% | 2.21 | 5.3% | 81% | -0.06 | 46% |
| 8 | past best | neural | 1.97 | 2.18 | 1.77 | 0.42 | 10.0% | -1.6% | -0.37 | 8.0% | 80% | 0.05 | 46% |
| 9 | past best | neural | 1.89 | 2.04 | 1.73 | 0.34 | 14.7% | +5.6% | 1.41 | 8.2% | 78% | -0.04 | 48% |
| 10 | past best | neural | 1.77 | 1.83 | 1.71 | 0.24 | 17.2% | +7.6% | 1.89 | 7.1% | 74% | 0.00 | 48% |
| 11 | Alts 4h 49 (crossbred) | neural | 2.14 | 2.46 | 1.83 | 0.59 | 13.8% | +0.3% | 0.18 | 6.4% | 85% | 0.04 | 46% |
| 12 | Core 1h 2 (chop) | neural | 1.78 | 1.93 | 1.64 | 0.29 | 15.3% | +12.7% | 3.43 | 5.0% | 72% | -0.01 | 46% |
| 13 | past best | neural | 1.93 | 1.69 | 2.18 | 0.18 | 15.7% | -1.6% | -0.23 | 8.2% | 72% | -0.01 | 48% |
| 14 | past best | neural | 1.51 | 1.45 | 1.56 | 0.10 | 14.8% | +7.9% | 1.92 | 5.4% | 83% | -0.05 | 48% |
| 15 | Core 1h 2 (chop) | neural | 1.70 | 1.83 | 1.57 | 0.24 | 13.6% | +1.5% | 0.50 | 7.5% | 78% | 0.01 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.55, 57% positive. Correlation between validation score and test Sharpe: 0.00 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Fear & Greed 7d change | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Long/short account ratio | 1.00 |
| VIX level | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| XS rank 1d return | 1.00 |
| Regression slope 3d | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +6.7% return, Sharpe 2.81, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.11 | 80% | +13.8% | 4.55 |
| 2 | +2.44·[BTC buying pressure 4h] +2.82·[min(Buying pressure 24h, MACD hist)] +2.43·[Return 1h × Wikipedia attention 7d change] (every 7d) | 1.07 | 59% | -0.9% | -0.15 |
| 3 | -1.22·[max(Donchian position, Stablecoin supply 7d change)] +3.01·[(Trend 30d (vol-scaled) - Ichimoku tenkan-kijun)] -0.31·[News tone shift (24h vs 7d) × Volume surprise] +0.39·[max(Market dispersion, Return 1h)] (every 7d) | 0.71 | 61% | +6.1% | 2.71 |
| 4 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.24 | 63% | +8.8% | 2.78 |
| 5 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.52 | 72% | +4.9% | 1.37 |
| 6 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.72 | 74% | +2.7% | 0.78 |
| 7 | +21.66·[min(RSI, Weekday sin)] +13.74·[Ichimoku cloud distance × ADX trend strength] +6.25·[max(Relative strength 1d, BTC 1d move)] +13.23·[(Bollinger %B - VIX level)] (every 7d) | 1.38 | 61% | +0.2% | 0.15 |
| 8 | -5.70·[Nasdaq 5d return × Hour cos] -2.00·[Kaufman efficiency when Elliott leg extension > 0] -0.79·[Nasdaq 5d return × ADX trend strength] -12.91·[(Fear & Greed 7d change - News tone 24h)] (every 7d) | 1.86 | 72% | -7.1% | -1.35 |
| 9 | +0.21·[max(Funding carry vs market, Funding carry vs market)] +17.24·[(Fear & Greed level - Fear & Greed 7d change)] -1.32·[max(Open interest 1d change, Regression projection 3d->1d)] -0.70·[Autocorrelation 3d × BTC 1d move] (every bar) | 1.26 | 63% | +10.9% | 3.23 |
| 10 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] (every bar) | 1.51 | 69% | +12.0% | 2.91 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.7% return, Sharpe -1.05, max drawdown 3.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.06·Funding carry +1.79·BTC lead-lag +1.60·RSI reversion -1.54·Short-term reversal -0.85·Mean reversion (every 7d) | No mirror 4h | 0.81 | 54% | +3.2% | 1.72 |
| 2 | -23.65·Moving-average trend +12.59·Momentum rotation +11.15·Funding carry +6.95·Trend-following -6.62·Short-term reversal (every 7d) | Past best | 1.18 | 69% | -4.0% | -1.29 |
| 3 | +5.60·Momentum rotation +3.51·Funding carry +2.50·Cascade fade +2.01·Trend-following +1.26·Grid (every 7d) | Majors 1h | 0.91 | 56% | -1.6% | -1.08 |
| 4 | +1.69·Funding carry +1.48·Cascade fade +1.35·Pairs / relative value +0.69·BTC lead-lag -0.47·Moving-average trend (every 7d) | No mirror 4h | 0.88 | 52% | -2.8% | -1.43 |
| 5 | +10.92·Breakout +3.05·Funding carry -1.60·RSI reversion -1.06·Pairs / relative value +0.88·Cascade fade (every 7d) | No mirror 1h | 1.41 | 61% | -5.3% | -2.22 |
| 6 | +5.36·Trend-following +2.58·Cascade fade -1.53·Short-term reversal -1.50·Mean reversion -1.03·RSI reversion (every 7d) | 4h swing | 0.84 | 57% | +11.3% | 3.94 |
| 7 | +15.37·Pairs / relative value +13.49·Funding carry +10.44·Breakout -8.95·Short-term reversal -6.39·Moving-average trend (every 7d) | Past best | 0.78 | 67% | +6.6% | 3.42 |
| 8 | +3.66·Grid +3.39·BTC lead-lag +3.10·Momentum rotation +2.22·Funding carry -2.16·Pairs / relative value (every 7d) | Bot styles | 1.18 | 69% | +7.4% | 2.06 |
| 9 | +15.27·Funding carry +14.44·Pairs / relative value +11.99·Breakout +8.52·Momentum rotation -8.19·Moving-average trend (every 7d) | Past best | 0.62 | 52% | -6.1% | -3.33 |
| 10 | +3.69·Grid +3.52·Funding carry +3.47·Trend-following -1.92·Pairs / relative value -1.51·Short-term reversal (every 7d) | Majors 1h | 0.82 | 59% | +14.6% | 3.90 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +8.3% | +8.3% | +4.3% | +9.0% |
| Core 1h twin (all 1h) | +4.8% | +4.8% | +3.0% | +5.2% |
| Core 1h triplet (all 1h) | +15.5% | +15.5% | +11.1% | +16.0% |
| Bot styles (all 1h) | +8.7% | +8.7% | +4.3% | +9.5% |
| 4h swing (all 4h) | -4.1% | -4.1% | -1.5% | -4.5% |
| 4h swing twin (all 4h) | -3.2% | -3.2% | -4.3% | -2.9% |
| Majors 1h (majors 1h) | -6.1% | -6.0% | -8.7% | -5.3% |
| Majors 4h (majors 4h) | +7.3% | +7.3% | +5.1% | +7.4% |
| Alts 1h (alts 1h) | +2.6% | +3.1% | +2.1% | +2.9% |
| Alts 4h (alts 4h) | +3.2% | +3.2% | +1.8% | +3.4% |
| Recent year 1h (all 1h recent) | -2.5% | -2.5% | -5.6% | -1.9% |
| Recent year 4h (all 4h recent) | -2.6% | -2.6% | -3.7% | -2.5% |
| Recent majors (majors 1h recent) | +5.4% | +5.4% | +6.1% | +5.5% |
| Recent alts (alts 1h recent) | +5.7% | +4.8% | +1.9% | +5.6% |
| No mirror 1h (all 1h) | -7.1% | -6.1% | -8.2% | -7.1% |
| No mirror 4h (all 4h) | +2.8% | +2.8% | -0.3% | +2.6% |

Species teams on the test window: neural +3.7%; formula +6.7%; style -1.7%.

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

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1587 |
| val drawdown | big losses in practice | 2126 |
| exposure | barely trading | 242 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 756 |
| months won | one lucky month carrying the rest | 1807 |
| up and down markets | only winning in one market direction | 1173 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2246 |
| both coin groups | edge on only a few coins | 1146 |
| early and late | edge in only one stretch of time | 1537 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3163 |
| beats null | scores luck alone reaches on scrambled history | 2762 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -3.62 (Sharpe -1.23); Core 1h triplet reached val score -0.97 (Sharpe 1.26); 4h swing twin reached val score -2.22 (Sharpe 0.28); Majors 1h reached val score -1.72 (Sharpe 0.45). **The bar for real genomes: val score above -0.97.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.94 | 3.16 | 2.37 |
| formula | 1.98 | 2.36 | 1.84 |
| style | 3.21 | 2.51 | 0.73 |

## What works with what (ledger after 55 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Coin Wikipedia attention + Spot ETF net flows 5d (-0.00); Last 15 min push + News: Lawsuits & fraud (-0.00); Coin news tone 7d + Volatility regime (-0.00); Autocorrelation 3d + Elliott phase sin (-0.00).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1882.71); 10y yield 5d change + US dollar 5d change (-564.19); Fear & Greed level + S&P 500 20d return (-496.52); 10y yield 5d change + Return 1d (-466.10); Kurtosis 7d + Return 12h (-419.81); 10y yield 5d change + Fear & Greed level (-392.95).

**Placebo check:** moon-phase inputs rank 5 and 83 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Wikipedia attention 7d change, BTC 1d move, ADX trend strength, Variance ratio (Hurst proxy), Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 200 | 6.40 | -0.45 |
| 1 | 260 | 7.19 | -2.57 |
| 2 | 200 | 4.75 | 0.15 |
| 3 | 330 | 3.11 | -1.74 |
| 4 | 180 | 5.47 | -0.06 |
| 5 | 810 | 3.99 | -1.49 |
| 6 | 620 | 0.50 | -1.57 |
| 7 | 390 | 3.36 | -1.79 |
| 8 | 370 | 9.35 | -1.42 |
| 9 | 280 | 4.73 | 0.30 |
| 10 | 420 | 5.74 | -1.69 |
| 11 | 640 | 4.82 | -1.90 |
| 12 | 260 | 5.53 | -0.41 |
| 13 | 270 | 2.02 | -0.98 |
| 14 | 190 | 7.90 | -0.14 |
| 15 | 620 | 1.15 | -1.31 |
| 16 | 620 | 2.49 | -1.57 |
| 17 | 620 | 2.74 | -1.14 |
| 18 | 960 | 2.95 | -1.67 |
| 19 | 200 | 6.67 | -0.12 |
| 20 | 160 | 4.30 | -0.57 |
| 21 | 250 | 7.90 | -2.95 |
| 22 | 200 | 7.26 | 0.05 |
| 23 | 330 | 1.68 | -1.10 |
| 24 | 180 | 5.49 | -0.75 |
| 25 | 690 | 4.27 | -1.76 |
| 26 | 520 | -0.52 | -1.19 |
| 27 | 340 | 2.91 | -1.21 |
| 28 | 340 | 3.12 | -2.22 |
| 29 | 240 | 4.05 | -0.07 |
| 30 | 390 | 11.41 | -1.19 |
| 31 | 400 | 7.87 | -3.17 |
| 32 | 400 | 3.12 | -1.68 |
| 33 | 620 | 2.47 | 0.05 |
| 34 | 400 | 1.21 | -0.41 |
| 35 | 2460 | 3.52 | -1.43 |
| 36 | 1910 | 6.04 | -0.36 |
| 37 | 880 | 5.49 | -1.49 |
| 38 | 860 | 7.39 | -1.69 |
| 39 | 1000 | 4.70 | -0.94 |
| 40 | 130 | 7.91 | -0.03 |
| 41 | 140 | 7.39 | -3.13 |
| 42 | 130 | 6.57 | -0.16 |
| 43 | 150 | 0.96 | -1.77 |
| 44 | 100 | 4.19 | 0.07 |
| 45 | 510 | 2.95 | -1.43 |
| 46 | 280 | 0.85 | -1.60 |
| 47 | 210 | 3.67 | -2.01 |
| 48 | 140 | 7.71 | -0.68 |
| 49 | 120 | 5.51 | 0.23 |
| 50 | 160 | 14.02 | -0.78 |
| 51 | 220 | 13.07 | -3.46 |
| 52 | 110 | 9.35 | -0.42 |
| 53 | 220 | 5.17 | -2.39 |
| 54 | 120 | 6.90 | 0.39 |
| 55 | 610 | 2.08 | -0.87 |
| 56 | 150 | 5.84 | -1.26 |
| 57 | 140 | 4.45 | -3.08 |
| 58 | 140 | 8.99 | -4.25 |
| 59 | 90 | 5.69 | -2.70 |
| 60 | 1960 | 7.11 | -1.90 |
| 61 | 2490 | 3.76 | -2.02 |
| 62 | 840 | 9.82 | -0.50 |
| 63 | 1000 | 11.26 | -3.08 |
| 64 | 960 | 10.21 | -2.31 |
| 65 | 170 | 6.16 | -1.10 |
| 66 | 680 | 3.16 | -1.66 |
| 67 | 160 | 3.99 | -2.87 |
| 68 | 210 | 13.65 | -0.98 |
| 69 | 100 | 6.83 | -3.02 |
| 70 | 140 | 6.44 | -0.63 |
| 71 | 140 | 5.83 | -2.64 |
| 72 | 150 | 1.28 | -1.07 |
| 73 | 630 | 1.24 | -2.20 |
| 74 | 90 | 5.49 | 0.04 |
| 75 | 140 | 2.34 | -2.30 |
| 76 | 140 | 5.73 | -0.58 |
| 77 | 150 | 0.42 | -0.93 |
| 78 | 630 | 1.07 | -1.92 |
| 79 | 90 | 4.43 | -0.35 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 18 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour sin | buy high, sell low | 1.4 | 1.1 | +70% |
| Hour cos | buy high, sell low | 1.4 | 1.1 | +70% |
| Market dispersion | buy high, sell low | 1.3 | 1.0 | +60% |
| Halving cycle cos | buy high, sell low | 0.5 | 1.4 | +88% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.9 | 0.9 | +51% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.9 | 0.6 | +34% |
| VIX level | buy high, sell low | 0.1 | 1.2 | +58% |
| Elliott phase cos | buy high, sell low | 0.5 | 0.8 | +19% |
| Margin longs vs shorts 7d change | sell high, buy low | 0.5 | 0.6 | +37% |
| Long/short account ratio | sell high, buy low | 0.8 | 0.2 | +2% |
| Wikipedia crypto attention | buy high, sell low | 0.1 | 0.8 | +47% |
| Implied minus realised vol | sell high, buy low | 0.7 | 0.0 | +1% |
| Funding 7d avg | sell high, buy low | 0.5 | 0.1 | +3% |
| US dollar 5d change | sell high, buy low | 0.4 | 0.1 | +7% |
| Distance from 7d mean | buy high, sell low | 0.3 | 0.2 | +13% |
| BTC implied vol (DVOL) | sell high, buy low | 0.4 | 0.1 | +4% |
| Donchian position | buy high, sell low | 0.1 | 0.4 | +20% |
| Weekday cos | sell high, buy low | 0.0 | 0.2 | +14% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.32 luck checks failed on average, 88 beat the null, 0 passed all, their 40 best by practice score made a median -1.0% on the test (42% positive), best val score 0.15; without: 1200 genomes, 7.92 luck checks failed on average, 35 beat the null, 0 passed all, their 40 best by practice score made a median +1.1% on the test (60% positive), best val score 0.11.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +0.6% median on the test, 92 beat the null; without the data +0.0% median on the test, 116 beat the null.
