# Overnight research leaderboard

History 2020-01-08 to 2026-10-28 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-28 to 2026-12-27** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.15.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.0% | 1.46 | 4.9% |
| Buy & hold, all 50 equal weight | -40.2% | -3.96 | 47.7% |
| Buy & hold, BTC | -39.0% | -4.07 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 1.85 | 1.96 | 1.74 | 0.30 | 10.8% | +8.4% | 2.26 | 5.4% | 78% | -0.18 | 44% |
| 2 | Core 1h triplet 14 (crossbred) | neural | 1.64 | 1.88 | 1.41 | 0.26 | 11.8% | +2.0% | 0.79 | 8.1% | 65% | 0.10 | 42% |
| 3 | Bot styles 19 (crossbred) | neural | 1.83 | 2.05 | 1.60 | 0.35 | 9.3% | +6.7% | 2.30 | 4.6% | 74% | -0.04 | 38% |
| 4 | Recent year 1h 52 (chop) | neural | 2.13 | 2.47 | 1.79 | 0.60 | 14.6% | +2.0% | 0.61 | 7.5% | 76% | 0.05 | 49% |
| 5 | Core 1h 4 (crossbred) | neural | 1.48 | 1.39 | 1.56 | 0.09 | 13.1% | -0.9% | -0.14 | 9.3% | 69% | 0.06 | 45% |
| 6 | 4h swing 24 (crossbred) | neural | 1.95 | 1.63 | 2.26 | 0.16 | 13.1% | +11.4% | 2.96 | 5.0% | 78% | -0.08 | 49% |
| 7 | Bot styles 19 (crossbred) | neural | 1.78 | 2.15 | 1.41 | 0.41 | 9.2% | -5.9% | -2.25 | 10.5% | 69% | 0.07 | 35% |
| 8 | Recent year 1h 52 (chop) | neural | 2.05 | 2.11 | 1.99 | 0.38 | 13.2% | -3.0% | -0.72 | 8.1% | 80% | 0.11 | 48% |
| 9 | past best | neural | 1.98 | 2.07 | 1.88 | 0.36 | 13.9% | -2.6% | -0.61 | 11.6% | 74% | 0.10 | 47% |
| 10 | Recent year 1h 52 (chop) | neural | 1.88 | 1.67 | 2.09 | 0.17 | 13.5% | -8.1% | -1.77 | 16.3% | 76% | 0.18 | 48% |
| 11 | Recent year 4h 59 (crossbred) | neural | 1.73 | 1.82 | 1.65 | 0.23 | 14.4% | +8.9% | 2.81 | 8.0% | 81% | 0.05 | 48% |
| 12 | past best | neural | 1.81 | 1.18 | 2.45 | 0.05 | 14.4% | -0.6% | -0.06 | 11.4% | 72% | 0.07 | 48% |
| 13 | Recent year 1h 52 (chop) | neural | 2.13 | 2.17 | 2.10 | 0.42 | 11.4% | -8.0% | -2.11 | 15.5% | 74% | 0.18 | 44% |
| 14 | past best | neural | 1.71 | 2.05 | 1.38 | 0.35 | 12.8% | +8.0% | 2.29 | 4.8% | 67% | 0.02 | 47% |
| 15 | Core 1h 4 (crossbred) | neural | 1.90 | 1.61 | 2.20 | 0.15 | 12.0% | +8.3% | 2.05 | 5.7% | 78% | -0.09 | 47% |

