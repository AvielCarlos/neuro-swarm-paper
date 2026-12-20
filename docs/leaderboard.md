# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.79.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +5.7% | 1.83 | 5.8% |
| Buy & hold, all 20 equal weight | -42.3% | -4.33 | 50.7% |
| Buy & hold, BTC | -44.7% | -5.14 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4h swing twin 29 (crossbred) | neural | 2.93 | 2.68 | 3.19 | 0.00 | 11.2% | +3.9% | 1.25 | 5.8% | 100% | 0.08 | 47% |
| 2 | past best | neural | 2.76 | 2.64 | 2.87 | 0.00 | 11.1% | +3.9% | 1.17 | 10.2% | 100% | 0.03 | 48% |
| 3 | Alts 1h 42 (chop) | neural | 2.59 | 2.75 | 2.44 | 0.00 | 11.1% | +0.4% | 0.21 | 7.6% | 100% | -0.02 | 47% |
| 4 | Core 1h 4 (crossbred) | neural | 2.60 | 2.64 | 2.56 | 0.00 | 10.1% | +16.0% | 3.63 | 6.3% | 100% | -0.14 | 47% |
| 5 | past best | neural | 2.71 | 2.85 | 2.58 | 0.01 | 10.4% | +3.1% | 0.96 | 8.6% | 97% | -0.01 | 46% |
| 6 | 4h swing twin 29 (crossbred) | neural | 2.90 | 2.76 | 3.04 | 0.00 | 10.8% | -2.8% | -0.78 | 10.4% | 97% | 0.10 | 47% |
| 7 | 4h swing twin 29 (crossbred) | neural | 2.68 | 2.63 | 2.72 | 0.00 | 9.7% | +8.3% | 2.60 | 5.1% | 95% | -0.02 | 47% |
| 8 | Core 1h twin 9 (crossbred) | neural | 2.64 | 2.64 | 2.65 | 0.00 | 10.5% | +9.4% | 2.46 | 7.3% | 95% | 0.04 | 48% |
| 9 | Core 1h twin 9 (crossbred) | neural | 2.86 | 3.06 | 2.65 | 0.01 | 10.9% | +11.6% | 2.92 | 5.6% | 95% | -0.10 | 48% |
| 10 | 4h swing twin 29 (crossbred) | neural | 2.57 | 2.26 | 2.88 | 0.00 | 10.0% | +17.5% | 4.02 | 5.3% | 100% | -0.11 | 47% |
| 11 | 4h swing twin 29 (crossbred) | neural | 2.78 | 2.24 | 3.33 | 0.00 | 10.9% | -2.0% | -0.50 | 9.7% | 100% | 0.09 | 47% |
| 12 | past best | neural | 2.72 | 2.59 | 2.85 | 0.00 | 10.8% | +2.5% | 0.73 | 8.2% | 95% | -0.02 | 47% |
| 13 | past best | neural | 2.66 | 2.80 | 2.53 | 0.01 | 11.3% | +2.0% | 0.63 | 7.7% | 97% | -0.06 | 47% |
| 14 | 4h swing twin 29 (crossbred) | neural | 2.81 | 2.97 | 2.65 | 0.01 | 10.1% | +16.4% | 3.98 | 5.3% | 95% | -0.08 | 47% |
| 15 | Core 1h 4 (crossbred) | neural | 2.55 | 2.65 | 2.45 | 0.00 | 10.3% | +6.5% | 1.96 | 5.3% | 97% | -0.04 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.65, 57% positive. Correlation between validation score and test Sharpe: 0.09 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Coin news tone 7d | 1.00 |
| Funding carry vs market | 1.00 |
| S&P 500 5d return | 1.00 |
| Distance from 7d mean | 1.00 |
| 10y yield 5d change | 1.00 |
| Daily pivot distance | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding rate | 0.99 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +10.5% return, Sharpe 3.81, max drawdown 3.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.01 | 84% | +22.8% | 4.65 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.11 | 79% | -6.5% | -1.77 |
| 3 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.58 | 66% | +14.6% | 3.06 |
| 4 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.30 | 61% | +4.9% | 1.25 |
| 5 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.61 | 61% | +16.1% | 4.48 |
| 6 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.31 | 61% | -8.3% | -1.92 |
| 7 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.55 | 71% | +12.2% | 3.29 |
| 8 | -0.65·[min(Regression slope 14d, BTC 1d move)] -0.09·[max(Return 1d, Regression slope 3d)] -41.47·[(10y yield 5d change - Wikipedia crypto attention)] -2.25·[(Fear & Greed level - Moon phase sin (placebo))] | 1.43 | 68% | -0.3% | 0.01 |
| 9 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.33 | 63% | -2.6% | -0.63 |
| 10 | +2.90·[Funding rate] +3.20·[Wikipedia attention 7d change × Wikipedia crypto attention] -32.93·[(10y yield 5d change - Moon phase sin (placebo))] -0.75·[Return 7d when Return 12h > 0] | 1.21 | 63% | -3.1% | -0.81 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -10.3% return, Sharpe -4.82, max drawdown 12.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.76·Trend-following +2.91·Moving-average trend -2.44·Funding carry +0.79·Momentum rotation +0.34·DCA (buy the dip) | Past best | 0.36 | 50% | -15.2% | -5.16 |
| 2 | -3.42·Trend-following -2.65·Funding carry +1.59·Moving-average trend +1.00·Momentum rotation +0.54·Pairs / relative value | Past best | 0.26 | 55% | -15.7% | -5.13 |
| 3 | -12.43·Funding carry -9.67·Trend-following +4.44·Moving-average trend +1.98·Pairs / relative value +1.27·Mean reversion | Past best | 0.22 | 53% | -10.0% | -6.02 |
| 4 | -4.40·Trend-following +2.71·Moving-average trend -2.29·Funding carry +0.68·Momentum rotation -0.64·Pairs / relative value | Past best | 0.58 | 53% | -13.4% | -4.94 |
| 5 | +20.47·Funding carry -9.70·Trend-following +1.34·Momentum rotation +1.16·Moving-average trend -1.09·DCA (buy the dip) | Past best | 0.42 | 61% | +3.4% | 2.68 |
| 6 | +50.59·Funding carry +5.45·Moving-average trend +0.96·DCA (buy the dip) -0.94·Momentum rotation +0.87·Mean reversion | Past best | 0.74 | 61% | +5.4% | 4.35 |
| 7 | -13.58·Funding carry -5.08·Trend-following +3.43·Moving-average trend +2.83·Mean reversion +1.42·Pairs / relative value | Past best | 0.47 | 55% | -12.3% | -5.69 |
| 8 | +14.77·Funding carry +8.45·Moving-average trend +3.90·Mean reversion +2.30·Trend-following +2.25·Pairs / relative value | Bot styles | 0.26 | 34% | +5.7% | 3.45 |
| 9 | +20.38·Funding carry -9.57·Trend-following +5.46·Moving-average trend +4.08·Momentum rotation +2.06·Pairs / relative value | Past best | 0.53 | 47% | +4.4% | 3.70 |
| 10 | -12.40·Funding carry -10.06·Trend-following +5.83·Moving-average trend -1.82·Grid +1.78·Mean reversion | Past best | 0.20 | 55% | -11.9% | -6.23 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +10.2% | +9.8% | +8.1% | +11.5% |
| Core 1h twin (all 1h) | +8.9% | +9.1% | +6.8% | +10.1% |
| Core 1h triplet (all 1h) | -1.6% | -1.4% | +0.2% | -2.0% |
| Bot styles (all 1h) | +12.1% | +11.7% | +12.0% | +11.4% |
| 4h swing (all 4h) | +11.4% | +12.3% | +13.2% | +11.1% |
| 4h swing twin (all 4h) | +3.2% | +3.8% | +7.1% | +2.6% |
| Majors 1h (majors 1h) | +2.2% | +3.1% | +3.7% | +2.3% |
| Majors 4h (majors 4h) | +4.4% | +5.3% | +3.3% | +6.4% |
| Alts 1h (alts 1h) | +4.1% | +4.1% | +6.3% | +2.9% |
| Alts 4h (alts 4h) | +4.2% | +4.4% | +7.0% | +4.3% |
| Recent year 1h (all 1h recent) | +1.9% | +2.1% | +2.5% | +1.2% |
| Recent year 4h (all 4h recent) | +2.0% | +3.8% | +3.0% | +2.1% |
| Recent majors (majors 1h recent) | +0.3% | +0.0% | +0.3% | +0.0% |
| Recent alts (alts 1h recent) | +3.0% | +4.4% | +5.7% | +1.5% |
| No mirror 1h (all 1h) | +11.3% | +11.0% | +10.3% | +11.4% |
| No mirror 4h (all 4h) | +2.8% | +2.4% | +5.0% | +1.8% |

