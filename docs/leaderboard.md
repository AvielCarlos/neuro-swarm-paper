# Overnight research leaderboard

History 2020-01-06 to 2026-10-26 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-26 to 2026-12-25** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.47.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.0% | 1.01 | 5.4% |
| Buy & hold, all 50 equal weight | -37.7% | -3.60 | 47.7% |
| Buy & hold, BTC | -37.9% | -3.91 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.08 | 2.11 | 2.05 | 0.38 | 12.4% | -3.0% | -0.70 | 9.0% | 78% | 0.08 | 42% |
| 2 | past best | neural | 1.97 | 2.18 | 1.76 | 0.42 | 13.6% | -1.0% | -0.14 | 7.9% | 81% | 0.05 | 46% |
| 3 | past best | neural | 1.74 | 1.67 | 1.80 | 0.17 | 11.9% | -1.2% | -0.19 | 9.0% | 78% | 0.07 | 47% |
| 4 | past best | neural | 1.93 | 2.31 | 1.54 | 0.50 | 14.0% | +9.5% | 2.52 | 5.3% | 78% | -0.04 | 43% |
| 5 | Bot styles 19 (crossbred) | neural | 1.70 | 1.87 | 1.53 | 0.26 | 14.0% | +9.5% | 2.34 | 7.7% | 65% | -0.11 | 46% |
| 6 | past best | neural | 1.94 | 2.32 | 1.57 | 0.51 | 13.1% | -6.0% | -1.72 | 9.0% | 78% | 0.08 | 48% |
| 7 | past best | neural | 1.74 | 1.98 | 1.50 | 0.31 | 15.5% | -0.3% | -0.01 | 8.4% | 72% | 0.06 | 45% |
| 8 | Core 1h 4 (crossbred) | neural | 1.82 | 1.80 | 1.85 | 0.22 | 13.9% | -1.9% | -0.33 | 7.0% | 76% | 0.08 | 48% |
| 9 | past best | neural | 2.05 | 1.84 | 2.25 | 0.24 | 14.6% | +1.0% | 0.36 | 6.3% | 80% | 0.08 | 45% |
| 10 | Bot styles 19 (crossbred) | neural | 1.90 | 1.66 | 2.14 | 0.17 | 15.2% | +3.2% | 1.01 | 5.4% | 80% | 0.00 | 48% |
| 11 | past best | neural | 2.00 | 1.72 | 2.27 | 0.19 | 18.7% | -3.8% | -0.86 | 8.1% | 81% | 0.13 | 47% |
| 12 | past best | neural | 2.06 | 2.35 | 1.77 | 0.52 | 13.9% | +7.3% | 1.80 | 7.1% | 83% | -0.05 | 48% |
| 13 | past best | neural | 2.02 | 2.01 | 2.02 | 0.33 | 12.0% | +7.0% | 1.83 | 5.3% | 74% | -0.05 | 46% |
| 14 | Core 1h 4 (crossbred) | neural | 1.79 | 1.64 | 1.95 | 0.16 | 12.3% | +0.7% | 0.34 | 4.4% | 72% | 0.01 | 37% |
| 15 | past best | neural | 1.71 | 1.53 | 1.88 | 0.12 | 17.2% | +3.2% | 0.90 | 6.1% | 78% | 0.01 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.02, 50% positive. Correlation between validation score and test Sharpe: 0.04 (near zero means validation skill did not carry forward).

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
| VIX level | 1.00 |
| Regression slope 3d | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding rate | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +5.6% return, Sharpe 2.60, max drawdown 2.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.15 | 80% | +13.8% | 4.56 |
| 2 | +0.43·[(Distance from 1d mean - Autocorrelation 3d)] -2.80·[Donchian position] +1.08·[max(ADX trend strength, Regression slope 3d)] +2.78·[Return 1d × Halving cycle sin] (every 7d) | 1.75 | 76% | -4.3% | -1.82 |
| 3 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.60 | 72% | +5.0% | 1.39 |
| 4 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.30 | 65% | +8.7% | 2.76 |
| 5 | +0.39·[BTC hash rate 14d change × Long/short account ratio] +0.08·[(Funding carry vs market - Hour cos)] +1.69·[(XS rank 1d return - BTC 1d move)] -1.04·[max(Elliott phase sin, Long/short account ratio)] (every 7d) | 0.63 | 56% | +4.2% | 2.40 |
| 6 | +0.70·[BTC hash rate 14d change] -0.10·[min(Volatility regime, BTC implied vol (DVOL))] +4.93·[(Fear & Greed level - Fear & Greed 7d change)] +0.67·[min(Kurtosis 7d, ADX trend strength)] (every bar) | 1.50 | 70% | +7.9% | 2.63 |
| 7 | -1.22·[max(Donchian position, Stablecoin supply 7d change)] +3.01·[(Trend 30d (vol-scaled) - Ichimoku tenkan-kijun)] -0.31·[News tone shift (24h vs 7d) × Volume surprise] +0.39·[max(Market dispersion, Return 1h)] (every 7d) | 0.72 | 57% | +6.0% | 2.67 |
| 8 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.74 | 76% | +2.7% | 0.79 |
| 9 | -0.17·[(Buying pressure 1h - Coin Wikipedia attention)] -2.03·[(BTC 1d move - Relative strength 7d)] +0.44·[ADX trend strength × Return 3d] (every 7d) | 0.78 | 54% | -1.1% | -0.22 |
| 10 | -5.70·[Nasdaq 5d return × Hour cos] -2.00·[Kaufman efficiency when Elliott leg extension > 0] -0.79·[Nasdaq 5d return × ADX trend strength] -12.91·[(Fear & Greed 7d change - News tone 24h)] (every 7d) | 1.75 | 70% | -1.8% | -0.21 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +4.7% return, Sharpe 2.15, max drawdown 3.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +5.60·Momentum rotation +3.51·Funding carry +2.50·Cascade fade +2.01·Trend-following +1.26·Grid (every 7d) | Past best | 0.94 | 54% | -2.9% | -1.95 |
| 2 | +13.59·Funding carry -11.77·Short-term reversal +9.49·Breakout -7.47·Moving-average trend +4.13·Hour-of-day seasonality (every 7d) | Core 1h triplet | 0.98 | 61% | +1.5% | 1.01 |
| 3 | +20.80·Funding carry +20.18·Cascade fade +16.17·Momentum rotation +15.66·BTC lead-lag -6.71·Hour-of-day seasonality (every 7d) | Past best | 1.18 | 56% | -1.1% | -0.54 |
| 4 | +1.90·Funding carry +1.24·Grid +0.89·Cascade fade +0.51·Trend-following -0.43·DCA (buy the dip) (every 7d) | Core 1h | 1.21 | 65% | +18.0% | 3.01 |
| 5 | +8.84·Funding carry +5.30·Momentum rotation +4.56·Trend-following -2.82·Breakout +1.86·Cascade fade (every 7d) | Bot styles | 1.01 | 59% | +7.3% | 3.60 |
| 6 | -23.65·Moving-average trend +12.59·Momentum rotation +11.15·Funding carry +6.95·Trend-following -6.62·Short-term reversal (every 7d) | Past best | 1.29 | 70% | -4.2% | -1.35 |
| 7 | +15.37·Pairs / relative value +13.49·Funding carry +10.44·Breakout -8.95·Short-term reversal -6.39·Moving-average trend (every 7d) | Past best | 1.06 | 70% | +7.5% | 3.14 |
| 8 | +5.37·Trend-following -4.34·Pairs / relative value +3.85·Cascade fade -3.42·Funding carry -2.93·Momentum rotation (every 7d) | Past best | 1.06 | 57% | +7.7% | 2.71 |
| 9 | +15.01·Funding carry +10.52·Breakout -7.79·Moving-average trend +3.44·Hour-of-day seasonality +3.13·Trend-following (every 7d) | Core 1h triplet | 1.55 | 65% | +4.6% | 3.33 |
| 10 | -3.48·RSI reversion +3.19·Cascade fade +2.86·BTC lead-lag -2.02·Hour-of-day seasonality +1.23·Moving-average trend (every 7d) | Past best | 0.83 | 59% | +3.5% | 1.88 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +0.5% | +0.5% | -4.4% | +1.2% |
| Core 1h twin (all 1h) | +11.0% | +11.0% | +10.1% | +11.1% |
| Core 1h triplet (all 1h) | +0.9% | +0.8% | -0.3% | +1.2% |
| Bot styles (all 1h) | +3.6% | +3.7% | +4.7% | +3.8% |
| 4h swing (all 4h) | -6.5% | -6.5% | -7.5% | -6.3% |
| 4h swing twin (all 4h) | +12.3% | +12.3% | +13.4% | +12.3% |
| Majors 1h (majors 1h) | -6.1% | -6.1% | -8.1% | -5.9% |
| Majors 4h (majors 4h) | -0.9% | -0.9% | -7.3% | +0.2% |
| Alts 1h (alts 1h) | +1.3% | +1.3% | -4.2% | +2.0% |
| Alts 4h (alts 4h) | +9.4% | +9.4% | +4.9% | +9.7% |
| Recent year 1h (all 1h recent) | -0.2% | -0.2% | +0.4% | -0.1% |
| Recent year 4h (all 4h recent) | +6.1% | +6.1% | +6.3% | +6.1% |
| Recent majors (majors 1h recent) | -3.0% | -3.0% | -1.4% | -2.9% |
| Recent alts (alts 1h recent) | -0.3% | -0.3% | -3.5% | +0.2% |
| No mirror 1h (all 1h) | +8.4% | +10.5% | +9.7% | +8.1% |
| No mirror 4h (all 4h) | -0.6% | -0.6% | -3.6% | -0.2% |

