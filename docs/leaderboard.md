# Overnight research leaderboard

History 2020-01-08 to 2026-10-28 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-28 to 2026-12-27** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.23.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -1.3% | -0.30 | 8.5% |
| Buy & hold, all 50 equal weight | -39.9% | -3.91 | 47.7% |
| Buy & hold, BTC | -38.5% | -3.99 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 1.77 | 1.86 | 1.69 | 0.25 | 10.3% | +9.0% | 2.41 | 5.4% | 76% | -0.17 | 44% |
| 2 | past best | neural | 1.85 | 1.88 | 1.83 | 0.26 | 15.0% | -5.7% | -1.41 | 13.6% | 76% | 0.14 | 47% |
| 3 | past best | neural | 1.82 | 2.04 | 1.60 | 0.34 | 14.2% | -4.2% | -0.98 | 15.2% | 76% | 0.16 | 47% |
| 4 | past best | neural | 1.98 | 2.37 | 1.60 | 0.54 | 15.6% | +4.8% | 1.31 | 7.0% | 67% | 0.06 | 49% |
| 5 | past best | neural | 1.71 | 1.69 | 1.73 | 0.18 | 12.3% | -11.0% | -2.51 | 17.8% | 69% | 0.19 | 48% |
| 6 | 4h swing 22 (chop) | neural | 1.95 | 2.35 | 1.54 | 0.53 | 13.9% | +6.2% | 1.74 | 8.1% | 87% | -0.00 | 49% |
| 7 | past best | neural | 1.53 | 1.58 | 1.48 | 0.14 | 9.2% | -3.5% | -0.96 | 12.5% | 61% | 0.14 | 44% |
| 8 | past best | neural | 1.66 | 1.71 | 1.61 | 0.19 | 9.7% | -5.5% | -2.05 | 10.9% | 72% | 0.09 | 36% |
| 9 | past best | neural | 1.66 | 1.56 | 1.76 | 0.13 | 10.8% | +21.1% | 5.96 | 5.0% | 72% | -0.02 | 46% |
| 10 | Alts 1h 44 (crossbred) | neural | 1.97 | 2.31 | 1.64 | 0.50 | 11.7% | -5.5% | -1.30 | 12.6% | 80% | 0.13 | 48% |
| 11 | past best | neural | 1.58 | 1.96 | 1.20 | 0.30 | 8.9% | +9.4% | 3.20 | 4.1% | 72% | -0.04 | 38% |
| 12 | past best | neural | 2.11 | 2.15 | 2.06 | 0.41 | 11.4% | -10.5% | -2.87 | 15.5% | 72% | 0.19 | 44% |
| 13 | past best | neural | 1.53 | 1.76 | 1.30 | 0.21 | 14.2% | +3.0% | 1.13 | 7.4% | 65% | 0.10 | 42% |
| 14 | Alts 1h 44 (crossbred) | neural | 1.78 | 2.11 | 1.46 | 0.38 | 12.6% | +2.8% | 0.89 | 7.3% | 78% | -0.02 | 47% |
| 15 | past best | neural | 1.81 | 2.20 | 1.41 | 0.44 | 12.2% | -7.0% | -2.47 | 11.2% | 70% | 0.11 | 34% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.32, 55% positive. Correlation between validation score and test Sharpe: -0.01 (near zero means validation skill did not carry forward).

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
| Long/short account ratio | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding rate | 1.00 |
| Volatility regime | 1.00 |
| Regression slope 3d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +18.7% return, Sharpe 4.06, max drawdown 6.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.17 | 57% | +13.5% | 4.74 |
| 2 | -0.88·[max(Implied minus realised vol, Funding 7d avg)] +8.36·[Stablecoin supply 7d change] +3.78·[(Elliott phase cos - OBV trend)] +2.80·[BTC 1d move] (every 7d) | 0.93 | 56% | +17.8% | 4.03 |
| 3 | +1.64·[Fear & Greed level] -0.06·[(Ichimoku cloud distance - Funding carry vs market)] +2.42·[BTC 1d move] +3.17·[OBV trend × BTC hash rate 14d change] (every 7d) | 0.81 | 61% | +3.7% | 1.01 |
| 4 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.46 | 70% | +2.5% | 0.72 |
| 5 | -0.37·[min(Elliott leg vs prior same-dir, S&P 500 20d return)] +3.04·[Stablecoin supply 7d change] -0.61·[VIX level] (every 3d) | 0.49 | 50% | +61.2% | 4.67 |
| 6 | +1.28·[max(Quarter-hour buying pressure 4h, Cascade shock (decaying))] +1.75·[Regression projection 14d->3d × Halving cycle sin] -0.73·[VIX level] -1.16·[Up vs down volatility 24h when Moon phase cos (placebo) > 0] (every 7d) | 0.83 | 46% | -13.0% | -4.65 |
| 7 | +2.30·[(BTC 1d move - Donchian position)] -1.10·[Last 15 min push when Variance ratio (Hurst proxy) > 0] -0.73·[News tone 24h × Options skew 25d] (every 7d) | 0.62 | 50% | -7.8% | -2.52 |
| 8 | +1.00·[min(Return 1h, BTC 1d move)] -1.01·[Halving cycle cos × Return 7d] -0.43·[RSI × Fear & Greed level] +1.32·[(Fear & Greed level - Regression slope 3d)] (every 7d) | 0.65 | 59% | +17.8% | 3.96 |
| 9 | -0.05·[Coin news tone 7d] -2.98·[(Open interest 1d change - DeFi TVL 7d change)] -1.42·[(S&P 500 5d return - Spot ETF net flows 5d)] (every 7d) | 0.64 | 61% | +30.6% | 5.19 |
| 10 | +1.42·[Coinbase premium shift] +1.06·[(BTC on-chain transactions 7d change - News: Fed & macro)] +1.91·[(Fear & Greed level - XS rank 30d return)] -2.91·[(Ichimoku tenkan-kijun - Stablecoin supply 7d change)] (every 7d) | 0.82 | 52% | +8.6% | 2.74 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +2.0% return, Sharpe 2.42, max drawdown 1.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +10.82·Funding carry -5.43·Breakout +2.02·Grid +0.97·Pairs / relative value -0.48·Cascade fade (every 7d) | Past best | 0.50 | 39% | -0.1% | -0.07 |
| 2 | +29.27·Funding carry +3.29·Cascade fade +1.97·Mean reversion -1.69·Momentum rotation -1.30·BTC lead-lag (every 7d) | Alts 4h | 0.82 | 54% | -0.8% | -0.74 |
| 3 | -10.77·Grid +8.68·Cascade fade +5.22·Funding carry -4.63·Breakout -3.87·Momentum rotation (every 7d) | Recent year 4h | 1.16 | 61% | +5.8% | 4.23 |
| 4 | +32.60·Funding carry +5.66·Grid -2.28·Short-term reversal -1.97·Mean reversion -1.60·BTC lead-lag (every 7d) | No mirror 1h | 0.54 | 52% | +0.7% | 0.67 |
| 5 | -9.89·Grid +8.16·Cascade fade -6.69·Momentum rotation -6.67·Breakout +5.31·Funding carry (every 7d) | Recent year 4h | 0.90 | 63% | +3.9% | 2.82 |
| 6 | +32.93·Funding carry +11.69·Grid -5.83·Mean reversion +4.27·RSI reversion +3.39·Trend-following (every 7d) | Past best | 0.63 | 50% | +5.7% | 3.51 |
| 7 | +32.60·Funding carry +12.20·Grid -5.83·Mean reversion +4.34·RSI reversion -3.04·Momentum rotation (every 7d) | Past best | 0.85 | 48% | +4.6% | 3.74 |
| 8 | +18.80·Funding carry -1.92·Momentum rotation -1.51·BTC lead-lag +1.10·Cascade fade +1.03·Trend-following (every 7d) | Past best | 0.48 | 48% | +0.4% | 0.53 |
| 9 | +3.32·Moving-average trend -2.48·Mean reversion -1.21·RSI reversion +1.04·Short-term reversal +0.92·Trend-following (every 3d) | Alts 1h | 0.58 | 52% | +9.2% | 1.95 |
| 10 | +33.05·Funding carry +6.15·Grid +2.19·Breakout +1.89·Trend-following +1.67·Hour-of-day seasonality (every 7d) | No mirror 1h | 0.77 | 54% | +3.5% | 2.42 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +5.9% | +5.9% | +4.1% | +6.0% |
| Core 1h twin (all 1h) | +11.0% | +11.0% | +4.6% | +11.9% |
| Core 1h triplet (all 1h) | +5.7% | +5.7% | +2.5% | +6.0% |
| Bot styles (all 1h) | +0.2% | +0.8% | -6.8% | +1.0% |
| 4h swing (all 4h) | +10.5% | +10.5% | +5.4% | +11.1% |
| 4h swing twin (all 4h) | +8.7% | +8.7% | +5.9% | +9.1% |
| Majors 1h (majors 1h) | +4.6% | +4.6% | +1.5% | +4.9% |
| Majors 4h (majors 4h) | +2.6% | +2.6% | -3.9% | +3.5% |
| Alts 1h (alts 1h) | -0.1% | +0.9% | -3.0% | -0.1% |
| Alts 4h (alts 4h) | +3.7% | +3.7% | +4.8% | +3.4% |
| Recent year 1h (all 1h recent) | -3.3% | -3.1% | -6.4% | -2.6% |
| Recent year 4h (all 4h recent) | -1.5% | -1.5% | -6.6% | -0.9% |
| Recent majors (majors 1h recent) | -3.5% | -3.0% | -12.5% | -2.3% |
| Recent alts (alts 1h recent) | +7.6% | +8.2% | +1.9% | +8.5% |
| No mirror 1h (all 1h) | -0.4% | +0.1% | -5.3% | -0.1% |
| No mirror 4h (all 4h) | +10.0% | +10.0% | +3.7% | +10.7% |

