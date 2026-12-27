# Overnight research leaderboard

History 2020-01-07 to 2026-10-27 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-27 to 2026-12-26** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.19.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.5% | 2.91 | 4.5% |
| Buy & hold, all 50 equal weight | -39.9% | -3.91 | 47.7% |
| Buy & hold, BTC | -39.1% | -4.08 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 1.98 | 1.92 | 2.03 | 0.28 | 9.3% | +7.8% | 2.77 | 3.9% | 69% | -0.03 | 35% |
| 2 | past best | neural | 1.91 | 1.94 | 1.89 | 0.29 | 12.0% | +0.1% | 0.15 | 10.1% | 76% | 0.10 | 44% |
| 3 | past best | neural | 1.83 | 1.95 | 1.71 | 0.29 | 11.4% | +4.4% | 1.33 | 5.3% | 70% | 0.04 | 41% |
| 4 | past best | neural | 1.99 | 1.80 | 2.18 | 0.22 | 16.0% | +16.5% | 4.11 | 5.7% | 78% | -0.07 | 44% |
| 5 | Core 1h 4 (crossbred) | neural | 1.93 | 2.18 | 1.68 | 0.43 | 19.5% | +18.3% | 4.48 | 5.5% | 72% | -0.04 | 45% |
| 6 | past best | neural | 1.76 | 2.06 | 1.46 | 0.35 | 10.5% | +12.8% | 3.63 | 5.0% | 65% | -0.06 | 41% |
| 7 | past best | neural | 1.54 | 1.74 | 1.35 | 0.20 | 12.2% | +6.5% | 1.87 | 5.1% | 70% | 0.03 | 46% |
| 8 | No mirror 4h 79 (crossbred) | neural | 2.15 | 2.26 | 2.04 | 0.47 | 7.0% | +4.9% | 1.99 | 4.3% | 70% | 0.01 | 31% |
| 9 | Alts 1h 40 (bull) | neural | 1.94 | 1.79 | 2.09 | 0.22 | 13.9% | -2.0% | -0.41 | 9.6% | 76% | 0.18 | 46% |
| 10 | past best | neural | 1.84 | 1.92 | 1.77 | 0.28 | 12.2% | +1.7% | 0.76 | 4.6% | 67% | -0.00 | 38% |
| 11 | 4h swing 24 (crossbred) | neural | 1.98 | 1.80 | 2.16 | 0.22 | 11.9% | +3.5% | 1.11 | 10.4% | 76% | 0.02 | 40% |
| 12 | past best | neural | 1.71 | 1.70 | 1.72 | 0.18 | 14.7% | +0.2% | 0.18 | 9.2% | 69% | -0.03 | 48% |
| 13 | past best | neural | 1.74 | 1.60 | 1.89 | 0.14 | 19.5% | +18.3% | 4.47 | 4.4% | 67% | -0.09 | 46% |
| 14 | past best | neural | 1.74 | 1.88 | 1.59 | 0.26 | 17.1% | +16.9% | 4.00 | 4.8% | 72% | -0.04 | 48% |
| 15 | past best | neural | 1.56 | 1.42 | 1.71 | 0.09 | 11.0% | +4.3% | 1.41 | 6.3% | 67% | 0.01 | 39% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.94, 61% positive. Correlation between validation score and test Sharpe: -0.02 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Distance from 7d mean | 1.00 |
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| S&P 500 5d return | 1.00 |
| VIX level | 1.00 |
| Long/short account ratio | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding rate | 1.00 |
| Volatility regime | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.3% return, Sharpe 0.20, max drawdown 5.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.87·[min(Fear & Greed level, S&P 500 5d return)] +1.33·[min(Variance ratio (Hurst proxy), News: Lawsuits & fraud)] +1.64·[Coinbase premium shift] -1.25·[(Return 4h - Quarter-hour buying pressure 4h)] (every 7d) | 1.18 | 61% | +0.8% | 0.34 |
| 2 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.11 | 50% | +13.7% | 4.81 |
| 3 | +2.96·[Open interest 1d change × Quarter-hour buying pressure 4h] +1.09·[max(Regression projection 3d->1d, Stablecoin supply 7d change)] +1.59·[Buying pressure 24h] +1.36·[Coinbase premium shift] (every 7d) | 0.75 | 61% | -14.3% | -3.58 |
| 4 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.48 | 72% | +3.0% | 0.84 |
| 5 | -10.18·[(Return 1h - Regression slope 14d)] +3.23·[Coin news tone 7d × Variance ratio (Hurst proxy)] -1.85·[min(Return 4h, XS rank 1d return)] -6.49·[Return 4h] (every 7d) | 0.65 | 50% | -1.9% | -0.63 |
| 6 | -1.50·[(Return 4h - OBV trend)] +0.05·[min(Market dispersion, Return 3d)] -0.10·[Volume surprise × Return 1h] -9.83·[Return 12h when Halving cycle sin > 0] (every 7d) | 1.32 | 67% | -7.4% | -1.37 |
| 7 | +2.23·[News: ETF & institutional when Elliott leg extension > 0] +13.59·[(Regression projection 3d->1d - Return 1h)] -9.80·[(Return 1h - Elliott phase cos)] -3.46·[(Funding rate - Fear & Greed level)] (every 7d) | 0.45 | 56% | -3.7% | -0.89 |
| 8 | -1.53·[max(BTC implied vol (DVOL), Donchian position)] +10.03·[(Regression projection 3d->1d - Return 1h)] -9.39·[min(Return 4h, Return 4h)] -0.95·[Kurtosis 7d × Ichimoku tenkan-kijun] (every 7d) | 0.47 | 65% | -0.7% | -0.03 |
| 9 | -8.98·[Volume surprise × Correlation to BTC 7d] +0.79·[(Margin longs vs shorts 7d change - Return 7d)] -5.93·[Elliott phase cos × Coin news mentions 7d] -7.90·[(Return 4h - Regression slope 3d)] (every 7d) | 0.72 | 57% | -1.4% | -0.43 |
| 10 | -3.02·[min(News: Regulation, MACD hist)] +13.50·[(Regression slope 14d - Return 4h)] -9.41·[max(Return 4h, Return 1h)] +2.04·[max(Correlation to BTC 7d, Regression slope 3d)] (every 7d) | 0.94 | 54% | +2.4% | 0.73 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -6.7% return, Sharpe -2.67, max drawdown 10.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +8.76·Funding carry -5.08·Short-term reversal +3.92·Pairs / relative value +3.19·Mean reversion -2.27·Moving-average trend (every 3d) | Past best | 0.90 | 61% | -9.8% | -3.25 |
| 2 | +6.35·Funding carry -5.16·Short-term reversal +3.78·Mean reversion +3.52·Pairs / relative value -2.45·Moving-average trend (every 3d) | Past best | 0.98 | 57% | -2.3% | -1.18 |
| 3 | +6.38·Mean reversion +6.17·Funding carry -5.17·Grid -4.84·Short-term reversal -4.68·RSI reversion (every 3d) | Past best | 0.78 | 54% | -6.1% | -2.75 |
| 4 | +6.86·Funding carry -6.83·Grid +6.65·Mean reversion -6.21·RSI reversion -5.29·Short-term reversal (every 3d) | Past best | 0.86 | 54% | -10.4% | -3.27 |
| 5 | +7.12·Mean reversion +6.17·Funding carry -6.16·Short-term reversal +5.03·Pairs / relative value -4.11·RSI reversion (every 3d) | Past best | 0.92 | 61% | -5.0% | -1.97 |
| 6 | +7.12·Mean reversion +5.90·Funding carry -5.80·Short-term reversal -5.54·Grid -4.89·Moving-average trend (every 3d) | Past best | 0.58 | 57% | -9.4% | -2.88 |
| 7 | +17.73·Funding carry +5.66·Short-term reversal -4.07·BTC lead-lag +3.01·Hour-of-day seasonality -2.92·RSI reversion (every 7d) | Alts 4h | 0.67 | 57% | -0.8% | -0.73 |
| 8 | -5.67·Short-term reversal +3.27·Mean reversion +3.03·Hour-of-day seasonality +3.01·Pairs / relative value +2.72·Funding carry (every 3d) | Past best | 0.44 | 61% | -10.4% | -3.79 |
| 9 | +26.30·Funding carry +1.40·Short-term reversal -1.29·Mean reversion -1.19·BTC lead-lag -0.96·DCA (buy the dip) (every 3d) | Past best | 0.52 | 48% | +0.1% | 0.17 |
| 10 | +16.11·Funding carry -6.57·Mean reversion +5.61·Cascade fade +4.92·Short-term reversal -4.49·Pairs / relative value (every 7d) | Past best | 0.80 | 54% | +6.7% | 2.44 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +11.1% | +11.1% | +5.7% | +11.9% |
| Core 1h twin (all 1h) | +16.2% | +16.2% | +10.0% | +17.4% |
| Core 1h triplet (all 1h) | +4.7% | +4.7% | -0.2% | +5.1% |
| Bot styles (all 1h) | +8.0% | +8.0% | +7.8% | +7.9% |
| 4h swing (all 4h) | -0.6% | -0.6% | -2.9% | -0.0% |
| 4h swing twin (all 4h) | +7.5% | +7.5% | +5.8% | +7.7% |
| Majors 1h (majors 1h) | +1.7% | +1.7% | -2.1% | +2.5% |
| Majors 4h (majors 4h) | +6.8% | +6.8% | +4.3% | +7.3% |
| Alts 1h (alts 1h) | -0.3% | -0.3% | -1.4% | -0.0% |
| Alts 4h (alts 4h) | +8.3% | +8.3% | +5.7% | +8.7% |
| Recent year 1h (all 1h recent) | -3.2% | -3.2% | -6.0% | -3.0% |
| Recent year 4h (all 4h recent) | +0.2% | +0.2% | -1.3% | +0.1% |
| Recent majors (majors 1h recent) | -2.6% | -2.6% | -4.3% | -2.6% |
| Recent alts (alts 1h recent) | -0.3% | +0.6% | -0.7% | -0.4% |
| No mirror 1h (all 1h) | +1.6% | +2.4% | -5.0% | +2.6% |
| No mirror 4h (all 4h) | +6.5% | +6.5% | +5.9% | +7.0% |

