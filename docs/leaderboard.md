# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.56.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +8.6% | 2.35 | 7.1% |
| Buy & hold, all 20 equal weight | -39.1% | -3.85 | 50.7% |
| Buy & hold, BTC | -42.4% | -4.77 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 3.08 | 2.33 | 3.84 | 0.33 | 7.7% | +12.9% | 3.14 | 7.8% | 100% | -0.08 | 34% |
| 2 | past best | formula | 3.09 | 3.10 | 3.08 | 0.54 | 7.8% | +13.6% | 3.25 | 8.0% | 83% | -0.11 | 43% |
| 3 | Core 1h twin 5 (formula) | formula | 2.50 | 2.33 | 2.67 | 0.33 | 7.6% | -2.0% | -0.36 | 10.1% | 100% | 0.07 | 36% |
| 4 | past best | formula | 2.82 | 3.00 | 2.63 | 0.51 | 14.9% | +10.0% | 1.40 | 14.0% | 92% | -0.25 | 71% |
| 5 | No mirror 4h 78 (formula) | formula | 2.21 | 1.98 | 2.44 | 0.25 | 9.4% | +5.2% | 1.34 | 8.3% | 100% | -0.30 | 36% |
| 6 | past best | formula | 2.92 | 3.10 | 2.74 | 0.54 | 17.0% | +18.1% | 2.83 | 12.0% | 92% | -0.13 | 54% |
| 7 | past best | formula | 2.84 | 1.72 | 3.95 | 0.19 | 10.4% | +11.4% | 2.73 | 7.7% | 92% | -0.07 | 35% |
| 8 | past best | formula | 2.45 | 1.68 | 3.22 | 0.18 | 7.9% | +2.5% | 0.74 | 8.4% | 100% | -0.00 | 35% |
| 9 | past best | formula | 2.50 | 2.42 | 2.57 | 0.35 | 7.4% | +6.8% | 1.85 | 7.2% | 83% | 0.01 | 33% |
| 10 | past best | formula | 2.21 | 2.06 | 2.36 | 0.26 | 8.3% | +7.5% | 1.69 | 9.4% | 100% | 0.03 | 41% |
| 11 | past best | formula | 2.78 | 2.82 | 2.74 | 0.46 | 8.1% | +4.4% | 1.14 | 8.6% | 75% | -0.01 | 37% |
| 12 | past best | formula | 2.48 | 2.38 | 2.59 | 0.34 | 7.6% | +2.5% | 0.73 | 8.2% | 75% | 0.02 | 36% |
| 13 | Bot styles 18 (formula) | formula | 2.07 | 2.13 | 2.01 | 0.28 | 7.4% | +3.2% | 0.96 | 7.5% | 92% | -0.01 | 32% |
| 14 | past best | formula | 2.33 | 2.01 | 2.65 | 0.25 | 7.4% | +4.1% | 1.11 | 7.7% | 83% | -0.01 | 35% |
| 15 | past best | formula | 2.52 | 2.53 | 2.51 | 0.38 | 7.3% | +2.5% | 0.84 | 7.1% | 75% | 0.01 | 29% |

