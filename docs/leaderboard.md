# Overnight research leaderboard

History 2020-01-05 to 2026-10-25 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-25 to 2026-12-24** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.54.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -9.2% | -2.74 | 15.0% |
| Buy & hold, all 50 equal weight | -38.6% | -3.72 | 47.7% |
| Buy & hold, BTC | -38.3% | -4.00 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.01 | 2.44 | 1.59 | 0.58 | 10.6% | -4.0% | -0.82 | 11.5% | 76% | 0.14 | 45% |
| 2 | past best | neural | 1.89 | 1.83 | 1.95 | 0.24 | 12.1% | -9.8% | -2.32 | 16.4% | 74% | 0.24 | 47% |
| 3 | past best | neural | 1.88 | 2.26 | 1.50 | 0.47 | 11.7% | -3.7% | -0.96 | 8.4% | 72% | 0.07 | 47% |
| 4 | past best | neural | 2.09 | 2.24 | 1.94 | 0.46 | 11.9% | +0.8% | 0.33 | 6.3% | 81% | 0.02 | 49% |
| 5 | past best | neural | 2.19 | 2.57 | 1.81 | 0.65 | 16.0% | +11.1% | 2.70 | 5.1% | 83% | -0.05 | 48% |
| 6 | Bot styles 19 (crossbred) | neural | 2.14 | 2.87 | 1.41 | 0.80 | 12.6% | +13.1% | 3.34 | 6.6% | 81% | -0.03 | 46% |
| 7 | 4h swing 22 (chop) | neural | 2.37 | 2.60 | 2.14 | 0.67 | 13.4% | +1.5% | 0.48 | 8.0% | 80% | 0.14 | 48% |
| 8 | past best | neural | 1.83 | 1.68 | 1.97 | 0.17 | 13.5% | -9.3% | -2.44 | 15.8% | 69% | 0.18 | 46% |
| 9 | past best | neural | 2.28 | 2.74 | 1.82 | 0.74 | 10.7% | -3.2% | -0.74 | 10.4% | 76% | 0.11 | 45% |
| 10 | past best | neural | 1.71 | 1.83 | 1.60 | 0.24 | 13.2% | +1.3% | 0.45 | 7.0% | 76% | 0.02 | 47% |
| 11 | past best | neural | 1.96 | 2.57 | 1.35 | 0.65 | 8.6% | +0.6% | 0.29 | 6.8% | 69% | 0.09 | 36% |
| 12 | past best | neural | 1.81 | 1.82 | 1.79 | 0.23 | 17.0% | +12.4% | 3.08 | 5.8% | 74% | -0.02 | 48% |
| 13 | past best | neural | 2.02 | 2.29 | 1.75 | 0.49 | 17.5% | +2.3% | 0.71 | 9.9% | 72% | 0.06 | 48% |
| 14 | past best | neural | 1.77 | 1.99 | 1.55 | 0.31 | 13.4% | +4.0% | 1.07 | 7.0% | 78% | 0.04 | 48% |
| 15 | past best | neural | 1.86 | 2.15 | 1.57 | 0.41 | 10.7% | +3.3% | 0.94 | 8.7% | 74% | 0.12 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.28, 55% positive. Correlation between validation score and test Sharpe: 0.02 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Funding carry vs market | 1.00 |
| 10y yield 5d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Long/short account ratio | 1.00 |
| Wikipedia crypto attention | 1.00 |
| XS rank 1d return | 1.00 |
| Regression slope 3d | 1.00 |
| Coin news tone 7d | 1.00 |
| Daily pivot distance | 1.00 |
| Distance from 7d mean | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.9% return, Sharpe 2.25, max drawdown 4.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.44 | 83% | +13.2% | 4.40 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.87 | 80% | +2.0% | 0.60 |
| 3 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.59 | 70% | +8.8% | 3.01 |
| 4 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.64 | 67% | +4.2% | 1.19 |
| 5 | -0.65·[Halving cycle cos × Weekday sin] -0.76·[(BTC implied vol (DVOL) - MACD hist)] +13.26·[(Fear & Greed level - Fear & Greed 7d change)] +0.38·[S&P 500 5d return × Long/short account ratio] (every bar) | 1.52 | 67% | +11.1% | 2.34 |
| 6 | +1.02·[Moon phase cos (placebo) × Weekday cos] +11.98·[(Fear & Greed level - Fear & Greed 7d change)] +0.14·[min(News tone shift (24h vs 7d), VIX 5d change)] (every bar) | 1.59 | 67% | +12.6% | 2.79 |
| 7 | +1.75·[Buying pressure 4h] +4.08·[(Last 15 min push - Coin news mentions 7d)] +7.64·[Bollinger %B] -0.64·[Return 1d × ADX trend strength] (every 7d) | 0.82 | 63% | +5.7% | 2.43 |
| 8 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.44 | 65% | +8.2% | 2.59 |
| 9 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] (every bar) | 1.70 | 69% | +9.9% | 2.37 |
| 10 | -0.88·[Halving cycle cos × DI+ minus DI-] -0.26·[max(Permutation entropy 2d, Daily pivot distance)] +20.58·[(Fear & Greed level - Fear & Greed 7d change)] -1.69·[max(Volatility regime, Kaufman efficiency)] (every bar) | 1.51 | 67% | +11.2% | 3.59 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +2.5% return, Sharpe 1.83, max drawdown 1.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -21.78·Moving-average trend -18.00·Grid -15.37·BTC lead-lag +13.62·Momentum rotation -10.39·Short-term reversal (every 7d) | Majors 4h | 0.94 | 54% | +1.7% | 1.13 |
| 2 | -21.78·Moving-average trend -18.00·Grid -15.48·BTC lead-lag +13.63·Momentum rotation -10.50·Short-term reversal (every 7d) | Majors 4h | 0.96 | 54% | +1.6% | 1.10 |
| 3 | +14.98·RSI reversion +10.24·Pairs / relative value -9.26·Moving-average trend -9.04·Grid +6.94·Breakout (every 7d) | 4h swing twin | 0.96 | 61% | +2.4% | 0.95 |
| 4 | +9.30·Breakout -8.83·Grid +6.84·Funding carry +6.55·RSI reversion -6.53·Moving-average trend (every 7d) | Past best | 0.84 | 56% | +1.4% | 1.35 |
| 5 | -23.59·Grid -22.13·Moving-average trend -15.34·BTC lead-lag +13.63·Momentum rotation -11.01·Cascade fade (every 7d) | Majors 4h | 0.94 | 56% | +3.8% | 2.29 |
| 6 | -20.45·Moving-average trend -18.93·Grid -13.15·BTC lead-lag +10.51·Breakout +10.40·Momentum rotation (every 7d) | Past best | 0.92 | 54% | +7.5% | 2.77 |
| 7 | -18.23·Grid +13.98·Momentum rotation -13.74·Moving-average trend -12.81·BTC lead-lag -10.67·Cascade fade (every 7d) | Past best | 0.49 | 52% | +4.1% | 2.09 |
| 8 | +15.11·RSI reversion +10.15·Pairs / relative value +10.11·Trend-following -9.78·Moving-average trend +8.74·Momentum rotation (every 7d) | 4h swing twin | 1.22 | 56% | +10.5% | 2.30 |
| 9 | -18.89·Grid +15.54·RSI reversion +10.58·Pairs / relative value -9.66·Moving-average trend +7.07·Trend-following (every 7d) | 4h swing twin | 1.06 | 57% | +13.0% | 3.24 |
| 10 | -16.89·Grid +15.53·RSI reversion +6.09·Breakout -4.24·BTC lead-lag +4.15·Funding carry (every 7d) | Alts 4h | 0.33 | 59% | +9.2% | 2.50 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +2.7% | +2.3% | +0.9% | +3.4% |
| Core 1h twin (all 1h) | +7.0% | +7.7% | +4.2% | +7.5% |
| Core 1h triplet (all 1h) | +1.6% | +2.3% | -0.2% | +1.9% |
| Bot styles (all 1h) | +4.1% | +6.0% | +1.8% | +4.8% |
| 4h swing (all 4h) | +0.7% | +0.7% | -1.2% | +1.3% |
| 4h swing twin (all 4h) | +11.4% | +11.4% | +11.5% | +11.1% |
| Majors 1h (majors 1h) | +6.3% | +6.8% | +5.3% | +6.2% |
| Majors 4h (majors 4h) | +8.7% | +8.7% | +2.7% | +9.6% |
| Alts 1h (alts 1h) | -1.0% | -0.4% | -4.1% | -0.6% |
| Alts 4h (alts 4h) | -2.3% | -2.3% | -5.5% | -1.8% |
| Recent year 1h (all 1h recent) | -3.3% | -2.9% | -4.1% | -3.1% |
| Recent year 4h (all 4h recent) | -9.9% | -9.9% | -11.3% | -9.6% |
| Recent majors (majors 1h recent) | +8.3% | +9.0% | +3.1% | +9.3% |
| Recent alts (alts 1h recent) | +0.7% | +1.0% | -1.3% | +1.0% |
| No mirror 1h (all 1h) | +11.2% | +11.5% | +11.7% | +11.5% |
| No mirror 4h (all 4h) | +0.1% | +0.1% | -6.6% | +0.9% |