Species teams on the test window: neural +5.7%; formula +10.5%; style -10.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| Headline volume 24h | high | 60 | +0.61% | 1.33x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| Hacker News crypto attention | high | 23 | -0.34% | 1.24x |
| News: Lawsuits & fraud | high | 107 | +0.24% | 1.01x |
| News: Adoption & partnerships | high | 102 | +0.24% | 0.98x |
| News: ETF & institutional | high | 121 | +0.17% | 0.94x |
| News tone shift (24h vs 7d) | low | 19 | -0.16% | 1.48x |
| BTC implied vol (DVOL) | high | 33 | +0.14% | 1.26x |
| Hacker News crypto attention | low | 75 | -0.10% | 0.89x |
| News: Hacks & exploits | high | 96 | +0.10% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1578 |
| val drawdown | big losses in practice | 413 |
| exposure | barely trading | 472 |
| months won | one lucky month carrying the rest | 1675 |
| up and down markets | only winning in one market direction | 813 |
| deflated Sharpe | best-of-many-tries luck | 3167 |
| enough trades | too few bets to judge | 50 |
| t-stat | returns not clearly above zero | 1830 |
| both coin groups | edge on only a few coins | 715 |
| early and late | edge in only one stretch of time | 1696 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3100 |
| beats null | scores luck alone reaches on scrambled history | 1138 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.24 (Sharpe -0.39); Core 1h triplet reached val score -2.11 (Sharpe 0.50); 4h swing twin reached val score -1.89 (Sharpe -0.42); Majors 1h reached val score -1.81 (Sharpe 0.17). **The bar for real genomes: val score above -1.81.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.14 | 1.99 | 2.62 |
| formula | 2.90 | 1.94 | 2.16 |
| style | 1.07 | -0.80 | 1.01 |

