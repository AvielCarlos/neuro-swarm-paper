# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.84.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +7.3% | 2.07 | 6.6% |
| Buy & hold, all 20 equal weight | -42.2% | -4.31 | 50.7% |
| Buy & hold, BTC | -45.4% | -5.26 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Core 1h 4 (crossbred) | neural | 2.78 | 2.76 | 2.81 | 0.01 | 11.1% | +4.6% | 1.37 | 10.2% | 100% | 0.03 | 48% |
| 2 | Core 1h 4 (crossbred) | neural | 2.72 | 2.78 | 2.65 | 0.01 | 11.3% | +5.9% | 1.53 | 7.1% | 97% | -0.01 | 47% |
| 3 | Core 1h 4 (crossbred) | neural | 2.70 | 2.76 | 2.65 | 0.01 | 11.3% | +4.4% | 1.27 | 7.5% | 100% | -0.07 | 46% |
| 4 | Core 1h 4 (crossbred) | neural | 2.60 | 2.81 | 2.40 | 0.01 | 11.1% | +9.8% | 2.47 | 7.3% | 100% | -0.08 | 47% |
| 5 | Core 1h 4 (crossbred) | neural | 2.86 | 2.86 | 2.86 | 0.01 | 11.1% | +10.6% | 2.71 | 7.3% | 95% | -0.06 | 47% |
| 6 | No mirror 4h 76 (chop) | neural | 2.73 | 2.90 | 2.55 | 0.02 | 9.1% | +0.1% | 0.14 | 10.1% | 97% | -0.01 | 47% |
| 7 | Recent year 4h 59 (crossbred) | neural | 2.71 | 2.57 | 2.84 | 0.01 | 11.4% | +3.6% | 0.99 | 8.2% | 89% | -0.02 | 47% |
| 8 | Core 1h 4 (crossbred) | neural | 2.65 | 2.82 | 2.47 | 0.01 | 11.4% | +3.5% | 0.97 | 5.9% | 89% | -0.08 | 48% |
| 9 | past best | neural | 2.64 | 2.72 | 2.56 | 0.01 | 10.3% | +3.1% | 0.96 | 8.6% | 97% | -0.00 | 46% |
| 10 | past best | neural | 2.56 | 2.73 | 2.39 | 0.01 | 11.6% | +5.3% | 1.41 | 8.2% | 97% | -0.11 | 48% |
| 11 | past best | neural | 2.64 | 2.68 | 2.59 | 0.01 | 10.1% | +12.9% | 3.02 | 5.5% | 89% | -0.07 | 48% |
| 12 | Core 1h 4 (crossbred) | neural | 2.49 | 2.84 | 2.14 | 0.01 | 10.0% | -1.5% | -0.26 | 9.7% | 97% | -0.02 | 47% |
| 13 | No mirror 1h 74 (crossbred) | neural | 2.55 | 2.78 | 2.31 | 0.01 | 11.2% | +16.9% | 3.75 | 7.0% | 92% | -0.12 | 46% |
| 14 | 4h swing 24 (crossbred) | neural | 2.44 | 2.50 | 2.39 | 0.00 | 11.3% | +15.6% | 3.73 | 5.0% | 92% | -0.13 | 47% |
| 15 | Core 1h 4 (crossbred) | neural | 2.55 | 2.65 | 2.46 | 0.01 | 10.3% | +11.2% | 2.73 | 8.2% | 95% | -0.09 | 47% |

