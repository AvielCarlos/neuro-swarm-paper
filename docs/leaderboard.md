# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.81.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.1% | 0.98 | 6.6% |
| Buy & hold, all 20 equal weight | -41.5% | -4.22 | 50.7% |
| Buy & hold, BTC | -44.3% | -5.09 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Bot styles 19 (crossbred) | neural | 2.48 | 2.51 | 2.44 | 0.00 | 11.3% | +9.4% | 2.37 | 7.0% | 89% | -0.01 | 47% |
| 2 | Bot styles 19 (crossbred) | neural | 2.33 | 2.45 | 2.20 | 0.00 | 12.1% | -1.9% | -0.36 | 10.0% | 95% | -0.02 | 48% |
| 3 | Bot styles 19 (crossbred) | neural | 2.50 | 2.87 | 2.12 | 0.00 | 11.3% | +3.6% | 1.04 | 7.5% | 95% | -0.03 | 47% |
| 4 | Bot styles 19 (crossbred) | neural | 2.57 | 2.37 | 2.77 | 0.00 | 10.0% | +7.2% | 2.15 | 5.5% | 87% | -0.07 | 48% |
| 5 | Bot styles 19 (crossbred) | neural | 2.53 | 2.68 | 2.38 | 0.00 | 13.3% | -4.3% | -1.06 | 9.6% | 95% | -0.01 | 47% |
| 6 | Bot styles 19 (crossbred) | neural | 2.38 | 2.47 | 2.29 | 0.00 | 11.0% | -2.3% | -0.51 | 8.8% | 87% | 0.01 | 48% |
| 7 | Bot styles 19 (crossbred) | neural | 2.33 | 2.18 | 2.47 | 0.00 | 10.6% | +14.1% | 3.51 | 5.6% | 89% | -0.12 | 47% |
| 8 | past best | neural | 2.25 | 2.53 | 1.97 | 0.00 | 11.4% | -10.5% | -4.23 | 13.1% | 89% | 0.12 | 47% |
| 9 | Bot styles 19 (crossbred) | neural | 2.22 | 2.13 | 2.32 | 0.00 | 10.7% | +4.6% | 1.21 | 8.6% | 92% | -0.06 | 47% |
| 10 | past best | neural | 2.34 | 2.72 | 1.97 | 0.00 | 12.1% | +12.9% | 3.21 | 5.4% | 92% | -0.11 | 47% |
| 11 | Bot styles 19 (crossbred) | neural | 2.36 | 2.32 | 2.40 | 0.00 | 11.3% | +4.3% | 1.33 | 7.3% | 89% | -0.00 | 47% |
| 12 | Bot styles 19 (crossbred) | neural | 2.57 | 2.51 | 2.63 | 0.00 | 11.2% | +8.1% | 2.72 | 3.9% | 92% | 0.02 | 47% |
| 13 | past best | neural | 2.02 | 1.72 | 2.33 | 0.00 | 10.7% | -10.5% | -3.04 | 16.0% | 92% | 0.19 | 43% |
| 14 | Bot styles 19 (crossbred) | neural | 2.65 | 2.89 | 2.40 | 0.00 | 12.9% | +6.2% | 1.73 | 6.4% | 92% | -0.06 | 48% |
| 15 | Alts 1h 44 (crossbred) | neural | 2.36 | 2.21 | 2.50 | 0.00 | 11.6% | +14.1% | 3.46 | 5.4% | 89% | -0.08 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.67, 55% positive. Correlation between validation score and test Sharpe: 0.14 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| Fibonacci level gap | 1.00 |
| 10y yield 5d change | 1.00 |
| Skewness 7d | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Distance from 7d mean | 1.00 |
| S&P 500 5d return | 1.00 |
| Funding 7d avg | 1.00 |
| VIX level | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +9.5% return, Sharpe 2.73, max drawdown 5.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.96 | 84% | +23.4% | 4.75 |
| 2 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.60 | 63% | +15.0% | 3.16 |
| 3 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.27 | 66% | +5.5% | 1.37 |
| 4 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.52 | 71% | +12.5% | 3.38 |
| 5 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.30 | 66% | -7.8% | -1.80 |
| 6 | -0.65·[min(Regression slope 14d, BTC 1d move)] -0.09·[max(Return 1d, Regression slope 3d)] -41.47·[(10y yield 5d change - Wikipedia crypto attention)] -2.25·[(Fear & Greed level - Moon phase sin (placebo))] | 1.45 | 74% | +0.0% | 0.11 |
| 7 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.15 | 66% | -0.7% | -0.01 |
| 8 | +1.10·[Regression slope 14d when Options skew 25d > 0] -1.18·[Fibonacci level gap when Weekday cos > 0] -34.99·[(10y yield 5d change - Wikipedia crypto attention)] +1.10·[VIX level] | 1.47 | 68% | +2.0% | 0.66 |
| 9 | +1.99·[min(Wikipedia attention 7d change, OBV trend)] +4.46·[Regression slope 14d] -32.49·[(10y yield 5d change - Weekday sin)] +2.22·[Nasdaq 5d return when Long/short account ratio > 0] | 1.08 | 68% | +4.4% | 1.32 |
| 10 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.33 | 68% | -2.2% | -0.51 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -10.0% return, Sharpe -5.80, max drawdown 11.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -12.43·Funding carry -9.67·Trend-following +4.44·Moving-average trend +1.98·Pairs / relative value +1.27·Mean reversion | Recent year 4h | 0.40 | 58% | -9.9% | -5.91 |
| 2 | -12.40·Funding carry -10.06·Trend-following +5.83·Moving-average trend -1.82·Grid +1.78·Mean reversion | Recent year 4h | 0.40 | 55% | -11.6% | -6.04 |
| 3 | -13.58·Funding carry -5.08·Trend-following +3.43·Moving-average trend +2.83·Mean reversion +1.42·Pairs / relative value | Past best | 0.58 | 58% | -11.8% | -5.55 |
| 4 | +11.73·Funding carry -11.41·Trend-following +4.79·Moving-average trend -2.61·Pairs / relative value -2.28·Grid | Core 1h twin | 0.66 | 58% | -5.7% | -4.15 |
| 5 | -12.89·Funding carry -10.69·Trend-following +3.14·Moving-average trend -1.81·Grid +1.70·Momentum rotation | Recent year 4h | 0.28 | 50% | -11.2% | -6.06 |
| 6 | +22.12·Funding carry -8.91·Trend-following +3.52·Moving-average trend +1.26·Momentum rotation -1.21·Cascade fade | Past best | 0.63 | 58% | -11.3% | -4.88 |
| 7 | +12.71·Funding carry -10.65·Trend-following +3.29·Moving-average trend -1.80·Cascade fade -1.52·Grid | Past best | 0.41 | 47% | -6.5% | -5.71 |
| 8 | +20.38·Funding carry -9.57·Trend-following +5.46·Moving-average trend +4.08·Momentum rotation +2.06·Pairs / relative value | Past best | 0.64 | 42% | +4.1% | 3.43 |
| 9 | -12.17·Funding carry -6.64·Trend-following +3.13·Moving-average trend +2.05·Pairs / relative value +1.84·Mean reversion | Past best | 0.50 | 55% | -11.8% | -5.71 |
| 10 | +21.85·Funding carry -11.37·Trend-following +7.64·Moving-average trend +3.53·Mean reversion +2.36·Momentum rotation | Past best | 0.84 | 55% | +0.6% | 0.61 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +13.3% | +13.6% | +18.8% | +10.9% |
| Core 1h twin (all 1h) | +7.9% | +6.8% | +5.5% | +8.6% |
| Core 1h triplet (all 1h) | +3.0% | +3.6% | +3.2% | +3.3% |
| Bot styles (all 1h) | +3.7% | +5.2% | +6.7% | +2.4% |
| 4h swing (all 4h) | +8.8% | +8.6% | +9.2% | +7.5% |
| 4h swing twin (all 4h) | +15.1% | +15.6% | +12.0% | +14.8% |
| Majors 1h (majors 1h) | -11.1% | -9.5% | -1.3% | -13.5% |
| Majors 4h (majors 4h) | +10.1% | +11.7% | +11.6% | +9.1% |
| Alts 1h (alts 1h) | +16.3% | +17.4% | +15.6% | +15.0% |
| Alts 4h (alts 4h) | +8.9% | +10.5% | +10.7% | +8.6% |
| Recent year 1h (all 1h recent) | -4.0% | -2.2% | -1.9% | -2.5% |
| Recent year 4h (all 4h recent) | -3.3% | -3.6% | -3.1% | -3.2% |
| Recent majors (majors 1h recent) | -3.4% | -3.2% | -6.0% | -3.4% |
| Recent alts (alts 1h recent) | +1.2% | +1.4% | -6.9% | +3.5% |
| No mirror 1h (all 1h) | +6.3% | +6.8% | +4.6% | +6.9% |
| No mirror 4h (all 4h) | -5.1% | -5.5% | -3.5% | -5.9% |

