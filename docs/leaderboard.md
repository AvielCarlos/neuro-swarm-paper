# Overnight research leaderboard

History 2020-01-07 to 2026-10-27 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-27 to 2026-12-26** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.17.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.6% | 1.02 | 4.3% |
| Buy & hold, all 50 equal weight | -39.5% | -3.87 | 47.7% |
| Buy & hold, BTC | -38.8% | -4.03 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.10 | 2.16 | 2.04 | 0.41 | 11.4% | -0.1% | 0.07 | 7.3% | 80% | 0.06 | 40% |
| 2 | past best | neural | 2.27 | 2.57 | 1.97 | 0.65 | 7.3% | -4.3% | -1.58 | 8.7% | 70% | 0.09 | 35% |
| 3 | No mirror 1h 74 (crossbred) | neural | 2.12 | 1.99 | 2.24 | 0.32 | 14.7% | +13.4% | 3.97 | 4.1% | 80% | -0.04 | 43% |
| 4 | No mirror 1h 74 (crossbred) | neural | 2.05 | 1.82 | 2.27 | 0.23 | 9.7% | +6.5% | 2.37 | 3.7% | 76% | -0.03 | 35% |
| 5 | past best | neural | 1.69 | 1.76 | 1.62 | 0.20 | 8.9% | -3.0% | -0.74 | 11.5% | 70% | 0.05 | 43% |
| 6 | No mirror 1h 74 (crossbred) | neural | 1.94 | 1.84 | 2.05 | 0.24 | 14.4% | +10.5% | 2.83 | 6.6% | 76% | -0.04 | 46% |
| 7 | Bot styles 19 (crossbred) | neural | 2.07 | 2.20 | 1.93 | 0.44 | 11.5% | +9.4% | 2.24 | 7.3% | 74% | -0.16 | 44% |
| 8 | past best | neural | 2.04 | 2.32 | 1.76 | 0.51 | 12.7% | +4.5% | 1.50 | 4.9% | 70% | -0.01 | 45% |
| 9 | No mirror 1h 74 (crossbred) | neural | 1.75 | 1.86 | 1.63 | 0.25 | 11.7% | +9.9% | 2.67 | 4.9% | 69% | -0.04 | 47% |
| 10 | past best | neural | 1.90 | 2.00 | 1.80 | 0.32 | 12.5% | +12.3% | 2.86 | 5.1% | 65% | -0.07 | 48% |
| 11 | Recent year 1h 54 (crossbred) | neural | 1.48 | 1.42 | 1.54 | 0.09 | 11.6% | +3.4% | 1.17 | 4.8% | 69% | -0.05 | 36% |
| 12 | past best | neural | 1.98 | 2.38 | 1.57 | 0.54 | 14.3% | +12.1% | 3.12 | 5.2% | 72% | -0.12 | 47% |
| 13 | past best | neural | 2.17 | 2.64 | 1.70 | 0.69 | 10.2% | +5.4% | 1.69 | 5.4% | 74% | 0.02 | 45% |
| 14 | No mirror 1h 70 (bull) | neural | 1.73 | 1.81 | 1.66 | 0.23 | 11.8% | +12.2% | 3.29 | 4.6% | 74% | -0.07 | 44% |
| 15 | No mirror 1h 74 (crossbred) | neural | 2.07 | 2.13 | 2.01 | 0.39 | 10.6% | +7.0% | 2.42 | 3.9% | 74% | -0.03 | 36% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.55, 71% positive. Correlation between validation score and test Sharpe: -0.09 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| VIX level | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Long/short account ratio | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Funding rate | 1.00 |
| Volatility regime | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.7% return, Sharpe 3.11, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.64 | 74% | +3.0% | 0.84 |
| 2 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 1.91 | 76% | +14.0% | 4.63 |
| 3 | +1.44·[Halving cycle cos when Coin news tone 7d > 0] +0.92·[DeFi TVL 7d change when BTC implied vol (DVOL) > 0] -0.98·[(Relative strength 7d - Stablecoin supply 7d change)] +2.09·[S&P 500 5d return when Moon phase cos (placebo) > 0] (every 7d) | 0.80 | 54% | +17.7% | 3.78 |
| 4 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.50 | 70% | +10.2% | 3.46 |
| 5 | -3.74·[Funding rate × Options skew 25d] +0.71·[Elliott phase cos] +6.96·[(Buying pressure 24h - News tone shift (24h vs 7d))] +1.69·[Fear & Greed level when Wikipedia attention 7d change > 0] (every 7d) | 1.04 | 61% | -1.9% | -0.76 |
| 6 | +0.34·[News tone 24h] +1.75·[max(10y yield 5d change, MACD hist)] +0.99·[(Autocorrelation 3d - BTC hash rate 14d change)] -2.01·[(Return 7d - Stablecoin supply 7d change)] (every 7d) | 0.76 | 54% | -4.7% | -2.66 |
| 7 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 0.99 | 61% | +18.4% | 5.19 |
| 8 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] (every bar) | 1.62 | 67% | +11.1% | 2.64 |
| 9 | +5.17·[(Fear & Greed level - Distance from 7d mean)] +0.66·[Fear & Greed level × News: Hacks & exploits] +2.12·[max(Weekday sin, Return 1d)] +1.34·[Autocorrelation 3d] (every 7d) | 1.25 | 63% | +4.8% | 0.95 |
| 10 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.33 | 67% | +9.2% | 2.90 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +1.1% return, Sharpe 0.60, max drawdown 5.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +8.42·Funding carry +4.12·BTC lead-lag -3.50·Moving-average trend -3.06·Hour-of-day seasonality +2.60·Momentum rotation (every 7d) | Bot styles | 1.11 | 63% | +0.8% | 0.36 |
| 2 | +8.83·Funding carry +5.15·BTC lead-lag -4.60·Moving-average trend -2.27·Mean reversion -1.55·RSI reversion (every 7d) | Alts 1h | 0.99 | 54% | +5.2% | 3.92 |
| 3 | +3.60·Funding carry +1.28·Momentum rotation -0.89·Moving-average trend -0.78·Hour-of-day seasonality +0.78·Cascade fade (every 7d) | Bot styles | 1.22 | 63% | -1.7% | -0.58 |
| 4 | +9.99·Funding carry +5.15·BTC lead-lag -3.73·Moving-average trend -2.81·Hour-of-day seasonality +1.96·DCA (buy the dip) (every 7d) | Bot styles | 1.04 | 57% | -2.1% | -0.80 |
| 5 | +8.26·Funding carry +6.79·BTC lead-lag +4.12·Momentum rotation -3.60·Short-term reversal -3.07·Hour-of-day seasonality (every 7d) | Bot styles | 0.66 | 57% | +2.5% | 1.27 |
| 6 | +6.80·Funding carry -3.44·Moving-average trend +3.29·Momentum rotation +2.73·Short-term reversal +2.24·BTC lead-lag (every 7d) | 4h swing twin | 0.70 | 50% | -7.1% | -3.30 |
| 7 | +7.98·Funding carry +5.15·BTC lead-lag -4.60·Moving-average trend +3.20·Trend-following -2.27·Mean reversion (every 7d) | Alts 1h | 1.05 | 65% | +3.4% | 2.36 |
| 8 | +6.85·Funding carry -3.70·Hour-of-day seasonality -3.40·Cascade fade -2.72·Moving-average trend +2.20·Trend-following (every 7d) | No mirror 1h | 0.91 | 56% | +0.6% | 0.40 |
| 9 | +10.21·Funding carry +7.35·BTC lead-lag -7.34·Moving-average trend -6.82·Hour-of-day seasonality +5.90·Momentum rotation (every 7d) | Bot styles | 0.74 | 61% | +0.7% | 0.51 |
| 10 | +9.50·Funding carry +7.09·BTC lead-lag +3.14·Trend-following +3.04·Momentum rotation -2.56·Moving-average trend (every 7d) | No mirror 1h | 0.71 | 52% | +1.1% | 1.14 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +7.0% | +6.8% | +3.8% | +7.4% |
| Core 1h twin (all 1h) | +10.1% | +11.0% | +13.2% | +9.9% |
| Core 1h triplet (all 1h) | -2.6% | -2.6% | -1.3% | -2.9% |
| Bot styles (all 1h) | +7.8% | +7.8% | +6.7% | +8.1% |
| 4h swing (all 4h) | +9.7% | +9.7% | +7.1% | +10.0% |
| 4h swing twin (all 4h) | +13.6% | +13.6% | +9.6% | +14.7% |
| Majors 1h (majors 1h) | -5.3% | -5.3% | -8.6% | -5.0% |
| Majors 4h (majors 4h) | +13.8% | +13.8% | +12.2% | +14.4% |
| Alts 1h (alts 1h) | +5.0% | +5.1% | +5.7% | +5.0% |
| Alts 4h (alts 4h) | +11.5% | +11.5% | +6.5% | +12.3% |
| Recent year 1h (all 1h recent) | -1.2% | -1.2% | -2.0% | -1.0% |
| Recent year 4h (all 4h recent) | +12.1% | +12.1% | +13.8% | +11.9% |
| Recent majors (majors 1h recent) | -1.1% | -1.2% | +1.0% | -1.4% |
| Recent alts (alts 1h recent) | +7.4% | +7.6% | +2.8% | +8.1% |
| No mirror 1h (all 1h) | +10.1% | +10.1% | +7.5% | +10.5% |
| No mirror 4h (all 4h) | +3.9% | +3.9% | +0.5% | +4.2% |

