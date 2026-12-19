# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.61.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +10.3% | 2.42 | 9.1% |
| Buy & hold, all 20 equal weight | -38.2% | -3.71 | 50.7% |
| Buy & hold, BTC | -42.0% | -4.71 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 3.14 | 2.40 | 3.88 | 0.24 | 7.7% | +13.4% | 3.25 | 7.8% | 100% | -0.08 | 34% |
| 2 | past best | formula | 3.14 | 3.17 | 3.12 | 0.43 | 7.8% | +14.0% | 3.32 | 8.0% | 83% | -0.11 | 43% |
| 3 | past best | formula | 2.97 | 3.13 | 2.80 | 0.42 | 15.0% | +8.7% | 1.25 | 14.0% | 100% | -0.25 | 71% |
| 4 | past best | formula | 2.68 | 2.61 | 2.76 | 0.29 | 7.4% | +7.2% | 1.95 | 7.2% | 92% | 0.01 | 33% |
| 5 | past best | formula | 2.96 | 2.98 | 2.94 | 0.38 | 8.2% | +4.9% | 1.25 | 8.6% | 75% | -0.01 | 37% |
| 6 | past best | formula | 2.37 | 2.21 | 2.53 | 0.20 | 8.3% | +8.0% | 1.79 | 9.4% | 100% | 0.03 | 41% |
| 7 | 4h swing twin 25 (formula) | formula | 2.96 | 3.14 | 2.78 | 0.43 | 17.0% | +18.9% | 2.93 | 12.0% | 92% | -0.13 | 54% |
| 8 | past best | formula | 2.56 | 1.76 | 3.35 | 0.12 | 7.9% | +3.0% | 0.86 | 8.4% | 100% | 0.00 | 35% |
| 9 | past best | formula | 2.68 | 2.58 | 2.78 | 0.28 | 7.6% | +2.9% | 0.82 | 8.2% | 83% | 0.02 | 36% |
| 10 | past best | formula | 2.89 | 1.78 | 3.99 | 0.13 | 10.4% | +11.9% | 2.83 | 7.7% | 92% | -0.07 | 35% |
| 11 | past best | formula | 2.36 | 2.21 | 2.50 | 0.20 | 8.3% | +5.2% | 1.32 | 8.1% | 92% | 0.00 | 37% |
| 12 | past best | formula | 2.44 | 2.11 | 2.76 | 0.18 | 8.0% | +3.6% | 1.00 | 7.8% | 83% | 0.01 | 35% |
| 13 | past best | formula | 2.71 | 2.66 | 2.77 | 0.30 | 8.1% | +7.4% | 1.75 | 8.8% | 75% | 0.04 | 39% |
| 14 | past best | formula | 2.72 | 2.73 | 2.71 | 0.32 | 7.2% | +2.9% | 0.95 | 7.1% | 92% | 0.01 | 29% |
| 15 | past best | formula | 2.51 | 2.19 | 2.83 | 0.20 | 7.4% | +4.5% | 1.22 | 7.7% | 83% | -0.00 | 35% |

