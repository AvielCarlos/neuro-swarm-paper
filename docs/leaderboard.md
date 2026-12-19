# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.68.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.5% | 2.58 | 8.2% |
| Buy & hold, all 20 equal weight | -39.7% | -3.95 | 50.7% |
| Buy & hold, BTC | -42.7% | -4.84 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Alts 1h 42 (chop) | neural | 3.06 | 3.14 | 2.98 | 0.09 | 6.7% | -7.4% | -1.55 | 14.7% | 100% | 0.29 | 49% |
| 2 | past best | formula | 3.26 | 2.52 | 3.99 | 0.33 | 7.7% | +12.5% | 3.10 | 7.8% | 100% | -0.09 | 34% |
| 3 | past best | formula | 3.13 | 3.15 | 3.12 | 0.50 | 7.8% | +13.4% | 3.21 | 8.0% | 83% | -0.12 | 43% |
| 4 | past best | formula | 3.09 | 3.28 | 2.89 | 0.54 | 17.0% | +17.6% | 2.78 | 12.0% | 92% | -0.14 | 54% |
| 5 | past best | formula | 3.00 | 1.89 | 4.11 | 0.19 | 10.4% | +11.1% | 2.68 | 7.7% | 92% | -0.08 | 35% |
| 6 | past best | formula | 2.77 | 2.92 | 2.61 | 0.44 | 15.0% | +10.6% | 1.47 | 14.0% | 92% | -0.25 | 71% |
| 7 | past best | formula | 2.50 | 2.43 | 2.57 | 0.31 | 7.4% | +6.5% | 1.80 | 7.2% | 75% | 0.01 | 33% |
| 8 | past best | formula | 2.24 | 1.97 | 2.51 | 0.20 | 9.4% | +5.1% | 1.33 | 8.5% | 100% | -0.30 | 36% |
| 9 | past best | neural | 2.79 | 2.21 | 3.38 | 0.02 | 6.7% | -6.7% | -1.46 | 13.3% | 83% | 0.21 | 48% |
| 10 | past best | neural | 3.26 | 3.65 | 2.87 | 0.17 | 8.7% | -9.7% | -1.96 | 19.0% | 83% | 0.38 | 51% |
| 11 | past best | neural | 3.04 | 3.45 | 2.62 | 0.14 | 10.0% | -8.5% | -2.05 | 18.6% | 83% | 0.27 | 45% |
| 12 | past best | formula | 2.36 | 1.50 | 3.21 | 0.12 | 7.9% | +2.2% | 0.67 | 8.4% | 100% | -0.01 | 35% |
| 13 | past best | formula | 2.45 | 2.24 | 2.66 | 0.26 | 7.6% | -2.3% | -0.44 | 10.1% | 83% | 0.06 | 36% |
| 14 | Recent majors 62 (all) | neural | 2.80 | 2.35 | 3.24 | 0.03 | 6.8% | -17.9% | -4.79 | 20.9% | 100% | 0.28 | 35% |
| 15 | past best | formula | 2.35 | 2.03 | 2.67 | 0.22 | 7.4% | +3.8% | 1.05 | 7.7% | 75% | -0.01 | 35% |

Across all 1940 hall-of-fame genomes: median test Sharpe -2.02, 17% positive. Correlation between validation score and test Sharpe: -0.53 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| MACD hist | 1.00 |
| Daily pivot distance | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Regression slope 3d | 1.00 |
| Nasdaq 5d return | 1.00 |
| Regression slope 14d | 1.00 |
| VIX level | 1.00 |
| Fibonacci level gap | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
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

