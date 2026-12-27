# Overnight research leaderboard

History 2020-01-07 to 2026-10-27 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-27 to 2026-12-26** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.15.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.6% | 1.44 | 4.3% |
| Buy & hold, all 50 equal weight | -39.6% | -3.87 | 47.7% |
| Buy & hold, BTC | -38.4% | -3.98 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | No mirror 1h 74 (crossbred) | neural | 2.09 | 2.37 | 1.82 | 0.54 | 9.2% | +8.9% | 3.19 | 4.3% | 81% | 0.01 | 34% |
| 2 | past best | neural | 1.89 | 1.82 | 1.96 | 0.23 | 9.1% | +7.4% | 2.63 | 3.9% | 70% | -0.03 | 35% |
| 3 | No mirror 1h 74 (crossbred) | neural | 1.82 | 1.86 | 1.78 | 0.25 | 12.9% | +0.4% | 0.24 | 6.7% | 70% | 0.03 | 33% |
| 4 | 4h swing twin 29 (crossbred) | neural | 1.90 | 2.02 | 1.78 | 0.33 | 13.8% | +2.4% | 0.76 | 6.9% | 76% | 0.08 | 46% |
| 5 | Bot styles 19 (crossbred) | neural | 1.76 | 1.75 | 1.77 | 0.20 | 11.9% | -2.1% | -0.51 | 9.1% | 69% | 0.10 | 48% |
| 6 | 4h swing twin 29 (crossbred) | neural | 1.91 | 2.04 | 1.78 | 0.34 | 9.5% | +10.4% | 2.72 | 6.0% | 76% | -0.17 | 44% |
| 7 | Majors 1h 30 (bull) | neural | 1.82 | 1.46 | 2.18 | 0.10 | 12.6% | -1.2% | -0.35 | 8.6% | 67% | 0.15 | 38% |
| 8 | past best | neural | 1.94 | 1.89 | 2.00 | 0.26 | 13.7% | +9.7% | 2.65 | 6.2% | 74% | -0.04 | 46% |
| 9 | Bot styles 19 (crossbred) | neural | 2.08 | 2.17 | 1.98 | 0.42 | 9.9% | -3.2% | -1.07 | 7.7% | 81% | 0.06 | 37% |
| 10 | Core 1h 4 (crossbred) | neural | 2.16 | 2.31 | 2.00 | 0.50 | 12.0% | +5.7% | 1.61 | 5.8% | 76% | -0.01 | 45% |
| 11 | Core 1h 4 (crossbred) | neural | 1.77 | 1.68 | 1.87 | 0.17 | 11.1% | +0.1% | 0.11 | 5.6% | 65% | 0.07 | 37% |
| 12 | Bot styles 19 (crossbred) | neural | 1.61 | 1.62 | 1.60 | 0.15 | 17.5% | +18.6% | 4.55 | 5.1% | 69% | -0.09 | 48% |
| 13 | Majors 1h 34 (crossbred) | neural | 1.80 | 1.98 | 1.62 | 0.31 | 14.1% | +5.5% | 1.73 | 5.8% | 69% | 0.05 | 47% |
| 14 | Core 1h 4 (crossbred) | neural | 2.18 | 2.46 | 1.91 | 0.59 | 15.0% | +10.8% | 2.69 | 5.6% | 78% | -0.06 | 47% |
| 15 | past best | neural | 1.96 | 2.05 | 1.87 | 0.35 | 13.4% | +11.6% | 2.75 | 5.1% | 67% | -0.07 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.56, 71% positive. Correlation between validation score and test Sharpe: 0.00 (near zero means validation skill did not carry forward).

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
| VIX level | 1.00 |
| S&P 500 5d return | 1.00 |
| Long/short account ratio | 1.00 |
| Regression slope 3d | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding rate | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.1% return, Sharpe 1.35, max drawdown 2.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 1.77 | 78% | +13.9% | 4.61 |
| 2 | +6.78·[max(Regression projection 14d->3d, Ichimoku cloud distance)] +11.79·[Lag gap vs BTC 4h] -0.64·[Daily pivot distance when Wikipedia attention 7d change > 0] -2.16·[min(Funding rate, Same-hour seasonality 60d)] (every 7d) | 0.84 | 65% | +0.9% | 0.53 |
| 3 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.52 | 74% | +2.9% | 0.82 |
| 4 | -3.74·[Funding rate × Options skew 25d] +0.71·[Elliott phase cos] +6.96·[(Buying pressure 24h - News tone shift (24h vs 7d))] +1.69·[Fear & Greed level when Wikipedia attention 7d change > 0] (every 7d) | 1.05 | 70% | -2.3% | -0.90 |
| 5 | +4.52·[Funding rate × News: ETF & institutional] -0.77·[(Hacker News crypto attention - Coinbase premium vs market)] +1.63·[max(DeFi TVL 7d change, Hacker News crypto attention)] (every 7d) | 0.38 | 52% | -6.3% | -2.76 |
| 6 | +1.44·[Halving cycle cos when Coin news tone 7d > 0] +0.92·[DeFi TVL 7d change when BTC implied vol (DVOL) > 0] -0.98·[(Relative strength 7d - Stablecoin supply 7d change)] +2.09·[S&P 500 5d return when Moon phase cos (placebo) > 0] (every 7d) | 0.80 | 59% | +18.6% | 3.90 |
| 7 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.07 | 65% | +13.8% | 4.88 |
| 8 | +1.65·[(Ichimoku cloud distance - DI+ minus DI-)] -0.96·[(DeFi TVL 7d change - BTC 1d move)] +0.95·[VIX 5d change × Weekday cos] -0.60·[(News tone shift (24h vs 7d) - Distance from 1d mean)] (every 7d) | 0.81 | 69% | +4.0% | 1.20 |
| 9 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.33 | 69% | +10.2% | 3.45 |
| 10 | +0.15·[max(Return 7d, Fear & Greed 7d change)] +0.43·[Donchian position] +5.31·[max(Trend 30d (vol-scaled), BTC buying pressure 4h)] +0.50·[VIX 5d change × Bollinger %B] (every 7d) | 0.86 | 57% | -9.2% | -2.25 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +5.7% return, Sharpe 2.52, max drawdown 4.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +17.89·Funding carry -5.05·Hour-of-day seasonality +4.61·BTC lead-lag -3.74·Cascade fade +2.98·Mean reversion (every 7d) | Past best | 1.38 | 80% | +6.7% | 4.14 |
| 2 | +6.80·Funding carry -3.44·Moving-average trend +3.29·Momentum rotation +2.73·Short-term reversal +2.24·BTC lead-lag (every 7d) | Past best | 0.90 | 56% | -2.9% | -1.73 |
| 3 | +5.17·BTC lead-lag +1.97·Funding carry +1.56·Trend-following +1.22·Hour-of-day seasonality +1.13·Moving-average trend (every 7d) | Core 1h | 1.46 | 74% | +12.4% | 2.49 |
| 4 | +6.97·Funding carry +5.00·BTC lead-lag -3.94·Momentum rotation +3.67·Trend-following -1.76·Breakout (every 7d) | Core 1h triplet | 1.41 | 67% | +8.0% | 2.98 |
| 5 | +7.09·BTC lead-lag +4.28·Funding carry -3.12·Pairs / relative value -2.63·RSI reversion +2.30·Trend-following (every 7d) | Core 1h triplet | 1.39 | 63% | +3.4% | 1.51 |
| 6 | +15.02·Funding carry -2.78·Momentum rotation -2.06·Hour-of-day seasonality -1.90·Mean reversion -1.76·DCA (buy the dip) (every 3d) | Past best | 1.41 | 56% | +3.5% | 2.33 |
| 7 | +8.43·Funding carry +7.77·BTC lead-lag +4.51·Breakout +3.42·Trend-following -3.11·Momentum rotation (every 7d) | Bot styles | 1.24 | 67% | +4.8% | 2.40 |
| 8 | -8.32·Hour-of-day seasonality +7.65·Grid +6.75·Funding carry +3.75·BTC lead-lag -3.17·RSI reversion (every 7d) | Past best | 1.17 | 72% | +4.3% | 1.81 |
| 9 | +9.99·Funding carry +5.15·BTC lead-lag -3.73·Moving-average trend -2.81·Hour-of-day seasonality +1.96·DCA (buy the dip) (every 7d) | Past best | 1.46 | 76% | +4.8% | 1.83 |
| 10 | +8.79·Funding carry +3.23·BTC lead-lag -2.46·RSI reversion +1.80·Hour-of-day seasonality +1.60·Trend-following (every 7d) | Alts 4h | 1.07 | 61% | +11.0% | 3.71 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +5.5% | +5.5% | +2.9% | +5.7% |
| Core 1h twin (all 1h) | +14.4% | +14.4% | +11.4% | +14.7% |
| Core 1h triplet (all 1h) | +8.7% | +8.7% | +8.3% | +8.8% |
| Bot styles (all 1h) | +4.4% | +4.4% | +1.2% | +4.8% |
| 4h swing (all 4h) | +13.5% | +13.5% | +12.9% | +13.8% |
| 4h swing twin (all 4h) | +5.6% | +5.6% | -1.9% | +6.9% |
| Majors 1h (majors 1h) | +3.2% | +3.2% | +2.9% | +2.9% |
| Majors 4h (majors 4h) | +12.0% | +12.0% | +20.4% | +11.2% |
| Alts 1h (alts 1h) | +8.4% | +10.2% | +5.6% | +8.8% |
| Alts 4h (alts 4h) | +7.9% | +7.9% | +2.5% | +8.9% |
| Recent year 1h (all 1h recent) | -1.9% | -1.9% | +4.5% | -2.6% |
| Recent year 4h (all 4h recent) | +6.5% | +6.5% | +6.1% | +6.4% |
| Recent majors (majors 1h recent) | -3.1% | -3.1% | -4.0% | -3.2% |
| Recent alts (alts 1h recent) | +3.0% | +4.3% | -1.7% | +3.4% |
| No mirror 1h (all 1h) | +6.6% | +7.2% | +4.6% | +6.7% |
| No mirror 4h (all 4h) | +14.9% | +14.9% | +11.3% | +15.3% |

