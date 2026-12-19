# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.60.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +8.4% | 1.95 | 9.4% |
| Buy & hold, all 20 equal weight | -38.1% | -3.69 | 50.7% |
| Buy & hold, BTC | -42.3% | -4.75 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.94 | 3.10 | 2.78 | 0.50 | 15.0% | +8.5% | 1.24 | 14.0% | 100% | -0.25 | 71% |
| 2 | past best | formula | 3.00 | 3.02 | 2.98 | 0.48 | 8.3% | +5.1% | 1.29 | 8.6% | 83% | -0.01 | 37% |
| 3 | past best | formula | 3.04 | 3.05 | 3.02 | 0.48 | 7.8% | +13.6% | 3.25 | 8.0% | 83% | -0.11 | 43% |
| 4 | past best | formula | 2.79 | 2.71 | 2.87 | 0.39 | 8.1% | +7.4% | 1.76 | 8.8% | 75% | 0.04 | 39% |
| 5 | past best | formula | 2.54 | 2.23 | 2.86 | 0.27 | 7.4% | +4.8% | 1.28 | 7.7% | 92% | -0.00 | 35% |
| 6 | past best | formula | 2.72 | 2.64 | 2.79 | 0.37 | 7.4% | +7.3% | 1.98 | 7.2% | 83% | 0.01 | 33% |
| 7 | past best | formula | 2.94 | 2.11 | 3.78 | 0.24 | 8.5% | +13.1% | 3.19 | 7.8% | 92% | -0.08 | 34% |
| 8 | past best | formula | 2.22 | 2.29 | 2.14 | 0.28 | 7.0% | +3.7% | 0.95 | 8.5% | 100% | -0.05 | 38% |
| 9 | past best | formula | 2.71 | 2.62 | 2.80 | 0.37 | 7.5% | +2.7% | 0.77 | 8.2% | 75% | 0.02 | 36% |
| 10 | 4h swing twin 25 (formula) | formula | 2.36 | 2.48 | 2.23 | 0.33 | 12.1% | +9.9% | 1.59 | 12.6% | 92% | -0.22 | 55% |
| 11 | past best | formula | 2.47 | 2.15 | 2.79 | 0.25 | 8.0% | +3.6% | 1.02 | 7.8% | 83% | 0.01 | 35% |
| 12 | past best | formula | 2.35 | 2.17 | 2.53 | 0.25 | 7.7% | +3.2% | 0.96 | 7.5% | 83% | 0.00 | 33% |
| 13 | Bot styles 18 (formula) | formula | 1.79 | 1.92 | 1.67 | 0.20 | 8.3% | -8.2% | -2.08 | 14.8% | 100% | 0.15 | 35% |
| 14 | Majors 4h 35 (formula) | formula | 2.31 | 2.02 | 2.60 | 0.22 | 9.4% | +4.2% | 0.80 | 14.6% | 92% | 0.02 | 57% |
| 15 | past best | formula | 2.76 | 2.79 | 2.73 | 0.41 | 7.2% | +3.0% | 0.98 | 7.1% | 83% | 0.01 | 29% |

