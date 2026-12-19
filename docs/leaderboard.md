# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.64.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.8% | 1.13 | 10.3% |
| Buy & hold, all 20 equal weight | -38.7% | -3.78 | 50.7% |
| Buy & hold, BTC | -42.4% | -4.78 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Core 1h twin 5 (formula) | formula | 2.91 | 3.05 | 2.77 | 0.63 | 14.9% | +9.3% | 1.32 | 14.0% | 100% | -0.25 | 71% |
| 2 | 4h swing twin 25 (formula) | formula | 2.97 | 2.97 | 2.98 | 0.61 | 7.8% | +13.6% | 3.24 | 8.0% | 83% | -0.11 | 43% |
| 3 | past best | formula | 3.09 | 2.98 | 3.19 | 0.61 | 14.0% | -4.9% | -0.47 | 17.4% | 83% | 0.01 | 64% |
| 4 | past best | formula | 2.86 | 2.77 | 2.95 | 0.55 | 7.7% | -2.8% | -0.60 | 10.1% | 83% | -0.00 | 34% |
| 5 | past best | formula | 2.73 | 2.63 | 2.82 | 0.52 | 8.1% | +6.9% | 1.66 | 8.8% | 75% | 0.04 | 39% |
| 6 | past best | formula | 2.85 | 2.16 | 3.55 | 0.39 | 9.8% | +12.9% | 3.15 | 7.8% | 92% | -0.08 | 34% |
| 7 | Bot styles 18 (formula) | formula | 2.08 | 2.13 | 2.04 | 0.38 | 7.8% | +6.6% | 1.75 | 7.5% | 100% | 0.06 | 34% |
| 8 | past best | formula | 2.86 | 2.88 | 2.85 | 0.59 | 8.2% | +4.5% | 1.15 | 8.6% | 83% | -0.01 | 37% |
| 9 | Bot styles 18 (formula) | formula | 2.81 | 2.58 | 3.04 | 0.50 | 9.1% | -4.4% | -0.80 | 13.1% | 83% | 0.00 | 42% |
| 10 | past best | formula | 2.79 | 3.00 | 2.59 | 0.62 | 7.7% | -0.2% | 0.06 | 9.1% | 83% | -0.02 | 34% |
| 11 | past best | formula | 2.70 | 1.74 | 3.66 | 0.28 | 10.5% | +11.4% | 2.74 | 7.7% | 92% | -0.07 | 35% |
| 12 | past best | formula | 2.84 | 2.83 | 2.85 | 0.57 | 8.8% | -3.7% | -0.75 | 10.9% | 83% | 0.01 | 38% |
| 13 | Core 1h triplet 11 (formula) | formula | 2.20 | 2.25 | 2.14 | 0.41 | 7.0% | +3.5% | 0.92 | 8.5% | 92% | -0.05 | 38% |
| 14 | past best | formula | 2.69 | 2.61 | 2.77 | 0.51 | 8.8% | -3.8% | -0.78 | 11.1% | 75% | 0.01 | 37% |
| 15 | past best | formula | 2.40 | 2.07 | 2.72 | 0.36 | 7.4% | +4.1% | 1.12 | 7.7% | 92% | -0.00 | 35% |