Top-5 style team on the test window: -8.6% return, Sharpe -6.23, max drawdown 9.6%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +7.73·Funding carry -5.57·Cascade fade -3.49·Pairs / relative value +3.28·Moving-average trend +2.29·DCA (buy the dip) | Past best | 1.05 | 83% | -3.5% | -2.32 |
| 2 | +6.87·Funding carry -3.72·Trend-following -3.32·Cascade fade +2.75·Moving-average trend -1.44·RSI reversion | Past best | 1.29 | 67% | -9.4% | -6.12 |
| 3 | +8.87·Funding carry -4.59·Trend-following -4.51·Cascade fade +3.51·Moving-average trend -1.77·Grid | Past best | 1.08 | 75% | -7.6% | -5.31 |
| 4 | +10.85·Funding carry -9.04·Trend-following -7.43·Cascade fade +3.51·Moving-average trend +2.58·Grid | Past best | 1.21 | 75% | -12.3% | -6.70 |
| 5 | -13.81·Cascade fade +12.36·Funding carry -9.82·Trend-following -3.27·Pairs / relative value +2.78·Moving-average trend | Past best | 1.08 | 67% | -10.1% | -7.12 |
| 6 | +8.67·Funding carry -6.46·Trend-following -5.99·Cascade fade +4.31·Moving-average trend +1.69·Mean reversion | Past best | 0.90 | 75% | -9.0% | -5.29 |
| 7 | +10.83·Funding carry -8.72·Cascade fade -5.14·Trend-following -3.34·Pairs / relative value +1.87·Mean reversion | Past best | 1.01 | 75% | -9.0% | -5.32 |
| 8 | +14.41·Funding carry -8.62·Trend-following +5.44·Moving-average trend -4.50·Cascade fade +4.48·Mean reversion | Past best | 0.73 | 50% | -3.5% | -2.94 |
| 9 | +10.17·Funding carry -7.11·Cascade fade -4.71·Trend-following -3.04·Pairs / relative value +2.86·Mean reversion | Past best | 0.82 | 67% | -4.1% | -2.63 |
| 10 | +11.22·Funding carry -9.03·Cascade fade -3.91·Trend-following +3.59·Moving-average trend -3.57·Pairs / relative value | Past best | 0.38 | 67% | -1.9% | -1.04 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -15.2% | -15.5% | -18.5% | -14.9% |
| Core 1h twin (all 1h) | -1.1% | -2.0% | -2.4% | -0.9% |
| Core 1h triplet (all 1h) | -0.3% | +2.3% | -1.6% | -0.4% |
| Bot styles (all 1h) | -1.4% | -1.4% | -0.6% | -1.8% |
| 4h swing (all 4h) | -9.3% | -8.4% | -14.1% | -8.9% |
| 4h swing twin (all 4h) | -6.0% | -4.6% | -8.6% | -5.6% |
| Majors 1h (majors 1h) | -2.2% | -2.9% | -5.1% | +0.1% |
| Majors 4h (majors 4h) | +6.3% | +8.5% | +7.3% | +5.9% |
| Alts 1h (alts 1h) | -8.8% | -7.3% | -13.2% | -7.8% |
| Alts 4h (alts 4h) | +0.5% | +1.9% | -0.2% | +0.7% |
| Recent year 1h (all 1h recent) | -14.2% | -12.1% | -13.0% | -13.8% |
| Recent year 4h (all 4h recent) | -13.9% | -10.0% | -13.0% | -11.4% |
| Recent majors (majors 1h recent) | -17.8% | -18.1% | -16.4% | -18.5% |
| Recent alts (alts 1h recent) | -8.9% | -6.8% | -10.6% | -8.9% |
| No mirror 1h (all 1h) | -6.4% | -7.3% | -5.3% | -7.7% |
| No mirror 4h (all 4h) | -3.5% | -3.5% | -5.1% | -3.7% |

Species teams on the test window: neural -8.7%; formula +13.8%; style -8.6%.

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

3178 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1173 |
| val drawdown | big losses in practice | 1059 |
| exposure | barely trading | 359 |
| months won | one lucky month carrying the rest | 1590 |
| up and down markets | only winning in one market direction | 1199 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 29 |
| t-stat | returns not clearly above zero | 2822 |
| both coin groups | edge on only a few coins | 1411 |
| early and late | edge in only one stretch of time | 1684 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3172 |
| beats null | scores luck alone reaches on scrambled history | 2893 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.58 (Sharpe 0.15); Core 1h triplet reached val score -0.69 (Sharpe 0.71); 4h swing twin reached val score 0.03 (Sharpe 1.44); Majors 1h reached val score -0.86 (Sharpe 0.55). **The bar for real genomes: val score above 0.03.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.86 | 3.92 | 2.52 |
| formula | 2.63 | 4.02 | 2.75 |
| style | 1.43 | 1.48 | 0.14 |

## What works with what (ledger after 11 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+1016.90); Halving cycle sin + S&P 500 5d return (+968.54); Fear & Greed 7d change + S&P 500 5d return (+920.53); S&P 500 5d return + Stablecoin supply 7d change (+539.53); Market dispersion + S&P 500 5d return (+514.92); S&P 500 5d return + Wikipedia crypto attention (+507.66).

Did not work: Skewness 7d + US dollar 5d change (-1101.51); Moon phase cos (placebo) + S&P 500 20d return (-320.07); Halving cycle cos + S&P 500 20d return (-313.74); Moon phase sin (placebo) + S&P 500 20d return (-301.75); Nasdaq 5d return + S&P 500 20d return (-253.04); Coin news tone 7d + S&P 500 20d return (-246.44).

