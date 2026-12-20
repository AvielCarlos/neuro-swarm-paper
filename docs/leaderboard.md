# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.70.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -3.1% | -1.07 | 9.4% |
| Buy & hold, all 20 equal weight | -41.3% | -4.18 | 50.7% |
| Buy & hold, BTC | -43.6% | -4.98 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 1.79 | 1.58 | 2.00 | 0.00 | 9.2% | -7.3% | -2.33 | 11.2% | 74% | 0.22 | 38% |
| 2 | Majors 1h 34 (crossbred) | neural | 1.57 | 1.46 | 1.69 | 0.00 | 14.0% | +5.7% | 1.72 | 8.1% | 76% | 0.00 | 42% |
| 3 | Core 1h 4 (crossbred) | neural | 2.15 | 2.00 | 2.29 | 0.00 | 9.4% | -3.4% | -1.30 | 8.3% | 74% | 0.10 | 32% |
| 4 | Core 1h 2 (chop) | neural | 1.97 | 1.94 | 2.00 | 0.00 | 9.1% | -6.1% | -1.85 | 12.8% | 74% | 0.25 | 36% |
| 5 | past best | neural | 1.99 | 1.82 | 2.17 | 0.00 | 10.0% | -5.2% | -1.09 | 11.9% | 76% | 0.30 | 48% |
| 6 | past best | neural | 1.62 | 1.64 | 1.61 | 0.00 | 8.5% | -17.9% | -4.81 | 20.2% | 71% | 0.22 | 35% |
| 7 | past best | neural | 1.73 | 1.67 | 1.79 | 0.00 | 9.5% | +1.0% | 0.37 | 11.5% | 74% | 0.22 | 42% |
| 8 | past best | neural | 1.95 | 1.87 | 2.04 | 0.00 | 9.4% | -9.8% | -2.78 | 14.6% | 79% | 0.28 | 40% |
| 9 | past best | neural | 2.17 | 1.74 | 2.60 | 0.00 | 10.3% | -19.8% | -5.71 | 20.3% | 76% | 0.27 | 33% |
| 10 | 4h swing 22 (chop) | neural | 1.60 | 1.39 | 1.81 | 0.00 | 11.1% | -3.9% | -0.81 | 15.8% | 71% | 0.27 | 45% |
| 11 | past best | neural | 2.09 | 2.57 | 1.62 | 0.00 | 8.5% | -10.8% | -2.55 | 17.0% | 71% | 0.31 | 46% |
| 12 | Recent alts 69 (crossbred) | neural | 2.04 | 2.12 | 1.95 | 0.00 | 12.8% | -15.3% | -4.29 | 19.4% | 63% | 0.29 | 40% |
| 13 | past best | neural | 1.85 | 1.84 | 1.86 | 0.00 | 10.9% | -12.6% | -3.48 | 17.7% | 76% | 0.29 | 40% |
| 14 | Alts 4h 49 (crossbred) | neural | 2.01 | 2.34 | 1.69 | 0.00 | 11.9% | -9.0% | -2.13 | 15.5% | 76% | 0.26 | 50% |
| 15 | past best | neural | 1.83 | 1.94 | 1.73 | 0.00 | 11.8% | -12.9% | -3.24 | 19.4% | 79% | 0.32 | 43% |