Across all 1938 hall-of-fame genomes: median test Sharpe -1.07, 24% positive. Correlation between validation score and test Sharpe: -0.24 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Wikipedia crypto attention | 1.00 |
| VIX level | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Regression slope 14d | 1.00 |
| 10y yield 5d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Nasdaq 5d return | 1.00 |
| Distance from 7d mean | 1.00 |
| Moon phase sin (placebo) | 1.00 |
| Ichimoku cloud distance | 0.90 |
| VIX 5d change | 0.90 |
| Daily pivot distance | 0.90 |
| Fear & Greed 7d change | 0.90 |
| MACD hist | 0.90 |
| Regression slope 3d | 0.90 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.8% return, Sharpe 1.13, max drawdown 10.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.64·[max(Halving cycle sin, Spot ETF net flows 5d)] -1.03·[(Long/short account ratio - Fear & Greed level)] -0.19·[News: Hacks & exploits × Cascade shock (decaying)] -8.20·[S&P 500 5d return when Wikipedia crypto attention > 0] | 2.91 | 100% | +9.3% | 1.32 |
| 2 | -0.08·[min(Halving cycle cos, Fear & Greed level)] +2.91·[Stablecoin supply 7d change] -2.44·[(S&P 500 5d return - Funding carry vs market)] | 2.97 | 83% | +13.6% | 3.24 |
| 3 | -0.71·[S&P 500 20d return when News: Adoption & partnerships > 0] -26.78·[(S&P 500 5d return - News tone shift (24h vs 7d))] -0.74·[(S&P 500 5d return - News: Regulation)] | 3.09 | 83% | -4.9% | -0.47 |
| 4 | -0.46·[Fear & Greed level × DeFi TVL 7d change] -18.20·[(S&P 500 5d return - News tone shift (24h vs 7d))] -0.13·[OBV trend] +0.36·[(Market dispersion - Autocorrelation 3d)] | 2.86 | 83% | -2.8% | -0.60 |
| 5 | +1.78·[max(Wikipedia attention 7d change, S&P 500 5d return)] -10.60·[S&P 500 5d return] -1.38·[min(US dollar 5d change, US dollar 5d change)] +0.17·[Wikipedia attention 7d change × Wikipedia crypto attention] | 2.73 | 75% | +6.9% | 1.66 |
| 6 | +0.24·[(News: Regulation - News: Hacks & exploits)] -28.26·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.01·[(News: Regulation - News: Adoption & partnerships)] -1.08·[max(News: Regulation, BTC implied vol (DVOL))] | 2.85 | 92% | +12.9% | 3.15 |
| 7 | +2.79·[Fear & Greed 7d change when Headline volume 24h > 0] -31.95·[(Nasdaq 5d return - VIX level)] -2.52·[(VIX level - Fear & Greed 7d change)] +0.76·[(Return 7d - Ichimoku tenkan-kijun)] | 2.08 | 100% | +6.6% | 1.75 |
| 8 | -0.71·[max(S&P 500 5d return, S&P 500 20d return)] -11.69·[S&P 500 5d return] -1.96·[(US dollar 5d change - Nasdaq 5d return)] -0.26·[(S&P 500 5d return - US dollar 5d change)] | 2.86 | 83% | +4.5% | 1.15 |
| 9 | -0.78·[min(Skewness 7d, Ichimoku cloud distance)] -37.23·[(S&P 500 5d return - News tone shift (24h vs 7d))] +0.30·[(News: Regulation - BTC hash rate 14d change)] +0.35·[min(Halving cycle sin, Kurtosis 7d)] | 2.81 | 83% | -4.4% | -0.80 |
| 10 | -0.11·[min(Daily pivot distance, News: Adoption & partnerships)] -15.73·[(S&P 500 5d return - News tone shift (24h vs 7d))] +0.36·[max(Halving cycle cos, Kaufman efficiency)] +0.82·[Volatility of volatility × Funding rate] | 2.79 | 83% | -0.2% | 0.06 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -7.0% return, Sharpe -5.31, max drawdown 7.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +8.87·Funding carry -4.59·Trend-following -4.51·Cascade fade +3.51·Moving-average trend -1.77·Grid | Past best | 1.02 | 83% | -8.7% | -6.03 |
| 2 | +6.87·Funding carry -3.72·Trend-following -3.32·Cascade fade +2.75·Moving-average trend -1.44·RSI reversion | Past best | 1.16 | 67% | -10.1% | -6.53 |
| 3 | +7.73·Funding carry -5.57·Cascade fade -3.49·Pairs / relative value +3.28·Moving-average trend +2.29·DCA (buy the dip) | Past best | 0.82 | 75% | -4.4% | -2.88 |
| 4 | +10.07·Funding carry -6.87·Cascade fade +5.36·Moving-average trend -4.73·Trend-following -2.76·Pairs / relative value | Past best | 0.56 | 58% | -2.1% | -1.72 |
| 5 | +12.83·Funding carry -11.55·Trend-following -8.76·Cascade fade +8.40·Moving-average trend +2.68·Mean reversion | Past best | 0.65 | 58% | -9.4% | -6.30 |
| 6 | +19.27·Funding carry -12.77·Trend-following -10.46·Cascade fade +7.55·Moving-average trend +3.20·Mean reversion | 4h swing twin | 0.55 | 67% | -6.7% | -3.79 |
| 7 | +6.73·Funding carry -3.64·Trend-following -3.10·Cascade fade +2.75·Moving-average trend -0.93·Pairs / relative value | Past best | 0.79 | 83% | -6.0% | -4.36 |
| 8 | +6.15·Funding carry -3.91·Cascade fade -3.49·Trend-following +2.12·Moving-average trend -0.76·Pairs / relative value | Past best | 0.87 | 83% | -6.8% | -4.60 |
| 9 | +5.52·Funding carry -2.54·Cascade fade -2.39·Trend-following -2.38·Pairs / relative value -1.64·Momentum rotation | Past best | 0.77 | 75% | -5.9% | -5.23 |
| 10 | +7.43·Funding carry -5.57·Cascade fade +3.28·Moving-average trend +2.29·DCA (buy the dip) -2.27·Trend-following | Past best | 0.37 | 67% | -4.4% | -3.10 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -11.2% | -10.5% | -4.2% | -14.0% |
| Core 1h twin (all 1h) | +6.4% | +4.2% | +8.1% | +5.8% |
| Core 1h triplet (all 1h) | +5.9% | +8.7% | +7.2% | +5.4% |
| Bot styles (all 1h) | +3.0% | +4.0% | +4.8% | +2.0% |
| 4h swing (all 4h) | -14.8% | -14.3% | -5.3% | -15.2% |
| 4h swing twin (all 4h) | +5.7% | +7.4% | +8.1% | +5.0% |
| Majors 1h (majors 1h) | -13.9% | -14.2% | -15.1% | -14.1% |
| Majors 4h (majors 4h) | +15.1% | +14.5% | +17.5% | +14.3% |
| Alts 1h (alts 1h) | -7.3% | -6.9% | +2.8% | -12.0% |
| Alts 4h (alts 4h) | +2.0% | +4.5% | +3.1% | +1.6% |
| Recent year 1h (all 1h recent) | -8.2% | -7.4% | +5.1% | -11.5% |
| Recent year 4h (all 4h recent) | -9.7% | -9.9% | -11.1% | -9.2% |
| Recent majors (majors 1h recent) | -9.4% | -7.6% | -9.2% | -8.7% |
| Recent alts (alts 1h recent) | -10.3% | -9.9% | -7.4% | -9.4% |
| No mirror 1h (all 1h) | +6.7% | +7.9% | +5.9% | +6.7% |
| No mirror 4h (all 4h) | +4.5% | +4.8% | +4.9% | +4.2% |

