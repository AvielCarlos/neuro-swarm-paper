# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.68.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -9.0% | -2.65 | 13.9% |
| Buy & hold, all 20 equal weight | -39.7% | -3.95 | 50.7% |
| Buy & hold, BTC | -42.7% | -4.84 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 3.06 | 3.14 | 2.98 | 0.04 | 6.7% | -7.4% | -1.55 | 14.7% | 100% | 0.29 | 49% |
| 2 | past best | neural | 2.80 | 2.35 | 3.24 | 0.01 | 6.8% | -17.9% | -4.79 | 20.9% | 100% | 0.28 | 35% |
| 3 | past best | formula | 3.26 | 2.52 | 3.99 | 0.32 | 7.7% | +12.5% | 3.10 | 7.8% | 100% | -0.09 | 34% |
| 4 | past best | neural | 3.58 | 3.09 | 4.07 | 0.04 | 5.6% | -18.9% | -4.87 | 20.3% | 92% | 0.28 | 39% |
| 5 | past best | neural | 3.11 | 2.33 | 3.90 | 0.01 | 8.1% | -16.2% | -4.29 | 20.1% | 100% | 0.18 | 32% |
| 6 | past best | formula | 3.13 | 3.15 | 3.12 | 0.50 | 7.8% | +13.4% | 3.21 | 8.0% | 83% | -0.12 | 43% |
| 7 | 4h swing 22 (chop) | neural | 3.91 | 3.96 | 3.85 | 0.12 | 10.8% | -19.3% | -4.80 | 21.1% | 100% | 0.22 | 34% |
| 8 | past best | neural | 2.71 | 2.68 | 2.73 | 0.02 | 6.3% | -17.9% | -4.69 | 20.6% | 83% | 0.28 | 35% |
| 9 | past best | formula | 3.09 | 3.28 | 2.89 | 0.53 | 17.0% | +17.6% | 2.78 | 12.0% | 92% | -0.14 | 54% |
| 10 | past best | neural | 3.12 | 3.44 | 2.80 | 0.06 | 6.9% | -5.3% | -1.05 | 14.6% | 83% | 0.29 | 51% |
| 11 | past best | formula | 3.00 | 1.89 | 4.11 | 0.19 | 10.4% | +11.1% | 2.68 | 7.7% | 92% | -0.08 | 35% |
| 12 | Alts 1h 44 (crossbred) | neural | 3.41 | 4.01 | 2.82 | 0.13 | 8.8% | -7.5% | -1.62 | 19.5% | 75% | 0.32 | 47% |
| 13 | past best | neural | 3.19 | 3.57 | 2.82 | 0.07 | 9.4% | -11.6% | -2.51 | 19.0% | 75% | 0.30 | 49% |
| 14 | past best | neural | 2.50 | 2.81 | 2.20 | 0.02 | 5.8% | -17.8% | -4.88 | 20.1% | 100% | 0.24 | 35% |
| 15 | past best | neural | 2.94 | 2.69 | 3.20 | 0.02 | 8.4% | -11.6% | -2.53 | 17.8% | 92% | 0.32 | 50% |