Across all 1938 hall-of-fame genomes: median test Sharpe 0.86, 60% positive. Correlation between validation score and test Sharpe: 0.07 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| S&P 500 5d return | 1.00 |
| Distance from 7d mean | 1.00 |
| 10y yield 5d change | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +10.0% return, Sharpe 2.84, max drawdown 5.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.05 | 84% | +23.1% | 4.69 |
| 2 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.64 | 66% | +14.8% | 3.10 |
| 3 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.29 | 63% | +5.0% | 1.27 |
| 4 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.32 | 63% | -8.2% | -1.89 |
| 5 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.60 | 63% | +16.3% | 4.51 |
| 6 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.53 | 71% | +12.4% | 3.33 |
| 7 | -0.65·[min(Regression slope 14d, BTC 1d move)] -0.09·[max(Return 1d, Regression slope 3d)] -41.47·[(10y yield 5d change - Wikipedia crypto attention)] -2.25·[(Fear & Greed level - Moon phase sin (placebo))] | 1.44 | 68% | -0.1% | 0.06 |
| 8 | +1.10·[Regression slope 14d when Options skew 25d > 0] -1.18·[Fibonacci level gap when Weekday cos > 0] -34.99·[(10y yield 5d change - Wikipedia crypto attention)] +1.10·[VIX level] | 1.45 | 68% | +1.9% | 0.63 |
| 9 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.16 | 66% | -1.2% | -0.12 |
| 10 | -11.39·[(10y yield 5d change - Wikipedia crypto attention)] +1.16·[min(Volatility of volatility, Fear & Greed level)] -0.62·[Autocorrelation 3d] +3.75·[max(News tone shift (24h vs 7d), Elliott phase cos)] | 1.15 | 66% | -0.3% | 0.02 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -9.3% return, Sharpe -5.01, max drawdown 11.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -3.76·Trend-following +2.91·Moving-average trend -2.44·Funding carry +0.79·Momentum rotation +0.34·DCA (buy the dip) | Recent alts | 0.45 | 53% | -14.9% | -5.21 |
| 2 | -12.43·Funding carry -9.67·Trend-following +4.44·Moving-average trend +1.98·Pairs / relative value +1.27·Mean reversion | Past best | 0.27 | 50% | -10.1% | -6.08 |
| 3 | -4.40·Trend-following +2.71·Moving-average trend -2.29·Funding carry +0.68·Momentum rotation -0.64·Pairs / relative value | Recent alts | 0.65 | 55% | -13.1% | -4.91 |
| 4 | -12.40·Funding carry -10.06·Trend-following +5.83·Moving-average trend -1.82·Grid +1.78·Mean reversion | Past best | 0.27 | 55% | -11.8% | -6.18 |
| 5 | +20.47·Funding carry -9.70·Trend-following +1.34·Momentum rotation +1.16·Moving-average trend -1.09·DCA (buy the dip) | 4h swing twin | 0.43 | 61% | +3.7% | 2.83 |
| 6 | -8.64·Funding carry +7.30·Moving-average trend -6.05·Trend-following +3.56·Mean reversion +2.95·Pairs / relative value | Past best | 0.22 | 47% | -16.2% | -5.32 |
| 7 | -12.89·Funding carry -10.69·Trend-following +3.14·Moving-average trend -1.81·Grid +1.70·Momentum rotation | Past best | 0.17 | 53% | -11.4% | -6.21 |
| 8 | +50.59·Funding carry +5.45·Moving-average trend +0.96·DCA (buy the dip) -0.94·Momentum rotation +0.87·Mean reversion | Past best | 0.72 | 55% | +5.5% | 4.37 |
| 9 | -13.58·Funding carry -5.08·Trend-following +3.43·Moving-average trend +2.83·Mean reversion +1.42·Pairs / relative value | Past best | 0.51 | 55% | -12.2% | -5.68 |
| 10 | -3.27·Trend-following +3.03·Moving-average trend -2.92·Funding carry +0.78·Mean reversion -0.41·RSI reversion | Recent alts | 0.60 | 53% | -15.6% | -5.74 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +5.0% | +3.9% | +11.5% | +2.8% |
| Core 1h twin (all 1h) | +7.1% | +8.3% | +6.5% | +7.4% |
| Core 1h triplet (all 1h) | +12.4% | +12.1% | +8.5% | +14.0% |
| Bot styles (all 1h) | +6.7% | +8.2% | +5.3% | +7.5% |
| 4h swing (all 4h) | +13.1% | +13.4% | +12.1% | +14.0% |
| 4h swing twin (all 4h) | +5.1% | +5.8% | +4.7% | +4.9% |
| Majors 1h (majors 1h) | +13.0% | +13.9% | +9.6% | +14.7% |
| Majors 4h (majors 4h) | +5.4% | +4.1% | +3.4% | +5.5% |
| Alts 1h (alts 1h) | +16.1% | +17.4% | +14.9% | +17.5% |
| Alts 4h (alts 4h) | +8.5% | +8.7% | +12.2% | +7.9% |
| Recent year 1h (all 1h recent) | +1.0% | +1.5% | -0.0% | +1.5% |
| Recent year 4h (all 4h recent) | +3.8% | +4.0% | +5.1% | +2.2% |
| Recent majors (majors 1h recent) | +4.3% | +5.2% | +3.8% | +4.4% |
| Recent alts (alts 1h recent) | +9.9% | +8.6% | +5.2% | +12.4% |
| No mirror 1h (all 1h) | +9.6% | +9.9% | +7.6% | +9.5% |
| No mirror 4h (all 4h) | +2.3% | +3.7% | +5.7% | +1.4% |