Across all 1940 hall-of-fame genomes: median test Sharpe -2.22, 31% positive. Correlation between validation score and test Sharpe: 0.29 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Ichimoku cloud distance | 1.00 |
| MACD hist | 1.00 |
| 10y yield 5d change | 1.00 |
| Skewness 7d | 1.00 |
| Regression slope 3d | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Distance from 7d mean | 1.00 |
| Spot ETF net flows 5d | 1.00 |
| VIX level | 0.98 |
| Moon phase sin (placebo) | 0.96 |
| Moon phase cos (placebo) | 0.95 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.2% return, Sharpe 1.37, max drawdown 6.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.06 | 66% | -0.5% | 0.04 |
| 2 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.46 | 71% | +12.9% | 3.46 |
| 3 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.17 | 63% | +5.6% | 1.39 |
| 4 | -11.39·[(10y yield 5d change - Wikipedia crypto attention)] +1.16·[min(Volatility of volatility, Fear & Greed level)] -0.62·[Autocorrelation 3d] +3.75·[max(News tone shift (24h vs 7d), Elliott phase cos)] | 1.15 | 68% | +0.2% | 0.16 |
| 5 | -11.26·[Wikipedia attention 7d change] +0.30·[DeFi TVL 7d change] -14.66·[(10y yield 5d change - Moon phase sin (placebo))] | 1.25 | 61% | +1.6% | 0.47 |
| 6 | -0.65·[min(Regression slope 14d, BTC 1d move)] -0.09·[max(Return 1d, Regression slope 3d)] -41.47·[(10y yield 5d change - Wikipedia crypto attention)] -2.25·[(Fear & Greed level - Moon phase sin (placebo))] | 1.37 | 71% | +0.3% | 0.20 |
| 7 | -0.54·[Regression projection 14d->3d when Market dispersion > 0] -1.18·[max(Distance from 1d mean, Regression slope 3d)] -26.65·[(10y yield 5d change - VIX 5d change)] +0.63·[Weekday cos when Relative strength 1d > 0] | 1.35 | 68% | -2.3% | -0.55 |
| 8 | -0.89·[min(News: Fed & macro, Kurtosis 7d)] +0.81·[S&P 500 20d return when Volatility of volatility > 0] -17.87·[(10y yield 5d change - Wikipedia crypto attention)] | 1.44 | 71% | +2.3% | 0.78 |
| 9 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.21 | 66% | -2.1% | -0.48 |
| 10 | +0.82·[min(VIX level, Regression slope 14d)] +1.04·[min(News: Adoption & partnerships, Regression slope 3d)] -20.05·[(10y yield 5d change - Wikipedia crypto attention)] +1.71·[max(Variance ratio (Hurst proxy), DeFi TVL 7d change)] | 1.31 | 68% | +2.3% | 0.71 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -3.8% return, Sharpe -3.87, max drawdown 5.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +15.41·Funding carry -10.77·Trend-following +6.17·Moving-average trend +3.10·Mean reversion +2.21·DCA (buy the dip) | Past best | 0.74 | 61% | -2.8% | -2.46 |
| 2 | +12.71·Funding carry -10.65·Trend-following +3.29·Moving-average trend -1.80·Cascade fade -1.52·Grid | Past best | 0.45 | 53% | -6.3% | -5.60 |
| 3 | +15.15·Funding carry -10.51·Trend-following +9.09·Moving-average trend +3.79·Grid +2.68·Mean reversion | Past best | 0.47 | 50% | -1.4% | -1.40 |
| 4 | +11.53·Funding carry -11.05·Trend-following +4.37·Moving-average trend -2.17·Cascade fade -1.81·Grid | Past best | 0.34 | 45% | -12.2% | -4.87 |
| 5 | +49.89·Funding carry +4.46·Moving-average trend +4.17·Mean reversion -1.83·Momentum rotation +0.73·Breakout | Past best | 0.70 | 63% | +3.9% | 3.09 |
| 6 | +11.51·Funding carry -10.35·Trend-following +6.69·Moving-average trend +1.90·Mean reversion +1.39·Pairs / relative value | Past best | 0.61 | 50% | -8.5% | -6.15 |
| 7 | +11.66·Funding carry -9.01·Trend-following +6.38·Moving-average trend +2.40·DCA (buy the dip) +1.33·Mean reversion | Past best | 0.67 | 47% | -7.1% | -5.97 |
| 8 | +49.81·Funding carry -9.93·Trend-following +7.39·Moving-average trend +2.87·Mean reversion -2.36·Cascade fade | Past best | 0.58 | 61% | +2.2% | 2.35 |
| 9 | -11.07·Trend-following +6.93·Moving-average trend -2.19·Funding carry +1.79·Mean reversion +0.92·DCA (buy the dip) | Past best | 0.16 | 42% | -12.1% | -4.29 |
| 10 | +13.92·Funding carry -10.39·Trend-following +7.38·Moving-average trend -2.96·Cascade fade +2.54·DCA (buy the dip) | Past best | 0.34 | 50% | -8.7% | -5.23 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -5.1% | -5.0% | -4.4% | -5.1% |
| Core 1h twin (all 1h) | +0.2% | +1.9% | +1.3% | +0.3% |
| Core 1h triplet (all 1h) | +1.1% | +1.4% | +2.7% | +0.3% |
| Bot styles (all 1h) | -3.3% | -1.6% | -3.1% | -3.3% |
| 4h swing (all 4h) | -3.0% | -3.8% | -9.1% | -1.9% |
| 4h swing twin (all 4h) | -4.1% | -4.0% | -5.2% | -3.4% |
| Majors 1h (majors 1h) | +0.9% | +1.7% | +2.5% | -0.2% |
| Majors 4h (majors 4h) | -6.7% | -6.0% | -6.4% | -7.7% |
| Alts 1h (alts 1h) | -5.6% | -4.9% | -12.2% | -4.7% |
| Alts 4h (alts 4h) | -8.4% | -6.7% | -8.6% | -8.4% |
| Recent year 1h (all 1h recent) | -4.6% | -5.1% | -6.0% | -4.6% |
| Recent year 4h (all 4h recent) | -3.9% | -2.4% | -1.6% | -3.9% |
| Recent majors (majors 1h recent) | -7.9% | -7.2% | -12.1% | -6.1% |
| Recent alts (alts 1h recent) | -12.7% | -12.2% | -16.0% | -12.1% |
| No mirror 1h (all 1h) | +4.8% | +4.5% | -0.4% | +6.1% |
| No mirror 4h (all 4h) | -10.4% | -10.0% | -15.2% | -10.1% |