Species teams on the test window: neural +2.6%; formula +8.7%; style +1.1%.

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
| News tone shift (24h vs 7d) | high | 46 | +0.19% | 0.73x |
| News tone 24h | low | 7 | +0.18% | 1.07x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1301 |
| val drawdown | big losses in practice | 2028 |
| exposure | barely trading | 183 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 630 |
| months won | one lucky month carrying the rest | 1824 |
| up and down markets | only winning in one market direction | 863 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2267 |
| both coin groups | edge on only a few coins | 886 |
| early and late | edge in only one stretch of time | 1280 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3142 |
| beats null | scores luck alone reaches on scrambled history | 2661 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.58 (Sharpe 0.13); Core 1h triplet reached val score -1.35 (Sharpe 0.50); 4h swing twin reached val score -2.08 (Sharpe 0.60); Majors 1h reached val score -1.41 (Sharpe 0.50). **The bar for real genomes: val score above -1.35.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.31 | 3.36 | 1.53 |
| formula | 3.26 | 1.52 | 2.35 |
| style | 2.83 | 1.70 | -0.11 |

## What works with what (ledger after 67 batch(es), older votes fade)

Worked best together: News: Hacks & exploits + Quarter-hour buying pressure 4h (-0.00); Coin Wikipedia attention + Elliott phase cos (-0.01); Coin Wikipedia attention + Moon phase sin (placebo) (-0.01); Permutation entropy 2d + Trade size surprise (-0.01); Halving cycle cos + Last 15 min push (-0.02); BTC buying pressure 4h + US dollar 5d change (-0.02).

