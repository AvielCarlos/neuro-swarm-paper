# Overnight research leaderboard

History 2020-01-06 to 2026-10-26 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-26 to 2026-12-25** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.33.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.8% | 1.14 | 5.4% |
| Buy & hold, all 50 equal weight | -38.6% | -3.73 | 47.7% |
| Buy & hold, BTC | -38.1% | -3.95 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Recent majors 62 (all) | neural | 2.07 | 2.07 | 2.08 | 0.36 | 10.4% | -0.2% | 0.07 | 6.3% | 72% | 0.01 | 42% |
| 2 | past best | neural | 1.94 | 1.96 | 1.93 | 0.30 | 13.6% | +10.0% | 2.38 | 6.0% | 76% | -0.07 | 48% |
| 3 | Core 1h 4 (crossbred) | neural | 1.79 | 1.81 | 1.77 | 0.23 | 14.2% | -0.1% | 0.08 | 7.4% | 74% | 0.03 | 41% |
| 4 | past best | neural | 1.92 | 2.09 | 1.74 | 0.37 | 13.0% | +8.8% | 2.26 | 6.0% | 72% | -0.04 | 45% |
| 5 | Core 1h twin 9 (crossbred) | neural | 1.89 | 1.89 | 1.88 | 0.27 | 9.4% | -0.3% | -0.01 | 5.6% | 74% | 0.04 | 35% |
| 6 | past best | neural | 2.14 | 2.21 | 2.08 | 0.44 | 9.6% | +2.8% | 0.96 | 5.5% | 78% | 0.01 | 37% |
| 7 | past best | neural | 1.96 | 1.85 | 2.06 | 0.25 | 12.5% | +5.8% | 1.58 | 6.4% | 74% | -0.02 | 44% |
| 8 | past best | neural | 1.87 | 1.92 | 1.83 | 0.28 | 14.1% | +2.7% | 0.71 | 8.1% | 80% | 0.06 | 48% |
| 9 | past best | neural | 1.87 | 1.91 | 1.83 | 0.28 | 13.6% | +7.5% | 1.99 | 6.8% | 80% | 0.01 | 48% |
| 10 | past best | neural | 1.83 | 1.89 | 1.77 | 0.27 | 13.7% | -2.2% | -0.47 | 9.0% | 80% | 0.07 | 47% |
| 11 | Alts 4h 49 (crossbred) | neural | 1.82 | 2.12 | 1.52 | 0.39 | 13.5% | +8.9% | 2.34 | 7.1% | 70% | -0.10 | 46% |
| 12 | 4h swing 22 (chop) | neural | 1.82 | 1.73 | 1.91 | 0.19 | 14.2% | +1.5% | 0.51 | 8.0% | 72% | 0.06 | 47% |
| 13 | past best | neural | 1.91 | 2.21 | 1.61 | 0.44 | 13.6% | +3.8% | 1.07 | 9.0% | 83% | -0.00 | 47% |
| 14 | 4h swing twin 29 (crossbred) | neural | 2.03 | 2.29 | 1.77 | 0.49 | 17.5% | +6.2% | 1.65 | 5.2% | 81% | -0.03 | 46% |
| 15 | No mirror 1h 74 (crossbred) | neural | 1.81 | 2.00 | 1.62 | 0.32 | 11.9% | +2.2% | 0.72 | 6.5% | 78% | 0.00 | 39% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.87, 68% positive. Correlation between validation score and test Sharpe: -0.05 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| VIX level | 1.00 |
| Long/short account ratio | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Funding rate | 1.00 |
| Regression slope 3d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +5.3% return, Sharpe 1.81, max drawdown 5.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.01 | 81% | +13.9% | 4.62 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.68 | 76% | +2.9% | 0.83 |
| 3 | -0.54·[Buying pressure 1h × Return 1d] -2.69·[Skewness 7d] +6.97·[Donchian position] +1.01·[Regression slope 3d × Kaufman efficiency] (every 3d) | 0.42 | 57% | -4.6% | -1.16 |
| 4 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.55 | 72% | +5.2% | 1.47 |
| 5 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.25 | 67% | +9.0% | 2.82 |
| 6 | +3.29·[(Trend 30d (vol-scaled) - Return 7d)] -0.30·[BTC on-chain transactions 7d change] -1.20·[max(VIX level, Binance volume surprise)] +2.23·[max(Buying pressure 1h, Regression slope 14d)] (every 7d) | 1.13 | 70% | +10.4% | 3.98 |
| 7 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.09 | 61% | +13.4% | 4.78 |
| 8 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] (every bar) | 1.36 | 70% | +13.3% | 4.85 |
| 9 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] (every bar) | 1.56 | 70% | +12.2% | 2.96 |
| 10 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.46 | 69% | +9.7% | 3.31 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +1.2% return, Sharpe 0.97, max drawdown 2.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +2.64·Funding carry -2.31·Moving-average trend -1.26·Hour-of-day seasonality -0.60·Cascade fade +0.23·Trend-following (every 7d) | Past best | 0.63 | 56% | -4.0% | -2.25 |
| 2 | +4.44·Grid +3.82·Trend-following -3.48·Moving-average trend +2.72·Breakout +1.60·Cascade fade (every 7d) | Bot styles | 0.94 | 67% | +2.5% | 0.78 |
| 3 | +4.93·Funding carry -4.31·Hour-of-day seasonality +4.05·Grid -2.91·Moving-average trend +2.27·Breakout (every 7d) | Past best | 0.63 | 57% | -3.7% | -1.74 |
| 4 | +0.96·Funding carry +0.15·Momentum rotation (every 3d) | No mirror 1h | 0.90 | 52% | +7.3% | 2.84 |
| 5 | -3.40·Moving-average trend +2.57·Trend-following +2.51·Funding carry +1.95·Momentum rotation +1.53·Cascade fade (every 7d) | Past best | 1.08 | 63% | +2.6% | 1.69 |
| 6 | +4.24·Grid -3.34·Moving-average trend +2.91·Trend-following +2.55·Momentum rotation -1.77·Pairs / relative value (every 7d) | Bot styles | 0.85 | 63% | -1.8% | -0.67 |
| 7 | +10.16·Moving-average trend +7.48·Trend-following +6.27·Breakout +6.07·BTC lead-lag +3.23·RSI reversion (every 3d) | Majors 4h | 0.62 | 44% | +13.0% | 2.29 |
| 8 | +3.94·Hour-of-day seasonality +3.37·Grid +3.15·Trend-following -2.94·Moving-average trend +2.01·Momentum rotation (every 7d) | Bot styles | 0.75 | 57% | +3.0% | 1.45 |
| 9 | +2.67·Hour-of-day seasonality +2.50·Funding carry -1.28·BTC lead-lag +0.90·Cascade fade -0.75·RSI reversion (every 7d) | Recent alts | 0.74 | 61% | +1.5% | 0.67 |
| 10 | -2.62·Moving-average trend +1.73·Trend-following -1.27·Mean reversion +1.27·Breakout -1.24·Pairs / relative value (every 7d) | Bot styles | 0.76 | 57% | +8.8% | 2.74 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +3.3% | +3.0% | +0.1% | +3.7% |
| Core 1h twin (all 1h) | -1.6% | -2.3% | -4.0% | -1.2% |
| Core 1h triplet (all 1h) | +2.5% | +2.2% | -0.5% | +2.9% |
| Bot styles (all 1h) | -2.7% | -2.7% | -0.9% | -3.1% |
| 4h swing (all 4h) | +4.4% | +4.4% | +3.0% | +4.8% |
| 4h swing twin (all 4h) | +5.9% | +5.9% | +2.0% | +6.5% |
| Majors 1h (majors 1h) | +2.9% | +3.6% | +1.8% | +2.9% |
| Majors 4h (majors 4h) | +0.2% | +0.2% | -0.9% | +0.3% |
| Alts 1h (alts 1h) | +3.3% | +3.0% | +2.9% | +3.8% |
| Alts 4h (alts 4h) | +11.8% | +11.8% | +9.3% | +12.4% |
| Recent year 1h (all 1h recent) | -1.1% | -0.9% | -2.5% | -0.9% |
| Recent year 4h (all 4h recent) | +2.2% | +2.2% | +5.0% | +1.8% |
| Recent majors (majors 1h recent) | +4.4% | +4.7% | +5.4% | +4.3% |
| Recent alts (alts 1h recent) | +1.8% | +2.8% | -2.4% | +2.6% |
| No mirror 1h (all 1h) | +4.6% | +5.5% | +6.3% | +4.4% |
| No mirror 4h (all 4h) | +0.3% | +0.3% | +3.0% | +0.1% |