Species teams on the test window: neural -1.3%; formula +18.7%; style +2.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 89 | +0.69% | 1.22x |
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
| News tone shift (24h vs 7d) | high | 45 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1454 |
| val drawdown | big losses in practice | 2335 |
| exposure | barely trading | 191 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 674 |
| months won | one lucky month carrying the rest | 1852 |
| up and down markets | only winning in one market direction | 894 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2226 |
| both coin groups | edge on only a few coins | 817 |
| early and late | edge in only one stretch of time | 1290 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3156 |
| beats null | scores luck alone reaches on scrambled history | 2454 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.45 (Sharpe -0.40); Core 1h triplet reached val score -2.24 (Sharpe -0.27); 4h swing twin reached val score -1.24 (Sharpe 1.07); Majors 1h reached val score -1.42 (Sharpe 0.56). **The bar for real genomes: val score above -1.24.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.38 | 1.42 | 2.72 |
| formula | 3.46 | 0.54 | 0.10 |
| style | 2.24 | 1.64 | 0.02 |

## What works with what (ledger after 73 batch(es), older votes fade)

Worked best together: Permutation entropy 2d + Trade size surprise (-0.01); BTC buying pressure 4h + US dollar 5d change (-0.01); Moon phase cos (placebo) + Spot ETF net flows 5d (-0.01); Autocorrelation 3d + Trade size surprise (-0.01); Coin news tone 7d + News: ETF & institutional (-0.01); Hour sin + Last 15 min push (-0.02).

