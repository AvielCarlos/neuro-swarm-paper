# Overnight research leaderboard

History 2020-01-07 to 2026-10-27 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-27 to 2026-12-26** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.24.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +5.0% | 1.54 | 4.9% |
| Buy & hold, all 50 equal weight | -39.3% | -3.83 | 47.7% |
| Buy & hold, BTC | -38.7% | -4.02 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.29 | 2.36 | 2.21 | 0.53 | 11.2% | +9.2% | 2.27 | 5.3% | 65% | -0.05 | 47% |
| 2 | Bot styles 19 (crossbred) | neural | 2.42 | 2.69 | 2.15 | 0.72 | 8.5% | +4.0% | 1.35 | 4.9% | 70% | -0.01 | 45% |
| 3 | Bot styles 19 (crossbred) | neural | 2.11 | 2.24 | 1.98 | 0.46 | 14.2% | -0.6% | -0.08 | 7.3% | 80% | 0.06 | 40% |
| 4 | No mirror 1h 70 (bull) | neural | 1.96 | 1.48 | 2.44 | 0.11 | 12.1% | +1.1% | 0.39 | 6.9% | 70% | 0.08 | 48% |
| 5 | Bot styles 19 (crossbred) | neural | 2.02 | 2.24 | 1.79 | 0.46 | 14.9% | +9.4% | 2.37 | 6.1% | 72% | -0.12 | 43% |
| 6 | Recent year 1h 54 (crossbred) | neural | 1.92 | 2.02 | 1.83 | 0.33 | 8.5% | -2.6% | -0.62 | 11.5% | 74% | 0.05 | 43% |
| 7 | Alts 1h 42 (chop) | neural | 1.86 | 1.72 | 2.00 | 0.19 | 12.9% | +10.4% | 2.34 | 7.6% | 72% | -0.09 | 47% |
| 8 | No mirror 4h 79 (crossbred) | neural | 2.00 | 2.30 | 1.70 | 0.50 | 12.7% | +2.7% | 0.92 | 8.6% | 74% | 0.07 | 43% |
| 9 | Bot styles 19 (crossbred) | neural | 2.21 | 2.36 | 2.06 | 0.53 | 8.7% | +8.6% | 3.01 | 4.0% | 74% | -0.07 | 32% |
| 10 | 4h swing twin 29 (crossbred) | neural | 1.93 | 2.16 | 1.70 | 0.41 | 13.5% | +11.8% | 2.97 | 5.1% | 72% | -0.07 | 43% |
| 11 | Alts 1h 44 (crossbred) | neural | 1.53 | 1.46 | 1.60 | 0.10 | 13.4% | +4.2% | 1.23 | 9.1% | 74% | 0.01 | 44% |
| 12 | Core 1h 4 (crossbred) | neural | 1.83 | 1.73 | 1.93 | 0.20 | 12.0% | +5.0% | 1.28 | 6.3% | 67% | -0.02 | 49% |
| 13 | Bot styles 19 (crossbred) | neural | 2.15 | 2.41 | 1.89 | 0.56 | 14.3% | +10.8% | 2.82 | 5.2% | 76% | -0.11 | 47% |
| 14 | Core 1h 4 (crossbred) | neural | 1.82 | 1.72 | 1.91 | 0.19 | 14.9% | -4.6% | -1.04 | 10.1% | 69% | 0.14 | 48% |
| 15 | Bot styles 19 (crossbred) | neural | 2.31 | 2.66 | 1.96 | 0.70 | 11.5% | +12.7% | 2.97 | 6.1% | 72% | -0.10 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.22, 72% positive. Correlation between validation score and test Sharpe: 0.19 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| VIX level | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Long/short account ratio | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Funding rate | 1.00 |
| XS rank 1d return | 1.00 |
| Volatility regime | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.8% return, Sharpe 3.42, max drawdown 3.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 1.92 | 78% | +14.2% | 4.68 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.61 | 74% | +3.2% | 0.89 |
| 3 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 0.87 | 56% | +16.3% | 4.62 |
| 4 | +0.34·[News tone 24h] +1.75·[max(10y yield 5d change, MACD hist)] +0.99·[(Autocorrelation 3d - BTC hash rate 14d change)] -2.01·[(Return 7d - Stablecoin supply 7d change)] (every 7d) | 0.97 | 52% | -4.5% | -2.42 |
| 5 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.44 | 70% | +10.2% | 3.44 |
| 6 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] (every bar) | 1.54 | 67% | +11.1% | 2.65 |
| 7 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.28 | 67% | +9.2% | 2.88 |
| 8 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.54 | 76% | +5.0% | 1.42 |
| 9 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] (every bar) | 1.38 | 67% | +13.4% | 4.90 |
| 10 | +5.17·[(Fear & Greed level - Distance from 7d mean)] +0.66·[Fear & Greed level × News: Hacks & exploits] +2.12·[max(Weekday sin, Return 1d)] +1.34·[Autocorrelation 3d] (every 7d) | 0.91 | 63% | +11.3% | 1.91 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +4.4% return, Sharpe 4.09, max drawdown 1.4%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.76·Funding carry -2.42·Cascade fade +1.99·Mean reversion +1.68·Momentum rotation -1.55·Grid (every 3d) | Majors 4h | 0.78 | 48% | -0.7% | -0.68 |
| 2 | +19.66·Funding carry -9.32·RSI reversion +6.42·Short-term reversal +4.74·DCA (buy the dip) -4.44·Grid (every 7d) | No mirror 1h | 0.32 | 43% | -2.0% | -1.90 |
| 3 | +7.34·Funding carry -3.84·Short-term reversal +1.96·Grid -1.30·Momentum rotation -1.23·Moving-average trend (every 3d) | Recent majors | 0.70 | 46% | +1.8% | 2.67 |
| 4 | +7.62·Funding carry +2.98·Grid -2.61·Pairs / relative value -2.57·RSI reversion +2.41·Breakout (every 7d) | Past best | 0.45 | 44% | +4.6% | 2.63 |
| 5 | +18.21·Funding carry -6.46·RSI reversion -5.68·Grid +3.34·Short-term reversal +3.32·Mean reversion (every 7d) | No mirror 1h | 0.81 | 46% | +18.5% | 4.26 |
| 6 | +21.50·Funding carry -7.92·RSI reversion +4.82·DCA (buy the dip) -4.55·Grid +4.37·Cascade fade (every 7d) | No mirror 1h | 0.40 | 41% | +0.4% | 0.36 |
| 7 | +20.94·Funding carry +7.77·Momentum rotation -7.45·RSI reversion +4.76·DCA (buy the dip) +4.41·Cascade fade (every 7d) | No mirror 1h | 0.41 | 41% | +1.4% | 1.07 |
| 8 | +5.05·Trend-following -2.24·Grid -1.57·Cascade fade -1.36·Momentum rotation -1.32·Hour-of-day seasonality (every 3d) | Past best | 0.40 | 44% | +12.2% | 4.30 |
| 9 | +11.42·Funding carry +7.93·Momentum rotation +3.65·Trend-following -3.27·BTC lead-lag +2.73·Pairs / relative value (every 3d) | Past best | 0.60 | 50% | +5.3% | 4.18 |
| 10 | +3.82·Trend-following -3.69·RSI reversion -2.30·Pairs / relative value +1.88·Grid -1.40·Short-term reversal (every 7d) | Bot styles | 0.59 | 46% | +15.5% | 3.69 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -0.6% | -0.6% | +0.0% | -0.6% |
| Core 1h twin (all 1h) | +9.1% | +9.1% | +6.5% | +9.5% |
| Core 1h triplet (all 1h) | +12.7% | +13.8% | +8.9% | +13.5% |
| Bot styles (all 1h) | +4.3% | +5.0% | +1.5% | +4.5% |
| 4h swing (all 4h) | +7.4% | +7.4% | +4.1% | +7.7% |
| 4h swing twin (all 4h) | +13.8% | +13.8% | +9.5% | +14.5% |
| Majors 1h (majors 1h) | +1.1% | +2.2% | -0.3% | +1.1% |
| Majors 4h (majors 4h) | +7.7% | +7.7% | +4.0% | +8.2% |
| Alts 1h (alts 1h) | +4.6% | +5.8% | +1.9% | +5.1% |
| Alts 4h (alts 4h) | +3.8% | +3.8% | +0.7% | +4.2% |
| Recent year 1h (all 1h recent) | -3.0% | -3.0% | -3.8% | -2.8% |
| Recent year 4h (all 4h recent) | +3.7% | +3.7% | +9.9% | +3.2% |
| Recent majors (majors 1h recent) | +6.4% | +5.8% | +4.8% | +6.7% |
| Recent alts (alts 1h recent) | +6.8% | +7.2% | +6.9% | +7.3% |
| No mirror 1h (all 1h) | +3.1% | +2.7% | -0.6% | +3.7% |
| No mirror 4h (all 4h) | +5.0% | +5.0% | +1.1% | +5.4% |