Species teams on the test window: neural -21.2%; formula +4.8%; style -7.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 12 | +2.76% | 1.75x |
| Implied minus realised vol | high | 8 | -2.45% | 1.39x |
| Hacker News crypto attention | high | 9 | -1.25% | 1.34x |
| BTC implied vol (DVOL) | low | 28 | -0.96% | 0.98x |
| BTC on-chain transactions 7d change | low | 8 | -0.86% | 1.19x |
| News: Lawsuits & fraud | high | 21 | +0.84% | 0.85x |
| News: ETF & institutional | high | 25 | +0.65% | 0.71x |
| News: Hacks & exploits | high | 20 | +0.63% | 0.81x |
| Implied minus realised vol | low | 21 | -0.61% | 1.69x |
| News tone shift (24h vs 7d) | high | 16 | +0.49% | 0.71x |
| News: Adoption & partnerships | high | 24 | +0.43% | 0.78x |
| News: Fed & macro | high | 25 | -0.28% | 1.02x |
| BTC implied vol (DVOL) | high | 29 | +0.23% | 1.21x |
| BTC on-chain transactions 7d change | high | 23 | +0.22% | 0.98x |
| Hacker News crypto attention | low | 25 | +0.15% | 0.65x |

## Luck filter (every check a genome must pass before it can go live)

3178 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1408 |
| val drawdown | big losses in practice | 1683 |
| exposure | barely trading | 390 |
| months won | one lucky month carrying the rest | 1848 |
| up and down markets | only winning in one market direction | 1291 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 32 |
| t-stat | returns not clearly above zero | 2947 |
| both coin groups | edge on only a few coins | 1556 |
| early and late | edge in only one stretch of time | 1718 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3178 |
| beats null | scores luck alone reaches on scrambled history | 3177 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -0.44 (Sharpe 1.12); Core 1h triplet reached val score -1.99 (Sharpe -0.45); 4h swing twin reached val score -1.73 (Sharpe 0.13); Majors 1h reached val score 1.67 (Sharpe 2.88). **The bar for real genomes: val score above 1.67.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.74 | 1.30 | 5.39 |
| formula | 6.30 | 4.87 | 2.33 |
| style | 1.80 | 0.56 | 0.57 |

## What works with what (ledger after 6 batch(es), older votes fade)

Worked best together: News tone shift (24h vs 7d) + S&P 500 5d return (+553.16); Halving cycle sin + S&P 500 5d return (+396.20); Fear & Greed 7d change + S&P 500 5d return (+322.75); Halving cycle cos + S&P 500 5d return (+308.17); BTC on-chain transactions 7d change + S&P 500 5d return (+287.82); Market dispersion + S&P 500 5d return (+225.46).

Did not work: Skewness 7d + US dollar 5d change (-230.91); Halving cycle cos + S&P 500 20d return (-216.58); S&P 500 20d return + Stablecoin supply 7d change (-167.40); S&P 500 20d return + US dollar 5d change (-149.86); S&P 500 20d return + Trend 30d (vol-scaled) (-149.11); Fear & Greed 7d change + S&P 500 20d return (-148.29).