Species teams on the test window: neural +3.6%; formula +2.1%; style +5.7%.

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
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |
| News tone 24h | low | 7 | +0.18% | 1.07x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1375 |
| val drawdown | big losses in practice | 2102 |
| exposure | barely trading | 162 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 495 |
| months won | one lucky month carrying the rest | 1741 |
| up and down markets | only winning in one market direction | 897 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2123 |
| both coin groups | edge on only a few coins | 918 |
| early and late | edge in only one stretch of time | 1354 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3114 |
| beats null | scores luck alone reaches on scrambled history | 1813 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.81 (Sharpe 0.00); Core 1h triplet reached val score -2.26 (Sharpe 0.37); 4h swing twin reached val score -1.85 (Sharpe 0.62); Majors 1h reached val score -2.07 (Sharpe 0.52). **The bar for real genomes: val score above -1.81.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.20 | 2.19 | 2.48 |
| formula | 2.71 | 1.18 | 2.35 |
| style | 2.67 | 1.31 | 1.57 |

## What works with what (ledger after 68 batch(es), older votes fade)

Worked best together: News: Hacks & exploits + Quarter-hour buying pressure 4h (-0.00); Coin Wikipedia attention + Elliott phase cos (-0.00); Coin Wikipedia attention + Moon phase sin (placebo) (-0.01); Permutation entropy 2d + Trade size surprise (-0.01); Halving cycle cos + Last 15 min push (-0.02); BTC buying pressure 4h + US dollar 5d change (-0.02).