Across all 1939 hall-of-fame genomes: median test Sharpe 0.96, 64% positive. Correlation between validation score and test Sharpe: -0.05 (near zero means validation skill did not carry forward).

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
| Funding rate | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Volatility regime | 1.00 |
| Fear & Greed 7d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +20.3% return, Sharpe 4.43, max drawdown 5.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.88·[max(Implied minus realised vol, Funding 7d avg)] +8.36·[Stablecoin supply 7d change] +3.78·[(Elliott phase cos - OBV trend)] +2.80·[BTC 1d move] (every 7d) | 0.76 | 48% | +12.9% | 3.15 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.47 | 70% | +2.3% | 0.69 |
| 3 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.02 | 57% | +15.7% | 5.42 |
| 4 | -0.37·[min(Elliott leg vs prior same-dir, S&P 500 20d return)] +3.04·[Stablecoin supply 7d change] -0.61·[VIX level] (every 3d) | 0.49 | 48% | +62.9% | 4.72 |
| 5 | +4.56·[Stablecoin supply 7d change] +2.18·[(Stablecoin supply 7d change - Coin news tone 7d)] -0.18·[(Bollinger %B - Correlation to BTC 7d)] +1.50·[DeFi TVL 7d change when Autocorrelation 3d > 0] (every 7d) | 1.08 | 56% | +12.8% | 5.03 |
| 6 | -0.63·[Elliott leg vs prior same-dir × Distance from 1d mean] -0.87·[Lag gap vs BTC 4h] +2.15·[S&P 500 20d return × Moon phase sin (placebo)] +2.89·[min(DeFi TVL 7d change, RSI)] (every 7d) | 0.67 | 61% | +9.4% | 2.05 |
| 7 | +1.56·[Return 4h when News: Fed & macro > 0] +3.27·[max(S&P 500 20d return, Stablecoin supply 7d change)] +0.94·[min(Return 1d, BTC 1d move)] +0.21·[Wikipedia crypto attention] (every 7d) | 0.91 | 52% | +13.9% | 3.59 |
| 8 | +1.64·[Fear & Greed level] -0.06·[(Ichimoku cloud distance - Funding carry vs market)] +2.42·[BTC 1d move] +3.17·[OBV trend × BTC hash rate 14d change] (every 7d) | 0.69 | 57% | +2.3% | 0.71 |
| 9 | +1.42·[Coinbase premium shift] +1.06·[(BTC on-chain transactions 7d change - News: Fed & macro)] +1.91·[(Fear & Greed level - XS rank 30d return)] -2.91·[(Ichimoku tenkan-kijun - Stablecoin supply 7d change)] (every 7d) | 0.67 | 48% | +9.4% | 2.98 |
| 10 | +1.46·[News tone 24h × Return 4h] +2.20·[Return 3d when Wikipedia attention 7d change > 0] +1.05·[(Return 3d - Regression projection 3d->1d)] -0.33·[Regression projection 3d->1d × Relative strength 1d] (every 3d) | 0.48 | 54% | -12.5% | -4.01 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +8.9% return, Sharpe 4.30, max drawdown 2.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.22·Funding carry -2.96·BTC lead-lag +1.80·Trend-following -1.30·Mean reversion -0.84·Grid (every 7d) | Bot styles | 0.83 | 65% | +18.4% | 3.79 |
| 2 | +10.82·Funding carry -5.43·Breakout +2.02·Grid +0.97·Pairs / relative value -0.48·Cascade fade (every 7d) | Bot styles | 0.78 | 44% | -0.4% | -0.44 |
| 3 | +32.93·Funding carry +11.69·Grid -5.83·Mean reversion +4.27·RSI reversion +3.39·Trend-following (every 7d) | Core 1h twin | 0.67 | 57% | +5.2% | 3.19 |
| 4 | +10.69·Funding carry +7.33·Grid +6.56·Trend-following -4.70·Breakout -3.64·BTC lead-lag (every 7d) | Past best | 0.96 | 52% | +9.2% | 4.55 |
| 5 | +4.81·Funding carry +3.52·Trend-following +3.00·Cascade fade -2.36·Moving-average trend -2.34·Breakout (every 7d) | Bot styles | 0.99 | 44% | +11.8% | 4.57 |
| 6 | +3.39·Funding carry -2.94·BTC lead-lag +2.59·Trend-following +2.27·Hour-of-day seasonality +1.94·Cascade fade (every 7d) | Bot styles | 0.39 | 52% | +12.5% | 4.28 |
| 7 | +10.17·Funding carry -2.45·BTC lead-lag -1.38·Breakout +1.03·Moving-average trend +0.73·Pairs / relative value (every 7d) | Bot styles | 0.89 | 57% | +8.3% | 2.63 |
| 8 | -2.64·BTC lead-lag +1.27·Trend-following +1.25·Funding carry +1.11·Pairs / relative value +1.10·Moving-average trend (every 7d) | No mirror 4h | 0.74 | 70% | +24.0% | 3.77 |
| 9 | +5.45·Grid +4.79·Trend-following +2.90·Hour-of-day seasonality +1.69·Pairs / relative value -1.67·BTC lead-lag (every 7d) | Bot styles | 0.83 | 56% | +23.8% | 4.35 |
| 10 | +21.69·Funding carry -4.33·Moving-average trend -3.25·RSI reversion -1.85·Hour-of-day seasonality -1.57·Trend-following (every 7d) | Past best | 1.10 | 67% | -1.3% | -2.26 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +2.2% | +2.2% | -4.4% | +2.9% |
| Core 1h twin (all 1h) | +4.6% | +4.4% | +6.3% | +4.5% |
| Core 1h triplet (all 1h) | +9.4% | +9.4% | +8.2% | +9.6% |
| Bot styles (all 1h) | -2.3% | -2.3% | -4.2% | -2.1% |
| 4h swing (all 4h) | +2.6% | +2.6% | -1.5% | +3.3% |
| 4h swing twin (all 4h) | +2.5% | +2.5% | +0.7% | +3.0% |
| Majors 1h (majors 1h) | -4.6% | -4.5% | -4.6% | -4.7% |
| Majors 4h (majors 4h) | -0.4% | -0.4% | -1.2% | -0.0% |
| Alts 1h (alts 1h) | +2.4% | +2.4% | +0.1% | +2.7% |
| Alts 4h (alts 4h) | +6.4% | +6.4% | +3.3% | +6.9% |
| Recent year 1h (all 1h recent) | -3.0% | -3.0% | -6.5% | -2.7% |
| Recent year 4h (all 4h recent) | +7.0% | +7.0% | +5.4% | +7.3% |
| Recent majors (majors 1h recent) | -4.2% | -4.4% | -5.1% | -3.7% |
| Recent alts (alts 1h recent) | -2.1% | -2.1% | -2.6% | -1.9% |
| No mirror 1h (all 1h) | +9.8% | +9.6% | +8.0% | +10.1% |
| No mirror 4h (all 4h) | +12.2% | +12.2% | +6.9% | +12.9% |