Across all 1933 hall-of-fame genomes: median test Sharpe -2.79, 13% positive. Correlation between validation score and test Sharpe: -0.54 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Regression slope 14d | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| MACD hist | 1.00 |
| Daily pivot distance | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Regression slope 3d | 1.00 |
| Fibonacci level gap | 1.00 |
| VIX level | 1.00 |
| Skewness 7d | 1.00 |
| Distance from 7d mean | 1.00 |
| Nasdaq 5d return | 1.00 |
| VIX 5d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +13.8% return, Sharpe 2.81, max drawdown 9.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.24·[(News: Regulation - News: Hacks & exploits)] -28.26·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.01·[(News: Regulation - News: Adoption & partnerships)] -1.08·[max(News: Regulation, BTC implied vol (DVOL))] | 3.26 | 100% | +12.5% | 3.10 |
| 2 | -0.08·[min(Halving cycle cos, Fear & Greed level)] +2.91·[Stablecoin supply 7d change] -2.44·[(S&P 500 5d return - Funding carry vs market)] | 3.13 | 83% | +13.4% | 3.21 |
| 3 | -32.80·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.22·[Same-hour seasonality 60d × Daily pivot distance] -2.74·[max(Halving cycle sin, DeFi TVL 7d change)] -0.08·[(Return 1h - Trend 30d (vol-scaled))] | 3.09 | 92% | +17.6% | 2.78 |
| 4 | -21.09·[(S&P 500 5d return - Stablecoin supply 7d change)] -0.54·[min(News tone 24h, BTC on-chain transactions 7d change)] -1.58·[News: Regulation when Weekday sin > 0] | 3.00 | 92% | +11.1% | 2.68 |
| 5 | +0.64·[max(Halving cycle sin, Spot ETF net flows 5d)] -1.03·[(Long/short account ratio - Fear & Greed level)] -0.19·[News: Hacks & exploits × Cascade shock (decaying)] -8.20·[S&P 500 5d return when Wikipedia crypto attention > 0] | 2.77 | 92% | +10.6% | 1.47 |
| 6 | +1.50·[Fear & Greed 7d change] -29.01·[S&P 500 5d return] -1.75·[Fear & Greed level × Moon phase cos (placebo)] -0.06·[Open interest 1d change × RSI] | 2.50 | 75% | +6.5% | 1.80 |
| 7 | +3.14·[min(News tone 24h, Fear & Greed level)] -38.45·[10y yield 5d change when Halving cycle sin > 0] -1.10·[(Elliott phase cos - News tone 24h)] +1.19·[max(Nasdaq 5d return, BTC on-chain transactions 7d change)] | 2.24 | 100% | +5.1% | 1.33 |
| 8 | +5.19·[VIX 5d change] -21.32·[S&P 500 5d return when Moon phase sin (placebo) > 0] +1.12·[(Fear & Greed level - VIX level)] +0.57·[min(Elliott leg vs prior same-dir, VIX 5d change)] | 2.36 | 100% | +2.2% | 0.67 |
| 9 | +1.49·[News: Adoption & partnerships when S&P 500 5d return > 0] +10.47·[Halving cycle cos when S&P 500 5d return > 0] -0.88·[min(Wikipedia attention 7d change, News: Hacks & exploits)] -1.02·[max(Donchian position, News: Lawsuits & fraud)] | 2.45 | 83% | -2.3% | -0.44 |
| 10 | +1.35·[min(Fear & Greed level, Fear & Greed level)] -11.93·[S&P 500 5d return] -1.16·[Fear & Greed level × Moon phase sin (placebo)] +0.18·[max(Nasdaq 5d return, Moon phase cos (placebo))] | 2.35 | 75% | +3.8% | 1.05 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -7.4% return, Sharpe -5.47, max drawdown 8.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +7.73·Funding carry -5.57·Cascade fade -3.49·Pairs / relative value +3.28·Moving-average trend +2.29·DCA (buy the dip) | Past best | 1.05 | 83% | -3.5% | -2.32 |
| 2 | +6.87·Funding carry -3.72·Trend-following -3.32·Cascade fade +2.75·Moving-average trend -1.44·RSI reversion | Past best | 1.29 | 67% | -9.4% | -6.12 |
| 3 | +8.87·Funding carry -4.59·Trend-following -4.51·Cascade fade +3.51·Moving-average trend -1.77·Grid | Past best | 1.08 | 75% | -7.6% | -5.31 |
| 4 | +10.85·Funding carry -9.04·Trend-following -7.43·Cascade fade +3.51·Moving-average trend +2.58·Grid | Past best | 1.21 | 75% | -12.3% | -6.70 |
| 5 | +9.07·Funding carry -7.40·Cascade fade -5.84·Trend-following +4.00·Moving-average trend -2.64·Pairs / relative value | Majors 4h | 1.07 | 67% | -4.4% | -2.82 |
| 6 | -13.81·Cascade fade +12.36·Funding carry -9.82·Trend-following -3.27·Pairs / relative value +2.78·Moving-average trend | Past best | 1.08 | 67% | -10.1% | -7.12 |
| 7 | -7.70·Cascade fade +6.52·Funding carry -6.44·Trend-following -1.84·Pairs / relative value +1.71·Mean reversion | Majors 4h | 1.17 | 75% | -12.6% | -6.95 |
| 8 | +8.67·Funding carry -6.46·Trend-following -5.99·Cascade fade +4.31·Moving-average trend +1.69·Mean reversion | Past best | 0.90 | 75% | -9.0% | -5.29 |
| 9 | +10.83·Funding carry -8.72·Cascade fade -5.14·Trend-following -3.34·Pairs / relative value +1.87·Mean reversion | Past best | 1.01 | 75% | -9.0% | -5.32 |
| 10 | +14.41·Funding carry -8.62·Trend-following +5.44·Moving-average trend -4.50·Cascade fade +4.48·Mean reversion | Past best | 0.73 | 50% | -3.5% | -2.94 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -13.0% | -11.4% | -18.8% | -11.7% |
| Core 1h twin (all 1h) | -17.4% | -14.3% | -15.7% | -18.3% |
| Core 1h triplet (all 1h) | -9.8% | -9.4% | -15.3% | -9.3% |
| Bot styles (all 1h) | -15.5% | -14.2% | -17.9% | -15.4% |
| 4h swing (all 4h) | -15.9% | -15.2% | -18.4% | -12.7% |
| 4h swing twin (all 4h) | -6.5% | -7.5% | -12.2% | -6.0% |
| Majors 1h (majors 1h) | -15.7% | -14.9% | -15.6% | -16.4% |
| Majors 4h (majors 4h) | -17.7% | -14.8% | -17.2% | -14.3% |
| Alts 1h (alts 1h) | -15.3% | -14.2% | -16.6% | -15.7% |
| Alts 4h (alts 4h) | -4.8% | -0.4% | -3.6% | -2.2% |
| Recent year 1h (all 1h recent) | -12.8% | -8.6% | -16.2% | -9.3% |
| Recent year 4h (all 4h recent) | -19.5% | -19.2% | -18.1% | -20.1% |
| Recent majors (majors 1h recent) | -17.4% | -17.9% | -16.3% | -18.6% |
| Recent alts (alts 1h recent) | -17.2% | -14.7% | -17.6% | -15.2% |
| No mirror 1h (all 1h) | -6.5% | -3.2% | -7.2% | -6.9% |
| No mirror 4h (all 4h) | -3.8% | -3.3% | -4.2% | -2.9% |

