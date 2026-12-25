# Overnight research leaderboard

History 2020-01-06 to 2026-10-26 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-26 to 2026-12-25** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.32.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.8% | 1.41 | 6.1% |
| Buy & hold, all 50 equal weight | -39.2% | -3.81 | 47.7% |
| Buy & hold, BTC | -38.4% | -4.00 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Core 1h 2 (chop) | neural | 2.12 | 2.18 | 2.05 | 0.42 | 10.2% | +2.5% | 0.86 | 5.4% | 78% | 0.01 | 37% |
| 2 | 4h swing 24 (crossbred) | neural | 2.19 | 2.19 | 2.20 | 0.43 | 12.1% | +0.2% | 0.18 | 8.6% | 74% | 0.02 | 47% |
| 3 | Alts 4h 49 (crossbred) | neural | 2.14 | 2.35 | 1.93 | 0.52 | 12.6% | +3.6% | 0.97 | 7.4% | 76% | -0.06 | 47% |
| 4 | Bot styles 19 (crossbred) | neural | 1.93 | 2.09 | 1.77 | 0.37 | 12.8% | +9.3% | 2.36 | 6.0% | 74% | -0.05 | 45% |
| 5 | past best | neural | 1.87 | 1.93 | 1.82 | 0.29 | 14.9% | +7.0% | 2.14 | 6.2% | 80% | 0.04 | 44% |
| 6 | past best | neural | 2.06 | 2.23 | 1.88 | 0.45 | 11.7% | -3.1% | -0.87 | 8.0% | 80% | 0.07 | 36% |
| 7 | past best | neural | 1.79 | 1.64 | 1.95 | 0.16 | 15.8% | +3.1% | 0.82 | 7.3% | 76% | -0.00 | 47% |
| 8 | Core 1h 2 (chop) | neural | 1.71 | 1.66 | 1.75 | 0.17 | 15.7% | -8.9% | -2.35 | 13.4% | 70% | 0.18 | 46% |
| 9 | Bot styles 19 (crossbred) | neural | 2.09 | 2.10 | 2.08 | 0.38 | 13.4% | +9.9% | 2.36 | 6.0% | 80% | -0.07 | 48% |
| 10 | Core 1h 4 (crossbred) | neural | 1.85 | 1.99 | 1.71 | 0.32 | 11.5% | +6.8% | 1.84 | 6.7% | 81% | -0.10 | 40% |
| 11 | 4h swing 24 (crossbred) | neural | 2.06 | 2.10 | 2.01 | 0.38 | 13.7% | +2.7% | 0.74 | 7.1% | 80% | 0.04 | 48% |
| 12 | No mirror 4h 79 (crossbred) | neural | 1.91 | 1.93 | 1.90 | 0.28 | 12.2% | +7.4% | 2.05 | 7.0% | 76% | -0.04 | 46% |
| 13 | 4h swing twin 29 (crossbred) | neural | 1.92 | 2.06 | 1.78 | 0.36 | 10.9% | +3.7% | 1.08 | 6.5% | 74% | -0.04 | 42% |
| 14 | Core 1h 2 (chop) | neural | 1.97 | 2.15 | 1.78 | 0.41 | 18.8% | -3.1% | -0.82 | 11.5% | 76% | 0.07 | 45% |
| 15 | No mirror 4h 79 (crossbred) | neural | 2.02 | 2.01 | 2.02 | 0.33 | 12.8% | +7.3% | 1.93 | 6.8% | 80% | 0.00 | 48% |