Species teams on the test window: neural +7.3%; formula +10.0%; style -9.3%.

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

3178 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1552 |
| val drawdown | big losses in practice | 409 |
| exposure | barely trading | 325 |
| months won | one lucky month carrying the rest | 1639 |
| up and down markets | only winning in one market direction | 775 |
| deflated Sharpe | best-of-many-tries luck | 3163 |
| enough trades | too few bets to judge | 53 |
| t-stat | returns not clearly above zero | 1846 |
| both coin groups | edge on only a few coins | 538 |
| early and late | edge in only one stretch of time | 1644 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2807 |
| beats null | scores luck alone reaches on scrambled history | 2575 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.40 (Sharpe 0.69); Core 1h triplet reached val score -2.19 (Sharpe 1.32); 4h swing twin reached val score 0.29 (Sharpe 1.73); Majors 1h reached val score -2.19 (Sharpe -0.53). **The bar for real genomes: val score above 0.29.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.95 | 1.71 | 3.36 |
| formula | 2.74 | 1.68 | 1.40 |
| style | 1.14 | -0.77 | 0.96 |

## What works with what (ledger after 23 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+134.21); Fear & Greed 7d change + S&P 500 5d return (+92.10); Halving cycle sin + S&P 500 5d return (+88.49); Market dispersion + S&P 500 5d return (+64.09); Correlation to BTC 7d + S&P 500 5d return (+33.33); S&P 500 5d return + VIX 5d change (+32.36).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3447.64); 10y yield 5d change + Moon phase sin (placebo) (-2324.65); 10y yield 5d change + VIX 5d change (-2177.21); 10y yield 5d change + S&P 500 5d return (-1832.06); 10y yield 5d change + Nasdaq 5d return (-1647.03); 10y yield 5d change + US dollar 5d change (-1599.82).