Species teams on the test window: neural +5.0%; formula +7.8%; style +4.4%.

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
| val Sharpe | weak practice score | 1711 |
| val drawdown | big losses in practice | 2116 |
| exposure | barely trading | 189 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 989 |
| months won | one lucky month carrying the rest | 1997 |
| up and down markets | only winning in one market direction | 1283 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2303 |
| both coin groups | edge on only a few coins | 1183 |
| early and late | edge in only one stretch of time | 1648 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3102 |
| beats null | scores luck alone reaches on scrambled history | 3161 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -0.39 (Sharpe 1.89); Core 1h triplet reached val score -1.32 (Sharpe 0.41); 4h swing twin reached val score -1.60 (Sharpe 0.19); Majors 1h reached val score -2.02 (Sharpe 0.13). **The bar for real genomes: val score above -0.39.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.80 | 2.94 | 2.60 |
| formula | 3.52 | 1.64 | 1.65 |
| style | 2.78 | 1.23 | -0.33 |

## What works with what (ledger after 66 batch(es), older votes fade)

Worked best together: Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); News: Hacks & exploits + Quarter-hour buying pressure 4h (-0.00); Coin Wikipedia attention + Elliott phase cos (-0.01); Coin Wikipedia attention + Moon phase sin (placebo) (-0.01); Quarter-hour buying pressure 4h + Return 3d (-0.02); Permutation entropy 2d + Trade size surprise (-0.02).