Across all 1939 hall-of-fame genomes: median test Sharpe 0.97, 68% positive. Correlation between validation score and test Sharpe: 0.10 (near zero means validation skill did not carry forward).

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
| VIX level | 1.00 |
| 10y yield 5d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Distance from 7d mean | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Long/short account ratio | 1.00 |
| Funding rate | 1.00 |
| Regression slope 3d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +6.6% return, Sharpe 4.77, max drawdown 1.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.46·[Distance from 7d mean when Donchian position > 0] +9.98·[(Return 4h - Regression slope 14d)] +2.26·[Stablecoin supply 7d change] -1.31·[BTC 1h move when Wikipedia crypto attention > 0] (every 7d) | 1.09 | 65% | -2.5% | -2.08 |
| 2 | +3.29·[(Trend 30d (vol-scaled) - Return 7d)] -0.30·[BTC on-chain transactions 7d change] -1.20·[max(VIX level, Binance volume surprise)] +2.23·[max(Buying pressure 1h, Regression slope 14d)] (every 7d) | 1.19 | 69% | +12.6% | 4.86 |
| 3 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 1.94 | 78% | +13.7% | 4.54 |
| 4 | +0.43·[(Distance from 1d mean - Autocorrelation 3d)] -2.80·[Donchian position] +1.08·[max(ADX trend strength, Regression slope 3d)] +2.78·[Return 1d × Halving cycle sin] (every 7d) | 1.32 | 59% | -0.9% | -0.33 |
| 5 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.22 | 65% | +9.0% | 2.82 |
| 6 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.54 | 74% | +4.9% | 1.38 |
| 7 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.60 | 76% | +2.6% | 0.76 |
| 8 | +0.07·[(Elliott leg extension - Return 1h)] -0.69·[max(MACD hist, Return 7d)] -0.27·[Return 7d] +7.13·[Trend 30d (vol-scaled) × Halving cycle cos] (every 7d) | 0.72 | 46% | -8.9% | -4.11 |
| 9 | +0.34·[News tone 24h] +1.75·[max(10y yield 5d change, MACD hist)] +0.99·[(Autocorrelation 3d - BTC hash rate 14d change)] -2.01·[(Return 7d - Stablecoin supply 7d change)] (every 7d) | 1.13 | 57% | +4.4% | 1.83 |
| 10 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] (every bar) | 1.50 | 69% | +11.8% | 2.87 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.9% return, Sharpe 1.09, max drawdown 2.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.40·Moving-average trend +2.57·Trend-following +2.51·Funding carry +1.95·Momentum rotation +1.53·Cascade fade (every 7d) | 4h swing | 1.11 | 59% | +6.0% | 3.63 |
| 2 | -2.33·Hour-of-day seasonality +1.95·Trend-following -1.60·Mean reversion +1.22·Funding carry +1.14·Pairs / relative value (every 3d) | 4h swing | 0.64 | 57% | +1.4% | 0.72 |
| 3 | +4.93·Funding carry -4.31·Hour-of-day seasonality +4.05·Grid -2.91·Moving-average trend +2.27·Breakout (every 7d) | Past best | 1.19 | 69% | +1.7% | 0.92 |
| 4 | +11.19·Funding carry -4.46·Hour-of-day seasonality -4.36·Pairs / relative value +4.14·Grid -3.20·Moving-average trend (every 7d) | Past best | 0.67 | 52% | -0.5% | -0.23 |
| 5 | +16.69·Breakout -11.65·Pairs / relative value -9.03·Mean reversion +4.77·Funding carry +2.43·Short-term reversal (every 7d) | Recent year 4h | 0.55 | 52% | -5.3% | -5.62 |
| 6 | +16.47·Breakout -11.35·Pairs / relative value +8.12·Cascade fade +7.67·Funding carry -6.17·Hour-of-day seasonality (every 7d) | Past best | 0.49 | 54% | -1.7% | -0.59 |
| 7 | +5.58·Grid +5.33·Breakout -4.25·Hour-of-day seasonality -3.48·Moving-average trend +2.67·RSI reversion (every 7d) | Past best | 0.81 | 54% | +6.6% | 2.46 |
| 8 | +5.77·Funding carry +5.24·Grid +4.20·Trend-following -3.68·Moving-average trend -2.52·BTC lead-lag (every 7d) | 4h swing twin | 1.18 | 69% | +4.8% | 4.03 |
| 9 | +2.84·Grid +1.99·Funding carry +1.87·Trend-following +1.45·Mean reversion +1.07·BTC lead-lag (every 3d) | No mirror 1h | 0.54 | 52% | +12.3% | 5.35 |
| 10 | +16.17·Breakout +13.38·Funding carry -11.31·Pairs / relative value -9.13·Mean reversion +4.16·Grid (every 7d) | Recent year 4h | 0.57 | 56% | -2.7% | -1.77 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +0.1% | +0.6% | -3.1% | +0.6% |
| Core 1h twin (all 1h) | +6.1% | +6.1% | +3.7% | +6.5% |
| Core 1h triplet (all 1h) | +6.1% | +6.8% | +2.6% | +6.4% |
| Bot styles (all 1h) | +7.8% | +7.8% | +6.4% | +8.1% |
| 4h swing (all 4h) | +3.1% | +3.1% | +4.4% | +3.2% |
| 4h swing twin (all 4h) | +6.3% | +6.3% | +5.8% | +6.4% |
| Majors 1h (majors 1h) | +5.1% | +5.8% | +4.4% | +5.3% |
| Majors 4h (majors 4h) | +0.5% | +0.5% | -4.1% | +1.1% |
| Alts 1h (alts 1h) | +0.7% | +0.7% | +0.5% | +0.9% |
| Alts 4h (alts 4h) | +6.7% | +6.7% | +5.4% | +7.0% |
| Recent year 1h (all 1h recent) | -1.4% | -1.4% | -3.0% | -1.0% |
| Recent year 4h (all 4h recent) | -4.4% | -4.4% | -5.3% | -4.1% |
| Recent majors (majors 1h recent) | -1.2% | -1.2% | -1.0% | -1.4% |
| Recent alts (alts 1h recent) | -0.4% | -0.4% | -1.0% | +0.1% |
| No mirror 1h (all 1h) | +8.5% | +9.2% | +5.7% | +9.0% |
| No mirror 4h (all 4h) | +8.0% | +8.0% | +6.9% | +8.1% |