Species teams on the test window: neural -3.1%; formula +4.2%; style -3.8%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| Headline volume 24h | high | 48 | +0.87% | 1.21x |
| News tone shift (24h vs 7d) | low | 16 | -0.64% | 1.53x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| News: Adoption & partnerships | high | 80 | +0.47% | 0.98x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| Hacker News crypto attention | high | 23 | -0.34% | 1.24x |
| News: Lawsuits & fraud | high | 84 | +0.34% | 0.96x |
| News: Hacks & exploits | high | 73 | +0.33% | 0.95x |
| News: Fed & macro | high | 101 | +0.22% | 1.00x |
| News tone shift (24h vs 7d) | high | 27 | +0.20% | 0.81x |
| News: ETF & institutional | high | 90 | +0.19% | 0.88x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1702 |
| val drawdown | big losses in practice | 786 |
| exposure | barely trading | 431 |
| months won | one lucky month carrying the rest | 1952 |
| up and down markets | only winning in one market direction | 756 |
| deflated Sharpe | best-of-many-tries luck | 3178 |
| enough trades | too few bets to judge | 9 |
| t-stat | returns not clearly above zero | 2824 |
| both coin groups | edge on only a few coins | 744 |
| early and late | edge in only one stretch of time | 2040 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3180 |
| beats null | scores luck alone reaches on scrambled history | 2619 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.41 (Sharpe 0.19); Core 1h triplet reached val score -2.21 (Sharpe 0.43); 4h swing twin reached val score -1.69 (Sharpe 0.14); Majors 1h reached val score -1.75 (Sharpe 0.11). **The bar for real genomes: val score above -1.41.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.10 | 1.98 | 1.49 |
| formula | 3.31 | 0.38 | 1.21 |
| style | 0.79 | 0.01 | 0.84 |

## What works with what (ledger after 17 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+379.31); Halving cycle sin + S&P 500 5d return (+320.74); Fear & Greed 7d change + S&P 500 5d return (+254.47); S&P 500 5d return + Volatility of volatility (+176.10); Market dispersion + S&P 500 5d return (+169.94); Nasdaq 5d return + S&P 500 5d return (+161.82).

Did not work: 10y yield 5d change + US dollar 5d change (-1703.61); 10y yield 5d change + VIX 5d change (-1331.56); Nasdaq 5d return + US dollar 5d change (-1057.37); 10y yield 5d change + Wikipedia crypto attention (-1030.01); 10y yield 5d change + S&P 500 5d return (-888.61); 10y yield 5d change + Moon phase sin (placebo) (-658.25).

**Placebo check:** moon-phase inputs rank 14 and 15 of 93 (attention 0.96 / 0.95). A high rank would mean genomes are fitting noise.

