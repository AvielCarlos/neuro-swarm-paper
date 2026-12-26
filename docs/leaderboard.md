# Overnight research leaderboard

History 2020-01-07 to 2026-10-27 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-27 to 2026-12-26** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.27.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +6.1% | 1.63 | 5.7% |
| Buy & hold, all 50 equal weight | -38.4% | -3.71 | 47.7% |
| Buy & hold, BTC | -38.5% | -4.00 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Alts 1h 44 (crossbred) | neural | 2.56 | 2.82 | 2.29 | 0.78 | 12.2% | +3.6% | 1.07 | 6.2% | 83% | 0.01 | 46% |
| 2 | No mirror 1h 74 (crossbred) | neural | 2.14 | 2.79 | 1.49 | 0.77 | 11.6% | -1.6% | -0.32 | 6.8% | 87% | 0.02 | 42% |
| 3 | past best | neural | 2.46 | 2.65 | 2.28 | 0.69 | 13.3% | +6.2% | 1.69 | 6.6% | 80% | -0.01 | 48% |
| 4 | No mirror 1h 74 (crossbred) | neural | 1.97 | 2.28 | 1.66 | 0.48 | 13.7% | +0.3% | 0.20 | 7.7% | 83% | 0.08 | 44% |
| 5 | 4h swing twin 29 (crossbred) | neural | 1.94 | 2.25 | 1.63 | 0.47 | 10.1% | +10.8% | 2.94 | 7.7% | 70% | -0.03 | 45% |
| 6 | Core 1h triplet 14 (crossbred) | neural | 2.05 | 2.18 | 1.91 | 0.42 | 11.0% | +9.9% | 2.85 | 5.2% | 78% | -0.07 | 38% |
| 7 | Majors 4h 39 (crossbred) | neural | 1.94 | 2.14 | 1.74 | 0.40 | 14.2% | +10.5% | 2.80 | 5.4% | 76% | -0.05 | 45% |
| 8 | past best | neural | 2.29 | 2.33 | 2.26 | 0.51 | 12.0% | +2.0% | 0.63 | 7.4% | 74% | 0.03 | 48% |
| 9 | past best | neural | 2.15 | 1.86 | 2.43 | 0.25 | 10.8% | -5.5% | -1.45 | 8.8% | 78% | 0.12 | 44% |
| 10 | Alts 1h 42 (chop) | neural | 2.11 | 2.58 | 1.63 | 0.66 | 13.9% | +2.3% | 0.70 | 7.9% | 78% | 0.05 | 48% |
| 11 | past best | neural | 2.09 | 2.25 | 1.93 | 0.46 | 8.9% | +7.2% | 2.17 | 5.1% | 80% | -0.07 | 38% |
| 12 | past best | neural | 2.41 | 2.50 | 2.32 | 0.61 | 11.7% | +9.0% | 2.37 | 6.6% | 81% | -0.08 | 48% |
| 13 | Core 1h 4 (crossbred) | neural | 2.05 | 2.39 | 1.71 | 0.55 | 11.3% | +8.8% | 2.31 | 6.0% | 70% | -0.01 | 47% |
| 14 | past best | neural | 2.14 | 2.00 | 2.27 | 0.32 | 8.7% | +2.0% | 0.74 | 6.1% | 76% | 0.04 | 38% |
| 15 | past best | neural | 2.18 | 2.43 | 1.94 | 0.57 | 11.2% | +4.7% | 1.20 | 7.7% | 80% | 0.05 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.39, 75% positive. Correlation between validation score and test Sharpe: -0.03 (near zero means validation skill did not carry forward).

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
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| VIX level | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Long/short account ratio | 1.00 |
| Funding rate | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Regression slope 3d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +5.5% return, Sharpe 3.94, max drawdown 2.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 1.98 | 80% | +14.2% | 4.68 |
| 2 | +3.25·[RSI] +14.52·[Last 15 min push] -0.88·[Fear & Greed 7d change × Variance ratio (Hurst proxy)] +0.68·[Permutation entropy 2d when Relative strength 1d > 0] (every 7d) | 1.10 | 63% | -3.9% | -0.94 |
| 3 | +0.34·[News tone 24h] +1.75·[max(10y yield 5d change, MACD hist)] +0.99·[(Autocorrelation 3d - BTC hash rate 14d change)] -2.01·[(Return 7d - Stablecoin supply 7d change)] (every 7d) | 1.14 | 59% | -4.1% | -1.94 |
| 4 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.66 | 76% | +3.2% | 0.90 |
| 5 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.08 | 59% | +17.4% | 5.22 |
| 6 | +3.43·[(Return 7d - Distance from 7d mean)] +17.95·[Last 15 min push × Hour cos] -2.49·[Permutation entropy 2d] +0.89·[Regression slope 14d when Margin longs vs shorts 7d change > 0] (every 7d) | 0.83 | 56% | +7.6% | 1.67 |
| 7 | +1.24·[Wikipedia attention 7d change when Relative strength 7d > 0] -0.37·[min(BTC on-chain transactions 7d change, BTC implied vol (DVOL))] +12.61·[Last 15 min push when Hour cos > 0] +2.63·[Spot ETF net flows 5d] (every 7d) | 0.84 | 57% | +3.9% | 1.54 |
| 8 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.41 | 65% | +9.8% | 3.32 |
| 9 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.50 | 70% | +5.0% | 1.42 |
| 10 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.23 | 67% | +8.9% | 2.81 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +12.8% return, Sharpe 4.50, max drawdown 3.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -4.22·Hour-of-day seasonality +3.53·Trend-following -3.41·Momentum rotation -2.12·Cascade fade +1.79·Grid (every 7d) | Alts 1h | 0.93 | 57% | +14.3% | 4.65 |
| 2 | +8.45·Funding carry -2.70·Hour-of-day seasonality +2.35·Trend-following -2.30·Breakout -1.73·Moving-average trend (every 3d) | Past best | 1.49 | 57% | +5.3% | 4.04 |
| 3 | -6.51·Hour-of-day seasonality +4.00·Trend-following +3.18·Pairs / relative value +2.24·Cascade fade +2.08·RSI reversion (every 7d) | Bot styles | 0.42 | 43% | +18.6% | 4.82 |
| 4 | +11.54·Funding carry +2.70·Trend-following +2.09·RSI reversion -1.55·Momentum rotation +1.19·Mean reversion (every 3d) | No mirror 1h | 1.39 | 59% | +8.5% | 3.30 |
| 5 | +7.18·Funding carry +5.17·Trend-following +4.97·Grid +3.04·Short-term reversal -2.42·BTC lead-lag (every 7d) | Alts 4h | 1.29 | 59% | +16.7% | 3.56 |
| 6 | -2.80·Hour-of-day seasonality -1.84·Momentum rotation -1.75·BTC lead-lag -1.68·Breakout -1.36·Pairs / relative value (every 7d) | Bot styles | 0.83 | 59% | +13.3% | 3.60 |
| 7 | +6.05·Trend-following -2.40·Funding carry -1.85·Hour-of-day seasonality -1.52·Short-term reversal +1.01·Breakout (every 3d) | Core 1h twin | 0.40 | 50% | +25.6% | 4.32 |
| 8 | +5.42·Trend-following -5.02·Hour-of-day seasonality +4.96·Grid +4.34·Funding carry +1.42·DCA (buy the dip) (every 7d) | Alts 4h | 0.63 | 56% | +24.8% | 4.63 |
| 9 | -8.19·Hour-of-day seasonality +4.81·Cascade fade +4.16·Trend-following -2.26·BTC lead-lag +2.13·DCA (buy the dip) (every 7d) | Bot styles | 0.74 | 46% | +13.6% | 4.02 |
| 10 | +3.43·Funding carry -2.45·Hour-of-day seasonality -1.62·Momentum rotation -1.39·Breakout +1.36·Grid (every 7d) | Bot styles | 0.78 | 59% | +9.9% | 3.96 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +6.6% | +7.3% | +5.0% | +6.7% |
| Core 1h twin (all 1h) | +8.9% | +8.9% | +4.9% | +9.6% |
| Core 1h triplet (all 1h) | +9.6% | +10.5% | +6.1% | +10.2% |
| Bot styles (all 1h) | +7.5% | +7.5% | +6.2% | +7.8% |
| 4h swing (all 4h) | +4.5% | +4.5% | +2.0% | +4.9% |
| 4h swing twin (all 4h) | +9.6% | +9.6% | +7.9% | +10.3% |
| Majors 1h (majors 1h) | +10.8% | +10.8% | +7.3% | +11.1% |
| Majors 4h (majors 4h) | +8.7% | +8.7% | +4.2% | +9.0% |
| Alts 1h (alts 1h) | +3.7% | +3.7% | +1.3% | +4.3% |
| Alts 4h (alts 4h) | +6.9% | +6.9% | +1.7% | +7.7% |
| Recent year 1h (all 1h recent) | +3.0% | +2.9% | +0.6% | +3.2% |
| Recent year 4h (all 4h recent) | -2.9% | -2.9% | -7.0% | -2.5% |
| Recent majors (majors 1h recent) | +3.7% | +3.7% | +1.3% | +3.9% |
| Recent alts (alts 1h recent) | +9.7% | +12.2% | +9.3% | +9.4% |
| No mirror 1h (all 1h) | +1.0% | +1.2% | -2.9% | +1.7% |
| No mirror 4h (all 4h) | +6.0% | +6.0% | +3.1% | +6.5% |