Species teams on the test window: neural -14.8%; formula +13.8%; style -7.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 8 | -2.45% | 1.39x |
| News tone shift (24h vs 7d) | low | 6 | -1.34% | 1.90x |
| Hacker News crypto attention | high | 9 | -1.25% | 1.34x |
| Headline volume 24h | high | 26 | +1.11% | 1.47x |
| BTC implied vol (DVOL) | low | 28 | -0.96% | 0.98x |
| BTC on-chain transactions 7d change | low | 8 | -0.86% | 1.19x |
| News: Adoption & partnerships | high | 40 | +0.69% | 0.95x |
| Implied minus realised vol | low | 21 | -0.61% | 1.69x |
| News tone shift (24h vs 7d) | high | 18 | +0.60% | 0.73x |
| News: Regulation | high | 37 | -0.27% | 1.01x |
| BTC implied vol (DVOL) | high | 29 | +0.23% | 1.21x |
| BTC on-chain transactions 7d change | high | 23 | +0.22% | 0.98x |
| News: Lawsuits & fraud | high | 36 | +0.20% | 1.09x |
| Hacker News crypto attention | low | 25 | +0.15% | 0.65x |
| News: ETF & institutional | high | 38 | -0.15% | 0.88x |

## Luck filter (every check a genome must pass before it can go live)

3144 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1142 |
| val drawdown | big losses in practice | 655 |
| exposure | barely trading | 349 |
| months won | one lucky month carrying the rest | 1485 |
| up and down markets | only winning in one market direction | 1177 |
| deflated Sharpe | best-of-many-tries luck | 3144 |
| enough trades | too few bets to judge | 19 |
| t-stat | returns not clearly above zero | 2624 |
| both coin groups | edge on only a few coins | 1409 |
| early and late | edge in only one stretch of time | 1564 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3140 |
| beats null | scores luck alone reaches on scrambled history | 2690 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.28 (Sharpe -1.50); Core 1h triplet reached val score -1.08 (Sharpe 0.54); 4h swing twin reached val score -1.04 (Sharpe 0.24); Majors 1h reached val score 0.11 (Sharpe 1.46). **The bar for real genomes: val score above 0.11.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 6.70 | 3.80 | 2.16 |
| formula | 2.63 | 4.02 | 2.75 |
| style | 1.46 | 1.53 | 0.25 |

## What works with what (ledger after 12 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+1084.36); Fear & Greed 7d change + S&P 500 5d return (+926.15); Halving cycle sin + S&P 500 5d return (+743.36); S&P 500 5d return + Wikipedia crypto attention (+682.08); S&P 500 5d return + Stablecoin supply 7d change (+598.54); Market dispersion + S&P 500 5d return (+537.47).

Did not work: Skewness 7d + US dollar 5d change (-1026.51); Fear & Greed level + Nasdaq 5d return (-424.91); Options skew 25d + S&P 500 20d return (-377.76); Moon phase cos (placebo) + S&P 500 20d return (-272.06); Coin news tone 7d + S&P 500 20d return (-271.62); Halving cycle cos + S&P 500 20d return (-267.17).

**Placebo check:** moon-phase inputs rank 16 and 17 of 93 (attention 1.00 / 0.99). A high rank would mean genomes are fitting noise.