Species teams on the test window: neural +3.8%; formula +5.3%; style +1.2%.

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
| Stablecoin supply 7d change | high | 33 | +0.31% | 0.65x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1601 |
| val drawdown | big losses in practice | 1970 |
| exposure | barely trading | 245 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 1049 |
| months won | one lucky month carrying the rest | 1823 |
| up and down markets | only winning in one market direction | 1179 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2168 |
| both coin groups | edge on only a few coins | 1141 |
| early and late | edge in only one stretch of time | 1530 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3135 |
| beats null | scores luck alone reaches on scrambled history | 2089 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.84 (Sharpe 0.14); Core 1h triplet reached val score -2.01 (Sharpe 0.24); 4h swing twin reached val score -2.43 (Sharpe 0.00); Majors 1h reached val score -2.74 (Sharpe -0.64). **The bar for real genomes: val score above -1.84.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.96 | 3.53 | 2.03 |
| formula | 2.59 | 1.99 | 1.43 |
| style | 2.67 | 1.52 | 0.38 |

## What works with what (ledger after 60 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Last 15 min push + News: Lawsuits & fraud (-0.00); Coin news tone 7d + Volatility regime (-0.00); Margin longs vs shorts 7d change + Return 12h (-0.00); Weekday sin + XS rank 30d return (-0.00).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1418.71); 10y yield 5d change + US dollar 5d change (-287.53); DeFi TVL 7d change + Fear & Greed level (-259.88); 10y yield 5d change + Return 4h (-259.57); Buying pressure 1h + Nasdaq 5d return (-248.52); 10y yield 5d change + Return 1d (-232.32).