Across all 1935 hall-of-fame genomes: median test Sharpe -1.07, 22% positive. Correlation between validation score and test Sharpe: -0.08 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Daily pivot distance | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Regression slope 3d | 1.00 |
| VIX level | 1.00 |
| Nasdaq 5d return | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| VIX 5d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +10.3% return, Sharpe 2.42, max drawdown 9.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.24·[(News: Regulation - News: Hacks & exploits)] -28.26·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.01·[(News: Regulation - News: Adoption & partnerships)] -1.08·[max(News: Regulation, BTC implied vol (DVOL))] | 3.14 | 100% | +13.4% | 3.25 |
| 2 | -0.08·[min(Halving cycle cos, Fear & Greed level)] +2.91·[Stablecoin supply 7d change] -2.44·[(S&P 500 5d return - Funding carry vs market)] | 3.14 | 83% | +14.0% | 3.32 |
| 3 | +0.64·[max(Halving cycle sin, Spot ETF net flows 5d)] -1.03·[(Long/short account ratio - Fear & Greed level)] -0.19·[News: Hacks & exploits × Cascade shock (decaying)] -8.20·[S&P 500 5d return when Wikipedia crypto attention > 0] | 2.97 | 100% | +8.7% | 1.25 |
| 4 | +1.50·[Fear & Greed 7d change] -29.01·[S&P 500 5d return] -1.75·[Fear & Greed level × Moon phase cos (placebo)] -0.06·[Open interest 1d change × RSI] | 2.68 | 92% | +7.2% | 1.95 |
| 5 | -0.71·[max(S&P 500 5d return, S&P 500 20d return)] -11.69·[S&P 500 5d return] -1.96·[(US dollar 5d change - Nasdaq 5d return)] -0.26·[(S&P 500 5d return - US dollar 5d change)] | 2.96 | 75% | +4.9% | 1.25 |
| 6 | +1.66·[max(News tone shift (24h vs 7d), Wikipedia attention 7d change)] -37.31·[max(S&P 500 5d return, S&P 500 5d return)] -1.46·[BTC on-chain transactions 7d change × Moon phase sin (placebo)] +1.34·[OBV trend when Regression slope 3d > 0] | 2.37 | 100% | +8.0% | 1.79 |
| 7 | -32.80·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.22·[Same-hour seasonality 60d × Daily pivot distance] -2.74·[max(Halving cycle sin, DeFi TVL 7d change)] -0.08·[(Return 1h - Trend 30d (vol-scaled))] | 2.96 | 92% | +18.9% | 2.93 |
| 8 | +5.19·[VIX 5d change] -21.32·[S&P 500 5d return when Moon phase sin (placebo) > 0] +1.12·[(Fear & Greed level - VIX level)] +0.57·[min(Elliott leg vs prior same-dir, VIX 5d change)] | 2.56 | 100% | +3.0% | 0.86 |
| 9 | -0.23·[Ichimoku tenkan-kijun when Market dispersion > 0] +0.54·[min(Fear & Greed 7d change, Bollinger %B)] +1.35·[(S&P 500 5d return - US dollar 5d change)] -13.09·[S&P 500 5d return] | 2.68 | 83% | +2.9% | 0.82 |
| 10 | -21.09·[(S&P 500 5d return - Stablecoin supply 7d change)] -0.54·[min(News tone 24h, BTC on-chain transactions 7d change)] -1.58·[News: Regulation when Weekday sin > 0] | 2.89 | 92% | +11.9% | 2.83 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -9.5% return, Sharpe -6.92, max drawdown 10.4%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +7.73·Funding carry -5.57·Cascade fade -3.49·Pairs / relative value +3.28·Moving-average trend +2.29·DCA (buy the dip) | Past best | 0.96 | 83% | -4.6% | -2.99 |
| 2 | +6.87·Funding carry -3.72·Trend-following -3.32·Cascade fade +2.75·Moving-average trend -1.44·RSI reversion | Past best | 1.19 | 67% | -10.3% | -6.66 |
| 3 | +8.87·Funding carry -4.59·Trend-following -4.51·Cascade fade +3.51·Moving-average trend -1.77·Grid | Past best | 1.09 | 75% | -9.1% | -6.28 |
| 4 | +10.85·Funding carry -9.04·Trend-following -7.43·Cascade fade +3.51·Moving-average trend +2.58·Grid | Past best | 1.08 | 67% | -13.1% | -7.10 |
| 5 | -13.81·Cascade fade +12.36·Funding carry -9.82·Trend-following -3.27·Pairs / relative value +2.78·Moving-average trend | Past best | 0.83 | 58% | -10.8% | -7.79 |
| 6 | +10.17·Funding carry -7.11·Cascade fade -4.71·Trend-following -3.04·Pairs / relative value +2.86·Mean reversion | Past best | 0.76 | 83% | -5.3% | -3.29 |
| 7 | +11.22·Funding carry -9.03·Cascade fade -3.91·Trend-following +3.59·Moving-average trend -3.57·Pairs / relative value | Past best | 0.38 | 58% | -3.8% | -2.08 |
| 8 | +11.63·Funding carry -7.02·Trend-following -6.58·Cascade fade +4.64·Moving-average trend -1.97·Pairs / relative value | Past best | 0.78 | 67% | -6.7% | -4.86 |
| 9 | +10.83·Funding carry -8.72·Cascade fade -5.14·Trend-following -3.34·Pairs / relative value +1.87·Mean reversion | Past best | 0.85 | 58% | -10.2% | -6.02 |
| 10 | +9.08·Funding carry -5.83·Trend-following -4.59·Cascade fade +3.78·Moving-average trend -1.87·Grid | No mirror 1h | 0.78 | 75% | -7.6% | -5.28 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -10.6% | -10.4% | -8.5% | -9.0% |
| Core 1h twin (all 1h) | -2.6% | -3.5% | -2.2% | -3.0% |
| Core 1h triplet (all 1h) | -4.2% | -4.7% | -6.7% | -3.8% |
| Bot styles (all 1h) | +6.4% | +6.9% | +6.9% | +5.7% |
| 4h swing (all 4h) | -7.6% | -6.4% | -9.0% | -8.9% |
| 4h swing twin (all 4h) | +9.7% | +11.4% | +10.5% | +9.8% |
| Majors 1h (majors 1h) | -3.7% | -1.4% | -4.1% | -3.6% |
| Majors 4h (majors 4h) | -9.5% | -8.1% | -8.2% | -10.3% |
| Alts 1h (alts 1h) | -14.0% | -11.8% | -4.2% | -13.3% |
| Alts 4h (alts 4h) | -1.7% | -0.7% | -1.0% | -1.9% |
| Recent year 1h (all 1h recent) | -7.9% | -6.0% | -7.1% | -8.4% |
| Recent year 4h (all 4h recent) | -13.2% | -14.1% | -13.4% | -13.2% |
| Recent majors (majors 1h recent) | -3.7% | -4.3% | -4.6% | -3.5% |
| Recent alts (alts 1h recent) | +11.5% | +13.7% | +13.4% | +10.5% |
| No mirror 1h (all 1h) | +8.1% | +9.6% | +8.2% | +8.1% |
| No mirror 4h (all 4h) | +3.6% | +3.4% | +2.9% | +3.8% |

