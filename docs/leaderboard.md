# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.72.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +1.1% | 0.43 | 7.7% |
| Buy & hold, all 20 equal weight | -41.1% | -4.15 | 50.7% |
| Buy & hold, BTC | -43.9% | -5.03 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4h swing 24 (crossbred) | neural | 2.01 | 1.82 | 2.19 | 0.01 | 13.3% | +12.5% | 2.99 | 5.6% | 76% | -0.01 | 46% |
| 2 | 4h swing 24 (crossbred) | neural | 1.95 | 1.65 | 2.26 | 0.01 | 11.4% | +0.0% | 0.14 | 10.2% | 84% | 0.03 | 48% |
| 3 | 4h swing 24 (crossbred) | neural | 1.54 | 1.37 | 1.72 | 0.00 | 11.1% | -2.2% | -0.78 | 4.6% | 79% | 0.02 | 44% |
| 4 | 4h swing 24 (crossbred) | neural | 1.80 | 1.55 | 2.06 | 0.00 | 13.3% | -7.1% | -2.22 | 12.9% | 82% | 0.06 | 47% |
| 5 | 4h swing 24 (crossbred) | neural | 1.88 | 1.62 | 2.13 | 0.01 | 12.9% | +1.2% | 0.43 | 8.0% | 71% | -0.04 | 48% |
| 6 | past best | neural | 2.04 | 1.78 | 2.31 | 0.01 | 10.0% | -5.7% | -1.19 | 12.9% | 76% | 0.31 | 48% |
| 7 | 4h swing 24 (crossbred) | neural | 1.75 | 1.68 | 1.81 | 0.01 | 14.0% | -6.5% | -1.96 | 12.5% | 82% | 0.17 | 49% |
| 8 | past best | neural | 2.56 | 2.34 | 2.77 | 0.05 | 10.6% | -10.3% | -2.56 | 16.3% | 84% | 0.29 | 45% |
| 9 | 4h swing 24 (crossbred) | neural | 2.03 | 2.06 | 2.01 | 0.02 | 11.7% | -11.4% | -3.42 | 14.8% | 84% | 0.16 | 47% |
| 10 | past best | neural | 1.44 | 1.05 | 1.83 | 0.00 | 13.6% | +3.5% | 1.02 | 8.7% | 74% | 0.03 | 48% |
| 11 | 4h swing 24 (crossbred) | neural | 1.93 | 2.01 | 1.84 | 0.02 | 13.6% | -14.0% | -4.01 | 17.9% | 87% | 0.27 | 45% |
| 12 | Core 1h 2 (chop) | neural | 2.11 | 2.05 | 2.16 | 0.02 | 12.4% | -6.4% | -1.50 | 13.7% | 82% | 0.28 | 49% |
| 13 | past best | neural | 1.91 | 1.81 | 2.00 | 0.01 | 9.5% | -4.2% | -1.63 | 9.4% | 71% | 0.10 | 32% |
| 14 | Recent year 4h 59 (crossbred) | neural | 1.74 | 1.94 | 1.54 | 0.02 | 10.6% | +0.3% | 0.18 | 7.8% | 71% | 0.10 | 35% |
| 15 | past best | neural | 1.60 | 1.70 | 1.51 | 0.01 | 9.1% | -19.4% | -5.28 | 20.3% | 71% | 0.23 | 35% |