**Placebo check:** moon-phase inputs rank 8 and 70 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Variance ratio (Hurst proxy), Kurtosis 7d, ADX trend strength, BTC 1d move, Ichimoku tenkan-kijun, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 220 | 8.69 | -0.34 |
| 1 | 230 | 8.97 | -3.20 |
| 2 | 220 | 7.28 | -0.14 |
| 3 | 360 | 1.68 | -1.84 |
| 4 | 190 | 7.09 | 0.21 |
| 5 | 650 | 2.94 | -1.68 |
| 6 | 150 | 3.75 | -1.30 |
| 7 | 140 | 2.75 | -1.92 |
| 8 | 140 | 2.62 | -0.48 |
| 9 | 90 | 6.35 | 0.15 |
| 10 | 150 | 2.33 | -1.52 |
| 11 | 620 | 1.59 | -1.77 |
| 12 | 140 | 5.20 | -0.49 |
| 13 | 140 | 2.67 | -2.01 |
| 14 | 90 | 3.69 | -0.17 |
| 15 | 200 | 4.98 | -1.48 |
| 16 | 200 | 4.19 | -1.12 |
| 17 | 200 | 2.92 | -1.25 |
| 18 | 840 | 4.55 | -1.00 |
| 19 | 90 | 3.68 | -0.08 |
| 20 | 130 | 7.34 | -0.63 |
| 21 | 130 | 8.22 | -2.72 |
| 22 | 130 | 6.93 | 0.07 |
| 23 | 140 | 4.92 | -1.67 |
| 24 | 90 | 5.17 | -0.01 |
| 25 | 510 | 3.27 | -1.35 |
| 26 | 270 | 4.12 | -1.73 |
| 27 | 240 | 2.34 | -2.03 |
| 28 | 150 | 5.49 | -2.51 |
| 29 | 140 | 4.09 | 0.06 |
| 30 | 620 | 9.44 | -0.71 |
| 31 | 790 | 8.94 | -2.49 |
| 32 | 780 | 5.83 | -2.10 |
| 33 | 1580 | 3.30 | -0.32 |
| 34 | 930 | 5.58 | -0.43 |
| 35 | 2460 | 4.27 | -1.45 |
| 36 | 2270 | 0.02 | -0.56 |
| 37 | 940 | 4.44 | -1.87 |
| 38 | 920 | 6.24 | -0.90 |
| 39 | 1090 | 4.18 | -0.67 |
| 40 | 210 | 8.55 | -0.79 |
| 41 | 280 | 7.55 | -2.97 |
| 42 | 210 | 7.03 | 0.01 |
| 43 | 330 | 4.42 | -1.32 |
| 44 | 220 | 5.35 | -0.16 |
| 45 | 590 | 4.65 | -1.72 |
| 46 | 310 | 1.31 | -1.38 |
| 47 | 280 | 5.41 | -1.89 |
| 48 | 190 | 3.75 | -0.22 |
| 49 | 160 | 6.68 | -0.03 |
| 50 | 170 | 15.34 | -0.98 |
| 51 | 140 | 9.95 | -3.46 |
| 52 | 120 | 9.94 | -0.60 |
| 53 | 130 | 6.27 | -1.71 |
| 54 | 90 | 8.59 | -0.37 |
| 55 | 680 | 4.51 | -1.63 |
| 56 | 400 | 6.99 | -2.00 |
| 57 | 300 | 7.09 | -2.76 |
| 58 | 220 | 7.32 | -1.84 |
| 59 | 240 | 7.75 | -2.84 |
| 60 | 2100 | 6.49 | -1.43 |
| 61 | 2660 | 3.60 | -1.44 |
| 62 | 840 | 9.53 | -0.92 |
| 63 | 1130 | 14.82 | -3.30 |
| 64 | 920 | 10.67 | -1.58 |
| 65 | 470 | 7.06 | -1.04 |
| 66 | 670 | 4.12 | -1.40 |
| 67 | 300 | 8.52 | -2.39 |
| 68 | 370 | 16.92 | -1.28 |
| 69 | 210 | 8.41 | -0.35 |
| 70 | 250 | 9.43 | -0.21 |
| 71 | 270 | 7.35 | -3.58 |
| 72 | 410 | 0.82 | -1.16 |
| 73 | 640 | 2.32 | -1.90 |
| 74 | 190 | 4.67 | 0.03 |
| 75 | 300 | 3.54 | -2.29 |
| 76 | 230 | 6.05 | -0.01 |
| 77 | 390 | 2.78 | -1.83 |
| 78 | 720 | 2.48 | -2.05 |
| 79 | 160 | 3.67 | -0.06 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.49). **0 of 106 signals passed** clearly; 16 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Market dispersion | buy high, sell low | 2.1 | 0.9 | +58% |
| Hour sin | sell high, buy low | 1.9 | 0.7 | +42% |
| Hour cos | buy high, sell low | 1.9 | 0.7 | +42% |
| Halving cycle cos | buy high, sell low | 0.6 | 1.5 | +96% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.2 | 0.8 | +46% |
| Implied minus realised vol | sell high, buy low | 1.6 | 0.4 | +10% |
| Return 7d | buy high, sell low | 0.4 | 1.5 | +82% |
| VIX level | buy high, sell low | 0.6 | 1.0 | +46% |
| Regression slope 14d | buy high, sell low | 0.2 | 1.4 | +79% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.3 | 0.3 | +16% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 1.5 | +83% |
| Weekday cos | sell high, buy low | 0.2 | 1.3 | +84% |
| Wikipedia crypto attention | buy high, sell low | 0.2 | 1.2 | +73% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 1.2 | 0.0 | +1% |
| Distance from 7d mean | buy high, sell low | 0.3 | 0.8 | +47% |
| Elliott phase cos | buy high, sell low | 0.3 | 0.8 | +19% |
| Donchian position | buy high, sell low | 0.1 | 0.9 | +47% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.88 luck checks failed on average, 215 beat the null, 0 passed all, their 40 best by practice score made a median +1.4% on the test (60% positive), best val score -0.21; without: 1200 genomes, 7.37 luck checks failed on average, 270 beat the null, 0 passed all, their 40 best by practice score made a median -1.3% on the test (45% positive), best val score 0.23.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +1.1% median on the test, 184 beat the null; without the data +0.4% median on the test, 166 beat the null.