Did not work: Fear & Greed 7d change + Fear & Greed level (-864.66); Lag gap vs BTC 4h + Return 1h (-363.48); Regression projection 3d->1d + XS rank 30d return (-326.18); MACD hist + Return 7d (-316.41); DeFi TVL 7d change + Fear & Greed level (-247.17); Distance from 1d mean + Return 7d (-191.76).

**Placebo check:** moon-phase inputs rank 5 and 88 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Wikipedia attention 7d change, BTC 1d move, ADX trend strength, Ichimoku tenkan-kijun, Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 5.98 | -0.80 |
| 1 | 130 | 9.31 | -3.16 |
| 2 | 130 | 8.27 | -1.13 |
| 3 | 130 | 3.40 | -1.24 |
| 4 | 90 | 4.27 | -0.76 |
| 5 | 620 | 2.25 | -1.63 |
| 6 | 150 | 4.10 | -0.87 |
| 7 | 140 | 5.72 | -1.95 |
| 8 | 140 | 4.49 | -0.99 |
| 9 | 90 | 5.91 | -0.84 |
| 10 | 610 | 3.65 | -0.96 |
| 11 | 820 | 2.61 | -1.49 |
| 12 | 370 | 7.15 | -1.56 |
| 13 | 390 | 1.65 | -1.44 |
| 14 | 280 | 4.64 | -0.62 |
| 15 | 620 | 1.87 | -0.92 |
| 16 | 620 | 5.06 | -0.99 |
| 17 | 620 | 2.04 | -0.58 |
| 18 | 1150 | 3.41 | -1.77 |
| 19 | 160 | 2.85 | -0.27 |
| 20 | 120 | 8.56 | -1.13 |
| 21 | 120 | 7.44 | -2.78 |
| 22 | 120 | 6.53 | -0.63 |
| 23 | 130 | 3.78 | -1.11 |
| 24 | 90 | 5.10 | -0.62 |
| 25 | 700 | 3.23 | -1.47 |
| 26 | 390 | 2.04 | -0.78 |
| 27 | 300 | 6.58 | -1.76 |
| 28 | 230 | 0.74 | -2.08 |
| 29 | 160 | 5.14 | -0.45 |
| 30 | 660 | 8.67 | -2.15 |
| 31 | 690 | 8.93 | -2.86 |
| 32 | 690 | 3.48 | -1.24 |
| 33 | 1450 | 4.82 | 0.03 |
| 34 | 980 | 7.01 | -0.99 |
| 35 | 2060 | 5.30 | -1.42 |
| 36 | 1550 | 2.83 | 0.15 |
| 37 | 770 | 4.91 | -0.85 |
| 38 | 630 | 9.83 | -1.51 |
| 39 | 700 | 8.41 | -0.86 |
| 40 | 240 | 6.30 | -1.63 |
| 41 | 250 | 8.05 | -3.06 |
| 42 | 240 | 8.54 | -0.79 |
| 43 | 390 | 4.02 | -1.10 |
| 44 | 210 | 4.31 | -0.49 |
| 45 | 670 | 2.58 | -1.40 |
| 46 | 170 | 1.56 | -1.02 |
| 47 | 150 | 3.22 | -2.12 |
| 48 | 150 | 5.23 | -0.59 |
| 49 | 100 | 5.14 | -1.03 |
| 50 | 290 | 14.26 | -1.03 |
| 51 | 260 | 13.88 | -3.74 |
| 52 | 220 | 8.82 | -0.86 |
| 53 | 350 | 6.77 | -1.46 |
| 54 | 200 | 9.49 | -0.42 |
| 55 | 770 | 4.88 | -1.82 |
| 56 | 590 | 7.49 | -1.76 |
| 57 | 380 | 8.27 | -2.05 |
| 58 | 380 | 8.55 | -2.81 |
| 59 | 280 | 9.54 | -1.76 |
| 60 | 1430 | 6.85 | -1.38 |
| 61 | 1900 | 3.10 | -0.66 |
| 62 | 580 | 9.17 | -1.48 |
| 63 | 840 | 14.44 | -3.74 |
| 64 | 680 | 11.06 | -2.08 |
| 65 | 470 | 7.75 | -2.29 |
| 66 | 670 | 6.95 | -1.55 |
| 67 | 300 | 8.27 | -2.18 |
| 68 | 380 | 14.06 | -1.43 |
| 69 | 210 | 7.66 | -0.59 |
| 70 | 130 | 6.30 | -0.45 |
| 71 | 200 | 6.05 | -2.88 |
| 72 | 260 | -0.06 | -0.83 |
| 73 | 460 | 0.63 | -1.77 |
| 74 | 100 | 2.75 | -0.08 |
| 75 | 330 | 4.30 | -1.90 |
| 76 | 330 | 4.28 | -0.60 |
| 77 | 530 | 2.41 | -1.01 |
| 78 | 690 | 1.77 | -1.66 |
| 79 | 230 | 3.87 | -0.56 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 15 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Trend 30d (vol-scaled) | buy high, sell low | 1.4 | 1.0 | +53% |
| Halving cycle cos | buy high, sell low | 0.7 | 1.6 | +98% |
| VIX level | buy high, sell low | 0.7 | 1.5 | +64% |
| Regression slope 14d | buy high, sell low | 0.5 | 1.6 | +86% |
| Market dispersion | buy high, sell low | 1.6 | 0.5 | +30% |
| Hour sin | sell high, buy low | 1.6 | 0.4 | +24% |
| Hour cos | sell high, buy low | 1.6 | 0.4 | +24% |
| Return 7d | buy high, sell low | 0.1 | 1.8 | +95% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.0 | 0.3 | +20% |
| Wikipedia crypto attention | buy high, sell low | 0.4 | 0.8 | +47% |
| Same-hour seasonality 60d | sell high, buy low vs other coins | 0.8 | 0.3 | +7% |
| Long/short account ratio | buy high, sell low | 0.4 | 0.5 | +4% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.8 | 0.1 | +1% |
| Weekday cos | sell high, buy low | 0.2 | 0.6 | +37% |
| Funding 7d avg | sell high, buy low | 0.4 | 0.3 | +8% |
| Elliott phase cos | buy high, sell low | 0.1 | 0.5 | +12% |
| Same-hour seasonality 60d | sell high, buy low | 0.1 | 0.4 | +17% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 6.86 luck checks failed on average, 112 beat the null, 0 passed all, their 40 best by practice score made a median +1.0% on the test (60% positive), best val score -0.59; without: 1200 genomes, 7.49 luck checks failed on average, 72 beat the null, 0 passed all, their 40 best by practice score made a median +3.0% on the test (65% positive), best val score -0.45.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +2.0% median on the test, 57 beat the null; without the data +4.1% median on the test, 37 beat the null.