Across all 1940 hall-of-fame genomes: median test Sharpe -2.11, 29% positive. Correlation between validation score and test Sharpe: -0.36 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Fibonacci level gap | 1.00 |
| MACD hist | 1.00 |
| 10y yield 5d change | 1.00 |
| Skewness 7d | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 0.98 |
| Moon phase cos (placebo) | 0.96 |
| Regression slope 3d | 0.95 |
| Trend 30d (vol-scaled) | 0.94 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.1% return, Sharpe 1.38, max drawdown 6.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.52 | 71% | +13.2% | 3.53 |
| 2 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.09 | 66% | -0.3% | 0.07 |
| 3 | -11.39·[(10y yield 5d change - Wikipedia crypto attention)] +1.16·[min(Volatility of volatility, Fear & Greed level)] -0.62·[Autocorrelation 3d] +3.75·[max(News tone shift (24h vs 7d), Elliott phase cos)] | 1.17 | 63% | +0.4% | 0.23 |
| 4 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.13 | 61% | +5.7% | 1.42 |
| 5 | -0.65·[min(Regression slope 14d, BTC 1d move)] -0.09·[max(Return 1d, Regression slope 3d)] -41.47·[(10y yield 5d change - Wikipedia crypto attention)] -2.25·[(Fear & Greed level - Moon phase sin (placebo))] | 1.38 | 71% | +0.6% | 0.27 |
| 6 | -0.54·[Regression projection 14d->3d when Market dispersion > 0] -1.18·[max(Distance from 1d mean, Regression slope 3d)] -26.65·[(10y yield 5d change - VIX 5d change)] +0.63·[Weekday cos when Relative strength 1d > 0] | 1.40 | 71% | -2.1% | -0.49 |
| 7 | +0.82·[min(VIX level, Regression slope 14d)] +1.04·[min(News: Adoption & partnerships, Regression slope 3d)] -20.05·[(10y yield 5d change - Wikipedia crypto attention)] +1.71·[max(Variance ratio (Hurst proxy), DeFi TVL 7d change)] | 1.31 | 68% | +2.5% | 0.77 |
| 8 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.26 | 68% | -2.0% | -0.45 |
| 9 | -0.51·[Wikipedia attention 7d change when Volume surprise > 0] +0.47·[Lag gap vs BTC 4h] -20.84·[(10y yield 5d change - Wikipedia crypto attention)] +1.13·[Weekday cos when Implied minus realised vol > 0] | 1.35 | 68% | +2.8% | 0.76 |
| 10 | -0.89·[min(News: Fed & macro, Kurtosis 7d)] +0.81·[S&P 500 20d return when Volatility of volatility > 0] -17.87·[(10y yield 5d change - Wikipedia crypto attention)] | 1.45 | 71% | +2.5% | 0.84 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -6.8% return, Sharpe -5.21, max drawdown 7.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +15.41·Funding carry -10.77·Trend-following +6.17·Moving-average trend +3.10·Mean reversion +2.21·DCA (buy the dip) | Past best | 0.73 | 61% | -2.9% | -2.55 |
| 2 | -9.70·Funding carry -4.72·Trend-following +3.91·Moving-average trend +2.20·Mean reversion +1.63·Pairs / relative value | Recent alts | 0.46 | 47% | -10.9% | -5.73 |
| 3 | +12.71·Funding carry -10.65·Trend-following +3.29·Moving-average trend -1.80·Cascade fade -1.52·Grid | Past best | 0.45 | 50% | -6.5% | -5.66 |
| 4 | +15.15·Funding carry -10.51·Trend-following +9.09·Moving-average trend +3.79·Grid +2.68·Mean reversion | Past best | 0.47 | 50% | -1.5% | -1.59 |
| 5 | +11.53·Funding carry -11.05·Trend-following +4.37·Moving-average trend -2.17·Cascade fade -1.81·Grid | Past best | 0.34 | 45% | -12.3% | -4.91 |
| 6 | -12.17·Funding carry -6.64·Trend-following +3.13·Moving-average trend +2.05·Pairs / relative value +1.84·Mean reversion | Recent alts | 0.47 | 50% | -11.7% | -5.59 |
| 7 | +11.66·Funding carry -9.01·Trend-following +6.38·Moving-average trend +2.40·DCA (buy the dip) +1.33·Mean reversion | Past best | 0.69 | 47% | -7.2% | -6.05 |
| 8 | +49.81·Funding carry -9.93·Trend-following +7.39·Moving-average trend +2.87·Mean reversion -2.36·Cascade fade | Past best | 0.57 | 61% | +2.2% | 2.28 |
| 9 | -1.84·Trend-following +0.89·Cascade fade -0.79·Momentum rotation -0.54·Mean reversion +0.37·Moving-average trend | Past best | 0.10 | 50% | -14.2% | -4.25 |
| 10 | +49.89·Funding carry +4.46·Moving-average trend +4.17·Mean reversion -1.83·Momentum rotation +0.73·Breakout | Past best | 0.70 | 63% | +3.7% | 2.92 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -5.7% | -5.0% | -6.7% | -4.3% |
| Core 1h twin (all 1h) | -6.5% | -5.8% | -7.7% | -6.3% |
| Core 1h triplet (all 1h) | -13.0% | -12.2% | -10.1% | -13.6% |
| Bot styles (all 1h) | +0.2% | +0.1% | +0.8% | -0.7% |
| 4h swing (all 4h) | +3.5% | +4.6% | +1.2% | +4.3% |
| 4h swing twin (all 4h) | -5.1% | -4.0% | -2.9% | -6.2% |
| Majors 1h (majors 1h) | -7.6% | -6.0% | -5.3% | -9.3% |
| Majors 4h (majors 4h) | -17.1% | -15.5% | -17.3% | -17.0% |
| Alts 1h (alts 1h) | -4.2% | -3.7% | -5.7% | -3.3% |
| Alts 4h (alts 4h) | -6.2% | -4.9% | -5.0% | -6.6% |
| Recent year 1h (all 1h recent) | -11.3% | -11.5% | -13.5% | -11.5% |
| Recent year 4h (all 4h recent) | -5.2% | -4.8% | -8.4% | -4.4% |
| Recent majors (majors 1h recent) | -12.6% | -12.5% | -9.6% | -12.7% |
| Recent alts (alts 1h recent) | -11.5% | -10.9% | -12.6% | -11.1% |
| No mirror 1h (all 1h) | -2.6% | -2.9% | -2.5% | -4.2% |
| No mirror 4h (all 4h) | -2.5% | -1.8% | -5.8% | -1.4% |