Species teams on the test window: neural +6.1%; formula +5.5%; style +12.8%.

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

3180 genomes scored this batch. 2 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1521 |
| val drawdown | big losses in practice | 1893 |
| exposure | barely trading | 249 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 770 |
| months won | one lucky month carrying the rest | 1802 |
| up and down markets | only winning in one market direction | 1088 |
| deflated Sharpe | best-of-many-tries luck | 3176 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1974 |
| both coin groups | edge on only a few coins | 923 |
| early and late | edge in only one stretch of time | 1439 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2992 |
| beats null | scores luck alone reaches on scrambled history | 2484 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -3.01 (Sharpe -0.43); Core 1h triplet reached val score -0.89 (Sharpe 0.94); 4h swing twin reached val score -1.26 (Sharpe 0.76); Majors 1h reached val score -0.93 (Sharpe 1.18). **The bar for real genomes: val score above -0.89.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.08 | 4.16 | 2.70 |
| formula | 3.94 | 0.61 | 2.30 |
| style | 3.46 | 2.58 | -0.03 |

## What works with what (ledger after 63 batch(es), older votes fade)

Worked best together: Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Coin Wikipedia attention + S&P 500 5d return (-0.00); News: Hacks & exploits + Quarter-hour buying pressure 4h (-0.00); Coin Wikipedia attention + Elliott phase sin (-0.01); Elliott phase cos + Skewness 7d (-0.01); Binance volume surprise + Coin Wikipedia attention (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1087.34); DeFi TVL 7d change + Fear & Greed level (-243.55); Relative strength 7d + Return 1d (-222.81); 10y yield 5d change + US dollar 5d change (-180.38); 10y yield 5d change + Return 4h (-170.35); 10y yield 5d change + Return 1d (-155.33).