Did not work: Fear & Greed 7d change + Fear & Greed level (-864.65); Lag gap vs BTC 4h + Return 1h (-308.96); Regression projection 3d->1d + XS rank 30d return (-277.25); MACD hist + Return 7d (-268.95); DeFi TVL 7d change + Fear & Greed level (-253.08); Distance from 1d mean + Return 7d (-163.00).

**Placebo check:** moon-phase inputs rank 6 and 77 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: BTC 1d move, Kurtosis 7d, Ichimoku tenkan-kijun, Correlation to BTC 7d, News: ETF & institutional, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 160 | 8.96 | -0.90 |
| 1 | 230 | 8.15 | -2.13 |
| 2 | 170 | 7.40 | -1.01 |
| 3 | 280 | 1.53 | -0.54 |
| 4 | 150 | 3.89 | -0.23 |
| 5 | 600 | 3.45 | -1.21 |
| 6 | 340 | 2.94 | -1.04 |
| 7 | 280 | 5.24 | -1.51 |
| 8 | 170 | 8.58 | -1.01 |
| 9 | 140 | 3.99 | -0.66 |
| 10 | 400 | 2.10 | -0.54 |
| 11 | 640 | 3.20 | -1.51 |
| 12 | 240 | 5.37 | -1.34 |
| 13 | 260 | 4.39 | -2.26 |
| 14 | 190 | 6.36 | -0.81 |
| 15 | 610 | 2.72 | -0.64 |
| 16 | 610 | 2.70 | -0.94 |
| 17 | 610 | 5.48 | -0.87 |
| 18 | 950 | 3.55 | -1.33 |
| 19 | 190 | 3.14 | -0.12 |
| 20 | 170 | 5.32 | -0.86 |
| 21 | 250 | 8.42 | -2.47 |
| 22 | 180 | 8.35 | -0.92 |
| 23 | 320 | 2.89 | -1.17 |
| 24 | 170 | 4.80 | -0.40 |
| 25 | 720 | 2.38 | -1.50 |
| 26 | 400 | 2.43 | -1.09 |
| 27 | 300 | 4.67 | -1.59 |
| 28 | 260 | 4.11 | -1.95 |
| 29 | 160 | 5.93 | -0.08 |
| 30 | 820 | 8.82 | -1.15 |
| 31 | 830 | 7.97 | -2.11 |
| 32 | 820 | 3.96 | -1.75 |
| 33 | 2080 | 5.59 | -0.21 |
| 34 | 1360 | 6.50 | -0.03 |
| 35 | 3030 | 3.62 | -0.60 |
| 36 | 2770 | 5.16 | 0.01 |
| 37 | 1090 | 6.01 | -0.72 |
| 38 | 1070 | 8.36 | -1.31 |
| 39 | 1440 | 3.00 | -1.13 |
| 40 | 240 | 7.73 | -0.81 |
| 41 | 250 | 8.88 | -1.81 |
| 42 | 240 | 6.84 | -0.70 |
| 43 | 410 | 6.68 | -1.19 |
| 44 | 210 | 8.10 | -0.53 |
| 45 | 820 | 1.01 | -1.52 |
| 46 | 620 | 3.78 | -1.20 |
| 47 | 390 | 3.34 | -1.55 |
| 48 | 370 | 7.68 | -0.87 |
| 49 | 290 | 6.03 | -0.37 |
| 50 | 280 | 15.06 | -1.38 |
| 51 | 250 | 11.64 | -3.52 |
| 52 | 220 | 7.85 | -1.08 |
| 53 | 340 | 6.36 | -1.24 |
| 54 | 180 | 7.99 | -0.94 |
| 55 | 660 | 6.42 | -2.40 |
| 56 | 390 | 8.05 | -0.96 |
| 57 | 300 | 7.61 | -2.92 |
| 58 | 190 | 7.30 | -2.29 |
| 59 | 200 | 9.68 | -0.48 |
| 60 | 740 | 7.57 | -2.42 |
| 61 | 2160 | 5.36 | -1.97 |
| 62 | 470 | 9.54 | -2.13 |
| 63 | 540 | 17.51 | -4.40 |
| 64 | 400 | 9.22 | -2.22 |
| 65 | 170 | 9.45 | -2.27 |
| 66 | 650 | 3.56 | -1.94 |
| 67 | 150 | 6.00 | -3.16 |
| 68 | 210 | 14.72 | -1.29 |
| 69 | 100 | 6.05 | -0.67 |
| 70 | 260 | 7.19 | -0.64 |
| 71 | 270 | 5.37 | -1.25 |
| 72 | 400 | 2.74 | -1.51 |
| 73 | 650 | 1.18 | -1.38 |
| 74 | 190 | 3.83 | 0.02 |
| 75 | 140 | 4.12 | -1.67 |
| 76 | 140 | 5.99 | -1.30 |
| 77 | 150 | 4.29 | -1.37 |
| 78 | 610 | 3.15 | -1.30 |
| 79 | 90 | 3.12 | -0.52 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.04). **0 of 106 signals passed** clearly; 19 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Implied minus realised vol | sell high, buy low | 1.9 | 0.9 | +24% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.5 | 1.1 | +58% |
| Halving cycle cos | buy high, sell low | 0.7 | 1.5 | +93% |
| Market dispersion | buy high, sell low | 1.7 | 0.4 | +26% |
| Hour sin | sell high, buy low | 1.6 | 0.5 | +28% |
| VIX level | buy high, sell low | 0.7 | 1.3 | +60% |
| Regression slope 14d | buy high, sell low | 0.5 | 1.5 | +81% |
| Return 7d | buy high, sell low | 0.1 | 1.5 | +85% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 1.0 | 0.4 | +7% |
| Wikipedia crypto attention | buy high, sell low | 0.5 | 0.9 | +54% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.3 | +19% |
| Distance from 7d mean | buy high, sell low | 0.1 | 1.0 | +56% |
| Donchian position | buy high, sell low | 0.1 | 1.0 | +54% |
| Elliott leg vs prior same-dir | buy high, sell low | 0.0 | 1.0 | +39% |
| Weekday cos | sell high, buy low | 0.3 | 0.7 | +44% |
| Same-hour seasonality 60d | buy high, sell low | 0.8 | 0.0 | +1% |
| Funding 7d avg | sell high, buy low | 0.4 | 0.3 | +9% |
| Elliott phase cos | buy high, sell low | 0.2 | 0.4 | +11% |
| Coinbase premium shift | buy high, sell low | 0.3 | 0.1 | +5% |
| Long/short account ratio | buy high, sell low | 0.0 | 0.1 | +1% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.29 luck checks failed on average, 247 beat the null, 0 passed all, their 40 best by practice score made a median +3.7% on the test (72% positive), best val score -0.15; without: 1200 genomes, 6.64 luck checks failed on average, 478 beat the null, 0 passed all, their 40 best by practice score made a median +6.3% on the test (78% positive), best val score -0.54.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +2.3% median on the test, 180 beat the null; without the data +4.7% median on the test, 275 beat the null.