Species teams on the test window: neural -5.9%; formula +10.3%; style -9.5%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 8 | -2.45% | 1.39x |
| Headline volume 24h | high | 20 | +1.58% | 1.49x |
| News tone shift (24h vs 7d) | low | 6 | -1.34% | 1.90x |
| Hacker News crypto attention | high | 9 | -1.25% | 1.34x |
| BTC implied vol (DVOL) | low | 28 | -0.96% | 0.98x |
| News: Adoption & partnerships | high | 36 | +0.88% | 0.96x |
| BTC on-chain transactions 7d change | low | 8 | -0.86% | 1.19x |
| Implied minus realised vol | low | 21 | -0.61% | 1.69x |
| News: Lawsuits & fraud | high | 33 | +0.53% | 1.04x |
| News tone shift (24h vs 7d) | high | 17 | +0.43% | 0.69x |
| BTC implied vol (DVOL) | high | 29 | +0.23% | 1.21x |
| BTC on-chain transactions 7d change | high | 23 | +0.22% | 0.98x |
| News: Hacks & exploits | high | 33 | +0.21% | 0.89x |
| Hacker News crypto attention | low | 25 | +0.15% | 0.65x |
| News: Fed & macro | high | 40 | +0.07% | 0.97x |

## Luck filter (every check a genome must pass before it can go live)

3174 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1266 |
| val drawdown | big losses in practice | 1658 |
| exposure | barely trading | 310 |
| months won | one lucky month carrying the rest | 1752 |
| up and down markets | only winning in one market direction | 1208 |
| deflated Sharpe | best-of-many-tries luck | 3174 |
| enough trades | too few bets to judge | 13 |
| t-stat | returns not clearly above zero | 2943 |
| both coin groups | edge on only a few coins | 1585 |
| early and late | edge in only one stretch of time | 1803 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3174 |
| beats null | scores luck alone reaches on scrambled history | 2766 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -0.86 (Sharpe 0.19); Core 1h triplet reached val score -1.10 (Sharpe 0.38); 4h swing twin reached val score -0.56 (Sharpe 1.28); Majors 1h reached val score -1.27 (Sharpe 0.25). **The bar for real genomes: val score above -0.56.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 5.19 | 1.86 | 5.12 |
| formula | 3.74 | 4.34 | 3.41 |
| style | 1.65 | 1.04 | 0.72 |

## What works with what (ledger after 9 batch(es), older votes fade)

Worked best together: Halving cycle sin + S&P 500 5d return (+881.61); Fear & Greed 7d change + S&P 500 5d return (+841.68); Halving cycle cos + S&P 500 5d return (+658.71); Market dispersion + S&P 500 5d return (+594.11); S&P 500 5d return + Wikipedia crypto attention (+524.69); Moon phase sin (placebo) + S&P 500 5d return (+503.49).

Did not work: Skewness 7d + US dollar 5d change (-732.48); S&P 500 20d return + US dollar 5d change (-317.74); Nasdaq 5d return + S&P 500 20d return (-307.87); S&P 500 20d return + Wikipedia crypto attention (-213.43); Halving cycle cos + S&P 500 20d return (-206.34); Fear & Greed level + S&P 500 20d return (-202.05).