Species teams on the test window: neural +1.1%; formula +4.1%; style -6.8%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| Headline volume 24h | high | 50 | +0.68% | 1.21x |
| News tone shift (24h vs 7d) | low | 16 | -0.64% | 1.53x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| News: Adoption & partnerships | high | 87 | +0.42% | 0.96x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| News: Lawsuits & fraud | high | 87 | +0.38% | 0.98x |
| Hacker News crypto attention | high | 23 | -0.34% | 1.24x |
| News: Hacks & exploits | high | 76 | +0.25% | 0.95x |
| News tone shift (24h vs 7d) | high | 27 | +0.20% | 0.81x |
| BTC implied vol (DVOL) | high | 33 | +0.14% | 1.26x |
| News: Fed & macro | high | 109 | +0.14% | 1.00x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1710 |
| val drawdown | big losses in practice | 774 |
| exposure | barely trading | 515 |
| months won | one lucky month carrying the rest | 1871 |
| up and down markets | only winning in one market direction | 807 |
| deflated Sharpe | best-of-many-tries luck | 3179 |
| enough trades | too few bets to judge | 101 |
| t-stat | returns not clearly above zero | 2777 |
| both coin groups | edge on only a few coins | 807 |
| early and late | edge in only one stretch of time | 1997 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3180 |
| beats null | scores luck alone reaches on scrambled history | 2560 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.93 (Sharpe -0.03); Core 1h triplet reached val score -1.42 (Sharpe 0.35); 4h swing twin reached val score -2.92 (Sharpe -1.03); Majors 1h reached val score -2.62 (Sharpe -0.06). **The bar for real genomes: val score above -1.42.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.41 | 2.08 | 0.96 |
| formula | 3.25 | -0.17 | 0.85 |
| style | 0.93 | -0.20 | 0.51 |

## What works with what (ledger after 18 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+312.90); Halving cycle sin + S&P 500 5d return (+272.63); Fear & Greed 7d change + S&P 500 5d return (+214.00); Market dispersion + S&P 500 5d return (+144.45); Nasdaq 5d return + S&P 500 5d return (+135.39); Nasdaq 5d return + Wikipedia crypto attention (+110.08).

Did not work: 10y yield 5d change + US dollar 5d change (-1505.17); 10y yield 5d change + VIX 5d change (-1494.70); 10y yield 5d change + Wikipedia crypto attention (-1328.66); Nasdaq 5d return + US dollar 5d change (-903.29); 10y yield 5d change + S&P 500 5d return (-871.39); 10y yield 5d change + Moon phase sin (placebo) (-736.43).

**Placebo check:** moon-phase inputs rank 13 and 25 of 93 (attention 0.96 / 0.40). A high rank would mean genomes are fitting noise.