Species teams on the test window: neural +4.0%; formula +20.3%; style +8.9%.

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

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1476 |
| val drawdown | big losses in practice | 2349 |
| exposure | barely trading | 201 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 743 |
| months won | one lucky month carrying the rest | 1857 |
| up and down markets | only winning in one market direction | 975 |
| deflated Sharpe | best-of-many-tries luck | 3179 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2336 |
| both coin groups | edge on only a few coins | 935 |
| early and late | edge in only one stretch of time | 1387 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3169 |
| beats null | scores luck alone reaches on scrambled history | 1570 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -3.47 (Sharpe -1.08); Core 1h triplet reached val score -2.48 (Sharpe -0.28); 4h swing twin reached val score -2.53 (Sharpe 0.63); Majors 1h reached val score -2.18 (Sharpe -0.08). **The bar for real genomes: val score above -2.18.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.76 | 2.34 | 2.56 |
| formula | 3.44 | 0.26 | 0.15 |
| style | 2.58 | 1.74 | 0.33 |

## What works with what (ledger after 72 batch(es), older votes fade)

Worked best together: Permutation entropy 2d + Trade size surprise (-0.01); BTC buying pressure 4h + US dollar 5d change (-0.01); Moon phase cos (placebo) + Spot ETF net flows 5d (-0.01); Autocorrelation 3d + Trade size surprise (-0.01); Coin news tone 7d + News: ETF & institutional (-0.02); Hour sin + Last 15 min push (-0.02).

Did not work: Regression projection 3d->1d + Return 1h (-969.77); Fear & Greed 7d change + Fear & Greed level (-504.65); Regression slope 3d + Return 4h (-366.88); DeFi TVL 7d change + Fear & Greed level (-343.97); Regression slope 14d + Return 4h (-261.72); Return 1d + Volatility of volatility (-258.99).