Species teams on the test window: neural +3.0%; formula +5.6%; style +4.7%.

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
| val Sharpe | weak practice score | 1592 |
| val drawdown | big losses in practice | 2074 |
| exposure | barely trading | 205 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 854 |
| months won | one lucky month carrying the rest | 1840 |
| up and down markets | only winning in one market direction | 1206 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2410 |
| both coin groups | edge on only a few coins | 1238 |
| early and late | edge in only one stretch of time | 1584 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3175 |
| beats null | scores luck alone reaches on scrambled history | 2478 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.28 (Sharpe 0.10); Core 1h triplet reached val score -1.34 (Sharpe 0.80); 4h swing twin reached val score -2.26 (Sharpe 0.57); Majors 1h reached val score -1.99 (Sharpe 0.31). **The bar for real genomes: val score above -1.34.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.94 | 3.61 | 1.54 |
| formula | 3.62 | 2.09 | 2.39 |
| style | 2.92 | 1.45 | 0.59 |

## What works with what (ledger after 56 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Last 15 min push + News: Lawsuits & fraud (-0.00); Coin news tone 7d + Volatility regime (-0.00); Autocorrelation 3d + Elliott phase sin (-0.00); Margin longs vs shorts 7d change + Return 12h (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1972.11); 10y yield 5d change + US dollar 5d change (-479.56); Fear & Greed level + S&P 500 20d return (-422.04); 10y yield 5d change + Return 1d (-396.18); Kurtosis 7d + Return 12h (-394.54); 10y yield 5d change + Fear & Greed level (-334.01).