**Placebo check:** moon-phase inputs rank 3 and 9 of 93 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: US dollar 5d change, BTC 1d move, Elliott phase cos, Kurtosis 7d, Correlation to BTC 7d, Return 3d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 600 | 16.21 | -1.80 |
| 1 | 600 | 11.70 | -3.38 |
| 2 | 590 | 13.56 | -1.07 |
| 3 | 640 | 0.98 | -1.65 |
| 4 | 430 | 11.60 | -0.28 |
| 5 | 2480 | 4.36 | 1.83 |
| 6 | 1490 | -0.72 | -0.27 |
| 7 | 1110 | -2.90 | -2.43 |
| 8 | 1100 | 14.63 | -0.41 |
| 9 | 830 | 11.35 | -0.70 |
| 10 | 1220 | 1.84 | -0.28 |
| 11 | 2580 | 2.13 | 1.19 |
| 12 | 1090 | 15.80 | -0.73 |
| 13 | 1120 | -2.90 | -1.99 |
| 14 | 810 | 11.42 | -0.69 |
| 15 | 930 | -0.01 | -1.57 |
| 16 | 920 | 1.23 | -0.38 |
| 17 | 930 | -0.71 | -1.48 |
| 18 | 3940 | 2.52 | 1.48 |
| 19 | 430 | 11.42 | -0.46 |
| 20 | 620 | 15.54 | -0.90 |
| 21 | 610 | 16.90 | -3.62 |
| 22 | 600 | 12.54 | 0.09 |
| 23 | 660 | 0.89 | -0.55 |
| 24 | 440 | 11.67 | -0.59 |
| 25 | 4020 | 4.10 | 1.38 |
| 26 | 2590 | -0.33 | -0.22 |
| 27 | 1590 | 7.66 | -1.20 |
| 28 | 1560 | 10.60 | -1.76 |
| 29 | 1420 | 12.73 | -0.50 |
| 30 | 1870 | 17.83 | -2.21 |
| 31 | 1890 | 16.64 | -4.01 |
| 32 | 1880 | 11.28 | 0.83 |
| 33 | 2590 | 0.59 | -1.97 |
| 34 | 2520 | 12.59 | -1.47 |
| 35 | 5610 | -0.00 | 0.66 |
| 36 | 1500 | 4.22 | 0.00 |
| 37 | 1200 | -2.90 | -1.92 |
| 38 | 1180 | 16.42 | -2.41 |
| 39 | 1020 | 12.65 | -1.72 |
| 40 | 1500 | 14.67 | -0.20 |
| 41 | 1480 | 13.75 | -3.04 |
| 42 | 1510 | 15.49 | -0.55 |
| 43 | 1830 | 0.56 | -1.48 |
| 44 | 1750 | 12.93 | -0.05 |
| 45 | 4330 | 2.59 | 1.04 |
| 46 | 2180 | 5.41 | 0.07 |
| 47 | 1770 | 6.91 | -1.45 |
| 48 | 1800 | 13.46 | -0.16 |
| 49 | 1690 | 12.87 | -0.09 |
| 50 | 3250 | 20.91 | -0.51 |
| 51 | 3220 | 31.70 | -3.65 |
| 52 | 1220 | 16.79 | -1.34 |
| 53 | 1440 | -1.60 | -1.83 |
| 54 | 1280 | 17.66 | -0.76 |
| 55 | 3070 | 7.12 | -1.13 |
| 56 | 1860 | 7.70 | -0.35 |
| 57 | 1310 | 8.76 | -2.51 |
| 58 | 1300 | 13.77 | -0.58 |
| 59 | 1070 | 17.64 | -1.21 |
| 60 | 4330 | 4.96 | 0.24 |
| 61 | 6990 | 8.80 | -1.04 |
| 62 | 2880 | 17.67 | -1.42 |
| 63 | 7040 | 31.26 | -5.28 |
| 64 | 3560 | 19.04 | -2.72 |
| 65 | 2070 | -0.64 | -1.35 |
| 66 | 3460 | 10.51 | -0.12 |
| 67 | 1490 | 0.24 | -1.38 |
| 68 | 3870 | 21.42 | -0.66 |
| 69 | 1360 | 17.49 | -0.44 |
| 70 | 2290 | 18.96 | -1.60 |
| 71 | 4060 | 27.03 | -4.87 |
| 72 | 2710 | 0.35 | -0.27 |
| 73 | 3800 | 3.45 | 1.05 |
| 74 | 1400 | 12.42 | 0.01 |
| 75 | 1490 | 10.25 | -2.08 |
| 76 | 1460 | 12.95 | -0.96 |
| 77 | 1750 | 1.79 | -0.36 |
| 78 | 3820 | 1.95 | 0.53 |
| 79 | 1270 | 11.82 | -0.65 |
