# Overnight research leaderboard

History 2020-01-06 to 2026-10-26 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-26 to 2026-12-25** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.55.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -11.7% | -3.26 | 17.1% |
| Buy & hold, all 50 equal weight | -37.9% | -3.62 | 47.7% |
| Buy & hold, BTC | -37.8% | -3.91 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4h swing twin 29 (crossbred) | neural | 2.35 | 2.14 | 2.56 | 0.40 | 14.2% | -3.2% | -0.70 | 7.0% | 87% | 0.14 | 47% |
| 2 | Alts 1h 44 (crossbred) | neural | 1.86 | 1.84 | 1.87 | 0.24 | 14.5% | +6.4% | 1.63 | 5.2% | 63% | 0.02 | 47% |
| 3 | past best | neural | 2.02 | 2.29 | 1.75 | 0.49 | 10.1% | -2.2% | -0.56 | 8.0% | 76% | 0.06 | 46% |
| 4 | 4h swing twin 29 (crossbred) | neural | 1.98 | 2.21 | 1.76 | 0.44 | 11.1% | +5.0% | 1.34 | 6.6% | 80% | 0.07 | 45% |
| 5 | 4h swing twin 29 (crossbred) | neural | 1.92 | 1.93 | 1.91 | 0.28 | 11.5% | +0.3% | 0.20 | 8.8% | 87% | 0.14 | 45% |
| 6 | Majors 1h 34 (crossbred) | neural | 1.69 | 1.69 | 1.69 | 0.18 | 15.8% | +10.5% | 2.52 | 5.1% | 72% | -0.06 | 48% |
| 7 | 4h swing twin 29 (crossbred) | neural | 2.02 | 2.12 | 1.91 | 0.39 | 14.1% | +9.4% | 2.18 | 5.2% | 74% | 0.01 | 48% |
| 8 | past best | neural | 2.14 | 2.59 | 1.70 | 0.66 | 13.7% | -3.6% | -0.79 | 10.0% | 74% | 0.18 | 48% |
| 9 | Majors 1h 34 (crossbred) | neural | 1.91 | 2.09 | 1.74 | 0.37 | 13.3% | -3.1% | -0.67 | 8.0% | 76% | 0.14 | 48% |
| 10 | 4h swing twin 29 (crossbred) | neural | 1.99 | 2.10 | 1.87 | 0.38 | 12.5% | +5.3% | 1.36 | 5.4% | 74% | -0.03 | 48% |
| 11 | Bot styles 19 (crossbred) | neural | 2.03 | 2.22 | 1.83 | 0.45 | 13.2% | -5.6% | -1.59 | 8.9% | 72% | 0.08 | 48% |
| 12 | Alts 1h 44 (crossbred) | neural | 1.82 | 1.84 | 1.80 | 0.24 | 15.3% | +10.8% | 2.40 | 7.5% | 74% | -0.07 | 48% |
| 13 | past best | neural | 2.08 | 2.38 | 1.79 | 0.54 | 12.0% | +2.4% | 0.76 | 7.0% | 78% | 0.04 | 43% |
| 14 | past best | neural | 1.60 | 1.35 | 1.86 | 0.08 | 12.4% | -10.5% | -2.62 | 16.5% | 67% | 0.21 | 46% |
| 15 | 4h swing twin 29 (crossbred) | neural | 2.40 | 2.34 | 2.45 | 0.52 | 14.3% | +5.8% | 1.45 | 6.8% | 80% | 0.08 | 45% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.53, 58% positive. Correlation between validation score and test Sharpe: 0.11 (near zero means validation skill did not carry forward).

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
| S&P 500 5d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Regression slope 3d | 1.00 |
| XS rank 1d return | 1.00 |
| Daily pivot distance | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.2% return, Sharpe 2.05, max drawdown 3.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.18 | 81% | +13.8% | 4.54 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.72 | 78% | +2.7% | 0.77 |
| 3 | -5.70·[Nasdaq 5d return × Hour cos] -2.00·[Kaufman efficiency when Elliott leg extension > 0] -0.79·[Nasdaq 5d return × ADX trend strength] -12.91·[(Fear & Greed 7d change - News tone 24h)] (every 7d) | 2.10 | 74% | -7.7% | -1.49 |
| 4 | -0.84·[min(ADX trend strength, BTC 1d move)] -0.87·[max(BTC 1d move, Distance from 7d mean)] +1.52·[min(Distance from 7d mean, Cascade shock (decaying))] -0.53·[(Ichimoku cloud distance - Fibonacci level gap)] (every 7d) | 0.97 | 59% | +1.6% | 0.62 |
| 5 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.39 | 70% | +9.5% | 3.24 |
| 6 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.26 | 63% | +8.7% | 2.76 |
| 7 | -0.88·[Halving cycle cos × DI+ minus DI-] -0.26·[max(Permutation entropy 2d, Daily pivot distance)] +20.58·[(Fear & Greed level - Fear & Greed 7d change)] -1.69·[max(Volatility regime, Kaufman efficiency)] (every bar) | 1.34 | 69% | +11.9% | 3.77 |
| 8 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.54 | 70% | +4.9% | 1.37 |
| 9 | +0.67·[min(OBV trend, ADX trend strength)] +15.69·[(Fear & Greed level - Fear & Greed 7d change)] +1.08·[Skewness 7d when MACD hist > 0] +1.86·[max(Halving cycle sin, XS rank 30d return)] (every bar) | 1.20 | 61% | +2.1% | 0.65 |
| 10 | +1.00·[min(Volatility of volatility, Fibonacci level gap)] +15.65·[(Fear & Greed level - Fear & Greed 7d change)] +0.93·[Market dispersion when Autocorrelation 3d > 0] +0.53·[min(Market dispersion, VIX level)] (every bar) | 1.39 | 65% | +0.4% | 0.23 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.0% return, Sharpe -0.43, max drawdown 3.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +14.77·Funding carry +9.52·Breakout +9.44·Momentum rotation -8.79·Short-term reversal -6.65·Moving-average trend (every 7d) | Past best | 1.35 | 65% | -1.2% | -0.72 |
| 2 | +15.41·Pairs / relative value +11.94·Funding carry +10.93·Breakout -9.70·Short-term reversal -8.02·Moving-average trend (every 7d) | Past best | 1.47 | 63% | -0.1% | -0.01 |
| 3 | +16.04·Funding carry +12.35·Breakout +11.21·Momentum rotation +9.39·Cascade fade -9.14·Short-term reversal (every 7d) | Past best | 1.37 | 61% | +0.0% | 0.08 |
| 4 | +10.68·Pairs / relative value +10.68·Funding carry +9.42·Breakout +9.30·Cascade fade +7.93·Momentum rotation (every 7d) | Past best | 1.63 | 65% | +3.3% | 1.54 |
| 5 | +13.73·Breakout +13.49·Funding carry +11.88·Cascade fade -11.80·Moving-average trend +8.43·Pairs / relative value (every 7d) | Majors 4h | 1.23 | 63% | -7.3% | -2.53 |
| 6 | +19.08·Breakout -16.12·Moving-average trend +14.97·Momentum rotation +14.92·Cascade fade +12.58·Pairs / relative value (every 7d) | Majors 4h | 1.40 | 61% | -2.9% | -2.22 |
| 7 | +18.29·Funding carry +15.03·Breakout +15.02·Pairs / relative value +11.27·Momentum rotation +9.43·Cascade fade (every 7d) | Majors 4h | 0.93 | 52% | -5.2% | -2.37 |
| 8 | +15.27·Funding carry +14.44·Pairs / relative value +11.99·Breakout +8.52·Momentum rotation -8.19·Moving-average trend (every 7d) | Majors 4h | 1.00 | 67% | -4.6% | -2.79 |
| 9 | +13.86·Pairs / relative value +13.10·Funding carry +13.02·Breakout +9.28·Momentum rotation -7.62·Moving-average trend (every 7d) | Past best | 1.21 | 61% | +0.3% | 0.21 |
| 10 | +15.40·Pairs / relative value +13.52·Breakout +11.41·Funding carry +10.82·Cascade fade -8.29·Moving-average trend (every 7d) | Majors 4h | 1.08 | 63% | -3.7% | -2.01 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +4.3% | +4.2% | +2.8% | +4.6% |
| Core 1h twin (all 1h) | +6.5% | +6.8% | +4.3% | +6.8% |
| Core 1h triplet (all 1h) | +1.4% | +1.5% | +0.7% | +1.8% |
| Bot styles (all 1h) | +0.8% | +0.9% | -1.3% | +0.9% |
| 4h swing (all 4h) | -0.5% | -0.5% | +2.3% | -0.6% |
| 4h swing twin (all 4h) | +0.7% | +0.7% | +1.1% | +0.8% |
| Majors 1h (majors 1h) | +1.9% | +2.7% | -3.1% | +2.7% |
| Majors 4h (majors 4h) | +6.7% | +6.7% | +4.4% | +6.9% |
| Alts 1h (alts 1h) | +6.4% | +7.4% | +5.9% | +6.2% |
| Alts 4h (alts 4h) | +9.1% | +9.1% | +7.9% | +9.2% |
| Recent year 1h (all 1h recent) | -9.9% | -9.9% | -9.4% | -10.2% |
| Recent year 4h (all 4h recent) | +0.2% | +0.2% | -2.9% | +0.8% |
| Recent majors (majors 1h recent) | -1.0% | -1.2% | -2.3% | -0.7% |
| Recent alts (alts 1h recent) | +1.9% | +3.1% | -3.2% | +2.3% |
| No mirror 1h (all 1h) | -5.5% | -3.8% | -3.1% | -5.7% |
| No mirror 4h (all 4h) | -0.4% | -0.4% | -6.8% | +0.4% |