Species teams on the test window: neural +3.1%; formula +9.5%; style -10.0%.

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

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1601 |
| val drawdown | big losses in practice | 634 |
| exposure | barely trading | 350 |
| months won | one lucky month carrying the rest | 1730 |
| up and down markets | only winning in one market direction | 840 |
| deflated Sharpe | best-of-many-tries luck | 3167 |
| enough trades | too few bets to judge | 23 |
| t-stat | returns not clearly above zero | 2217 |
| both coin groups | edge on only a few coins | 617 |
| early and late | edge in only one stretch of time | 1760 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3158 |
| beats null | scores luck alone reaches on scrambled history | 1866 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.86 (Sharpe -0.29); Core 1h triplet reached val score -2.08 (Sharpe 0.54); 4h swing twin reached val score -2.14 (Sharpe 0.19); Majors 1h reached val score -1.58 (Sharpe 0.58). **The bar for real genomes: val score above -1.58.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.71 | 1.58 | 2.72 |
| formula | 2.47 | 1.46 | 1.81 |
| style | 1.52 | -0.57 | 0.25 |

## What works with what (ledger after 22 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+157.89); Fear & Greed 7d change + S&P 500 5d return (+108.35); Halving cycle sin + S&P 500 5d return (+107.76); Market dispersion + S&P 500 5d return (+75.40); Funding carry vs market + S&P 500 5d return (+46.06); S&P 500 5d return + Stablecoin supply 7d change (+39.58).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-2864.49); 10y yield 5d change + S&P 500 5d return (-1990.72); 10y yield 5d change + VIX 5d change (-1987.33); 10y yield 5d change + Moon phase sin (placebo) (-1986.88); 10y yield 5d change + US dollar 5d change (-1699.77); 10y yield 5d change + Fear & Greed level (-1147.16).

