# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.59.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.1% | 2.07 | 9.8% |
| Buy & hold, all 20 equal weight | -38.0% | -3.69 | 50.7% |
| Buy & hold, BTC | -42.2% | -4.74 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 3.08 | 3.09 | 3.08 | 0.46 | 8.2% | +5.3% | 1.33 | 8.6% | 83% | -0.01 | 37% |
| 2 | past best | formula | 2.90 | 3.04 | 2.76 | 0.45 | 15.0% | +8.5% | 1.23 | 14.0% | 100% | -0.25 | 71% |
| 3 | Bot styles 18 (formula) | formula | 2.46 | 2.31 | 2.62 | 0.26 | 8.3% | +7.9% | 1.77 | 9.4% | 100% | 0.03 | 41% |
| 4 | past best | formula | 2.85 | 2.78 | 2.92 | 0.38 | 8.1% | +7.6% | 1.80 | 8.8% | 75% | 0.04 | 39% |
| 5 | past best | formula | 3.02 | 3.02 | 3.01 | 0.44 | 7.8% | +13.7% | 3.27 | 8.0% | 83% | -0.11 | 43% |
| 6 | Bot styles 18 (formula) | formula | 2.65 | 1.93 | 3.36 | 0.18 | 7.9% | +3.2% | 0.91 | 8.4% | 100% | 0.00 | 35% |
| 7 | past best | formula | 2.78 | 2.71 | 2.86 | 0.36 | 7.4% | +7.5% | 2.02 | 7.2% | 83% | 0.01 | 33% |
| 8 | past best | formula | 2.78 | 2.70 | 2.87 | 0.36 | 7.6% | +2.8% | 0.80 | 8.2% | 75% | 0.02 | 36% |
| 9 | past best | formula | 3.04 | 2.28 | 3.79 | 0.26 | 7.7% | +13.2% | 3.22 | 7.8% | 92% | -0.08 | 34% |
| 10 | past best | formula | 2.48 | 2.65 | 2.31 | 0.35 | 12.1% | +10.0% | 1.60 | 12.6% | 100% | -0.22 | 55% |
| 11 | Majors 4h 35 (formula) | formula | 2.44 | 2.29 | 2.59 | 0.26 | 8.3% | +5.1% | 1.30 | 8.1% | 83% | 0.00 | 37% |
| 12 | past best | formula | 2.28 | 2.36 | 2.20 | 0.27 | 7.0% | +3.8% | 0.98 | 8.5% | 100% | -0.05 | 38% |
| 13 | past best | formula | 2.61 | 2.30 | 2.92 | 0.26 | 7.4% | +5.0% | 1.33 | 7.7% | 92% | -0.00 | 35% |
| 14 | past best | formula | 2.53 | 2.21 | 2.85 | 0.24 | 8.0% | +3.8% | 1.06 | 7.8% | 83% | 0.01 | 35% |
| 15 | past best | formula | 2.41 | 2.23 | 2.60 | 0.24 | 7.7% | +3.4% | 0.99 | 7.5% | 83% | 0.00 | 33% |