Species teams on the test window: neural +9.5%; formula +0.3%; style -6.7%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 89 | +0.69% | 1.23x |
| Implied minus realised vol | low | 22 | -0.67% | 1.86x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 35 | -0.42% | 1.19x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| Stablecoin supply 7d change | high | 33 | +0.31% | 0.65x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1433 |
| val drawdown | big losses in practice | 2290 |
| exposure | barely trading | 138 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 532 |
| months won | one lucky month carrying the rest | 1760 |
| up and down markets | only winning in one market direction | 885 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2274 |
| both coin groups | edge on only a few coins | 844 |
| early and late | edge in only one stretch of time | 1165 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3148 |
| beats null | scores luck alone reaches on scrambled history | 2644 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.20 (Sharpe 1.17); Core 1h triplet reached val score -2.18 (Sharpe 0.11); 4h swing twin reached val score -1.75 (Sharpe 0.15); Majors 1h reached val score -1.54 (Sharpe 0.16). **The bar for real genomes: val score above -1.20.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.19 | 3.11 | 2.16 |
| formula | 3.53 | 1.04 | 0.84 |
| style | 2.63 | 0.30 | 0.98 |

## What works with what (ledger after 70 batch(es), older votes fade)

Worked best together: Coin Wikipedia attention + Moon phase sin (placebo) (-0.00); Permutation entropy 2d + Trade size surprise (-0.01); BTC buying pressure 4h + US dollar 5d change (-0.01); Moon phase cos (placebo) + Spot ETF net flows 5d (-0.01); Autocorrelation 3d + Trade size surprise (-0.02); Coin news tone 7d + News: ETF & institutional (-0.02).