Species teams on the test window: neural -9.2%; formula +7.9%; style +2.5%.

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
| val Sharpe | weak practice score | 1786 |
| val drawdown | big losses in practice | 2224 |
| exposure | barely trading | 181 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 912 |
| months won | one lucky month carrying the rest | 2077 |
| up and down markets | only winning in one market direction | 1404 |
| deflated Sharpe | best-of-many-tries luck | 3177 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2357 |
| both coin groups | edge on only a few coins | 1328 |
| early and late | edge in only one stretch of time | 1788 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3138 |
| beats null | scores luck alone reaches on scrambled history | 2447 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.75 (Sharpe 0.53); Core 1h triplet reached val score -2.28 (Sharpe -0.33); 4h swing twin reached val score -1.82 (Sharpe -0.23); Majors 1h reached val score -1.72 (Sharpe 0.56). **The bar for real genomes: val score above -1.72.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.78 | 4.23 | 2.84 |
| formula | 3.59 | 1.77 | 1.56 |
| style | 2.71 | 1.46 | 0.17 |

## What works with what (ledger after 51 batch(es), older votes fade)

Worked best together: Lag gap vs BTC 4h + XS rank 30d return (+0.00); Buying pressure 1h + Elliott phase sin (-0.00); Coin news tone 7d + XS rank 1d return (-0.00); Kurtosis 7d + News: Hacks & exploits (-0.00); Same-hour seasonality 60d + Variance ratio (Hurst proxy) (-0.00); Elliott leg vs prior same-dir + Hacker News crypto attention (-0.00).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1824.93); 10y yield 5d change + US dollar 5d change (-1013.55); Fear & Greed level + S&P 500 20d return (-942.67); 10y yield 5d change + Fear & Greed level (-752.77); Fear & Greed level + Nasdaq 5d return (-731.20); 10y yield 5d change + Wikipedia crypto attention (-711.66).