Species teams on the test window: neural -11.7%; formula +4.2%; style -1.0%.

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

3180 genomes scored this batch. 2 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1642 |
| val drawdown | big losses in practice | 2020 |
| exposure | barely trading | 246 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 666 |
| months won | one lucky month carrying the rest | 1954 |
| up and down markets | only winning in one market direction | 1154 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 3 |
| t-stat | returns not clearly above zero | 2319 |
| both coin groups | edge on only a few coins | 1237 |
| early and late | edge in only one stretch of time | 1537 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3132 |
| beats null | scores luck alone reaches on scrambled history | 2341 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.13 (Sharpe 0.02); Core 1h triplet reached val score -1.96 (Sharpe 0.10); 4h swing twin reached val score -1.72 (Sharpe 0.37); Majors 1h reached val score -2.29 (Sharpe 0.09). **The bar for real genomes: val score above -1.72.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.99 | 4.05 | 3.93 |
| formula | 3.65 | 2.74 | 1.96 |
| style | 2.39 | 1.89 | 0.96 |

## What works with what (ledger after 54 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Kurtosis 7d + News: Hacks & exploits (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Coin Wikipedia attention + Spot ETF net flows 5d (-0.00); Last 15 min push + News: Lawsuits & fraud (-0.00); Coin news tone 7d + Volatility regime (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1836.28); 10y yield 5d change + US dollar 5d change (-663.75); Fear & Greed level + S&P 500 20d return (-584.14); 10y yield 5d change + Return 1d (-548.35); Kurtosis 7d + Return 12h (-486.45); 10y yield 5d change + Fear & Greed level (-462.30).