**Placebo check:** moon-phase inputs rank 7 and 51 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Variance ratio (Hurst proxy), DI+ minus DI-, Correlation to BTC 7d, Regression projection 3d->1d, Relative strength 7d, VIX 5d change.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1020 | 12.18 | 0.25 |
| 1 | 1090 | 5.72 | -3.47 |
| 2 | 850 | 11.60 | 1.03 |
| 3 | 1370 | -1.71 | -1.75 |
| 4 | 900 | 9.29 | 1.71 |
| 5 | 3010 | 1.95 | -1.51 |
| 6 | 1650 | 0.22 | -1.19 |
| 7 | 1300 | -2.90 | -2.82 |
| 8 | 1160 | 11.66 | 0.78 |
| 9 | 910 | 6.14 | 1.35 |
| 10 | 1310 | -0.36 | -1.35 |
| 11 | 2330 | 2.54 | -1.59 |
| 12 | 800 | 10.81 | 0.41 |
| 13 | 1000 | -2.90 | -2.19 |
| 14 | 620 | 6.41 | 1.13 |
| 15 | 3910 | 0.84 | -1.57 |
| 16 | 3850 | 0.89 | -1.32 |
| 17 | 3900 | -0.79 | -1.65 |
| 18 | 5750 | -0.39 | -1.20 |
| 19 | 1240 | 7.31 | 1.41 |
| 20 | 1230 | 12.81 | -0.29 |
| 21 | 1220 | 7.15 | -3.27 |
| 22 | 1210 | 11.09 | 1.01 |
| 23 | 2060 | -0.99 | -1.69 |
| 24 | 1350 | 8.29 | 1.41 |
| 25 | 3140 | -0.88 | -1.59 |
| 26 | 1640 | -0.67 | -1.07 |
| 27 | 1330 | 2.53 | -1.68 |
| 28 | 1130 | 6.67 | 0.27 |
| 29 | 980 | 9.00 | 1.30 |
| 30 | 940 | 10.60 | -0.15 |
| 31 | 950 | 6.67 | -3.17 |
| 32 | 950 | 3.67 | -2.16 |
| 33 | 1240 | -0.63 | -1.98 |
| 34 | 910 | 6.85 | 0.39 |
| 35 | 4990 | 0.06 | -1.41 |
| 36 | 2800 | -0.19 | -1.32 |
| 37 | 1940 | -2.90 | -1.80 |
| 38 | 1600 | 10.04 | 0.16 |
| 39 | 1800 | 7.46 | 0.63 |
| 40 | 1100 | 12.35 | 0.76 |
| 41 | 1310 | 8.47 | -3.69 |
| 42 | 1080 | 10.60 | 0.63 |
| 43 | 1720 | 0.26 | -1.81 |
| 44 | 1250 | 8.78 | 1.56 |
| 45 | 4550 | 0.15 | -1.73 |
| 46 | 2090 | -1.55 | -1.02 |
| 47 | 1600 | -1.46 | -1.73 |
| 48 | 1300 | 13.25 | 0.43 |
| 49 | 1280 | 8.31 | 1.27 |
| 50 | 1140 | 18.70 | -0.56 |
| 51 | 1130 | 16.33 | -3.74 |
| 52 | 940 | 14.98 | 1.02 |
| 53 | 1440 | 1.49 | -1.57 |
| 54 | 940 | 13.74 | 1.03 |
| 55 | 3210 | 3.22 | -0.94 |
| 56 | 2180 | 4.86 | -1.13 |
| 57 | 1320 | 8.16 | -1.90 |
| 58 | 1300 | 12.13 | -1.18 |
| 59 | 1150 | 12.38 | 1.59 |
| 60 | 1400 | 4.14 | -1.36 |
| 61 | 4710 | 0.25 | -1.60 |
| 62 | 1060 | 11.62 | -0.25 |
| 63 | 1250 | 15.36 | -3.36 |
| 64 | 930 | 12.36 | -0.54 |
| 65 | 1880 | 5.88 | -1.07 |
| 66 | 3350 | 4.83 | -0.74 |
| 67 | 1370 | 11.65 | -1.89 |
| 68 | 1510 | 17.76 | 0.01 |
| 69 | 1150 | 14.77 | 1.23 |
| 70 | 1120 | 12.02 | -0.42 |
| 71 | 1140 | 5.52 | -2.95 |
| 72 | 1820 | 0.81 | -1.61 |
| 73 | 2710 | 0.06 | -1.47 |
| 74 | 930 | 7.72 | 1.42 |
| 75 | 1150 | 2.36 | -1.74 |
| 76 | 1170 | 12.88 | 1.70 |
| 77 | 1910 | 1.86 | -1.72 |
| 78 | 3490 | 3.76 | -0.60 |
| 79 | 1000 | 6.73 | 1.42 |