**Placebo check:** moon-phase inputs rank 5 and 80 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Variance ratio (Hurst proxy), Ichimoku tenkan-kijun, BTC 1d move, Kurtosis 7d, News: ETF & institutional, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 7.84 | -0.33 |
| 1 | 130 | 8.54 | -3.28 |
| 2 | 130 | 6.50 | -0.10 |
| 3 | 130 | 3.23 | -0.90 |
| 4 | 90 | 7.00 | 0.12 |
| 5 | 790 | 3.52 | -1.58 |
| 6 | 600 | 2.10 | -1.60 |
| 7 | 380 | 3.38 | -2.18 |
| 8 | 360 | 7.78 | -0.87 |
| 9 | 270 | 6.99 | -0.24 |
| 10 | 340 | 6.92 | -0.85 |
| 11 | 610 | 2.44 | -1.36 |
| 12 | 200 | 10.41 | -0.52 |
| 13 | 280 | 6.17 | -1.38 |
| 14 | 140 | 6.23 | -0.10 |
| 15 | 890 | 5.33 | -0.94 |
| 16 | 900 | 1.68 | -1.19 |
| 17 | 890 | 2.28 | -1.16 |
| 18 | 1230 | 4.75 | -0.93 |
| 19 | 270 | 8.16 | 0.16 |
| 20 | 110 | 6.54 | -0.66 |
| 21 | 150 | 7.44 | -2.79 |
| 22 | 120 | 8.64 | -0.11 |
| 23 | 200 | 1.83 | -1.72 |
| 24 | 100 | 4.69 | -0.27 |
| 25 | 700 | 2.07 | -1.85 |
| 26 | 380 | 0.95 | -1.94 |
| 27 | 300 | 2.26 | -1.34 |
| 28 | 200 | 2.98 | -2.29 |
| 29 | 140 | 6.12 | -0.01 |
| 30 | 510 | 7.60 | -0.84 |
| 31 | 600 | 8.47 | -2.65 |
| 32 | 590 | 4.49 | -2.07 |
| 33 | 1160 | 3.33 | -0.96 |
| 34 | 680 | 4.02 | -0.31 |
| 35 | 2460 | 2.46 | -1.48 |
| 36 | 1890 | 3.16 | -0.10 |
| 37 | 870 | 2.57 | -1.58 |
| 38 | 860 | 8.16 | -1.35 |
| 39 | 1000 | 6.21 | -1.15 |
| 40 | 240 | 6.97 | -1.19 |
| 41 | 240 | 8.12 | -2.94 |
| 42 | 240 | 5.13 | -0.25 |
| 43 | 390 | 0.96 | -1.62 |
| 44 | 210 | 5.36 | -0.24 |
| 45 | 740 | 3.06 | -1.73 |
| 46 | 400 | 1.06 | -1.19 |
| 47 | 330 | 3.40 | -2.43 |
| 48 | 240 | 7.51 | -0.92 |
| 49 | 210 | 7.94 | -0.25 |
| 50 | 220 | 12.32 | -0.49 |
| 51 | 320 | 13.79 | -3.37 |
| 52 | 180 | 8.43 | -0.31 |
| 53 | 310 | 5.64 | -2.94 |
| 54 | 180 | 9.03 | -0.13 |
| 55 | 740 | 3.91 | -1.45 |
| 56 | 570 | 6.98 | -2.54 |
| 57 | 370 | 7.93 | -2.40 |
| 58 | 370 | 9.33 | -2.31 |
| 59 | 270 | 8.58 | -3.05 |
| 60 | 2040 | 7.53 | -0.79 |
| 61 | 2740 | 3.57 | -1.20 |
| 62 | 790 | 10.89 | -1.76 |
| 63 | 1090 | 15.38 | -3.18 |
| 64 | 870 | 10.98 | -1.87 |
| 65 | 350 | 8.31 | -2.64 |
| 66 | 720 | 4.65 | -2.03 |
| 67 | 310 | 6.57 | -2.12 |
| 68 | 270 | 16.27 | -1.52 |
| 69 | 250 | 7.86 | -2.50 |
| 70 | 180 | 7.73 | -0.72 |
| 71 | 250 | 5.61 | -3.04 |
| 72 | 300 | 1.95 | -1.34 |
| 73 | 550 | 3.80 | -1.70 |
| 74 | 120 | 2.63 | -0.16 |
| 75 | 140 | 2.54 | -2.47 |
| 76 | 140 | 4.65 | -0.74 |
| 77 | 150 | 0.61 | -2.21 |
| 78 | 620 | 0.58 | -1.85 |
| 79 | 90 | 4.19 | 0.00 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 21 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour sin | buy high, sell low | 1.5 | 1.1 | +64% |
| Market dispersion | buy high, sell low | 1.3 | 0.8 | +53% |
| Halving cycle cos | buy high, sell low | 0.6 | 1.2 | +76% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.8 | +47% |
| VIX level | buy high, sell low | 0.2 | 1.4 | +67% |
| Wikipedia crypto attention | buy high, sell low | 0.2 | 1.2 | +76% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.7 | 0.7 | +35% |
| Elliott phase cos | buy high, sell low | 0.4 | 0.9 | +23% |
| Margin longs vs shorts 7d change | sell high, buy low | 0.5 | 0.7 | +41% |
| Distance from 7d mean | buy high, sell low | 0.3 | 0.9 | +47% |
| Long/short account ratio | sell high, buy low | 1.0 | 0.0 | +0% |
| Hour cos | buy high, sell low | 0.6 | 0.5 | +0% |
| Return 3d | buy high, sell low | 0.1 | 0.7 | +36% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.7 | 0.0 | +1% |
| Weekday cos | sell high, buy low | 0.1 | 0.6 | +37% |
| News tone shift (24h vs 7d) | buy high, sell low | 0.1 | 0.5 | +33% |
| Weekday sin | sell high, buy low | 0.1 | 0.6 | +32% |
| XS rank 30d return | buy high, sell low | 0.7 | 0.0 | +1% |
| Funding 7d avg | sell high, buy low | 0.5 | 0.2 | +5% |
| XS rank 30d return | buy high, sell low vs other coins | 0.7 | 0.0 | +1% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.92 luck checks failed on average, 64 beat the null, 0 passed all, their 40 best by practice score made a median +0.1% on the test (50% positive), best val score -0.19; without: 1200 genomes, 7.54 luck checks failed on average, 152 beat the null, 0 passed all, their 40 best by practice score made a median -5.0% on the test (25% positive), best val score -0.1.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -0.4% median on the test, 76 beat the null; without the data -1.9% median on the test, 94 beat the null.