Across all 1936 hall-of-fame genomes: median test Sharpe -1.06, 22% positive. Correlation between validation score and test Sharpe: 0.11 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Regression slope 14d | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Daily pivot distance | 1.00 |
| VIX 5d change | 1.00 |
| Skewness 7d | 1.00 |
| VIX level | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 3d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Nasdaq 5d return | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +9.1% return, Sharpe 2.07, max drawdown 9.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.71·[max(S&P 500 5d return, S&P 500 20d return)] -11.69·[S&P 500 5d return] -1.96·[(US dollar 5d change - Nasdaq 5d return)] -0.26·[(S&P 500 5d return - US dollar 5d change)] | 3.08 | 83% | +5.3% | 1.33 |
| 2 | +0.64·[max(Halving cycle sin, Spot ETF net flows 5d)] -1.03·[(Long/short account ratio - Fear & Greed level)] -0.19·[News: Hacks & exploits × Cascade shock (decaying)] -8.20·[S&P 500 5d return when Wikipedia crypto attention > 0] | 2.90 | 100% | +8.5% | 1.23 |
| 3 | +1.66·[max(News tone shift (24h vs 7d), Wikipedia attention 7d change)] -37.31·[max(S&P 500 5d return, S&P 500 5d return)] -1.46·[BTC on-chain transactions 7d change × Moon phase sin (placebo)] +1.34·[OBV trend when Regression slope 3d > 0] | 2.46 | 100% | +7.9% | 1.77 |
| 4 | +1.78·[max(Wikipedia attention 7d change, S&P 500 5d return)] -10.60·[S&P 500 5d return] -1.38·[min(US dollar 5d change, US dollar 5d change)] +0.17·[Wikipedia attention 7d change × Wikipedia crypto attention] | 2.85 | 75% | +7.6% | 1.80 |
| 5 | -0.08·[min(Halving cycle cos, Fear & Greed level)] +2.91·[Stablecoin supply 7d change] -2.44·[(S&P 500 5d return - Funding carry vs market)] | 3.02 | 83% | +13.7% | 3.27 |
| 6 | +5.19·[VIX 5d change] -21.32·[S&P 500 5d return when Moon phase sin (placebo) > 0] +1.12·[(Fear & Greed level - VIX level)] +0.57·[min(Elliott leg vs prior same-dir, VIX 5d change)] | 2.65 | 100% | +3.2% | 0.91 |
| 7 | +1.50·[Fear & Greed 7d change] -29.01·[S&P 500 5d return] -1.75·[Fear & Greed level × Moon phase cos (placebo)] -0.06·[Open interest 1d change × RSI] | 2.78 | 83% | +7.5% | 2.02 |
| 8 | -0.23·[Ichimoku tenkan-kijun when Market dispersion > 0] +0.54·[min(Fear & Greed 7d change, Bollinger %B)] +1.35·[(S&P 500 5d return - US dollar 5d change)] -13.09·[S&P 500 5d return] | 2.78 | 75% | +2.8% | 0.80 |
| 9 | +0.24·[(News: Regulation - News: Hacks & exploits)] -28.26·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.01·[(News: Regulation - News: Adoption & partnerships)] -1.08·[max(News: Regulation, BTC implied vol (DVOL))] | 3.04 | 92% | +13.2% | 3.22 |
| 10 | +0.32·[min(Trend 30d (vol-scaled), News: Hacks & exploits)] +0.14·[Funding carry vs market] -3.44·[S&P 500 5d return when Hacker News crypto attention > 0] | 2.48 | 100% | +10.0% | 1.60 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -9.7% return, Sharpe -7.01, max drawdown 10.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +6.87·Funding carry -3.72·Trend-following -3.32·Cascade fade +2.75·Moving-average trend -1.44·RSI reversion | Past best | 1.27 | 67% | -10.4% | -6.75 |
| 2 | +8.87·Funding carry -4.59·Trend-following -4.51·Cascade fade +3.51·Moving-average trend -1.77·Grid | Past best | 1.15 | 83% | -9.0% | -6.22 |
| 3 | +7.73·Funding carry -5.57·Cascade fade -3.49·Pairs / relative value +3.28·Moving-average trend +2.29·DCA (buy the dip) | Past best | 0.98 | 83% | -5.2% | -3.36 |
| 4 | +10.85·Funding carry -9.04·Trend-following -7.43·Cascade fade +3.51·Moving-average trend +2.58·Grid | 4h swing twin | 1.15 | 67% | -13.3% | -7.21 |
| 5 | -13.81·Cascade fade +12.36·Funding carry -9.82·Trend-following -3.27·Pairs / relative value +2.78·Moving-average trend | Past best | 0.98 | 58% | -10.7% | -7.73 |
| 6 | +11.63·Funding carry -7.02·Trend-following -6.58·Cascade fade +4.64·Moving-average trend -1.97·Pairs / relative value | Past best | 0.89 | 67% | -7.0% | -5.00 |
| 7 | +10.07·Funding carry -6.87·Cascade fade +5.36·Moving-average trend -4.73·Trend-following -2.76·Pairs / relative value | Past best | 0.66 | 58% | -2.6% | -2.15 |
| 8 | +11.22·Funding carry -9.03·Cascade fade -3.91·Trend-following +3.59·Moving-average trend -3.57·Pairs / relative value | Recent majors | 0.41 | 67% | -4.5% | -2.43 |
| 9 | +10.17·Funding carry -7.11·Cascade fade -4.71·Trend-following -3.04·Pairs / relative value +2.86·Mean reversion | Past best | 0.79 | 67% | -5.7% | -3.50 |
| 10 | +10.83·Funding carry -8.72·Cascade fade -5.14·Trend-following -3.34·Pairs / relative value +1.87·Mean reversion | Past best | 0.88 | 58% | -10.5% | -6.29 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -13.2% | -12.8% | +0.5% | -13.2% |
| Core 1h twin (all 1h) | +5.5% | +4.4% | +7.4% | -5.9% |
| Core 1h triplet (all 1h) | -2.7% | -4.1% | +6.4% | -3.0% |
| Bot styles (all 1h) | +6.3% | +6.0% | +6.3% | +5.9% |
| 4h swing (all 4h) | -14.4% | -11.3% | -3.8% | -13.7% |
| 4h swing twin (all 4h) | +7.0% | +6.5% | +7.2% | +7.0% |
| Majors 1h (majors 1h) | -9.9% | -9.5% | -15.7% | -9.6% |
| Majors 4h (majors 4h) | +4.3% | +3.5% | +4.6% | +4.0% |
| Alts 1h (alts 1h) | -10.9% | -9.8% | +0.2% | -13.0% |
| Alts 4h (alts 4h) | -3.3% | +0.7% | +2.4% | -5.5% |
| Recent year 1h (all 1h recent) | -11.5% | -9.7% | -2.4% | -12.9% |
| Recent year 4h (all 4h recent) | -11.4% | -10.6% | -13.1% | -12.5% |
| Recent majors (majors 1h recent) | +1.0% | +1.1% | -1.6% | +1.9% |
| Recent alts (alts 1h recent) | -8.0% | +0.0% | +2.2% | -9.3% |
| No mirror 1h (all 1h) | +7.0% | +6.2% | +8.3% | +7.0% |
| No mirror 4h (all 4h) | +6.2% | +5.4% | +7.6% | +5.6% |