**Placebo check:** moon-phase inputs rank 5 and 77 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: News: ETF & institutional, Ichimoku tenkan-kijun, ADX trend strength, BTC 1d move, Relative strength 7d, VIX 5d change.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 220 | 4.75 | -0.85 |
| 1 | 230 | 5.82 | -3.08 |
| 2 | 230 | 4.37 | 0.00 |
| 3 | 350 | 5.20 | -1.88 |
| 4 | 190 | 4.79 | 0.00 |
| 5 | 830 | 1.24 | -1.11 |
| 6 | 640 | -0.27 | -1.69 |
| 7 | 400 | 2.49 | -1.86 |
| 8 | 370 | 9.03 | -0.95 |
| 9 | 290 | 4.84 | -0.04 |
| 10 | 150 | 4.34 | -1.96 |
| 11 | 620 | 3.55 | -1.45 |
| 12 | 140 | 8.17 | -0.62 |
| 13 | 140 | 2.56 | -1.98 |
| 14 | 90 | 7.15 | -0.23 |
| 15 | 590 | 0.74 | -1.81 |
| 16 | 580 | 4.02 | -1.56 |
| 17 | 580 | 1.89 | -1.58 |
| 18 | 910 | 4.76 | -1.39 |
| 19 | 180 | 7.80 | 0.15 |
| 20 | 120 | 6.17 | -0.62 |
| 21 | 190 | 7.75 | -2.12 |
| 22 | 130 | 6.30 | -0.20 |
| 23 | 200 | 5.56 | -2.01 |
| 24 | 120 | 4.73 | -0.37 |
| 25 | 630 | 3.39 | -1.60 |
| 26 | 410 | 3.87 | -1.47 |
| 27 | 270 | 4.05 | -1.52 |
| 28 | 270 | 1.81 | -1.71 |
| 29 | 200 | 6.63 | 0.60 |
| 30 | 670 | 6.88 | -1.12 |
| 31 | 700 | 9.36 | -2.89 |
| 32 | 690 | 1.85 | -1.47 |
| 33 | 1500 | 4.05 | -0.58 |
| 34 | 990 | 7.23 | -0.25 |
| 35 | 2620 | 0.90 | -1.45 |
| 36 | 1850 | 3.71 | -0.36 |
| 37 | 940 | 3.24 | -1.58 |
| 38 | 760 | 7.58 | -0.98 |
| 39 | 860 | 6.07 | -0.47 |
| 40 | 230 | 4.85 | -0.87 |
| 41 | 240 | 6.67 | -3.17 |
| 42 | 250 | 4.78 | -0.20 |
| 43 | 380 | 3.00 | -1.58 |
| 44 | 200 | 2.99 | 0.23 |
| 45 | 700 | 2.57 | -1.24 |
| 46 | 460 | 1.97 | -1.66 |
| 47 | 290 | 3.47 | -2.34 |
| 48 | 290 | 6.91 | -0.74 |
| 49 | 210 | 5.29 | 0.26 |
| 50 | 180 | 12.86 | -1.74 |
| 51 | 270 | 16.08 | -3.54 |
| 52 | 140 | 10.27 | -0.33 |
| 53 | 230 | 5.85 | -2.54 |
| 54 | 120 | 8.46 | -0.64 |
| 55 | 780 | 4.50 | -2.35 |
| 56 | 610 | 5.32 | -1.75 |
| 57 | 380 | 6.03 | -2.81 |
| 58 | 380 | 8.58 | -2.84 |
| 59 | 280 | 7.53 | -2.39 |
| 60 | 2780 | 8.70 | -1.30 |
| 61 | 3060 | 4.92 | -1.47 |
| 62 | 1080 | 7.91 | -1.72 |
| 63 | 1350 | 13.44 | -3.33 |
| 64 | 1430 | 9.60 | -2.05 |
| 65 | 400 | 6.66 | -1.72 |
| 66 | 720 | 4.82 | -2.12 |
| 67 | 340 | 6.64 | -2.70 |
| 68 | 280 | 15.23 | -1.00 |
| 69 | 260 | 7.11 | -2.05 |
| 70 | 360 | 8.28 | -0.38 |
| 71 | 390 | 7.23 | -2.68 |
| 72 | 610 | 2.23 | -1.43 |
| 73 | 830 | 4.05 | -1.64 |
| 74 | 270 | 4.86 | -0.53 |
| 75 | 150 | 2.70 | -2.16 |
| 76 | 150 | 6.44 | -0.44 |
| 77 | 150 | 2.01 | -2.08 |
| 78 | 660 | 2.33 | -1.81 |
| 79 | 90 | 3.91 | 0.00 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.19). **0 of 106 signals passed** clearly; 17 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour sin | buy high, sell low | 1.4 | 1.2 | +78% |
| Hour cos | buy high, sell low | 1.4 | 1.2 | +78% |
| Market dispersion | buy high, sell low | 1.4 | 0.9 | +58% |
| Long/short account ratio | sell high, buy low | 0.8 | 1.2 | +9% |
| Halving cycle cos | buy high, sell low | 0.5 | 1.4 | +87% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.8 | +46% |
| VIX level | buy high, sell low | 0.1 | 1.4 | +66% |
| Implied minus realised vol | sell high, buy low | 0.7 | 0.7 | +22% |
| Regression slope 14d | buy high, sell low | 0.1 | 1.2 | +69% |
| Elliott phase cos | buy high, sell low | 0.4 | 0.8 | +20% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.8 | 0.3 | +17% |
| Distance from 7d mean | buy high, sell low | 0.2 | 0.5 | +27% |
| XS rank 30d return | buy high, sell low | 0.4 | 0.2 | +3% |
| XS rank 30d return | buy high, sell low vs other coins | 0.4 | 0.2 | +3% |
| Funding 7d avg | sell high, buy low | 0.5 | 0.1 | +4% |
| Donchian position | buy high, sell low | 0.1 | 0.5 | +26% |
| US dollar 5d change | sell high, buy low | 0.3 | 0.2 | +12% |
| BTC implied vol (DVOL) | sell high, buy low | 0.3 | 0.2 | +5% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 8.0 luck checks failed on average, 96 beat the null, 0 passed all, their 40 best by practice score made a median +2.1% on the test (65% positive), best val score -0.38; without: 1200 genomes, 7.27 luck checks failed on average, 196 beat the null, 1 passed all, their 40 best by practice score made a median -1.0% on the test (47% positive), best val score 0.0.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -1.9% median on the test, 356 beat the null; without the data -0.8% median on the test, 188 beat the null.