Did not work: Regression projection 3d->1d + Return 1h (-824.30); Fear & Greed 7d change + Fear & Greed level (-428.95); DeFi TVL 7d change + Fear & Greed level (-379.84); Regression slope 3d + Return 4h (-311.85); Regression slope 14d + Return 4h (-222.46); Return 1d + Volatility of volatility (-222.04).

**Placebo check:** moon-phase inputs rank 6 and 78 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Correlation to BTC 7d, Variance ratio (Hurst proxy), BTC 1d move, Relative strength 7d, News: ETF & institutional, Kurtosis 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 130 | 6.32 | -0.86 |
| 1 | 200 | 4.82 | -3.14 |
| 2 | 130 | 5.98 | -0.65 |
| 3 | 240 | 0.87 | -1.68 |
| 4 | 110 | 7.70 | -0.61 |
| 5 | 650 | 3.77 | -1.37 |
| 6 | 420 | 3.56 | -1.42 |
| 7 | 270 | 1.11 | -1.48 |
| 8 | 260 | 7.20 | -0.44 |
| 9 | 190 | 7.44 | -0.26 |
| 10 | 260 | 3.71 | -1.85 |
| 11 | 480 | 3.05 | -1.86 |
| 12 | 150 | 7.89 | -0.52 |
| 13 | 190 | 0.83 | -2.39 |
| 14 | 100 | 5.81 | -0.29 |
| 15 | 200 | 3.53 | -1.59 |
| 16 | 200 | 1.23 | -1.78 |
| 17 | 200 | 3.08 | -1.93 |
| 18 | 830 | 1.77 | -2.01 |
| 19 | 90 | 6.27 | -0.32 |
| 20 | 160 | 10.24 | -0.49 |
| 21 | 220 | 7.06 | -3.08 |
| 22 | 160 | 9.78 | -0.04 |
| 23 | 270 | 1.03 | -1.64 |
| 24 | 160 | 6.04 | -0.35 |
| 25 | 620 | 4.01 | -1.41 |
| 26 | 150 | 0.58 | -1.40 |
| 27 | 140 | 3.10 | -1.94 |
| 28 | 140 | 4.03 | -1.24 |
| 29 | 90 | 6.36 | -0.33 |
| 30 | 660 | 9.58 | -2.28 |
| 31 | 690 | 10.63 | -2.84 |
| 32 | 690 | 4.15 | -1.35 |
| 33 | 1490 | 4.51 | -0.92 |
| 34 | 980 | 3.96 | -0.92 |
| 35 | 3000 | 2.73 | -1.24 |
| 36 | 2640 | 2.55 | -0.71 |
| 37 | 1050 | 5.82 | -0.88 |
| 38 | 1050 | 9.95 | -1.29 |
| 39 | 1370 | 6.51 | -1.12 |
| 40 | 230 | 7.67 | -0.69 |
| 41 | 240 | 6.70 | -2.43 |
| 42 | 230 | 6.27 | -0.33 |
| 43 | 380 | 4.08 | -1.15 |
| 44 | 210 | 8.79 | -0.12 |
| 45 | 670 | 3.76 | -1.47 |
| 46 | 320 | 3.15 | -0.49 |
| 47 | 290 | 2.10 | -1.85 |
| 48 | 190 | 8.31 | -0.53 |
| 49 | 160 | 6.77 | -0.43 |
| 50 | 340 | 18.88 | -1.05 |
| 51 | 300 | 17.29 | -3.08 |
| 52 | 220 | 11.28 | -0.36 |
| 53 | 340 | 6.88 | -2.39 |
| 54 | 190 | 9.55 | -0.50 |
| 55 | 610 | 5.88 | -1.92 |
| 56 | 410 | 5.84 | -1.16 |
| 57 | 260 | 6.45 | -2.34 |
| 58 | 360 | 9.24 | -2.98 |
| 59 | 200 | 9.55 | -0.55 |
| 60 | 740 | 7.39 | -1.56 |
| 61 | 2210 | 8.29 | -1.67 |
| 62 | 460 | 11.45 | -2.19 |
| 63 | 740 | 12.03 | -3.91 |
| 64 | 400 | 10.24 | -1.84 |
| 65 | 310 | 5.26 | -1.96 |
| 66 | 560 | 5.29 | -2.15 |
| 67 | 260 | 7.33 | -2.19 |
| 68 | 230 | 14.06 | -0.99 |
| 69 | 130 | 8.15 | -0.54 |
| 70 | 140 | 5.71 | -1.01 |
| 71 | 140 | 5.44 | -2.67 |
| 72 | 150 | 0.60 | -1.21 |
| 73 | 610 | 2.06 | -1.31 |
| 74 | 90 | 2.82 | -0.91 |
| 75 | 340 | 4.77 | -1.88 |
| 76 | 330 | 6.25 | -0.67 |
| 77 | 520 | 1.51 | -1.56 |
| 78 | 690 | 1.71 | -1.48 |
| 79 | 230 | 7.21 | -0.35 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.25). **0 of 106 signals passed** clearly; 12 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Halving cycle cos | buy high, sell low | 0.9 | 1.6 | +100% |
| Hour sin | buy high, sell low | 1.7 | 0.5 | +31% |
| Hour cos | sell high, buy low | 1.7 | 0.5 | +31% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.8 | 1.2 | +65% |
| Market dispersion | buy high, sell low | 1.6 | 0.4 | +22% |
| Regression slope 14d | buy high, sell low | 0.2 | 1.7 | +93% |
| VIX level | buy high, sell low | 0.4 | 1.5 | +71% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.6 | +34% |
| Fear & Greed level | buy high, sell low | 0.0 | 1.2 | +75% |
| Elliott phase cos | buy high, sell low | 0.6 | 0.5 | +14% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.5 | 0.4 | +7% |
| BTC hash rate 14d change | buy high, sell low | 0.1 | 0.7 | +22% |
| Weekday sin | sell high, buy low | 0.1 | 0.3 | +19% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.22 luck checks failed on average, 148 beat the null, 0 passed all, their 40 best by practice score made a median -0.8% on the test (42% positive), best val score -0.04; without: 1200 genomes, 7.66 luck checks failed on average, 43 beat the null, 0 passed all, their 40 best by practice score made a median -1.5% on the test (45% positive), best val score -0.44.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +1.5% median on the test, 258 beat the null; without the data -3.9% median on the test, 319 beat the null.