Species teams on the test window: neural -14.6%; formula +9.1%; style -9.7%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 8 | -2.45% | 1.39x |
| Headline volume 24h | high | 21 | +1.73% | 1.51x |
| Hacker News crypto attention | high | 9 | -1.25% | 1.34x |
| News tone shift (24h vs 7d) | low | 5 | -1.16% | 1.78x |
| BTC implied vol (DVOL) | low | 28 | -0.96% | 0.98x |
| BTC on-chain transactions 7d change | low | 8 | -0.86% | 1.19x |
| News: Adoption & partnerships | high | 33 | +0.81% | 0.94x |
| Implied minus realised vol | low | 21 | -0.61% | 1.69x |
| News tone shift (24h vs 7d) | high | 16 | +0.49% | 0.71x |
| News: Lawsuits & fraud | high | 32 | +0.35% | 0.97x |
| News: Hacks & exploits | high | 32 | +0.27% | 0.84x |
| BTC implied vol (DVOL) | high | 29 | +0.23% | 1.21x |
| BTC on-chain transactions 7d change | high | 23 | +0.22% | 0.98x |
| News: Fed & macro | high | 36 | +0.20% | 0.95x |
| News: ETF & institutional | high | 33 | +0.18% | 0.82x |

## Luck filter (every check a genome must pass before it can go live)

3176 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1170 |
| val drawdown | big losses in practice | 1616 |
| exposure | barely trading | 374 |
| months won | one lucky month carrying the rest | 1665 |
| up and down markets | only winning in one market direction | 1189 |
| deflated Sharpe | best-of-many-tries luck | 3176 |
| enough trades | too few bets to judge | 18 |
| t-stat | returns not clearly above zero | 2870 |
| both coin groups | edge on only a few coins | 1588 |
| early and late | edge in only one stretch of time | 1640 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3176 |
| beats null | scores luck alone reaches on scrambled history | 3060 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -0.67 (Sharpe 0.40); Core 1h triplet reached val score -2.26 (Sharpe 1.33); 4h swing twin reached val score -1.18 (Sharpe -0.12); Majors 1h reached val score 0.88 (Sharpe 2.18). **The bar for real genomes: val score above 0.88.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.41 | 1.95 | 5.54 |
| formula | 4.50 | 3.78 | 3.18 |
| style | 1.54 | 1.10 | 0.82 |

## What works with what (ledger after 8 batch(es), older votes fade)

Worked best together: Halving cycle sin + S&P 500 5d return (+824.87); Fear & Greed 7d change + S&P 500 5d return (+668.67); Halving cycle cos + S&P 500 5d return (+560.74); Fear & Greed level + S&P 500 5d return (+487.97); Market dispersion + S&P 500 5d return (+462.00); Moon phase sin (placebo) + S&P 500 5d return (+461.26).

Did not work: S&P 500 20d return + US dollar 5d change (-334.61); Skewness 7d + US dollar 5d change (-270.04); Nasdaq 5d return + S&P 500 20d return (-263.42); S&P 500 20d return + Wikipedia crypto attention (-219.03); 10y yield 5d change + S&P 500 20d return (-214.56); Halving cycle cos + S&P 500 20d return (-210.74).