**Placebo check:** moon-phase inputs rank 5 and 75 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Fibonacci level gap, BTC 1d move, Regression projection 3d->1d, Ichimoku tenkan-kijun, Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 220 | 9.96 | -0.44 |
| 1 | 230 | 6.82 | -2.81 |
| 2 | 220 | 4.59 | 0.22 |
| 3 | 350 | 2.19 | -1.40 |
| 4 | 190 | 5.94 | 0.23 |
| 5 | 610 | 2.10 | -1.67 |
| 6 | 150 | 5.28 | -1.12 |
| 7 | 140 | 3.59 | -1.72 |
| 8 | 140 | 7.26 | -0.32 |
| 9 | 90 | 4.02 | -0.24 |
| 10 | 400 | 1.23 | -1.50 |
| 11 | 710 | 2.46 | -1.53 |
| 12 | 220 | 6.05 | -0.58 |
| 13 | 310 | 5.86 | -1.12 |
| 14 | 180 | 6.66 | 0.37 |
| 15 | 620 | 1.84 | -1.26 |
| 16 | 620 | 1.45 | -1.11 |
| 17 | 620 | 3.58 | -1.03 |
| 18 | 970 | 2.84 | -1.53 |
| 19 | 190 | 6.31 | 0.19 |
| 20 | 130 | 3.60 | -0.64 |
| 21 | 130 | 7.78 | -2.46 |
| 22 | 130 | 7.13 | 0.12 |
| 23 | 130 | 3.32 | -1.33 |
| 24 | 90 | 5.25 | -0.06 |
| 25 | 620 | 3.55 | -1.50 |
| 26 | 150 | 6.30 | -1.46 |
| 27 | 140 | 2.92 | -2.14 |
| 28 | 140 | 1.59 | -1.26 |
| 29 | 90 | 4.28 | 0.43 |
| 30 | 800 | 9.05 | -0.38 |
| 31 | 830 | 10.26 | -2.91 |
| 32 | 840 | 6.64 | -0.79 |
| 33 | 2120 | 6.96 | -0.75 |
| 34 | 1340 | 5.01 | -0.55 |
| 35 | 2120 | 2.22 | -1.45 |
| 36 | 730 | 4.84 | -0.73 |
| 37 | 470 | 0.92 | -1.82 |
| 38 | 460 | 8.93 | -0.92 |
| 39 | 400 | 6.06 | -0.21 |
| 40 | 170 | 7.17 | -0.42 |
| 41 | 250 | 4.95 | -2.73 |
| 42 | 190 | 8.65 | 0.21 |
| 43 | 290 | 2.72 | -1.58 |
| 44 | 170 | 4.24 | 0.75 |
| 45 | 750 | 3.47 | -1.48 |
| 46 | 390 | 2.21 | -1.12 |
| 47 | 330 | 6.87 | -2.04 |
| 48 | 220 | 9.78 | -0.08 |
| 49 | 190 | 6.62 | -0.00 |
| 50 | 170 | 13.57 | -0.33 |
| 51 | 170 | 10.40 | -3.16 |
| 52 | 120 | 10.30 | -0.19 |
| 53 | 130 | 3.85 | -2.97 |
| 54 | 90 | 9.56 | -0.04 |
| 55 | 700 | 3.70 | -1.05 |
| 56 | 410 | 6.22 | -1.71 |
| 57 | 310 | 6.85 | -2.12 |
| 58 | 210 | 7.97 | -3.10 |
| 59 | 210 | 9.40 | -0.02 |
| 60 | 1220 | 7.26 | -1.47 |
| 61 | 1720 | 6.05 | -0.54 |
| 62 | 560 | 9.96 | -0.88 |
| 63 | 680 | 13.56 | -3.04 |
| 64 | 490 | 9.90 | -1.30 |
| 65 | 310 | 7.27 | -2.31 |
| 66 | 570 | 4.87 | -0.89 |
| 67 | 270 | 7.42 | -2.09 |
| 68 | 250 | 15.79 | -0.51 |
| 69 | 150 | 8.74 | -0.55 |
| 70 | 250 | 7.87 | -0.49 |
| 71 | 270 | 5.89 | -2.18 |
| 72 | 410 | 2.00 | -1.04 |
| 73 | 650 | 0.36 | -1.83 |
| 74 | 190 | 4.52 | 0.57 |
| 75 | 310 | 2.84 | -1.75 |
| 76 | 200 | 5.31 | -0.40 |
| 77 | 390 | -0.15 | -1.27 |
| 78 | 710 | 1.92 | -1.88 |
| 79 | 170 | 4.67 | -0.10 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 23 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour sin | buy high, sell low | 1.9 | 0.5 | +32% |
| Hour cos | buy high, sell low | 1.9 | 0.5 | +32% |
| Market dispersion | buy high, sell low | 1.6 | 0.8 | +53% |
| Halving cycle cos | buy high, sell low | 0.5 | 1.5 | +93% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.0 | 0.8 | +42% |
| Regression slope 14d | buy high, sell low | 0.0 | 1.7 | +92% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.1 | 0.3 | +15% |
| VIX level | buy high, sell low | 0.2 | 1.2 | +57% |
| Stablecoin supply 7d change | buy high, sell low | 0.0 | 1.3 | +82% |
| Long/short account ratio | sell high, buy low | 0.8 | 0.5 | +4% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 1.1 | +62% |
| Elliott phase cos | buy high, sell low | 0.6 | 0.5 | +13% |
| Weekday cos | sell high, buy low | 0.2 | 0.7 | +42% |
| Wikipedia crypto attention | buy high, sell low | 0.1 | 0.8 | +47% |
| Distance from 7d mean | buy high, sell low | 0.2 | 0.6 | +33% |
| Donchian position | buy high, sell low | 0.0 | 0.7 | +35% |
| Funding 7d avg | sell high, buy low | 0.3 | 0.3 | +9% |
| Weekday sin | sell high, buy low | 0.2 | 0.4 | +21% |
| VIX 5d change | buy high, sell low | 0.2 | 0.3 | +14% |
| Implied minus realised vol | sell high, buy low | 0.2 | 0.2 | +6% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.33 luck checks failed on average, 131 beat the null, 1 passed all, their 40 best by practice score made a median +4.1% on the test (78% positive), best val score 0.3; without: 1200 genomes, 7.55 luck checks failed on average, 46 beat the null, 0 passed all, their 40 best by practice score made a median +4.0% on the test (78% positive), best val score -0.04.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +1.8% median on the test, 88 beat the null; without the data +3.2% median on the test, 110 beat the null.
