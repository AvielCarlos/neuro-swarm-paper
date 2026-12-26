# Overnight research leaderboard

History 2020-01-06 to 2026-10-26 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-26 to 2026-12-25** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.33.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.3% | 1.09 | 5.4% |
| Buy & hold, all 50 equal weight | -38.3% | -3.69 | 47.7% |
| Buy & hold, BTC | -37.5% | -3.86 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4h swing 22 (chop) | neural | 2.17 | 2.19 | 2.16 | 0.43 | 12.8% | -2.2% | -0.67 | 8.1% | 76% | -0.00 | 34% |
| 2 | No mirror 4h 79 (crossbred) | neural | 2.12 | 2.37 | 1.87 | 0.54 | 10.8% | +5.4% | 1.47 | 7.4% | 80% | 0.04 | 45% |
| 3 | Core 1h 2 (chop) | neural | 1.87 | 1.91 | 1.83 | 0.28 | 14.0% | +3.4% | 1.00 | 7.4% | 76% | 0.06 | 47% |
| 4 | past best | neural | 2.14 | 2.24 | 2.04 | 0.46 | 10.2% | +0.0% | 0.12 | 6.3% | 70% | 0.01 | 42% |
| 5 | 4h swing 24 (crossbred) | neural | 2.09 | 2.12 | 2.07 | 0.39 | 12.7% | +8.4% | 2.04 | 6.4% | 81% | -0.13 | 45% |
| 6 | past best | neural | 1.90 | 1.97 | 1.83 | 0.31 | 8.5% | -0.2% | 0.03 | 5.5% | 74% | 0.04 | 35% |
| 7 | Alts 1h 42 (chop) | neural | 2.04 | 2.20 | 1.88 | 0.43 | 11.6% | -3.5% | -0.80 | 11.3% | 78% | -0.02 | 43% |
| 8 | past best | neural | 1.92 | 2.16 | 1.68 | 0.41 | 10.9% | -10.3% | -2.79 | 14.8% | 72% | 0.18 | 46% |
| 9 | 4h swing twin 29 (crossbred) | neural | 1.91 | 2.01 | 1.81 | 0.33 | 10.9% | -3.0% | -0.82 | 5.8% | 74% | 0.06 | 36% |
| 10 | past best | neural | 1.92 | 2.02 | 1.82 | 0.33 | 13.5% | +8.1% | 2.08 | 6.2% | 70% | -0.04 | 45% |
| 11 | Alts 1h 44 (crossbred) | neural | 2.26 | 2.29 | 2.23 | 0.49 | 13.8% | +4.7% | 1.31 | 7.4% | 74% | -0.01 | 47% |
| 12 | past best | neural | 2.00 | 1.88 | 2.11 | 0.26 | 10.7% | +9.4% | 2.45 | 6.2% | 80% | 0.01 | 43% |
| 13 | past best | neural | 1.81 | 1.87 | 1.75 | 0.26 | 14.7% | +7.3% | 1.92 | 6.5% | 74% | 0.01 | 48% |
| 14 | past best | neural | 1.85 | 2.08 | 1.63 | 0.36 | 10.2% | +6.1% | 1.90 | 5.8% | 80% | -0.03 | 36% |
| 15 | Core 1h twin 9 (crossbred) | neural | 2.08 | 1.96 | 2.20 | 0.30 | 14.2% | +4.1% | 1.01 | 7.6% | 74% | -0.01 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.15, 72% positive. Correlation between validation score and test Sharpe: -0.16 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| VIX level | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Distance from 7d mean | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Long/short account ratio | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Volatility regime | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +6.2% return, Sharpe 2.25, max drawdown 4.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.01 | 80% | +13.8% | 4.59 |
| 2 | +0.07·[min(BTC 1d move, Regression projection 3d->1d)] +4.73·[(Nasdaq 5d return - BTC 1h move)] -0.15·[min(Hacker News crypto attention, Same-hour seasonality 60d)] -0.73·[Return 1d × Return 1h] (every 3d) | 1.02 | 56% | -0.3% | 0.06 |
| 3 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.58 | 72% | +5.1% | 1.44 |
| 4 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.67 | 80% | +2.8% | 0.80 |
| 5 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.27 | 67% | +8.8% | 2.78 |
| 6 | -1.05·[Elliott phase cos × Fibonacci level gap] +8.15·[(Relative strength 7d - Return 1d)] +0.72·[US dollar 5d change × Funding rate] +0.89·[(Coinbase premium shift - XS rank 1d return)] (every 7d) | 0.40 | 63% | +5.5% | 2.55 |
| 7 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] (every bar) | 1.58 | 69% | +12.0% | 2.93 |
| 8 | +0.72·[(Return 1d - Autocorrelation 3d)] +15.05·[(Relative strength 7d - Return 1d)] -0.78·[Moon phase cos (placebo) when Up vs down volatility 24h > 0] (every 7d) | 0.43 | 57% | +4.1% | 1.34 |
| 9 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 0.99 | 54% | +12.9% | 4.51 |
| 10 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] (every bar) | 1.38 | 67% | +13.2% | 4.83 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -7.6% return, Sharpe -3.54, max drawdown 9.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -8.37·Short-term reversal +7.63·Momentum rotation +6.45·Hour-of-day seasonality +3.65·BTC lead-lag +3.51·Cascade fade (every 7d) | 4h swing twin | 0.38 | 56% | -12.2% | -3.72 |
| 2 | +4.24·Hour-of-day seasonality -4.14·Short-term reversal +4.13·Grid +3.17·Funding carry +2.99·BTC lead-lag (every 7d) | Core 1h twin | 1.03 | 72% | -10.0% | -3.47 |
| 3 | +4.41·Funding carry +3.04·BTC lead-lag +2.15·Mean reversion -1.95·RSI reversion +1.91·Trend-following (every 7d) | Core 1h triplet | 0.92 | 59% | +4.1% | 2.07 |
| 4 | -7.23·Short-term reversal +5.94·Hour-of-day seasonality +4.42·Momentum rotation +4.36·Funding carry +3.71·Mean reversion (every 7d) | 4h swing twin | 0.50 | 56% | -7.3% | -3.08 |
| 5 | +4.10·Funding carry +2.14·BTC lead-lag -1.34·Breakout -1.30·Momentum rotation -1.18·Short-term reversal (every 7d) | 4h swing twin | 1.12 | 59% | -12.6% | -3.84 |
| 6 | +4.37·Momentum rotation +4.35·Hour-of-day seasonality +3.33·Grid +3.20·RSI reversion +2.39·BTC lead-lag (every 7d) | Core 1h twin | 0.47 | 48% | -13.0% | -4.01 |
| 7 | -8.55·Short-term reversal +7.56·Momentum rotation +5.45·Hour-of-day seasonality +4.64·BTC lead-lag -3.54·Cascade fade (every 7d) | 4h swing twin | 0.45 | 48% | -9.7% | -3.25 |
| 8 | +3.75·BTC lead-lag +3.72·Hour-of-day seasonality +3.36·Mean reversion -3.17·Cascade fade -2.77·Short-term reversal (every 7d) | Core 1h triplet | 0.75 | 63% | -7.1% | -2.81 |
| 9 | +4.45·Momentum rotation +4.35·Hour-of-day seasonality -3.93·Short-term reversal +3.10·RSI reversion +2.55·Grid (every 7d) | Core 1h twin | 0.26 | 54% | -15.5% | -3.93 |
| 10 | +8.11·Momentum rotation -6.91·Short-term reversal +6.45·BTC lead-lag +5.58·Hour-of-day seasonality +3.72·RSI reversion (every 7d) | 4h swing twin | 0.57 | 59% | -7.6% | -2.89 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +1.1% | +1.4% | +0.0% | +1.3% |
| Core 1h twin (all 1h) | +6.0% | +7.0% | +2.8% | +6.3% |
| Core 1h triplet (all 1h) | +7.8% | +7.8% | +3.1% | +8.4% |
| Bot styles (all 1h) | +8.6% | +8.2% | +10.4% | +8.5% |
| 4h swing (all 4h) | +1.8% | +1.8% | -2.1% | +2.3% |
| 4h swing twin (all 4h) | -2.1% | -2.1% | -6.9% | -1.6% |
| Majors 1h (majors 1h) | +8.5% | +8.0% | +6.2% | +8.8% |
| Majors 4h (majors 4h) | +6.3% | +6.3% | +2.0% | +6.9% |
| Alts 1h (alts 1h) | +1.6% | +0.8% | -2.2% | +2.0% |
| Alts 4h (alts 4h) | -1.0% | -1.0% | +2.5% | -1.3% |
| Recent year 1h (all 1h recent) | -0.5% | -0.8% | +1.3% | -0.7% |
| Recent year 4h (all 4h recent) | -1.9% | -1.9% | +2.2% | -2.4% |
| Recent majors (majors 1h recent) | -2.5% | -2.5% | +2.5% | -3.5% |
| Recent alts (alts 1h recent) | +3.6% | +5.3% | +2.6% | +3.7% |
| No mirror 1h (all 1h) | +7.1% | +9.1% | +5.8% | +7.4% |
| No mirror 4h (all 4h) | +7.9% | +7.9% | +4.4% | +8.5% |