**Placebo check:** moon-phase inputs rank 14 and 17 of 93 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: Relative strength 1d, Donchian position, Correlation to BTC 7d, ADX trend strength, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1180 | 18.37 | -0.35 |
| 1 | 1260 | 12.10 | -3.30 |
| 2 | 1170 | 13.84 | 0.29 |
| 3 | 1390 | 2.43 | -1.42 |
| 4 | 1150 | 12.45 | 0.10 |
| 5 | 3410 | -2.62 | 0.82 |
| 6 | 690 | 1.09 | -0.33 |
| 7 | 650 | -2.90 | -1.60 |
| 8 | 650 | 15.23 | 0.64 |
| 9 | 430 | 11.91 | 0.26 |
| 10 | 710 | -0.43 | -0.35 |
| 11 | 3220 | 0.87 | 0.68 |
| 12 | 650 | 15.45 | -0.52 |
| 13 | 650 | -2.90 | -2.26 |
| 14 | 440 | 11.13 | -0.31 |
| 15 | 2790 | 2.70 | -1.49 |
| 16 | 2750 | 3.16 | -0.07 |
| 17 | 2750 | 2.17 | -1.54 |
| 18 | 4700 | 4.25 | 1.72 |
| 19 | 1010 | 12.15 | 0.44 |
| 20 | 610 | 16.89 | -0.50 |
| 21 | 620 | 16.02 | -2.72 |
| 22 | 600 | 14.64 | -0.38 |
| 23 | 660 | 2.26 | -1.53 |
| 24 | 450 | 11.48 | 0.12 |
| 25 | 2740 | 5.26 | 0.92 |
| 26 | 1230 | 1.62 | -0.10 |
| 27 | 1160 | 8.99 | -0.58 |
| 28 | 1110 | 11.36 | -1.52 |
| 29 | 880 | 11.93 | -0.35 |
| 30 | 2520 | 19.01 | -2.79 |
| 31 | 2470 | 10.72 | -3.46 |
| 32 | 2440 | 12.45 | 1.22 |
| 33 | 3870 | 3.45 | -2.20 |
| 34 | 3790 | 14.28 | -1.62 |
| 35 | 5990 | 2.16 | 1.26 |
| 36 | 3130 | 4.33 | -0.90 |
| 37 | 2420 | -2.90 | -1.79 |
| 38 | 2410 | 17.78 | -1.99 |
| 39 | 2690 | 11.67 | -2.11 |
| 40 | 1310 | 14.72 | 0.04 |
| 41 | 1330 | 20.17 | -3.10 |
| 42 | 1310 | 17.18 | 1.29 |
| 43 | 1770 | -0.03 | -1.45 |
| 44 | 1400 | 11.92 | 0.40 |
| 45 | 3610 | -0.73 | -0.13 |
| 46 | 910 | 3.50 | 0.65 |
| 47 | 820 | 8.39 | -0.19 |
| 48 | 830 | 14.95 | 0.34 |
| 49 | 580 | 10.89 | 0.05 |
| 50 | 2540 | 20.07 | -0.12 |
| 51 | 2510 | 34.25 | -5.54 |
| 52 | 950 | 16.30 | -0.36 |
| 53 | 1120 | 2.15 | -1.85 |
| 54 | 890 | 16.15 | -0.00 |
| 55 | 3700 | 10.81 | -1.40 |
| 56 | 1730 | 7.53 | -0.26 |
| 57 | 1500 | 10.02 | -1.77 |
| 58 | 1450 | 15.35 | -1.40 |
| 59 | 1320 | 16.84 | -0.32 |
| 60 | 4250 | 5.70 | 0.51 |
| 61 | 6240 | 8.99 | -0.19 |
| 62 | 2810 | 17.46 | -1.70 |
| 63 | 6860 | 27.81 | -4.15 |
| 64 | 3450 | 18.31 | -1.30 |
| 65 | 2840 | 5.89 | -1.62 |
| 66 | 4300 | 7.66 | -0.14 |
| 67 | 1890 | 4.00 | -2.62 |
| 68 | 4850 | 20.07 | -0.05 |
| 69 | 1820 | 17.08 | 0.57 |
| 70 | 1650 | 20.44 | -1.33 |
| 71 | 2130 | 26.62 | -3.66 |
| 72 | 1340 | 0.73 | -0.26 |
| 73 | 2730 | 2.69 | 0.96 |
| 74 | 910 | 11.53 | 0.12 |
| 75 | 1570 | 8.02 | -2.52 |
| 76 | 1560 | 11.84 | -0.01 |
| 77 | 2900 | 2.02 | -2.02 |
| 78 | 4150 | 5.42 | 0.68 |
| 79 | 1440 | 13.15 | -0.21 |