Species teams on the test window: neural +4.8%; formula +6.6%; style +0.9%.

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
| val Sharpe | weak practice score | 1528 |
| val drawdown | big losses in practice | 1956 |
| exposure | barely trading | 205 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 774 |
| months won | one lucky month carrying the rest | 1848 |
| up and down markets | only winning in one market direction | 1059 |
| deflated Sharpe | best-of-many-tries luck | 3179 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2197 |
| both coin groups | edge on only a few coins | 1019 |
| early and late | edge in only one stretch of time | 1497 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3139 |
| beats null | scores luck alone reaches on scrambled history | 2461 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.38 (Sharpe 0.40); Core 1h triplet reached val score -1.16 (Sharpe 0.72); 4h swing twin reached val score -2.40 (Sharpe 0.22); Majors 1h reached val score -2.05 (Sharpe 0.83). **The bar for real genomes: val score above -1.16.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.29 | 3.55 | 2.24 |
| formula | 2.69 | 2.56 | 1.98 |
| style | 2.04 | 1.04 | 1.17 |

## What works with what (ledger after 59 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Last 15 min push + News: Lawsuits & fraud (-0.00); Coin news tone 7d + Volatility regime (-0.00); Margin longs vs shorts 7d change + Return 12h (-0.00); Coin Wikipedia attention + Kaufman efficiency (-0.00).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1568.58); 10y yield 5d change + US dollar 5d change (-338.26); 10y yield 5d change + Return 4h (-302.26); DeFi TVL 7d change + Fear & Greed level (-271.52); 10y yield 5d change + Return 1d (-259.69); Fear & Greed level + S&P 500 20d return (-259.18).