Across all 1936 hall-of-fame genomes: median test Sharpe -1.44, 16% positive. Correlation between validation score and test Sharpe: -0.39 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Daily pivot distance | 1.00 |
| MACD hist | 1.00 |
| 10y yield 5d change | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Fibonacci level gap | 1.00 |
| VIX level | 1.00 |
| Regression slope 3d | 1.00 |
| Nasdaq 5d return | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| VIX 5d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.6% return, Sharpe 2.35, max drawdown 7.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.24·[(News: Regulation - News: Hacks & exploits)] -28.26·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.01·[(News: Regulation - News: Adoption & partnerships)] -1.08·[max(News: Regulation, BTC implied vol (DVOL))] | 3.08 | 100% | +12.9% | 3.14 |
| 2 | -0.08·[min(Halving cycle cos, Fear & Greed level)] +2.91·[Stablecoin supply 7d change] -2.44·[(S&P 500 5d return - Funding carry vs market)] | 3.09 | 83% | +13.6% | 3.25 |
| 3 | +1.49·[News: Adoption & partnerships when S&P 500 5d return > 0] +10.47·[Halving cycle cos when S&P 500 5d return > 0] -0.88·[min(Wikipedia attention 7d change, News: Hacks & exploits)] -1.02·[max(Donchian position, News: Lawsuits & fraud)] | 2.50 | 100% | -2.0% | -0.36 |
| 4 | +0.64·[max(Halving cycle sin, Spot ETF net flows 5d)] -1.03·[(Long/short account ratio - Fear & Greed level)] -0.19·[News: Hacks & exploits × Cascade shock (decaying)] -8.20·[S&P 500 5d return when Wikipedia crypto attention > 0] | 2.82 | 92% | +10.0% | 1.40 |
| 5 | +3.14·[min(News tone 24h, Fear & Greed level)] -38.45·[10y yield 5d change when Halving cycle sin > 0] -1.10·[(Elliott phase cos - News tone 24h)] +1.19·[max(Nasdaq 5d return, BTC on-chain transactions 7d change)] | 2.21 | 100% | +5.2% | 1.34 |
| 6 | -32.80·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.22·[Same-hour seasonality 60d × Daily pivot distance] -2.74·[max(Halving cycle sin, DeFi TVL 7d change)] -0.08·[(Return 1h - Trend 30d (vol-scaled))] | 2.92 | 92% | +18.1% | 2.83 |
| 7 | -21.09·[(S&P 500 5d return - Stablecoin supply 7d change)] -0.54·[min(News tone 24h, BTC on-chain transactions 7d change)] -1.58·[News: Regulation when Weekday sin > 0] | 2.84 | 92% | +11.4% | 2.73 |
| 8 | +5.19·[VIX 5d change] -21.32·[S&P 500 5d return when Moon phase sin (placebo) > 0] +1.12·[(Fear & Greed level - VIX level)] +0.57·[min(Elliott leg vs prior same-dir, VIX 5d change)] | 2.45 | 100% | +2.5% | 0.74 |
| 9 | +1.50·[Fear & Greed 7d change] -29.01·[S&P 500 5d return] -1.75·[Fear & Greed level × Moon phase cos (placebo)] -0.06·[Open interest 1d change × RSI] | 2.50 | 83% | +6.8% | 1.85 |
| 10 | +1.66·[max(News tone shift (24h vs 7d), Wikipedia attention 7d change)] -37.31·[max(S&P 500 5d return, S&P 500 5d return)] -1.46·[BTC on-chain transactions 7d change × Moon phase sin (placebo)] +1.34·[OBV trend when Regression slope 3d > 0] | 2.21 | 100% | +7.5% | 1.69 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -9.4% return, Sharpe -6.78, max drawdown 10.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +6.87·Funding carry -3.72·Trend-following -3.32·Cascade fade +2.75·Moving-average trend -1.44·RSI reversion | Past best | 1.21 | 67% | -10.1% | -6.53 |
| 2 | +8.87·Funding carry -4.59·Trend-following -4.51·Cascade fade +3.51·Moving-average trend -1.77·Grid | Past best | 1.08 | 83% | -8.7% | -5.98 |
| 3 | +7.73·Funding carry -5.57·Cascade fade -3.49·Pairs / relative value +3.28·Moving-average trend +2.29·DCA (buy the dip) | Past best | 0.94 | 83% | -4.4% | -2.88 |
| 4 | +10.85·Funding carry -9.04·Trend-following -7.43·Cascade fade +3.51·Moving-average trend +2.58·Grid | Past best | 1.06 | 67% | -13.0% | -7.05 |
| 5 | -13.81·Cascade fade +12.36·Funding carry -9.82·Trend-following -3.27·Pairs / relative value +2.78·Moving-average trend | Past best | 0.86 | 50% | -10.7% | -7.76 |
| 6 | +8.67·Funding carry -6.46·Trend-following -5.99·Cascade fade +4.31·Moving-average trend +1.69·Mean reversion | No mirror 1h | 0.77 | 75% | -10.0% | -5.80 |
| 7 | +14.41·Funding carry -8.62·Trend-following +5.44·Moving-average trend -4.50·Cascade fade +4.48·Mean reversion | Core 1h twin | 0.64 | 50% | -4.0% | -3.28 |
| 8 | +11.22·Funding carry -9.03·Cascade fade -3.91·Trend-following +3.59·Moving-average trend -3.57·Pairs / relative value | Past best | 0.31 | 42% | -3.6% | -1.94 |
| 9 | +11.63·Funding carry -7.02·Trend-following -6.58·Cascade fade +4.64·Moving-average trend -1.97·Pairs / relative value | Past best | 0.81 | 67% | -6.6% | -4.76 |
| 10 | +10.07·Funding carry -6.87·Cascade fade +5.36·Moving-average trend -4.73·Trend-following -2.76·Pairs / relative value | Past best | 0.55 | 58% | -2.1% | -1.75 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -15.9% | -14.7% | -15.3% | -15.3% |
| Core 1h twin (all 1h) | +0.3% | +0.4% | +1.3% | -0.1% |
| Core 1h triplet (all 1h) | -1.7% | -8.0% | -1.1% | -8.7% |
| Bot styles (all 1h) | +3.5% | +2.3% | +4.6% | +3.5% |
| 4h swing (all 4h) | -9.9% | -7.8% | -13.8% | -9.3% |
| 4h swing twin (all 4h) | +2.5% | +3.7% | +2.6% | +2.4% |
| Majors 1h (majors 1h) | -2.4% | +1.0% | -4.0% | -6.2% |
| Majors 4h (majors 4h) | -12.2% | -10.8% | -15.6% | -12.9% |
| Alts 1h (alts 1h) | -9.8% | -3.6% | -1.9% | -11.5% |
| Alts 4h (alts 4h) | +6.3% | +6.3% | +7.4% | +5.5% |
| Recent year 1h (all 1h recent) | -10.3% | -9.1% | -7.9% | -12.7% |
| Recent year 4h (all 4h recent) | -10.8% | -9.7% | -13.1% | -10.6% |
| Recent majors (majors 1h recent) | -9.2% | -8.2% | -11.0% | -8.5% |
| Recent alts (alts 1h recent) | +8.5% | +5.8% | +10.6% | +7.5% |
| No mirror 1h (all 1h) | +9.7% | +8.1% | +11.0% | +8.2% |
| No mirror 4h (all 4h) | +3.6% | +2.9% | +4.6% | +3.2% |