Least used: Regression projection 3d->1d, Correlation to BTC 7d, Elliott phase sin, Wikipedia attention 7d change, Relative strength 7d, ADX trend strength.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1070 | 14.33 | 0.73 |
| 1 | 1070 | 17.77 | -3.32 |
| 2 | 1090 | 17.44 | 1.16 |
| 3 | 1540 | -2.52 | -1.59 |
| 4 | 1010 | 10.92 | 1.00 |
| 5 | 3240 | -1.13 | 0.37 |
| 6 | 1670 | -0.13 | -0.21 |
| 7 | 1440 | -1.82 | -1.61 |
| 8 | 1290 | 15.73 | -0.22 |
| 9 | 1240 | 12.53 | 0.67 |
| 10 | 700 | 0.87 | -0.47 |
| 11 | 3100 | -0.99 | 0.02 |
| 12 | 650 | 14.46 | 0.03 |
| 13 | 660 | 3.10 | -1.08 |
| 14 | 440 | 8.66 | 0.78 |
| 15 | 920 | -2.48 | -1.63 |
| 16 | 920 | 2.33 | -0.21 |
| 17 | 920 | 0.81 | -1.57 |
| 18 | 4120 | 2.81 | 1.21 |
| 19 | 430 | 11.93 | 1.42 |
| 20 | 1360 | 13.11 | 0.67 |
| 21 | 1350 | 14.07 | -3.54 |
| 22 | 1380 | 16.92 | 2.25 |
| 23 | 2200 | 1.70 | -0.99 |
| 24 | 1420 | 11.09 | 1.38 |
| 25 | 3650 | -0.23 | 0.20 |
| 26 | 710 | -0.20 | -0.28 |
| 27 | 660 | 6.86 | 0.19 |
| 28 | 660 | 9.37 | -1.25 |
| 29 | 440 | 12.62 | 0.87 |
| 30 | 1420 | 15.45 | -0.14 |
| 31 | 1440 | 13.98 | -3.97 |
| 32 | 1420 | 9.51 | -1.05 |
| 33 | 1870 | 6.50 | -2.38 |
| 34 | 1580 | 12.06 | -0.18 |
| 35 | 5680 | 1.57 | 0.44 |
| 36 | 1460 | 1.47 | -0.05 |
| 37 | 1180 | -2.90 | -1.92 |
| 38 | 1170 | 15.89 | -0.41 |
| 39 | 1020 | 13.19 | 0.04 |
| 40 | 1160 | 15.70 | 1.25 |
| 41 | 1160 | 17.44 | -2.60 |
| 42 | 1150 | 17.30 | 1.64 |
| 43 | 1420 | 2.31 | -1.61 |
| 44 | 1140 | 12.61 | 1.39 |
| 45 | 4400 | 0.23 | 0.66 |
| 46 | 2300 | 0.11 | 0.61 |
| 47 | 1850 | 9.29 | 0.27 |
| 48 | 1860 | 13.10 | 0.73 |
| 49 | 1850 | 12.35 | 1.45 |
| 50 | 2480 | 22.23 | 0.56 |
| 51 | 2460 | 34.28 | -4.65 |
| 52 | 940 | 16.67 | 1.45 |
| 53 | 1080 | -0.22 | -1.79 |
| 54 | 860 | 16.97 | 1.34 |
| 55 | 3010 | 6.81 | -1.48 |
| 56 | 720 | 3.79 | -0.15 |
| 57 | 660 | 8.97 | -1.52 |
| 58 | 800 | 12.41 | -3.42 |
| 59 | 440 | 15.54 | 0.96 |
| 60 | 1680 | 4.04 | -2.31 |
| 61 | 5570 | 1.01 | 0.44 |
| 62 | 1350 | 14.66 | -0.59 |
| 63 | 5120 | 34.76 | -4.77 |
| 64 | 1180 | 15.98 | -1.16 |
| 65 | 2170 | 1.10 | -1.70 |
| 66 | 3600 | 6.14 | 0.12 |
| 67 | 1520 | 7.13 | -2.61 |
| 68 | 3970 | 22.30 | 1.01 |
| 69 | 1400 | 17.96 | 1.53 |
| 70 | 1800 | 20.09 | 0.71 |
| 71 | 1770 | 22.22 | -3.62 |
| 72 | 1930 | 0.53 | -0.50 |
| 73 | 3000 | 2.07 | 0.58 |
| 74 | 1000 | 14.10 | 1.04 |
| 75 | 1180 | 10.80 | -1.33 |
| 76 | 1420 | 15.13 | 2.19 |
| 77 | 1500 | 3.36 | -1.60 |
| 78 | 3240 | 2.91 | 1.03 |
| 79 | 980 | 9.73 | 1.17 |