Across all 1938 hall-of-fame genomes: median test Sharpe -1.20, 20% positive. Correlation between validation score and test Sharpe: -0.07 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Ichimoku cloud distance | 1.00 |
| 10y yield 5d change | 1.00 |
| Fibonacci level gap | 1.00 |
| VIX level | 1.00 |
| Regression slope 3d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Nasdaq 5d return | 1.00 |
| Skewness 7d | 1.00 |
| VIX 5d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.4% return, Sharpe 1.95, max drawdown 9.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.64·[max(Halving cycle sin, Spot ETF net flows 5d)] -1.03·[(Long/short account ratio - Fear & Greed level)] -0.19·[News: Hacks & exploits × Cascade shock (decaying)] -8.20·[S&P 500 5d return when Wikipedia crypto attention > 0] | 2.94 | 100% | +8.5% | 1.24 |
| 2 | -0.71·[max(S&P 500 5d return, S&P 500 20d return)] -11.69·[S&P 500 5d return] -1.96·[(US dollar 5d change - Nasdaq 5d return)] -0.26·[(S&P 500 5d return - US dollar 5d change)] | 3.00 | 83% | +5.1% | 1.29 |
| 3 | -0.08·[min(Halving cycle cos, Fear & Greed level)] +2.91·[Stablecoin supply 7d change] -2.44·[(S&P 500 5d return - Funding carry vs market)] | 3.04 | 83% | +13.6% | 3.25 |
| 4 | +1.78·[max(Wikipedia attention 7d change, S&P 500 5d return)] -10.60·[S&P 500 5d return] -1.38·[min(US dollar 5d change, US dollar 5d change)] +0.17·[Wikipedia attention 7d change × Wikipedia crypto attention] | 2.79 | 75% | +7.4% | 1.76 |
| 5 | +1.35·[min(Fear & Greed level, Fear & Greed level)] -11.93·[S&P 500 5d return] -1.16·[Fear & Greed level × Moon phase sin (placebo)] +0.18·[max(Nasdaq 5d return, Moon phase cos (placebo))] | 2.54 | 92% | +4.8% | 1.28 |
| 6 | +1.50·[Fear & Greed 7d change] -29.01·[S&P 500 5d return] -1.75·[Fear & Greed level × Moon phase cos (placebo)] -0.06·[Open interest 1d change × RSI] | 2.72 | 83% | +7.3% | 1.98 |
| 7 | +0.24·[(News: Regulation - News: Hacks & exploits)] -28.26·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.01·[(News: Regulation - News: Adoption & partnerships)] -1.08·[max(News: Regulation, BTC implied vol (DVOL))] | 2.94 | 92% | +13.1% | 3.19 |
| 8 | +1.94·[Halving cycle cos] +1.16·[10y yield 5d change] +1.19·[BTC on-chain transactions 7d change × Halving cycle cos] +29.06·[max(VIX 5d change, Halving cycle cos)] | 2.22 | 100% | +3.7% | 0.95 |
| 9 | -0.23·[Ichimoku tenkan-kijun when Market dispersion > 0] +0.54·[min(Fear & Greed 7d change, Bollinger %B)] +1.35·[(S&P 500 5d return - US dollar 5d change)] -13.09·[S&P 500 5d return] | 2.71 | 75% | +2.7% | 0.77 |
| 10 | +0.32·[min(Trend 30d (vol-scaled), News: Hacks & exploits)] +0.14·[Funding carry vs market] -3.44·[S&P 500 5d return when Hacker News crypto attention > 0] | 2.36 | 92% | +9.9% | 1.59 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -9.0% return, Sharpe -6.47, max drawdown 9.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +6.87·Funding carry -3.72·Trend-following -3.32·Cascade fade +2.75·Moving-average trend -1.44·RSI reversion | Past best | 1.21 | 67% | -10.4% | -6.71 |
| 2 | +8.87·Funding carry -4.59·Trend-following -4.51·Cascade fade +3.51·Moving-average trend -1.77·Grid | Past best | 1.05 | 83% | -8.9% | -6.19 |
| 3 | +7.73·Funding carry -5.57·Cascade fade -3.49·Pairs / relative value +3.28·Moving-average trend +2.29·DCA (buy the dip) | Past best | 0.90 | 83% | -5.1% | -3.24 |
| 4 | -13.81·Cascade fade +12.36·Funding carry -9.82·Trend-following -3.27·Pairs / relative value +2.78·Moving-average trend | 4h swing | 0.91 | 58% | -10.7% | -7.63 |
| 5 | +10.83·Funding carry -8.72·Cascade fade -5.14·Trend-following -3.34·Pairs / relative value +1.87·Mean reversion | Majors 4h | 0.84 | 58% | -10.1% | -5.95 |
| 6 | +10.17·Funding carry -7.11·Cascade fade -4.71·Trend-following -3.04·Pairs / relative value +2.86·Mean reversion | Majors 4h | 0.73 | 67% | -5.6% | -3.45 |
| 7 | +11.63·Funding carry -7.02·Trend-following -6.58·Cascade fade +4.64·Moving-average trend -1.97·Pairs / relative value | Bot styles | 0.82 | 75% | -6.7% | -4.86 |
| 8 | +4.60·Funding carry -3.60·Trend-following -3.28·Cascade fade -1.29·Pairs / relative value +0.56·Moving-average trend | Past best | 0.71 | 58% | -12.4% | -6.41 |
| 9 | +7.43·Funding carry -5.57·Cascade fade +3.28·Moving-average trend +2.29·DCA (buy the dip) -2.27·Trend-following | Past best | 0.49 | 75% | -4.5% | -3.12 |
| 10 | +12.83·Funding carry -11.55·Trend-following -8.76·Cascade fade +8.40·Moving-average trend +2.68·Mean reversion | Past best | 0.67 | 75% | -9.5% | -6.35 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -11.2% | -11.8% | -12.3% | -11.0% |
| Core 1h twin (all 1h) | +7.2% | +7.5% | +8.6% | +6.7% |
| Core 1h triplet (all 1h) | -7.2% | -9.0% | -4.6% | -9.0% |
| Bot styles (all 1h) | +1.3% | +1.2% | +3.0% | +0.3% |
| 4h swing (all 4h) | -12.3% | -11.9% | -8.3% | -13.4% |
| 4h swing twin (all 4h) | +8.3% | +8.3% | +10.6% | +6.7% |
| Majors 1h (majors 1h) | -17.2% | -14.7% | -16.9% | -17.5% |
| Majors 4h (majors 4h) | +3.6% | +3.5% | +4.7% | +3.1% |
| Alts 1h (alts 1h) | -6.5% | -7.5% | +7.1% | -9.1% |
| Alts 4h (alts 4h) | -4.7% | -4.7% | +1.9% | -4.6% |
| Recent year 1h (all 1h recent) | -13.3% | -10.1% | -14.4% | -14.2% |
| Recent year 4h (all 4h recent) | -9.5% | -7.3% | -8.7% | -8.8% |
| Recent majors (majors 1h recent) | -15.3% | -15.0% | -15.0% | -15.3% |
| Recent alts (alts 1h recent) | -7.1% | -7.1% | -8.9% | -6.9% |
| No mirror 1h (all 1h) | +5.8% | +5.9% | +6.6% | +5.4% |
| No mirror 4h (all 4h) | +5.3% | +5.1% | +5.8% | +4.8% |