## What works with what (ledger after 24 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+114.08); Fear & Greed 7d change + S&P 500 5d return (+78.28); Market dispersion + S&P 500 5d return (+54.48); Coin news tone 7d + Long/short account ratio (+31.38); S&P 500 5d return + VIX 5d change (+27.32); S&P 500 5d return + Stablecoin supply 7d change (+22.34).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3776.99); 10y yield 5d change + Moon phase sin (placebo) (-2684.43); 10y yield 5d change + VIX 5d change (-2290.55); 10y yield 5d change + S&P 500 5d return (-1802.49); 10y yield 5d change + Nasdaq 5d return (-1787.97); 10y yield 5d change + Fear & Greed level (-1584.49).

**Placebo check:** moon-phase inputs rank 6 and 47 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Kurtosis 7d, Correlation to BTC 7d, Variance ratio (Hurst proxy), Regression projection 3d->1d, VIX 5d change, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 690 | 10.31 | 0.57 |
| 1 | 810 | 6.66 | -3.28 |
| 2 | 600 | 9.82 | 1.10 |
| 3 | 1010 | 1.01 | -1.57 |
| 4 | 690 | 7.59 | 1.71 |
| 5 | 2640 | 3.83 | -1.60 |
| 6 | 1690 | 2.50 | -1.55 |
| 7 | 1140 | 4.11 | -1.67 |
| 8 | 1130 | 11.31 | 0.90 |
| 9 | 940 | 6.44 | 1.64 |
| 10 | 1670 | 0.09 | -1.52 |
| 11 | 3090 | -0.10 | -1.40 |
| 12 | 1120 | 12.01 | 1.20 |
| 13 | 1130 | -2.90 | -2.11 |
| 14 | 930 | 10.09 | 1.52 |
| 15 | 2510 | 0.87 | -1.88 |
| 16 | 2620 | 1.14 | -1.17 |
| 17 | 2610 | 2.30 | -1.64 |
| 18 | 4710 | 1.11 | -1.08 |
| 19 | 730 | 8.96 | 1.48 |
| 20 | 810 | 12.84 | 1.02 |
| 21 | 1090 | 9.57 | -3.21 |
| 22 | 830 | 11.25 | 1.45 |
| 23 | 1410 | -2.50 | -1.75 |
| 24 | 810 | 8.37 | 1.76 |
| 25 | 4380 | -0.61 | -1.60 |
| 26 | 2480 | 4.29 | -1.06 |
| 27 | 1450 | -0.52 | -1.63 |
| 28 | 1440 | 5.00 | -1.77 |
| 29 | 1390 | 7.29 | 1.90 |
| 30 | 940 | 11.49 | -0.06 |
| 31 | 940 | 7.44 | -3.37 |
| 32 | 940 | 1.80 | -1.27 |
| 33 | 1240 | -1.25 | -1.74 |
| 34 | 880 | 7.98 | 0.58 |
| 35 | 4710 | -0.11 | -1.66 |
| 36 | 2340 | 2.60 | -0.99 |
| 37 | 1600 | -0.10 | -1.66 |
| 38 | 1320 | 12.71 | 0.14 |
| 39 | 1380 | 9.48 | 0.77 |
| 40 | 650 | 11.57 | 0.60 |
| 41 | 650 | 6.33 | -3.79 |
| 42 | 660 | 9.21 | 1.75 |
| 43 | 740 | -1.54 | -1.91 |
| 44 | 520 | 5.41 | 1.27 |
| 45 | 3170 | 1.83 | -1.73 |
| 46 | 850 | 2.66 | -1.08 |
| 47 | 740 | -2.90 | -1.79 |
| 48 | 740 | 12.62 | 0.79 |
| 49 | 540 | 7.55 | 1.73 |
| 50 | 810 | 15.19 | 1.09 |
| 51 | 1080 | 21.01 | -3.81 |
| 52 | 640 | 13.34 | 1.48 |
| 53 | 950 | 4.25 | -1.69 |
| 54 | 630 | 12.73 | 1.28 |
| 55 | 3550 | 8.85 | -0.85 |
| 56 | 2460 | 6.57 | -1.35 |
| 57 | 1430 | 11.64 | -2.05 |
| 58 | 1460 | 12.64 | -2.53 |
| 59 | 1360 | 15.46 | 1.31 |
| 60 | 4080 | 4.06 | -1.40 |
| 61 | 6440 | 3.41 | -1.72 |
| 62 | 2480 | 14.02 | -0.15 |
| 63 | 3280 | 13.73 | -3.63 |
| 64 | 3130 | 14.71 | -0.34 |
| 65 | 1430 | 5.70 | -1.78 |
| 66 | 2630 | 2.85 | 0.20 |
| 67 | 1040 | 9.80 | -1.98 |
| 68 | 1150 | 15.59 | 1.11 |
| 69 | 800 | 12.94 | -2.49 |
| 70 | 1010 | 10.67 | 0.19 |
| 71 | 1290 | 3.23 | -3.31 |
| 72 | 1550 | -0.20 | -1.67 |
| 73 | 2990 | 2.28 | -1.58 |
| 74 | 1060 | 6.53 | 1.12 |
| 75 | 1150 | 2.26 | -1.77 |
| 76 | 1180 | 13.72 | 1.52 |
| 77 | 1830 | -2.80 | -1.68 |
| 78 | 3380 | 1.81 | -1.02 |
| 79 | 980 | 7.31 | 1.53 |