**Placebo check:** moon-phase inputs rank 14 and 17 of 93 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: Relative strength 1d, Correlation to BTC 7d, Elliott phase sin, Relative strength 7d, Regression projection 3d->1d, ADX trend strength.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 600 | 13.14 | -1.70 |
| 1 | 600 | 17.67 | -3.31 |
| 2 | 600 | 16.43 | 1.17 |
| 3 | 650 | 1.87 | -1.64 |
| 4 | 430 | 12.56 | 0.62 |
| 5 | 2630 | -0.96 | 0.28 |
| 6 | 1410 | 0.74 | -0.28 |
| 7 | 1150 | -1.30 | -1.56 |
| 8 | 1010 | 14.23 | -0.96 |
| 9 | 910 | 12.53 | -0.64 |
| 10 | 700 | 3.55 | -0.49 |
| 11 | 2760 | -0.05 | 0.21 |
| 12 | 650 | 12.87 | -2.13 |
| 13 | 650 | 6.85 | -0.77 |
| 14 | 430 | 10.29 | -1.05 |
| 15 | 4190 | -0.86 | -1.60 |
| 16 | 4170 | 2.42 | -0.37 |
| 17 | 4240 | 0.36 | -1.57 |
| 18 | 6600 | 6.59 | 1.00 |
| 19 | 1460 | 11.25 | 0.86 |
| 20 | 1360 | 12.74 | -1.34 |
| 21 | 1350 | 18.48 | -2.46 |
| 22 | 1370 | 16.76 | 1.21 |
| 23 | 2220 | 2.66 | -0.58 |
| 24 | 1410 | 13.00 | 0.68 |
| 25 | 2840 | -2.35 | 0.45 |
| 26 | 1380 | 1.05 | -0.09 |
| 27 | 1190 | 8.99 | 0.21 |
| 28 | 1150 | 10.25 | 0.39 |
| 29 | 880 | 11.86 | 0.95 |
| 30 | 1880 | 16.53 | -0.91 |
| 31 | 1850 | 12.82 | -3.55 |
| 32 | 1860 | 10.55 | -0.80 |
| 33 | 2510 | 3.63 | -1.60 |
| 34 | 2480 | 13.26 | -1.52 |
| 35 | 6110 | -1.22 | 1.24 |
| 36 | 2780 | 2.16 | 0.04 |
| 37 | 2100 | -2.90 | -2.42 |
| 38 | 1950 | 17.64 | -1.24 |
| 39 | 2260 | 13.02 | -0.11 |
| 40 | 1640 | 14.41 | -1.11 |
| 41 | 1620 | 14.82 | -3.21 |
| 42 | 1640 | 17.23 | 1.93 |
| 43 | 2500 | 2.70 | -1.48 |
| 44 | 2030 | 13.72 | 0.63 |
| 45 | 3590 | 1.39 | 0.47 |
| 46 | 920 | 1.89 | 0.68 |
| 47 | 830 | 3.95 | -0.27 |
| 48 | 830 | 13.73 | -0.47 |
| 49 | 580 | 10.42 | 1.19 |
| 50 | 3600 | 23.99 | -0.93 |
| 51 | 3570 | 34.90 | -3.85 |
| 52 | 1370 | 16.88 | 1.23 |
| 53 | 2180 | -0.68 | -1.90 |
| 54 | 1500 | 17.93 | 0.73 |
| 55 | 3250 | 9.70 | -1.37 |
| 56 | 1680 | 4.38 | 0.16 |
| 57 | 1360 | 7.14 | -1.11 |
| 58 | 1330 | 14.16 | -2.06 |
| 59 | 1160 | 17.70 | 1.35 |
| 60 | 3110 | 5.34 | -1.88 |
| 61 | 5420 | 3.20 | 0.71 |
| 62 | 2320 | 17.53 | -0.61 |
| 63 | 8170 | 41.83 | -5.21 |
| 64 | 2550 | 17.47 | 0.13 |
| 65 | 2260 | 2.06 | -1.80 |
| 66 | 4260 | 7.86 | -0.06 |
| 67 | 1760 | 7.83 | -2.83 |
| 68 | 4570 | 24.41 | -1.57 |
| 69 | 1740 | 17.76 | 1.51 |
| 70 | 960 | 18.94 | -0.52 |
| 71 | 930 | 21.35 | -3.51 |
| 72 | 730 | 1.39 | -0.27 |
| 73 | 2740 | 2.80 | 0.54 |
| 74 | 440 | 10.87 | -0.13 |
| 75 | 1290 | 14.11 | -1.50 |
| 76 | 1560 | 16.39 | 1.22 |
| 77 | 2040 | 3.18 | -0.38 |
| 78 | 3290 | 2.43 | 0.54 |
| 79 | 1060 | 10.88 | 0.77 |