Species teams on the test window: neural +3.3%; formula +6.2%; style -7.6%.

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
| val Sharpe | weak practice score | 1472 |
| val drawdown | big losses in practice | 1902 |
| exposure | barely trading | 221 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 534 |
| months won | one lucky month carrying the rest | 1761 |
| up and down markets | only winning in one market direction | 961 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2062 |
| both coin groups | edge on only a few coins | 882 |
| early and late | edge in only one stretch of time | 1357 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3138 |
| beats null | scores luck alone reaches on scrambled history | 1915 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -3.16 (Sharpe -1.23); Core 1h triplet reached val score -1.69 (Sharpe 1.45); 4h swing twin reached val score -2.01 (Sharpe 0.46); Majors 1h reached val score -2.26 (Sharpe 0.58). **The bar for real genomes: val score above -1.69.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.33 | 4.34 | 2.10 |
| formula | 2.30 | 2.52 | 1.89 |
| style | 3.06 | 0.69 | 0.39 |

## What works with what (ledger after 61 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Last 15 min push + News: Lawsuits & fraud (-0.00); Coin news tone 7d + Volatility regime (-0.00); Weekday sin + XS rank 30d return (-0.00); Coin Wikipedia attention + S&P 500 5d return (-0.00).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1286.66); DeFi TVL 7d change + Fear & Greed level (-255.61); 10y yield 5d change + US dollar 5d change (-249.66); 10y yield 5d change + Return 4h (-220.64); Buying pressure 1h + Nasdaq 5d return (-211.24); Fear & Greed level + S&P 500 20d return (-199.45).