Species teams on the test window: neural -5.4%; formula +8.6%; style -9.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 8 | -2.45% | 1.39x |
| News tone shift (24h vs 7d) | low | 6 | -1.34% | 1.90x |
| Hacker News crypto attention | high | 9 | -1.25% | 1.34x |
| Headline volume 24h | high | 22 | +1.12% | 1.52x |
| BTC implied vol (DVOL) | low | 28 | -0.96% | 0.98x |
| BTC on-chain transactions 7d change | low | 8 | -0.86% | 1.19x |
| News: Adoption & partnerships | high | 38 | +0.78% | 0.94x |
| Implied minus realised vol | low | 21 | -0.61% | 1.69x |
| News tone shift (24h vs 7d) | high | 17 | +0.43% | 0.69x |
| News: Lawsuits & fraud | high | 34 | +0.40% | 1.07x |
| News: Regulation | high | 36 | -0.25% | 1.02x |
| News: Fed & macro | high | 43 | +0.24% | 1.01x |
| BTC implied vol (DVOL) | high | 29 | +0.23% | 1.21x |
| BTC on-chain transactions 7d change | high | 23 | +0.22% | 0.98x |
| News: Hacks & exploits | high | 33 | +0.22% | 0.84x |

## Luck filter (every check a genome must pass before it can go live)

3176 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1263 |
| val drawdown | big losses in practice | 1456 |
| exposure | barely trading | 462 |
| months won | one lucky month carrying the rest | 1712 |
| up and down markets | only winning in one market direction | 1200 |
| deflated Sharpe | best-of-many-tries luck | 3176 |
| enough trades | too few bets to judge | 9 |
| t-stat | returns not clearly above zero | 2999 |
| both coin groups | edge on only a few coins | 1545 |
| early and late | edge in only one stretch of time | 1679 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3176 |
| beats null | scores luck alone reaches on scrambled history | 3155 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.66 (Sharpe -1.01); Core 1h triplet reached val score -1.49 (Sharpe 1.21); 4h swing twin reached val score -0.90 (Sharpe 0.85); Majors 1h reached val score 1.19 (Sharpe 2.65). **The bar for real genomes: val score above 1.19.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.07 | 2.57 | 3.80 |
| formula | 4.07 | 4.31 | 3.49 |
| style | 1.72 | 1.02 | 0.74 |

## What works with what (ledger after 10 batch(es), older votes fade)

Worked best together: Halving cycle sin + S&P 500 5d return (+1020.84); Halving cycle cos + S&P 500 5d return (+993.67); Fear & Greed 7d change + S&P 500 5d return (+908.53); Market dispersion + S&P 500 5d return (+545.04); Nasdaq 5d return + S&P 500 5d return (+508.73); Moon phase sin (placebo) + S&P 500 5d return (+483.70).

Did not work: Skewness 7d + US dollar 5d change (-756.49); Moon phase sin (placebo) + S&P 500 20d return (-351.69); Halving cycle cos + S&P 500 20d return (-339.02); Nasdaq 5d return + S&P 500 20d return (-295.69); Moon phase cos (placebo) + S&P 500 20d return (-283.30); Fear & Greed level + S&P 500 20d return (-274.79).