Species teams on the test window: neural -10.5%; formula +8.4%; style -9.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 8 | -2.45% | 1.39x |
| Headline volume 24h | high | 20 | +1.69% | 1.55x |
| Hacker News crypto attention | high | 9 | -1.25% | 1.34x |
| BTC implied vol (DVOL) | low | 28 | -0.96% | 0.98x |
| BTC on-chain transactions 7d change | low | 8 | -0.86% | 1.19x |
| Implied minus realised vol | low | 21 | -0.61% | 1.69x |
| News: Adoption & partnerships | high | 33 | +0.55% | 0.86x |
| News tone shift (24h vs 7d) | high | 16 | +0.49% | 0.71x |
| News: Hacks & exploits | high | 29 | +0.31% | 0.87x |
| News: Regulation | high | 30 | -0.26% | 0.85x |
| News: Lawsuits & fraud | high | 31 | +0.25% | 0.96x |
| BTC implied vol (DVOL) | high | 29 | +0.23% | 1.21x |
| BTC on-chain transactions 7d change | high | 23 | +0.22% | 0.98x |
| News: ETF & institutional | high | 32 | +0.20% | 0.80x |
| News: Fed & macro | high | 36 | +0.20% | 0.95x |

## Luck filter (every check a genome must pass before it can go live)

3178 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1279 |
| val drawdown | big losses in practice | 1738 |
| exposure | barely trading | 389 |
| months won | one lucky month carrying the rest | 1857 |
| up and down markets | only winning in one market direction | 1190 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 6 |
| t-stat | returns not clearly above zero | 2956 |
| both coin groups | edge on only a few coins | 1718 |
| early and late | edge in only one stretch of time | 1822 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3178 |
| beats null | scores luck alone reaches on scrambled history | 2200 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.90 (Sharpe 0.33); Core 1h triplet reached val score -2.31 (Sharpe -0.07); 4h swing twin reached val score -1.25 (Sharpe 0.66); Majors 1h reached val score -1.19 (Sharpe 0.10). **The bar for real genomes: val score above -1.19.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.91 | 1.13 | 5.53 |
| formula | 4.06 | 4.16 | 2.93 |
| style | 1.70 | 0.95 | 0.64 |

## What works with what (ledger after 7 batch(es), older votes fade)

Worked best together: Halving cycle sin + S&P 500 5d return (+771.15); Halving cycle cos + S&P 500 5d return (+525.90); Market dispersion + S&P 500 5d return (+472.30); Fear & Greed 7d change + S&P 500 5d return (+466.16); Fear & Greed level + S&P 500 5d return (+359.99); Moon phase sin (placebo) + S&P 500 5d return (+307.53).

Did not work: S&P 500 20d return + US dollar 5d change (-319.54); Skewness 7d + US dollar 5d change (-196.78); 10y yield 5d change + S&P 500 20d return (-184.92); Halving cycle cos + S&P 500 20d return (-184.10); DeFi TVL 7d change + US dollar 5d change (-178.76); S&P 500 20d return + Wikipedia crypto attention (-173.58).