**Placebo check:** moon-phase inputs rank 9 and 64 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Wikipedia attention 7d change, Kurtosis 7d, ADX trend strength, Regression projection 3d->1d, BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 150 | 7.30 | -0.39 |
| 1 | 180 | 5.55 | -2.95 |
| 2 | 140 | 8.37 | 0.26 |
| 3 | 230 | 0.37 | -1.26 |
| 4 | 120 | 4.84 | -0.20 |
| 5 | 530 | 2.61 | -1.50 |
| 6 | 290 | 5.28 | -0.85 |
| 7 | 250 | 4.50 | -1.77 |
| 8 | 160 | 5.83 | -0.56 |
| 9 | 140 | 4.77 | 0.15 |
| 10 | 420 | 1.80 | -0.87 |
| 11 | 640 | 3.69 | -0.93 |
| 12 | 260 | 7.03 | -1.00 |
| 13 | 270 | 2.77 | -1.69 |
| 14 | 200 | 6.97 | -0.01 |
| 15 | 190 | 1.92 | -1.03 |
| 16 | 190 | 0.38 | -1.09 |
| 17 | 190 | 0.67 | -1.06 |
| 18 | 820 | 2.98 | -1.44 |
| 19 | 90 | 6.60 | -0.11 |
| 20 | 140 | 7.46 | -0.18 |
| 21 | 180 | 9.35 | -2.90 |
| 22 | 130 | 7.74 | 0.38 |
| 23 | 240 | 0.30 | -1.31 |
| 24 | 110 | 6.98 | 0.24 |
| 25 | 700 | 1.33 | -1.56 |
| 26 | 370 | 6.55 | -0.81 |
| 27 | 290 | 2.26 | -1.87 |
| 28 | 220 | 4.67 | -2.28 |
| 29 | 160 | 3.03 | 0.21 |
| 30 | 670 | 10.01 | -0.46 |
| 31 | 690 | 9.64 | -2.73 |
| 32 | 700 | 6.35 | -1.93 |
| 33 | 1470 | 5.40 | -0.27 |
| 34 | 960 | 6.18 | -0.52 |
| 35 | 2740 | 4.68 | -1.21 |
| 36 | 1940 | 7.15 | -0.57 |
| 37 | 980 | 4.91 | -1.00 |
| 38 | 850 | 7.85 | -0.96 |
| 39 | 1040 | 6.48 | 0.01 |
| 40 | 190 | 7.36 | -0.81 |
| 41 | 250 | 8.45 | -2.81 |
| 42 | 180 | 5.45 | 0.23 |
| 43 | 290 | 4.73 | -1.54 |
| 44 | 180 | 5.39 | 0.15 |
| 45 | 670 | 3.39 | -1.47 |
| 46 | 170 | 2.23 | -1.24 |
| 47 | 150 | 0.86 | -2.07 |
| 48 | 150 | 8.64 | -0.34 |
| 49 | 100 | 7.14 | -0.22 |
| 50 | 420 | 17.57 | -0.71 |
| 51 | 370 | 9.63 | -3.04 |
| 52 | 310 | 11.99 | -0.54 |
| 53 | 520 | 4.93 | -2.10 |
| 54 | 270 | 10.45 | -0.08 |
| 55 | 720 | 6.13 | -1.22 |
| 56 | 580 | 4.36 | -1.45 |
| 57 | 370 | 7.66 | -2.83 |
| 58 | 360 | 7.10 | -3.27 |
| 59 | 270 | 7.56 | -3.67 |
| 60 | 2040 | 7.67 | -2.37 |
| 61 | 2680 | 4.79 | -1.27 |
| 62 | 910 | 11.21 | -0.76 |
| 63 | 1140 | 15.73 | -2.75 |
| 64 | 940 | 10.83 | -1.01 |
| 65 | 170 | 3.99 | -1.67 |
| 66 | 660 | 1.25 | -1.07 |
| 67 | 150 | 6.55 | -2.29 |
| 68 | 210 | 15.22 | -0.47 |
| 69 | 100 | 10.25 | -0.30 |
| 70 | 220 | 8.01 | -1.07 |
| 71 | 310 | 8.52 | -2.45 |
| 72 | 390 | 0.95 | -1.07 |
| 73 | 710 | 1.44 | -1.43 |
| 74 | 170 | 5.26 | 0.06 |
| 75 | 310 | 2.17 | -2.04 |
| 76 | 270 | 6.37 | -0.04 |
| 77 | 400 | 3.18 | -1.47 |
| 78 | 730 | 1.01 | -1.31 |
| 79 | 170 | 4.11 | 0.28 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 26 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Return 7d | buy high, sell low | 0.8 | 2.1 | +108% |
| Hour sin | sell high, buy low | 2.0 | 0.5 | +27% |
| Hour cos | buy high, sell low | 2.0 | 0.5 | +27% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.4 | 1.0 | +49% |
| Ichimoku cloud distance | buy high, sell low | 0.7 | 1.7 | +88% |
| Market dispersion | buy high, sell low | 1.9 | 0.5 | +27% |
| Distance from 7d mean | buy high, sell low | 1.1 | 1.1 | +59% |
| Donchian position | buy high, sell low | 1.0 | 1.2 | +60% |
| Halving cycle cos | buy high, sell low | 0.6 | 1.5 | +89% |
| 10y yield 5d change | sell high, buy low | 1.9 | 0.0 | +0% |
| Same-hour seasonality 60d | buy high, sell low | 0.9 | 1.0 | +46% |
| Regression slope 14d | buy high, sell low | 0.1 | 1.7 | +86% |
| VIX level | buy high, sell low | 0.6 | 1.0 | +47% |
| Wikipedia crypto attention | buy high, sell low | 0.2 | 1.4 | +82% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.4 | 0.0 | +1% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 1.3 | 0.0 | +0% |
| Weekday cos | sell high, buy low | 0.5 | 0.7 | +41% |
| Elliott phase cos | buy high, sell low | 0.5 | 0.7 | +15% |
| Hacker News crypto attention | buy high, sell low | 0.5 | 0.6 | +36% |
| Stablecoin supply 7d change | buy high, sell low | 0.0 | 1.0 | +61% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 6.71 luck checks failed on average, 385 beat the null, 0 passed all, their 40 best by practice score made a median +0.9% on the test (60% positive), best val score 0.38; without: 1200 genomes, 7.26 luck checks failed on average, 246 beat the null, 0 passed all, their 40 best by practice score made a median +4.1% on the test (80% positive), best val score -0.14.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +1.1% median on the test, 300 beat the null; without the data +1.4% median on the test, 258 beat the null.