**Placebo check:** moon-phase inputs rank 14 and 17 of 93 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: Wikipedia attention 7d change, Donchian position, Correlation to BTC 7d, Relative strength 7d, Regression projection 3d->1d, ADX trend strength.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1060 | 14.03 | -1.55 |
| 1 | 1060 | 14.20 | -3.30 |
| 2 | 1080 | 16.47 | -0.62 |
| 3 | 1470 | 3.85 | -1.28 |
| 4 | 990 | 12.40 | -1.31 |
| 5 | 2610 | 4.14 | 1.60 |
| 6 | 1290 | 1.03 | -0.03 |
| 7 | 1170 | -2.90 | -1.49 |
| 8 | 1190 | 13.66 | -1.18 |
| 9 | 940 | 10.42 | -0.62 |
| 10 | 1640 | 2.99 | -0.19 |
| 11 | 3490 | 0.07 | 0.29 |
| 12 | 1430 | 15.45 | -1.16 |
| 13 | 1450 | -2.90 | -1.49 |
| 14 | 1210 | 11.22 | -1.17 |
| 15 | 2890 | 1.04 | -1.63 |
| 16 | 2820 | 1.23 | -0.25 |
| 17 | 2770 | -0.26 | -1.20 |
| 18 | 4880 | 2.87 | 1.31 |
| 19 | 1000 | 10.10 | -0.47 |
| 20 | 1090 | 14.30 | -0.29 |
| 21 | 1090 | 20.71 | -2.48 |
| 22 | 1110 | 16.70 | -0.47 |
| 23 | 1800 | 2.82 | -1.64 |
| 24 | 950 | 12.89 | -0.68 |
| 25 | 3080 | 5.27 | 0.88 |
| 26 | 720 | -0.09 | -0.33 |
| 27 | 670 | 5.68 | -1.04 |
| 28 | 660 | 8.27 | -1.44 |
| 29 | 440 | 9.63 | -0.13 |
| 30 | 2300 | 17.22 | -2.18 |
| 31 | 2300 | 13.42 | -4.05 |
| 32 | 2290 | 10.44 | 0.62 |
| 33 | 3430 | 3.19 | -1.90 |
| 34 | 3470 | 13.99 | -1.58 |
| 35 | 5940 | 1.31 | 0.21 |
| 36 | 1480 | 5.07 | 0.18 |
| 37 | 1160 | 10.59 | 0.40 |
| 38 | 1160 | 15.05 | -2.31 |
| 39 | 1020 | 10.24 | 0.31 |
| 40 | 740 | 14.80 | -0.73 |
| 41 | 740 | 16.61 | -3.06 |
| 42 | 740 | 15.36 | -0.65 |
| 43 | 820 | 2.40 | -1.41 |
| 44 | 560 | 11.57 | -1.10 |
| 45 | 4220 | 2.04 | 0.37 |
| 46 | 2310 | 4.78 | 0.28 |
| 47 | 1840 | 2.02 | -1.39 |
| 48 | 1880 | 14.14 | -0.85 |
| 49 | 1910 | 11.85 | -0.25 |
| 50 | 1580 | 21.37 | -2.10 |
| 51 | 1570 | 32.58 | -3.75 |
| 52 | 570 | 17.40 | -0.73 |
| 53 | 630 | -0.30 | -1.97 |
| 54 | 430 | 15.07 | -0.89 |
| 55 | 4020 | 7.14 | -1.91 |
| 56 | 2590 | 7.91 | -0.69 |
| 57 | 1590 | 10.28 | -2.79 |
| 58 | 1580 | 13.58 | -2.93 |
| 59 | 1440 | 17.57 | -0.61 |
| 60 | 2980 | 5.98 | -0.76 |
| 61 | 5190 | 7.54 | 0.74 |
| 62 | 2290 | 16.84 | -1.14 |
| 63 | 5750 | 24.83 | -4.38 |
| 64 | 2510 | 18.07 | -1.77 |
| 65 | 900 | -1.38 | -1.79 |
| 66 | 3430 | 9.63 | -0.08 |
| 67 | 800 | 9.31 | -1.94 |
| 68 | 2170 | 20.59 | -1.42 |
| 69 | 570 | 15.53 | -0.87 |
| 70 | 2280 | 21.46 | -1.51 |
| 71 | 2820 | 27.72 | -4.45 |
| 72 | 2720 | -0.87 | -0.02 |
| 73 | 3670 | 2.97 | 0.43 |
| 74 | 1360 | 11.78 | -0.42 |
| 75 | 670 | 10.15 | -1.16 |
| 76 | 680 | 13.92 | -1.11 |
| 77 | 750 | -0.65 | -2.14 |
| 78 | 3530 | 3.53 | 1.40 |
| 79 | 460 | 10.23 | -0.52 |