**Placebo check:** moon-phase inputs rank 4 and 66 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: News: Fed & macro, Variance ratio (Hurst proxy), ADX trend strength, BTC 1d move, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 140 | 5.59 | -1.50 |
| 1 | 240 | 8.40 | -2.75 |
| 2 | 160 | 6.92 | -0.39 |
| 3 | 300 | 2.37 | -1.76 |
| 4 | 150 | 7.05 | -0.21 |
| 5 | 620 | 2.09 | -1.04 |
| 6 | 150 | 2.64 | -2.38 |
| 7 | 140 | 5.83 | -2.06 |
| 8 | 140 | 6.64 | -1.98 |
| 9 | 90 | 3.61 | -0.25 |
| 10 | 390 | 0.36 | -1.82 |
| 11 | 690 | 1.04 | -1.41 |
| 12 | 210 | 5.83 | -2.05 |
| 13 | 310 | 2.60 | -2.36 |
| 14 | 160 | 6.62 | -0.28 |
| 15 | 200 | 1.65 | -1.70 |
| 16 | 200 | 3.05 | -1.81 |
| 17 | 200 | 4.31 | -2.44 |
| 18 | 830 | 2.12 | -1.79 |
| 19 | 90 | 4.10 | 0.05 |
| 20 | 150 | 4.88 | -1.49 |
| 21 | 250 | 7.42 | -3.31 |
| 22 | 170 | 5.67 | 0.05 |
| 23 | 310 | 2.68 | -2.03 |
| 24 | 170 | 5.49 | -0.71 |
| 25 | 640 | 5.11 | -1.19 |
| 26 | 410 | 2.44 | -1.22 |
| 27 | 270 | 3.92 | -1.96 |
| 28 | 270 | 3.87 | -1.84 |
| 29 | 190 | 2.88 | -0.58 |
| 30 | 420 | 6.88 | -1.69 |
| 31 | 430 | 7.43 | -2.90 |
| 32 | 430 | 5.46 | -1.63 |
| 33 | 650 | 1.82 | -0.96 |
| 34 | 430 | 2.28 | -0.50 |
| 35 | 3000 | 3.87 | -0.73 |
| 36 | 2800 | 4.75 | -0.30 |
| 37 | 1060 | 6.43 | -1.18 |
| 38 | 1080 | 8.68 | -2.13 |
| 39 | 1390 | 5.93 | -0.98 |
| 40 | 170 | 5.89 | -1.97 |
| 41 | 270 | 7.43 | -2.09 |
| 42 | 160 | 5.75 | -0.16 |
| 43 | 320 | 2.66 | -2.09 |
| 44 | 150 | 5.38 | -0.02 |
| 45 | 710 | 2.68 | -1.76 |
| 46 | 460 | 1.34 | -1.59 |
| 47 | 290 | 4.11 | -1.53 |
| 48 | 280 | 6.30 | -1.41 |
| 49 | 210 | 1.67 | -0.47 |
| 50 | 170 | 12.14 | -0.78 |
| 51 | 170 | 11.35 | -3.96 |
| 52 | 120 | 9.46 | -0.35 |
| 53 | 130 | 6.98 | -3.15 |
| 54 | 90 | 8.07 | -1.22 |
| 55 | 660 | 5.05 | -2.59 |
| 56 | 380 | 5.75 | -2.77 |
| 57 | 300 | 7.29 | -1.97 |
| 58 | 200 | 8.75 | -2.37 |
| 59 | 240 | 7.82 | -2.85 |
| 60 | 1920 | 6.20 | -1.80 |
| 61 | 2490 | 7.09 | -2.52 |
| 62 | 850 | 9.08 | -1.58 |
| 63 | 1130 | 11.55 | -2.88 |
| 64 | 960 | 12.52 | -1.80 |
| 65 | 470 | 7.38 | -3.00 |
| 66 | 680 | 5.25 | -2.26 |
| 67 | 290 | 7.55 | -1.90 |
| 68 | 380 | 16.83 | -1.25 |
| 69 | 220 | 8.19 | -3.30 |
| 70 | 250 | 6.02 | -3.05 |
| 71 | 270 | 5.90 | -3.64 |
| 72 | 400 | 2.38 | -1.85 |
| 73 | 640 | 1.81 | -1.90 |
| 74 | 190 | 3.57 | -0.50 |
| 75 | 300 | 3.72 | -2.20 |
| 76 | 210 | 4.81 | -0.55 |
| 77 | 380 | 1.99 | -2.40 |
| 78 | 700 | 1.50 | -1.96 |
| 79 | 160 | 4.27 | -0.51 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.65). **0 of 106 signals passed** clearly; 10 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Market dispersion | buy high, sell low | 1.3 | 1.2 | +76% |
| Hour sin | sell high, buy low | 1.3 | 1.2 | +71% |
| Hour cos | sell high, buy low | 1.3 | 1.2 | +71% |
| Halving cycle cos | buy high, sell low | 0.7 | 1.5 | +92% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.0 | 0.8 | +44% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 1.0 | +56% |
| VIX level | buy high, sell low | 0.3 | 1.4 | +59% |
| Regression slope 14d | buy high, sell low | 0.2 | 1.4 | +74% |
| Elliott phase cos | buy high, sell low | 0.2 | 1.1 | +28% |
| Wikipedia crypto attention | buy high, sell low | 0.1 | 1.0 | +63% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.65 luck checks failed on average, 207 beat the null, 0 passed all, their 40 best by practice score made a median -5.1% on the test (30% positive), best val score 0.05; without: 1200 genomes, 8.65 luck checks failed on average, 23 beat the null, 0 passed all, their 40 best by practice score made a median +2.7% on the test (65% positive), best val score -0.78.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -1.4% median on the test, 135 beat the null; without the data -0.2% median on the test, 173 beat the null.