**Placebo check:** moon-phase inputs rank 5 and 86 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Fibonacci level gap, BTC 1d move, Correlation to BTC 7d, Kurtosis 7d, Relative strength 7d, News: ETF & institutional.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 180 | 8.56 | -0.94 |
| 1 | 250 | 4.60 | -2.24 |
| 2 | 180 | 6.21 | -0.94 |
| 3 | 310 | 0.58 | -1.34 |
| 4 | 180 | 2.72 | -0.20 |
| 5 | 770 | 2.60 | -1.68 |
| 6 | 580 | 2.39 | -1.02 |
| 7 | 370 | 3.18 | -1.50 |
| 8 | 350 | 6.35 | -0.72 |
| 9 | 270 | 4.19 | -0.58 |
| 10 | 380 | 1.29 | -1.36 |
| 11 | 680 | 2.13 | -0.80 |
| 12 | 210 | 8.72 | -0.69 |
| 13 | 300 | 2.53 | -2.52 |
| 14 | 160 | 3.40 | -0.06 |
| 15 | 930 | 4.10 | -1.19 |
| 16 | 920 | 3.87 | -0.96 |
| 17 | 920 | 2.16 | -0.88 |
| 18 | 1260 | 2.80 | -1.54 |
| 19 | 270 | 6.28 | -0.07 |
| 20 | 140 | 8.14 | -0.86 |
| 21 | 210 | 7.77 | -2.75 |
| 22 | 160 | 7.98 | -0.39 |
| 23 | 260 | 1.17 | -1.90 |
| 24 | 130 | 7.17 | -0.22 |
| 25 | 540 | 1.34 | -1.55 |
| 26 | 290 | 0.77 | -1.32 |
| 27 | 250 | 4.38 | -1.54 |
| 28 | 210 | 4.72 | -2.58 |
| 29 | 140 | 5.54 | -0.46 |
| 30 | 830 | 10.24 | -1.59 |
| 31 | 820 | 7.47 | -2.92 |
| 32 | 830 | 2.43 | -1.86 |
| 33 | 2060 | 3.32 | -0.36 |
| 34 | 1340 | 7.67 | -1.86 |
| 35 | 2440 | 4.23 | -1.31 |
| 36 | 1890 | 3.72 | -0.78 |
| 37 | 870 | 7.69 | -1.09 |
| 38 | 860 | 8.96 | -2.12 |
| 39 | 1010 | 4.54 | -1.72 |
| 40 | 240 | 8.32 | -0.85 |
| 41 | 240 | 8.54 | -2.81 |
| 42 | 240 | 7.03 | -0.52 |
| 43 | 380 | 0.91 | -1.53 |
| 44 | 200 | 7.14 | -0.59 |
| 45 | 670 | 2.34 | -1.43 |
| 46 | 170 | -0.26 | -1.43 |
| 47 | 160 | 2.13 | -1.64 |
| 48 | 150 | 8.34 | -0.74 |
| 49 | 100 | 6.25 | -0.39 |
| 50 | 350 | 17.88 | -1.60 |
| 51 | 310 | 17.00 | -3.73 |
| 52 | 220 | 9.53 | -0.14 |
| 53 | 360 | 5.48 | -1.34 |
| 54 | 200 | 9.06 | -0.46 |
| 55 | 630 | 4.36 | -2.18 |
| 56 | 320 | 7.28 | -2.27 |
| 57 | 270 | 7.73 | -3.46 |
| 58 | 210 | 6.91 | -4.10 |
| 59 | 170 | 7.82 | -0.30 |
| 60 | 2840 | 8.00 | -2.42 |
| 61 | 3140 | 7.30 | -2.55 |
| 62 | 1030 | 11.43 | -1.57 |
| 63 | 1550 | 15.35 | -3.30 |
| 64 | 1310 | 13.57 | -2.82 |
| 65 | 320 | 7.04 | -1.74 |
| 66 | 580 | 2.80 | -1.71 |
| 67 | 270 | 9.52 | -2.97 |
| 68 | 260 | 14.16 | -1.35 |
| 69 | 150 | 8.85 | -0.33 |
| 70 | 140 | 6.05 | -0.66 |
| 71 | 140 | 6.38 | -3.34 |
| 72 | 150 | 1.53 | -1.32 |
| 73 | 620 | 3.78 | -1.58 |
| 74 | 90 | 4.22 | -0.96 |
| 75 | 270 | 4.59 | -1.82 |
| 76 | 270 | 6.63 | -0.85 |
| 77 | 410 | 0.91 | -1.22 |
| 78 | 650 | 1.69 | -1.81 |
| 79 | 200 | 5.46 | -0.42 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.22). **0 of 106 signals passed** clearly; 18 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Halving cycle cos | buy high, sell low | 0.9 | 1.6 | +96% |
| Hour sin | buy high, sell low | 1.8 | 0.5 | +32% |
| Hour cos | sell high, buy low | 1.8 | 0.5 | +32% |
| Market dispersion | buy high, sell low | 1.6 | 0.4 | +27% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.8 | 1.1 | +56% |
| VIX level | buy high, sell low | 0.3 | 1.5 | +71% |
| Regression slope 14d | buy high, sell low | 0.1 | 1.6 | +90% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 1.5 | +79% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.6 | +37% |
| Stablecoin supply 7d change | buy high, sell low | 0.1 | 1.3 | +77% |
| Elliott phase cos | buy high, sell low | 0.7 | 0.5 | +14% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.7 | 0.5 | +9% |
| Elliott leg extension | buy high, sell low | 0.2 | 0.9 | +42% |
| Elliott leg vs prior same-dir | buy high, sell low | 0.5 | 0.6 | +26% |
| Binance volume surprise | buy high, sell low | 0.4 | 0.7 | +31% |
| Weekday cos | sell high, buy low | 0.1 | 0.9 | +53% |
| Distance from 7d mean | buy high, sell low | 0.0 | 0.9 | +52% |
| Fear & Greed level | buy high, sell low | 0.0 | 0.9 | +56% |
| Weekday sin | sell high, buy low | 0.4 | 0.5 | +27% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.47 luck checks failed on average, 367 beat the null, 0 passed all, their 40 best by practice score made a median +3.8% on the test (72% positive), best val score -0.66; without: 1200 genomes, 6.85 luck checks failed on average, 595 beat the null, 0 passed all, their 40 best by practice score made a median -6.3% on the test (12% positive), best val score -0.14.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +4.0% median on the test, 213 beat the null; without the data -1.6% median on the test, 336 beat the null.