Did not work: Fear & Greed 7d change + Fear & Greed level (-899.04); MACD hist + Return 7d (-357.33); DeFi TVL 7d change + Fear & Greed level (-238.24); Distance from 1d mean + Return 7d (-225.60); Return 1h + Return 7d (-166.63); Hour sin + Return 7d (-165.56).

**Placebo check:** moon-phase inputs rank 5 and 76 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Wikipedia attention 7d change, ADX trend strength, Fibonacci level gap, Ichimoku tenkan-kijun, Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 6.92 | -0.35 |
| 1 | 120 | 5.56 | -2.70 |
| 2 | 120 | 7.89 | -0.72 |
| 3 | 130 | 0.58 | -1.86 |
| 4 | 90 | 3.64 | -0.30 |
| 5 | 700 | 3.78 | -1.23 |
| 6 | 380 | 1.48 | -1.65 |
| 7 | 300 | 2.72 | -2.08 |
| 8 | 220 | 7.77 | -0.81 |
| 9 | 170 | 4.98 | -0.47 |
| 10 | 380 | 2.23 | -1.69 |
| 11 | 590 | 1.54 | -1.85 |
| 12 | 240 | 7.50 | -0.84 |
| 13 | 250 | 2.02 | -1.38 |
| 14 | 180 | 7.65 | -0.36 |
| 15 | 450 | 0.33 | -1.45 |
| 16 | 440 | 0.81 | -1.55 |
| 17 | 440 | 3.06 | -2.08 |
| 18 | 850 | 2.66 | -1.39 |
| 19 | 120 | 5.75 | -0.08 |
| 20 | 180 | 7.14 | -0.45 |
| 21 | 230 | 7.65 | -2.92 |
| 22 | 170 | 8.23 | -0.83 |
| 23 | 270 | 1.95 | -1.81 |
| 24 | 160 | 3.23 | -0.73 |
| 25 | 640 | 1.80 | -1.81 |
| 26 | 410 | 0.68 | -1.56 |
| 27 | 270 | 3.30 | -2.20 |
| 28 | 270 | -0.92 | -1.89 |
| 29 | 200 | 4.08 | -0.27 |
| 30 | 660 | 8.49 | -1.43 |
| 31 | 690 | 7.92 | -2.42 |
| 32 | 690 | 5.26 | -1.92 |
| 33 | 1460 | 1.50 | 0.03 |
| 34 | 960 | 6.14 | -0.58 |
| 35 | 2400 | 2.13 | -0.92 |
| 36 | 1850 | 1.77 | -0.79 |
| 37 | 860 | 7.46 | -1.59 |
| 38 | 870 | 9.28 | -1.58 |
| 39 | 980 | 6.01 | -0.74 |
| 40 | 190 | 9.04 | -1.21 |
| 41 | 280 | 6.95 | -2.55 |
| 42 | 200 | 8.68 | -0.49 |
| 43 | 340 | 0.74 | -1.92 |
| 44 | 190 | 7.64 | -0.26 |
| 45 | 690 | 2.28 | -1.66 |
| 46 | 340 | 4.69 | -1.48 |
| 47 | 290 | 3.13 | -2.11 |
| 48 | 210 | 8.24 | -1.12 |
| 49 | 160 | 7.26 | -0.77 |
| 50 | 170 | 14.31 | -1.28 |
| 51 | 170 | 11.96 | -3.59 |
| 52 | 120 | 8.02 | -0.51 |
| 53 | 130 | 7.90 | -2.99 |
| 54 | 90 | 8.03 | -0.25 |
| 55 | 490 | 4.81 | -1.35 |
| 56 | 280 | 7.68 | -1.59 |
| 57 | 240 | 8.00 | -2.69 |
| 58 | 150 | 8.19 | -0.69 |
| 59 | 180 | 8.44 | -2.77 |
| 60 | 1490 | 6.57 | -0.63 |
| 61 | 1930 | 8.02 | -1.12 |
| 62 | 560 | 9.75 | -1.65 |
| 63 | 860 | 11.09 | -3.48 |
| 64 | 630 | 10.63 | -2.43 |
| 65 | 400 | 6.88 | -2.59 |
| 66 | 740 | 5.73 | -2.25 |
| 67 | 330 | 9.01 | -2.75 |
| 68 | 330 | 14.61 | -1.63 |
| 69 | 200 | 8.72 | -0.77 |
| 70 | 360 | 5.59 | -0.23 |
| 71 | 380 | 8.27 | -2.57 |
| 72 | 590 | 0.22 | -1.02 |
| 73 | 810 | 1.92 | -1.71 |
| 74 | 260 | 4.44 | -0.74 |
| 75 | 270 | 4.73 | -2.16 |
| 76 | 270 | 6.92 | -1.05 |
| 77 | 400 | 2.23 | -1.57 |
| 78 | 640 | 1.99 | -1.75 |
| 79 | 190 | 3.09 | -0.26 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.73). **0 of 106 signals passed** clearly; 9 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour cos | sell high, buy low | 1.9 | 0.5 | +30% |
| Halving cycle cos | buy high, sell low | 0.8 | 1.3 | +83% |
| VIX level | buy high, sell low | 0.3 | 1.6 | +75% |
| Market dispersion | buy high, sell low | 1.6 | 0.2 | +16% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.3 | 0.5 | +28% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.1 | 0.6 | +36% |
| Regression slope 14d | buy high, sell low | 0.1 | 1.4 | +80% |
| Binance volume surprise | buy high, sell low | 0.1 | 1.2 | +66% |
| Elliott phase cos | buy high, sell low | 0.6 | 0.6 | +16% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.9 | 0.1 | +2% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 8.1 luck checks failed on average, 2 beat the null, 0 passed all, their 40 best by practice score made a median +3.0% on the test (82% positive), best val score -0.23; without: 1200 genomes, 7.99 luck checks failed on average, 2 beat the null, 0 passed all, their 40 best by practice score made a median +5.2% on the test (72% positive), best val score -0.25.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +4.1% median on the test, 123 beat the null; without the data +3.2% median on the test, 48 beat the null.