**Placebo check:** moon-phase inputs rank 12 and 17 of 93 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: Wikipedia attention 7d change, Elliott phase sin, Relative strength 1d, Regression projection 3d->1d, Relative strength 7d, ADX trend strength.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1110 | 14.41 | -0.75 |
| 1 | 1150 | 18.58 | -3.04 |
| 2 | 1150 | 17.19 | 0.13 |
| 3 | 1320 | 2.83 | -1.47 |
| 4 | 1130 | 11.88 | -0.45 |
| 5 | 4330 | 1.74 | 0.74 |
| 6 | 2510 | -0.05 | -0.19 |
| 7 | 1600 | 3.54 | -0.74 |
| 8 | 1610 | 18.44 | -0.23 |
| 9 | 1450 | 12.26 | -0.36 |
| 10 | 710 | 2.12 | -0.18 |
| 11 | 2850 | 1.06 | -0.68 |
| 12 | 650 | 14.09 | -0.41 |
| 13 | 660 | 0.92 | -2.32 |
| 14 | 440 | 10.79 | -0.30 |
| 15 | 2820 | -0.12 | -0.83 |
| 16 | 2850 | 1.02 | -0.04 |
| 17 | 2840 | 2.27 | -1.48 |
| 18 | 5810 | 4.07 | 1.29 |
| 19 | 1170 | 11.56 | -0.63 |
| 20 | 1100 | 13.86 | -0.12 |
| 21 | 1120 | 21.77 | -3.48 |
| 22 | 1100 | 13.08 | -0.76 |
| 23 | 1560 | 4.00 | 0.10 |
| 24 | 1060 | 11.76 | 0.12 |
| 25 | 3050 | 0.70 | 1.44 |
| 26 | 720 | 2.44 | 0.14 |
| 27 | 670 | 6.59 | -1.48 |
| 28 | 670 | 10.32 | -1.15 |
| 29 | 450 | 12.00 | -0.54 |
| 30 | 1070 | 18.09 | -1.97 |
| 31 | 1070 | 9.79 | -2.68 |
| 32 | 1050 | 10.65 | -1.09 |
| 33 | 1340 | 3.01 | -1.51 |
| 34 | 990 | 12.27 | -1.02 |
| 35 | 7350 | 2.84 | 1.16 |
| 36 | 3510 | -0.31 | 0.34 |
| 37 | 2470 | 8.57 | -1.65 |
| 38 | 2530 | 17.33 | -1.83 |
| 39 | 2740 | 12.87 | -2.03 |
| 40 | 740 | 13.85 | -0.26 |
| 41 | 740 | 17.09 | -2.76 |
| 42 | 740 | 14.40 | 0.11 |
| 43 | 820 | 2.43 | -1.37 |
| 44 | 560 | 11.36 | 0.06 |
| 45 | 4540 | 1.60 | 0.77 |
| 46 | 900 | 5.33 | 0.47 |
| 47 | 810 | 4.50 | -0.92 |
| 48 | 820 | 15.60 | -0.07 |
| 49 | 580 | 11.62 | -0.31 |
| 50 | 2820 | 22.14 | -1.65 |
| 51 | 2820 | 37.08 | -4.01 |
| 52 | 1060 | 17.14 | -1.17 |
| 53 | 1290 | -1.06 | -1.69 |
| 54 | 1040 | 17.04 | -0.62 |
| 55 | 2960 | 8.33 | -0.87 |
| 56 | 730 | 3.48 | -0.19 |
| 57 | 680 | 8.48 | -1.69 |
| 58 | 670 | 11.34 | -1.92 |
| 59 | 450 | 14.98 | 0.51 |
| 60 | 3000 | 2.39 | -2.44 |
| 61 | 5550 | 9.78 | -0.96 |
| 62 | 2290 | 16.75 | -1.87 |
| 63 | 5730 | 32.90 | -4.86 |
| 64 | 2520 | 17.23 | -2.71 |
| 65 | 1900 | 2.76 | -1.39 |
| 66 | 3890 | 6.85 | -0.23 |
| 67 | 1530 | 11.24 | -1.74 |
| 68 | 4060 | 20.94 | -1.10 |
| 69 | 1410 | 16.79 | -0.55 |
| 70 | 960 | 18.69 | -2.03 |
| 71 | 1240 | 17.71 | -3.67 |
| 72 | 730 | -0.05 | -0.22 |
| 73 | 2820 | 2.44 | 0.78 |
| 74 | 440 | 12.67 | -0.17 |
| 75 | 1470 | 14.44 | -1.81 |
| 76 | 1480 | 11.24 | -0.01 |
| 77 | 1750 | 3.41 | -1.21 |
| 78 | 4030 | 4.72 | 1.08 |
| 79 | 1340 | 10.31 | -0.23 |