**Placebo check:** moon-phase inputs rank 4 and 63 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 3d, News: Fed & macro, VIX 5d change, Relative strength 7d, ADX trend strength, Regression projection 3d->1d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 550 | 11.06 | 0.21 |
| 1 | 550 | 4.10 | -3.36 |
| 2 | 550 | 9.39 | 0.88 |
| 3 | 610 | -1.42 | -1.68 |
| 4 | 420 | 7.01 | 0.94 |
| 5 | 2980 | 0.07 | -1.54 |
| 6 | 1600 | -1.57 | -1.04 |
| 7 | 1280 | -2.90 | -1.72 |
| 8 | 1050 | 12.64 | -0.46 |
| 9 | 950 | 6.85 | 1.02 |
| 10 | 1690 | 0.48 | -1.57 |
| 11 | 2650 | 1.70 | -1.42 |
| 12 | 1120 | 12.16 | -0.72 |
| 13 | 1150 | -0.87 | -2.08 |
| 14 | 940 | 8.39 | 0.84 |
| 15 | 4110 | -0.79 | -1.67 |
| 16 | 4040 | -1.20 | -1.27 |
| 17 | 4060 | 0.85 | -1.62 |
| 18 | 6020 | -1.94 | -1.32 |
| 19 | 1310 | 6.80 | 1.32 |
| 20 | 550 | 11.57 | -0.30 |
| 21 | 540 | 4.77 | -3.51 |
| 22 | 530 | 11.62 | 0.25 |
| 23 | 610 | -0.29 | -1.67 |
| 24 | 410 | 7.19 | 0.97 |
| 25 | 3030 | -0.56 | -1.35 |
| 26 | 1230 | 3.85 | -1.34 |
| 27 | 1000 | 0.65 | -2.77 |
| 28 | 870 | 6.45 | -2.14 |
| 29 | 770 | 6.24 | 0.94 |
| 30 | 1200 | 10.23 | -0.85 |
| 31 | 1250 | 6.77 | -3.05 |
| 32 | 1180 | 6.36 | -1.23 |
| 33 | 1770 | 0.17 | -1.59 |
| 34 | 1300 | 9.16 | 0.47 |
| 35 | 4570 | -0.67 | -1.55 |
| 36 | 1420 | 4.08 | -1.87 |
| 37 | 1070 | -0.13 | -1.55 |
| 38 | 1050 | 12.59 | -1.14 |
| 39 | 920 | 8.58 | 0.32 |
| 40 | 1180 | 12.04 | -0.78 |
| 41 | 1290 | 9.49 | -3.71 |
| 42 | 1220 | 10.61 | 0.59 |
| 43 | 1800 | -0.05 | -1.76 |
| 44 | 1410 | 6.48 | 0.86 |
| 45 | 4130 | 0.42 | -1.43 |
| 46 | 2210 | 2.21 | -0.95 |
| 47 | 1620 | 1.27 | -1.75 |
| 48 | 1530 | 14.01 | -0.34 |
| 49 | 1340 | 8.83 | 0.46 |
| 50 | 540 | 15.84 | -0.20 |
| 51 | 780 | 9.91 | -3.79 |
| 52 | 520 | 17.13 | 0.08 |
| 53 | 600 | 1.16 | -1.83 |
| 54 | 410 | 14.31 | 0.88 |
| 55 | 2900 | -0.74 | -1.71 |
| 56 | 1820 | 3.98 | -0.88 |
| 57 | 1210 | 9.25 | -2.90 |
| 58 | 1210 | 13.44 | -2.66 |
| 59 | 1020 | 14.36 | 0.58 |
| 60 | 3310 | 2.40 | -1.18 |
| 61 | 6010 | 2.16 | -1.55 |
| 62 | 2220 | 13.54 | -0.47 |
| 63 | 2660 | 13.98 | -3.53 |
| 64 | 2650 | 14.69 | -1.20 |
| 65 | 2070 | 4.96 | -1.51 |
| 66 | 4070 | 5.01 | -1.44 |
| 67 | 1610 | 11.72 | -1.88 |
| 68 | 1400 | 16.20 | -0.24 |
| 69 | 1340 | 15.59 | -0.00 |
| 70 | 1410 | 12.97 | -0.75 |
| 71 | 1390 | 12.19 | -3.26 |
| 72 | 2590 | 0.09 | -1.67 |
| 73 | 3360 | -0.97 | -1.34 |
| 74 | 1310 | 8.32 | 0.49 |
| 75 | 1160 | 2.09 | -1.77 |
| 76 | 1150 | 11.63 | 0.31 |
| 77 | 1870 | 0.76 | -1.71 |
| 78 | 3290 | 0.19 | -0.90 |
| 79 | 990 | 7.68 | 0.52 |