Least used: Relative strength 1d, Elliott phase sin, Relative strength 7d, OBV trend, ADX trend strength, Regression projection 3d->1d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1020 | 12.92 | -1.29 |
| 1 | 1080 | 5.31 | -3.42 |
| 2 | 1070 | 11.18 | 0.31 |
| 3 | 1420 | 0.38 | -1.80 |
| 4 | 1090 | 8.36 | 0.35 |
| 5 | 2930 | 3.31 | -1.74 |
| 6 | 1650 | -1.36 | -1.73 |
| 7 | 1310 | -2.90 | -1.66 |
| 8 | 1240 | 13.35 | -1.77 |
| 9 | 1110 | 5.93 | -0.44 |
| 10 | 1720 | -0.52 | -1.77 |
| 11 | 2570 | 1.20 | -1.58 |
| 12 | 1140 | 13.68 | -1.58 |
| 13 | 1140 | -2.90 | -2.21 |
| 14 | 940 | 9.76 | -0.29 |
| 15 | 4150 | -0.90 | -1.74 |
| 16 | 4150 | 3.24 | -1.77 |
| 17 | 4150 | 1.82 | -1.76 |
| 18 | 6470 | 3.32 | -1.24 |
| 19 | 1310 | 7.31 | -0.27 |
| 20 | 540 | 9.36 | -0.84 |
| 21 | 530 | 4.90 | -3.41 |
| 22 | 540 | 10.99 | 0.23 |
| 23 | 600 | 2.17 | -1.81 |
| 24 | 410 | 4.59 | 0.11 |
| 25 | 2540 | 2.53 | -1.57 |
| 26 | 660 | -0.51 | -1.71 |
| 27 | 600 | 1.12 | -1.82 |
| 28 | 590 | 6.15 | -1.81 |
| 29 | 410 | 10.04 | -0.72 |
| 30 | 1820 | 12.84 | -1.40 |
| 31 | 1810 | 7.33 | -3.40 |
| 32 | 1660 | 6.63 | -1.16 |
| 33 | 2680 | 0.30 | -1.79 |
| 34 | 2470 | 6.28 | -0.18 |
| 35 | 4770 | 0.71 | -1.79 |
| 36 | 2480 | 3.11 | -1.64 |
| 37 | 1770 | 8.27 | -2.30 |
| 38 | 1700 | 13.94 | -1.51 |
| 39 | 1980 | 6.35 | -2.20 |
| 40 | 1130 | 12.64 | -1.57 |
| 41 | 1140 | 5.97 | -3.74 |
| 42 | 1160 | 11.07 | -0.01 |
| 43 | 1690 | 0.42 | -1.88 |
| 44 | 1250 | 8.08 | -0.44 |
| 45 | 3450 | 0.02 | -1.70 |
| 46 | 2110 | -2.90 | -1.81 |
| 47 | 1420 | -1.63 | -1.84 |
| 48 | 1400 | 14.44 | -1.32 |
| 49 | 1330 | 8.31 | -0.50 |
| 50 | 1590 | 20.63 | -0.88 |
| 51 | 1900 | 21.78 | -3.64 |
| 52 | 1120 | 15.52 | -0.38 |
| 53 | 1380 | 2.66 | -2.08 |
| 54 | 1180 | 16.15 | -0.85 |
| 55 | 2650 | 3.31 | -1.56 |
| 56 | 680 | 5.84 | -1.90 |
| 57 | 610 | 8.10 | -2.52 |
| 58 | 610 | 11.80 | -1.94 |
| 59 | 420 | 6.48 | -2.66 |
| 60 | 2930 | 3.80 | -1.42 |
| 61 | 5010 | 2.01 | -2.71 |
| 62 | 2050 | 16.00 | -1.01 |
| 63 | 3280 | 25.02 | -4.59 |
| 64 | 2300 | 13.78 | -1.91 |
| 65 | 1800 | 7.49 | -1.76 |
| 66 | 3580 | 5.33 | -1.40 |
| 67 | 1380 | 2.36 | -3.01 |
| 68 | 1620 | 20.25 | -1.59 |
| 69 | 1260 | 16.08 | -0.24 |
| 70 | 1120 | 13.58 | -1.42 |
| 71 | 1130 | 7.13 | -3.42 |
| 72 | 1810 | -1.39 | -1.68 |
| 73 | 2630 | -0.83 | -1.66 |
| 74 | 940 | 9.16 | -0.68 |
| 75 | 1330 | -2.71 | -1.80 |
| 76 | 1210 | 12.41 | -0.12 |
| 77 | 1690 | 0.97 | -1.73 |
| 78 | 3680 | 3.52 | -0.90 |
| 79 | 1150 | 7.01 | -0.39 |