Least used: OBV trend, Bollinger %B, ADX trend strength, Regression projection 3d->1d, Relative strength 7d, Elliott phase sin.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 530 | 11.56 | -1.26 |
| 1 | 530 | 5.38 | -3.43 |
| 2 | 530 | 9.60 | 0.11 |
| 3 | 590 | 0.65 | -2.50 |
| 4 | 400 | 4.63 | -0.10 |
| 5 | 2850 | 0.08 | -1.72 |
| 6 | 1510 | 0.40 | -1.75 |
| 7 | 1200 | 0.25 | -1.74 |
| 8 | 1120 | 13.99 | -1.32 |
| 9 | 990 | 6.81 | -0.68 |
| 10 | 1710 | 0.20 | -1.81 |
| 11 | 2640 | 1.00 | -1.63 |
| 12 | 1130 | 13.09 | -0.12 |
| 13 | 1130 | -2.90 | -1.42 |
| 14 | 930 | 6.00 | -0.05 |
| 15 | 2820 | 0.29 | -1.79 |
| 16 | 2800 | 1.24 | -1.76 |
| 17 | 2870 | 0.81 | -1.74 |
| 18 | 5520 | 0.08 | -1.17 |
| 19 | 1180 | 5.55 | 0.01 |
| 20 | 980 | 13.12 | -0.74 |
| 21 | 1090 | 9.01 | -3.42 |
| 22 | 1090 | 9.42 | 0.03 |
| 23 | 1500 | -0.56 | -1.73 |
| 24 | 1140 | 9.17 | 0.65 |
| 25 | 2660 | 3.72 | -1.68 |
| 26 | 660 | 1.54 | -1.21 |
| 27 | 600 | -2.90 | -1.69 |
| 28 | 600 | 6.15 | -2.74 |
| 29 | 410 | 6.64 | -0.50 |
| 30 | 940 | 10.38 | -1.56 |
| 31 | 940 | 8.07 | -3.45 |
| 32 | 940 | 7.12 | -2.17 |
| 33 | 1240 | 3.39 | -2.29 |
| 34 | 900 | 8.18 | -0.71 |
| 35 | 5580 | 2.35 | -1.79 |
| 36 | 3020 | 1.88 | -1.35 |
| 37 | 2090 | -2.90 | -3.00 |
| 38 | 2050 | 13.73 | -1.43 |
| 39 | 2390 | 6.01 | -0.20 |
| 40 | 970 | 12.57 | -1.31 |
| 41 | 1050 | 6.80 | -3.80 |
| 42 | 1030 | 11.63 | 0.00 |
| 43 | 1350 | 0.29 | -1.91 |
| 44 | 1080 | 7.04 | -0.86 |
| 45 | 3560 | -0.15 | -1.80 |
| 46 | 840 | 1.94 | -1.90 |
| 47 | 730 | 1.02 | -2.88 |
| 48 | 730 | 12.16 | -1.85 |
| 49 | 540 | 8.64 | -0.25 |
| 50 | 1030 | 20.10 | -1.13 |
| 51 | 1480 | 23.40 | -4.55 |
| 52 | 880 | 15.89 | -0.51 |
| 53 | 1040 | 5.05 | -1.80 |
| 54 | 860 | 15.34 | -0.22 |
| 55 | 3520 | 8.18 | -1.57 |
| 56 | 2550 | 6.73 | -1.41 |
| 57 | 1510 | 9.08 | -2.60 |
| 58 | 1500 | 14.15 | -2.10 |
| 59 | 1430 | 13.69 | 0.11 |
| 60 | 3530 | 6.74 | -1.40 |
| 61 | 6080 | 1.12 | -1.62 |
| 62 | 2220 | 15.93 | 0.13 |
| 63 | 2580 | 16.74 | -3.51 |
| 64 | 2720 | 13.26 | -0.77 |
| 65 | 1970 | 4.42 | -1.30 |
| 66 | 3250 | 6.19 | -1.57 |
| 67 | 1370 | 6.45 | -3.27 |
| 68 | 1390 | 18.73 | -0.85 |
| 69 | 1260 | 16.35 | -0.25 |
| 70 | 1130 | 13.17 | -0.95 |
| 71 | 1130 | 11.25 | -3.35 |
| 72 | 1860 | -1.01 | -1.72 |
| 73 | 2600 | 2.60 | -1.60 |
| 74 | 940 | 7.29 | -0.63 |
| 75 | 1180 | 1.18 | -1.77 |
| 76 | 1180 | 12.70 | -0.48 |
| 77 | 1950 | -0.89 | -1.69 |
| 78 | 3290 | 0.44 | -1.65 |
| 79 | 1010 | 7.94 | -0.65 |