**Placebo check:** moon-phase inputs rank 14 and 16 of 93 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: Donchian position, Wikipedia attention 7d change, Correlation to BTC 7d, ADX trend strength, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1090 | 16.90 | -1.39 |
| 1 | 1170 | 20.04 | -3.54 |
| 2 | 1090 | 16.09 | -0.91 |
| 3 | 1320 | 3.20 | -1.12 |
| 4 | 1180 | 13.50 | -1.01 |
| 5 | 3880 | 2.28 | -0.05 |
| 6 | 1620 | 2.45 | -0.04 |
| 7 | 1440 | -0.52 | -1.49 |
| 8 | 1410 | 14.42 | -0.75 |
| 9 | 1110 | 12.20 | -0.22 |
| 10 | 1710 | -4.19 | -0.06 |
| 11 | 3140 | 2.25 | 0.16 |
| 12 | 1260 | 14.02 | -1.60 |
| 13 | 1260 | 6.89 | -1.14 |
| 14 | 1020 | 11.89 | -1.14 |
| 15 | 2810 | -1.51 | -1.59 |
| 16 | 2730 | 1.75 | -0.20 |
| 17 | 2870 | 2.70 | -1.36 |
| 18 | 4840 | 1.74 | 1.25 |
| 19 | 1000 | 11.75 | -0.19 |
| 20 | 1230 | 13.76 | -1.01 |
| 21 | 1260 | 18.13 | -2.83 |
| 22 | 1240 | 13.41 | -0.32 |
| 23 | 1490 | 0.74 | 0.34 |
| 24 | 1220 | 11.02 | -0.55 |
| 25 | 4080 | 2.89 | 1.82 |
| 26 | 2660 | 0.38 | 0.08 |
| 27 | 1650 | 9.91 | -1.18 |
| 28 | 1630 | 8.19 | -0.64 |
| 29 | 1470 | 10.74 | 0.22 |
| 30 | 2110 | 18.64 | -2.20 |
| 31 | 2170 | 10.40 | -3.57 |
| 32 | 2030 | 9.73 | -3.01 |
| 33 | 2890 | 3.60 | -1.44 |
| 34 | 2920 | 13.76 | -0.90 |
| 35 | 5840 | 2.86 | 0.59 |
| 36 | 1490 | 4.60 | -0.35 |
| 37 | 1180 | 1.96 | -0.62 |
| 38 | 1180 | 18.71 | -2.68 |
| 39 | 1020 | 11.68 | -1.55 |
| 40 | 1320 | 16.88 | -1.44 |
| 41 | 1330 | 14.11 | -3.17 |
| 42 | 1310 | 17.11 | 0.25 |
| 43 | 1780 | 2.52 | -1.12 |
| 44 | 1400 | 12.39 | -0.16 |
| 45 | 4080 | 1.67 | 0.46 |
| 46 | 2240 | 7.88 | 0.32 |
| 47 | 1790 | 11.99 | -0.59 |
| 48 | 1850 | 14.23 | 0.11 |
| 49 | 1810 | 13.14 | -0.14 |
| 50 | 1580 | 20.81 | -1.09 |
| 51 | 1580 | 22.19 | -3.64 |
| 52 | 580 | 17.60 | -1.31 |
| 53 | 620 | -0.76 | -1.93 |
| 54 | 440 | 15.18 | -0.71 |
| 55 | 3010 | 7.52 | -1.52 |
| 56 | 1880 | 9.92 | -0.51 |
| 57 | 1320 | 10.43 | -2.04 |
| 58 | 1310 | 14.86 | -1.20 |
| 59 | 1080 | 14.98 | -0.63 |
| 60 | 3460 | 4.99 | -2.42 |
| 61 | 6630 | 6.36 | -2.11 |
| 62 | 2470 | 17.69 | -1.62 |
| 63 | 6130 | 32.78 | -3.96 |
| 64 | 2970 | 18.09 | -1.31 |
| 65 | 3030 | 1.01 | -0.52 |
| 66 | 4650 | 6.36 | 0.38 |
| 67 | 1940 | 11.15 | -1.63 |
| 68 | 5020 | 21.36 | -0.50 |
| 69 | 2020 | 17.43 | -0.30 |
| 70 | 2090 | 20.71 | -1.53 |
| 71 | 2760 | 25.43 | -3.59 |
| 72 | 1620 | 0.31 | -0.02 |
| 73 | 3450 | 3.88 | 0.52 |
| 74 | 1270 | 13.03 | -1.02 |
| 75 | 670 | 5.39 | -2.39 |
| 76 | 660 | 11.32 | 0.03 |
| 77 | 750 | -0.00 | -0.17 |
| 78 | 3080 | 3.47 | 1.11 |
| 79 | 450 | 11.18 | -0.20 |