Did not work: Regression projection 3d->1d + Return 1h (-906.65); Fear & Greed 7d change + Fear & Greed level (-692.22); DeFi TVL 7d change + Fear & Greed level (-295.28); Lag gap vs BTC 4h + Return 1h (-277.98); Regression slope 14d + Return 4h (-251.16); Regression slope 3d + Return 4h (-247.79).

**Placebo check:** moon-phase inputs rank 6 and 73 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression projection 3d->1d, Ichimoku tenkan-kijun, BTC 1d move, Kurtosis 7d, Relative strength 7d, News: ETF & institutional.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 220 | 4.15 | -0.72 |
| 1 | 230 | 6.85 | -2.73 |
| 2 | 230 | 9.78 | -0.42 |
| 3 | 360 | 4.23 | -1.72 |
| 4 | 190 | 8.51 | -0.11 |
| 5 | 640 | 0.71 | -1.67 |
| 6 | 400 | 1.64 | -1.80 |
| 7 | 260 | 4.58 | -0.92 |
| 8 | 250 | 9.16 | -1.02 |
| 9 | 190 | 8.20 | -0.70 |
| 10 | 410 | 4.66 | -1.71 |
| 11 | 650 | 3.67 | -1.39 |
| 12 | 260 | 8.33 | -0.47 |
| 13 | 270 | 2.31 | -2.20 |
| 14 | 190 | 5.25 | -0.74 |
| 15 | 620 | 4.62 | -1.17 |
| 16 | 620 | 2.89 | -1.18 |
| 17 | 620 | 1.21 | -1.47 |
| 18 | 1140 | 2.71 | -1.33 |
| 19 | 140 | 6.06 | -0.29 |
| 20 | 190 | 8.84 | -1.03 |
| 21 | 250 | 5.70 | -2.91 |
| 22 | 200 | 7.09 | -0.51 |
| 23 | 320 | 6.12 | -1.62 |
| 24 | 180 | 4.74 | -0.23 |
| 25 | 530 | 1.38 | -1.68 |
| 26 | 280 | 0.52 | -1.35 |
| 27 | 250 | 2.94 | -1.58 |
| 28 | 180 | 5.89 | -1.75 |
| 29 | 130 | 5.01 | -0.51 |
| 30 | 830 | 11.05 | -1.55 |
| 31 | 880 | 8.54 | -2.79 |
| 32 | 870 | 6.29 | -1.10 |
| 33 | 2240 | 0.08 | -1.04 |
| 34 | 1380 | 8.55 | -1.49 |
| 35 | 2130 | 7.13 | -1.46 |
| 36 | 740 | 5.53 | -1.39 |
| 37 | 470 | 3.44 | -0.93 |
| 38 | 460 | 4.32 | -1.64 |
| 39 | 400 | 6.47 | -0.89 |
| 40 | 240 | 7.35 | -0.45 |
| 41 | 240 | 6.38 | -2.66 |
| 42 | 250 | 7.32 | -0.44 |
| 43 | 400 | 2.36 | -1.48 |
| 44 | 210 | 6.10 | -0.44 |
| 45 | 860 | 4.93 | -1.53 |
| 46 | 670 | -0.82 | -1.13 |
| 47 | 400 | 4.40 | -1.25 |
| 48 | 400 | 9.06 | -0.98 |
| 49 | 290 | 4.50 | -0.60 |
| 50 | 150 | 11.37 | -0.95 |
| 51 | 230 | 14.41 | -3.60 |
| 52 | 130 | 9.20 | -0.69 |
| 53 | 220 | 7.79 | -2.97 |
| 54 | 110 | 8.75 | -0.98 |
| 55 | 610 | 2.98 | -1.23 |
| 56 | 150 | 4.67 | -1.36 |
| 57 | 140 | 6.30 | -2.35 |
| 58 | 140 | 6.54 | -1.20 |
| 59 | 90 | 7.95 | -0.56 |
| 60 | 760 | 8.18 | -2.26 |
| 61 | 2240 | 4.72 | -1.01 |
| 62 | 500 | 9.32 | -0.64 |
| 63 | 570 | 12.66 | -3.76 |
| 64 | 430 | 8.44 | -2.36 |
| 65 | 380 | 6.88 | -2.61 |
| 66 | 640 | 4.00 | -1.04 |
| 67 | 310 | 8.05 | -1.96 |
| 68 | 270 | 14.87 | -0.97 |
| 69 | 180 | 8.92 | -0.77 |
| 70 | 260 | 6.23 | -0.57 |
| 71 | 270 | 6.73 | -2.62 |
| 72 | 420 | 2.86 | -1.58 |
| 73 | 660 | 1.07 | -2.00 |
| 74 | 200 | 3.38 | -0.30 |
| 75 | 270 | 4.08 | -1.94 |
| 76 | 270 | 7.51 | -0.50 |
| 77 | 430 | 2.12 | -1.26 |
| 78 | 650 | 0.82 | -1.24 |
| 79 | 200 | 6.05 | -0.21 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 27 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Return 7d | buy high, sell low | 0.7 | 2.2 | +116% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.7 | 1.3 | +63% |
| Ichimoku cloud distance | buy high, sell low | 0.7 | 1.8 | +93% |
| Halving cycle cos | buy high, sell low | 0.9 | 1.6 | +96% |
| Same-hour seasonality 60d | buy high, sell low | 1.4 | 1.0 | +46% |
| Regression slope 14d | buy high, sell low | 0.5 | 1.8 | +91% |
| Hour sin | sell high, buy low | 1.9 | 0.2 | +15% |
| Hour cos | buy high, sell low | 1.9 | 0.2 | +15% |
| Distance from 7d mean | buy high, sell low | 1.0 | 1.1 | +56% |
| Donchian position | buy high, sell low | 0.9 | 1.1 | +59% |
| Market dispersion | buy high, sell low | 1.7 | 0.2 | +14% |
| VIX level | buy high, sell low | 0.3 | 1.5 | +67% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 1.2 | 0.4 | +7% |
| Wikipedia crypto attention | buy high, sell low | 0.3 | 1.2 | +73% |
| Fear & Greed level | buy high, sell low | 0.1 | 1.2 | +71% |
| Hacker News crypto attention | buy high, sell low | 0.8 | 0.4 | +25% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.1 | 0.1 | +3% |
| XS rank 30d return | buy high, sell low | 1.0 | 0.1 | +2% |
| XS rank 30d return | buy high, sell low vs other coins | 1.0 | 0.1 | +2% |
| Implied minus realised vol | sell high, buy low | 0.6 | 0.3 | +8% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.3 luck checks failed on average, 31 beat the null, 0 passed all, their 40 best by practice score made a median +2.0% on the test (62% positive), best val score -0.22; without: 1200 genomes, 7.33 luck checks failed on average, 84 beat the null, 0 passed all, their 40 best by practice score made a median +1.7% on the test (57% positive), best val score -0.42.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +0.0% median on the test, 50 beat the null; without the data +3.5% median on the test, 50 beat the null.