**Placebo check:** moon-phase inputs rank 5 and 76 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression projection 3d->1d, ADX trend strength, Kurtosis 7d, BTC 1d move, Ichimoku tenkan-kijun, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 220 | 8.28 | -0.13 |
| 1 | 230 | 9.09 | -2.56 |
| 2 | 230 | 6.67 | 0.34 |
| 3 | 360 | 1.03 | -1.85 |
| 4 | 200 | 6.44 | 0.18 |
| 5 | 840 | 0.90 | -1.92 |
| 6 | 640 | 3.87 | -1.48 |
| 7 | 400 | 2.63 | -1.81 |
| 8 | 380 | 9.48 | -1.54 |
| 9 | 270 | 7.78 | -0.13 |
| 10 | 340 | 1.33 | -1.57 |
| 11 | 610 | 1.80 | -1.60 |
| 12 | 220 | 7.60 | -0.86 |
| 13 | 290 | 4.41 | -1.16 |
| 14 | 160 | 6.88 | -0.11 |
| 15 | 200 | 2.27 | -1.76 |
| 16 | 200 | 2.74 | -1.58 |
| 17 | 200 | 3.94 | -1.43 |
| 18 | 830 | 2.51 | -1.67 |
| 19 | 90 | 4.22 | 0.31 |
| 20 | 130 | 3.72 | -0.62 |
| 21 | 130 | 7.93 | -2.48 |
| 22 | 130 | 6.86 | -0.06 |
| 23 | 140 | 5.91 | -0.46 |
| 24 | 90 | 5.40 | 0.32 |
| 25 | 620 | 2.93 | -1.78 |
| 26 | 370 | 2.80 | -1.17 |
| 27 | 290 | 3.53 | -1.91 |
| 28 | 220 | 7.15 | -2.40 |
| 29 | 190 | 4.29 | 0.12 |
| 30 | 580 | 8.76 | -0.71 |
| 31 | 730 | 9.67 | -2.93 |
| 32 | 730 | 2.41 | -1.64 |
| 33 | 1480 | 1.62 | -0.62 |
| 34 | 800 | 4.15 | -0.24 |
| 35 | 1960 | 3.92 | -1.16 |
| 36 | 1490 | 2.18 | -0.45 |
| 37 | 760 | 2.73 | -1.54 |
| 38 | 610 | 9.10 | -1.30 |
| 39 | 680 | 5.28 | -0.78 |
| 40 | 140 | 6.48 | -0.63 |
| 41 | 140 | 7.53 | -2.73 |
| 42 | 140 | 5.21 | 0.27 |
| 43 | 150 | 0.24 | -1.82 |
| 44 | 100 | 7.35 | -0.26 |
| 45 | 830 | 2.70 | -1.20 |
| 46 | 640 | 2.86 | -1.85 |
| 47 | 390 | -0.24 | -1.98 |
| 48 | 390 | 8.06 | -0.33 |
| 49 | 300 | 7.89 | 0.38 |
| 50 | 230 | 13.81 | -0.73 |
| 51 | 350 | 12.64 | -2.68 |
| 52 | 180 | 10.19 | -0.55 |
| 53 | 330 | 6.71 | -1.93 |
| 54 | 170 | 9.11 | -0.71 |
| 55 | 780 | 4.06 | -1.89 |
| 56 | 620 | 5.68 | -1.13 |
| 57 | 390 | 8.44 | -2.75 |
| 58 | 390 | 8.56 | -2.64 |
| 59 | 290 | 8.86 | -0.27 |
| 60 | 750 | 5.76 | -1.75 |
| 61 | 2160 | 3.22 | -0.82 |
| 62 | 460 | 12.14 | -1.95 |
| 63 | 540 | 10.57 | -2.69 |
| 64 | 400 | 10.20 | -2.21 |
| 65 | 470 | 6.93 | -2.97 |
| 66 | 670 | 2.71 | -1.61 |
| 67 | 300 | 7.73 | -2.31 |
| 68 | 380 | 18.11 | -1.13 |
| 69 | 210 | 10.55 | -0.93 |
| 70 | 360 | 8.42 | -0.14 |
| 71 | 390 | 7.18 | -2.17 |
| 72 | 620 | 0.50 | -1.17 |
| 73 | 820 | 2.30 | -0.73 |
| 74 | 260 | 4.18 | -0.40 |
| 75 | 270 | 2.91 | -2.02 |
| 76 | 190 | 4.51 | -0.04 |
| 77 | 340 | 2.39 | -1.46 |
| 78 | 660 | 2.04 | -1.90 |
| 79 | 170 | 4.08 | 0.16 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.86). **0 of 106 signals passed** clearly; 14 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Market dispersion | buy high, sell low | 1.6 | 1.1 | +65% |
| Hour sin | sell high, buy low | 1.7 | 1.0 | +58% |
| Hour cos | sell high, buy low | 1.7 | 1.0 | +58% |
| Return 7d | buy high, sell low | 0.4 | 2.0 | +108% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.1 | 1.1 | +55% |
| Ichimoku cloud distance | buy high, sell low | 0.2 | 2.0 | +106% |
| VIX level | buy high, sell low | 0.6 | 1.5 | +63% |
| Halving cycle cos | buy high, sell low | 0.6 | 1.4 | +82% |
| Regression slope 14d | buy high, sell low | 0.3 | 1.6 | +85% |
| Donchian position | buy high, sell low | 0.1 | 1.6 | +84% |
| Distance from 7d mean | buy high, sell low | 0.1 | 1.6 | +87% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.1 | 0.5 | +28% |
| Weekday cos | sell high, buy low | 0.2 | 1.2 | +72% |
| Nasdaq 5d return | sell high, buy low | 1.2 | 0.1 | +6% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.29 luck checks failed on average, 153 beat the null, 0 passed all, their 40 best by practice score made a median +0.8% on the test (55% positive), best val score 0.34; without: 1200 genomes, 7.72 luck checks failed on average, 63 beat the null, 0 passed all, their 40 best by practice score made a median +2.2% on the test (78% positive), best val score -0.13.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +3.1% median on the test, 80 beat the null; without the data +1.1% median on the test, 56 beat the null.
