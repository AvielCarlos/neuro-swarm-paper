# Overnight research leaderboard

History 2022-01-19 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.68.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -8.4% | -2.42 | 12.8% |
| Buy & hold, all 20 equal weight | -40.2% | -4.03 | 50.7% |
| Buy & hold, BTC | -43.3% | -4.92 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Core 1h 2 (chop) | neural | 2.08 | 2.31 | 1.86 | 0.02 | 7.8% | -11.1% | -3.06 | 17.2% | 79% | 0.26 | 38% |
| 2 | past best | neural | 2.27 | 1.88 | 2.66 | 0.01 | 10.1% | -13.8% | -3.36 | 19.9% | 71% | 0.34 | 44% |
| 3 | Core 1h 2 (chop) | neural | 1.77 | 1.68 | 1.85 | 0.00 | 10.5% | -1.4% | -0.31 | 10.4% | 74% | 0.19 | 43% |
| 4 | Majors 4h 39 (crossbred) | neural | 2.18 | 2.29 | 2.07 | 0.02 | 14.7% | -10.7% | -2.65 | 17.5% | 74% | 0.21 | 49% |
| 5 | Core 1h 2 (chop) | neural | 1.74 | 1.82 | 1.65 | 0.00 | 12.4% | -5.6% | -1.22 | 14.9% | 79% | 0.30 | 47% |
| 6 | Core 1h 2 (chop) | neural | 2.27 | 1.60 | 2.95 | 0.00 | 8.7% | -8.8% | -2.64 | 13.6% | 79% | 0.24 | 37% |
| 7 | past best | neural | 1.83 | 1.76 | 1.89 | 0.00 | 11.7% | -19.3% | -5.52 | 20.1% | 66% | 0.25 | 41% |
| 8 | past best | neural | 1.87 | 2.01 | 1.72 | 0.01 | 10.4% | -12.6% | -2.64 | 19.7% | 74% | 0.38 | 50% |
| 9 | past best | neural | 2.07 | 1.78 | 2.35 | 0.00 | 11.3% | -4.8% | -0.98 | 14.7% | 74% | 0.27 | 46% |
| 10 | past best | neural | 1.60 | 1.73 | 1.48 | 0.00 | 18.0% | -12.8% | -3.07 | 20.9% | 71% | 0.21 | 36% |
| 11 | Core 1h 2 (chop) | neural | 1.70 | 1.61 | 1.78 | 0.00 | 10.0% | -4.1% | -0.88 | 14.9% | 71% | 0.27 | 44% |
| 12 | past best | neural | 1.73 | 1.40 | 2.07 | 0.00 | 11.7% | -16.4% | -4.16 | 20.1% | 79% | 0.26 | 36% |
| 13 | past best | neural | 1.97 | 2.40 | 1.54 | 0.03 | 12.5% | -11.6% | -2.80 | 18.3% | 68% | 0.33 | 45% |
| 14 | Core 1h 2 (chop) | neural | 1.60 | 1.56 | 1.64 | 0.00 | 11.6% | -4.9% | -1.12 | 12.1% | 68% | 0.22 | 45% |
| 15 | past best | neural | 1.66 | 1.83 | 1.49 | 0.00 | 16.9% | +6.7% | 1.83 | 9.7% | 74% | 0.03 | 48% |

Across all 1939 hall-of-fame genomes: median test Sharpe -2.10, 28% positive. Correlation between validation score and test Sharpe: -0.13 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Skewness 7d | 1.00 |
| MACD hist | 1.00 |
| Fibonacci level gap | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 0.99 |
| Regression slope 3d | 0.98 |
| Moon phase cos (placebo) | 0.95 |
| Moon phase sin (placebo) | 0.88 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.9% return, Sharpe 1.02, max drawdown 7.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -11.39·[(10y yield 5d change - Wikipedia crypto attention)] +1.16·[min(Volatility of volatility, Fear & Greed level)] -0.62·[Autocorrelation 3d] +3.75·[max(News tone shift (24h vs 7d), Elliott phase cos)] | 1.16 | 68% | -0.2% | 0.05 |
| 2 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.45 | 68% | +12.5% | 3.36 |
| 3 | -0.89·[min(News: Fed & macro, Kurtosis 7d)] +0.81·[S&P 500 20d return when Volatility of volatility > 0] -17.87·[(10y yield 5d change - Wikipedia crypto attention)] | 1.50 | 74% | +2.0% | 0.69 |
| 4 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.17 | 66% | -1.5% | -0.31 |
| 5 | +0.82·[min(VIX level, Regression slope 14d)] +1.04·[min(News: Adoption & partnerships, Regression slope 3d)] -20.05·[(10y yield 5d change - Wikipedia crypto attention)] +1.71·[max(Variance ratio (Hurst proxy), DeFi TVL 7d change)] | 1.29 | 68% | +1.9% | 0.60 |
| 6 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.10 | 63% | +6.3% | 1.55 |
| 7 | -0.51·[Wikipedia attention 7d change when Volume surprise > 0] +0.47·[Lag gap vs BTC 4h] -20.84·[(10y yield 5d change - Wikipedia crypto attention)] +1.13·[Weekday cos when Implied minus realised vol > 0] | 1.36 | 68% | +2.1% | 0.60 |
| 8 | +1.27·[max(XS rank 1d return, Kurtosis 7d)] -0.14·[MACD hist] -35.46·[(10y yield 5d change - Wikipedia crypto attention)] +0.21·[min(Fear & Greed level, MACD hist)] | 1.36 | 71% | +2.4% | 0.68 |
| 9 | +0.81·[max(News: Adoption & partnerships, DeFi TVL 7d change)] -27.11·[(10y yield 5d change - Wikipedia crypto attention)] -1.07·[Volatility of volatility × Return 4h] | 1.30 | 71% | +2.6% | 0.77 |
| 10 | +0.50·[(Elliott phase sin - Weekday sin)] +1.28·[min(Wikipedia attention 7d change, Distance from 7d mean)] -34.51·[(10y yield 5d change - VIX 5d change)] -0.59·[min(Wikipedia crypto attention, Regression projection 3d->1d)] | 1.31 | 68% | -3.4% | -0.61 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -6.1% return, Sharpe -4.82, max drawdown 7.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +15.41·Funding carry -10.77·Trend-following +6.17·Moving-average trend +3.10·Mean reversion +2.21·DCA (buy the dip) | Alts 4h | 0.82 | 66% | -2.7% | -2.36 |
| 2 | +12.71·Funding carry -10.65·Trend-following +3.29·Moving-average trend -1.80·Cascade fade -1.52·Grid | Past best | 0.52 | 58% | -6.4% | -5.61 |
| 3 | +15.15·Funding carry -10.51·Trend-following +9.09·Moving-average trend +3.79·Grid +2.68·Mean reversion | Past best | 0.51 | 53% | -1.3% | -1.29 |
| 4 | +11.53·Funding carry -11.05·Trend-following +4.37·Moving-average trend -2.17·Cascade fade -1.81·Grid | Past best | 0.40 | 53% | -11.8% | -4.72 |
| 5 | +11.51·Funding carry -10.35·Trend-following +6.69·Moving-average trend +1.90·Mean reversion +1.39·Pairs / relative value | Past best | 0.64 | 47% | -8.3% | -5.95 |
| 6 | +11.66·Funding carry -9.01·Trend-following +6.38·Moving-average trend +2.40·DCA (buy the dip) +1.33·Mean reversion | Past best | 0.67 | 50% | -7.0% | -5.88 |
| 7 | +49.89·Funding carry +4.46·Moving-average trend +4.17·Mean reversion -1.83·Momentum rotation +0.73·Breakout | Past best | 0.58 | 68% | +3.6% | 2.80 |
| 8 | +49.81·Funding carry -9.93·Trend-following +7.39·Moving-average trend +2.87·Mean reversion -2.36·Cascade fade | Core 1h triplet | 0.64 | 66% | +2.3% | 2.33 |
| 9 | +13.92·Funding carry -10.39·Trend-following +7.38·Moving-average trend -2.96·Cascade fade +2.54·DCA (buy the dip) | Past best | 0.40 | 53% | -8.5% | -5.13 |
| 10 | -1.84·Trend-following +0.89·Cascade fade -0.79·Momentum rotation -0.54·Mean reversion +0.37·Moving-average trend | Alts 1h | 0.21 | 55% | -14.3% | -4.25 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -6.0% | -4.7% | -6.6% | -5.1% |
| Core 1h twin (all 1h) | +0.7% | +1.8% | +2.4% | -0.3% |
| Core 1h triplet (all 1h) | -2.5% | -1.0% | -4.9% | -2.1% |
| Bot styles (all 1h) | -6.6% | -4.4% | -9.2% | -5.7% |
| 4h swing (all 4h) | +1.1% | +3.4% | -1.3% | +2.6% |
| 4h swing twin (all 4h) | -18.0% | -18.4% | -19.3% | -18.2% |
| Majors 1h (majors 1h) | -2.3% | -0.8% | -0.3% | -3.3% |
| Majors 4h (majors 4h) | -11.6% | -11.1% | -11.8% | -11.8% |
| Alts 1h (alts 1h) | -14.1% | -12.5% | -14.7% | -13.6% |
| Alts 4h (alts 4h) | -5.4% | -4.4% | -4.9% | -5.5% |
| Recent year 1h (all 1h recent) | -12.8% | -12.0% | -12.4% | -13.0% |
| Recent year 4h (all 4h recent) | -7.2% | -9.0% | -12.6% | -5.3% |
| Recent majors (majors 1h recent) | -4.9% | -3.4% | -6.7% | -4.1% |
| Recent alts (alts 1h recent) | -5.6% | -3.1% | -6.1% | -3.2% |
| No mirror 1h (all 1h) | -3.4% | -2.1% | -2.2% | -3.8% |
| No mirror 4h (all 4h) | -6.7% | -4.0% | -4.3% | -7.9% |

Species teams on the test window: neural -8.4%; formula +2.9%; style -6.1%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| Headline volume 24h | high | 38 | +0.94% | 1.28x |
| News tone shift (24h vs 7d) | low | 14 | -0.92% | 1.68x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| News: Adoption & partnerships | high | 63 | +0.49% | 1.09x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| News: Lawsuits & fraud | high | 67 | +0.37% | 1.02x |
| News: ETF & institutional | high | 68 | +0.35% | 0.96x |
| Hacker News crypto attention | high | 23 | -0.34% | 1.24x |
| News tone shift (24h vs 7d) | high | 24 | +0.32% | 0.83x |
| News: Fed & macro | high | 80 | +0.20% | 1.02x |
| News: Hacks & exploits | high | 58 | +0.19% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1832 |
| val drawdown | big losses in practice | 816 |
| exposure | barely trading | 360 |
| months won | one lucky month carrying the rest | 1975 |
| up and down markets | only winning in one market direction | 746 |
| deflated Sharpe | best-of-many-tries luck | 3174 |
| enough trades | too few bets to judge | 29 |
| t-stat | returns not clearly above zero | 2928 |
| both coin groups | edge on only a few coins | 714 |
| early and late | edge in only one stretch of time | 2116 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3179 |
| beats null | scores luck alone reaches on scrambled history | 2947 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.81 (Sharpe 0.36); Core 1h triplet reached val score -1.92 (Sharpe 0.44); 4h swing twin reached val score -1.21 (Sharpe 0.12); Majors 1h reached val score -1.59 (Sharpe 0.76). **The bar for real genomes: val score above -1.21.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.69 | 2.03 | 0.95 |
| formula | 3.39 | 0.26 | 0.04 |
| style | 1.45 | -0.14 | 0.33 |

## What works with what (ledger after 15 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+536.08); Halving cycle sin + S&P 500 5d return (+452.86); Fear & Greed 7d change + S&P 500 5d return (+352.21); S&P 500 5d return + Volatility of volatility (+243.73); Market dispersion + S&P 500 5d return (+237.77); Nasdaq 5d return + S&P 500 5d return (+232.64).

Did not work: 10y yield 5d change + S&P 500 5d return (-854.61); Skewness 7d + US dollar 5d change (-711.56); 10y yield 5d change + VIX 5d change (-573.30); 10y yield 5d change + Wikipedia crypto attention (-540.64); Nasdaq 5d return + US dollar 5d change (-522.06); 10y yield 5d change + Moon phase sin (placebo) (-465.13).

**Placebo check:** moon-phase inputs rank 14 and 15 of 93 (attention 0.95 / 0.88). A high rank would mean genomes are fitting noise.

Least used: Elliott phase sin, OBV trend, Relative strength 1d, Regression projection 3d->1d, ADX trend strength, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1090 | 12.05 | -1.02 |
| 1 | 1090 | 5.83 | -3.33 |
| 2 | 1070 | 11.25 | 0.25 |
| 3 | 1790 | -1.64 | -1.65 |
| 4 | 1080 | 8.08 | -0.50 |
| 5 | 2660 | -0.90 | -1.67 |
| 6 | 1690 | -0.18 | -1.67 |
| 7 | 1150 | -1.91 | -1.72 |
| 8 | 1150 | 12.94 | -2.12 |
| 9 | 940 | 7.00 | -0.81 |
| 10 | 2360 | 1.24 | -1.43 |
| 11 | 3830 | -0.22 | -1.70 |
| 12 | 1410 | 12.94 | -1.15 |
| 13 | 1440 | -2.90 | -1.92 |
| 14 | 1290 | 8.43 | -0.65 |
| 15 | 4010 | 0.91 | -1.67 |
| 16 | 3950 | 0.98 | -1.68 |
| 17 | 3970 | 0.46 | -1.68 |
| 18 | 7100 | 0.19 | -1.23 |
| 19 | 1280 | 6.83 | -0.94 |
| 20 | 980 | 12.11 | -1.03 |
| 21 | 990 | 10.56 | -3.40 |
| 22 | 970 | 11.79 | -0.54 |
| 23 | 1470 | 0.80 | -1.59 |
| 24 | 990 | 4.74 | -0.60 |
| 25 | 3710 | 0.57 | -1.60 |
| 26 | 2400 | 0.41 | -1.56 |
| 27 | 1430 | 0.85 | -1.70 |
| 28 | 1420 | 8.36 | -1.43 |
| 29 | 1370 | 5.97 | -1.28 |
| 30 | 1620 | 11.53 | -1.61 |
| 31 | 1650 | 8.19 | -3.32 |
| 32 | 1630 | 5.66 | -2.01 |
| 33 | 2310 | -1.33 | -2.11 |
| 34 | 2250 | 7.31 | -0.76 |
| 35 | 7200 | 2.19 | -1.59 |
| 36 | 4160 | 1.17 | -1.47 |
| 37 | 2520 | -2.90 | -1.59 |
| 38 | 2520 | 12.20 | -1.63 |
| 39 | 3270 | 9.52 | -0.72 |
| 40 | 1420 | 12.42 | -1.36 |
| 41 | 1430 | 6.47 | -3.63 |
| 42 | 1400 | 12.72 | -0.96 |
| 43 | 2270 | 1.42 | -1.64 |
| 44 | 1800 | 8.92 | -1.17 |
| 45 | 3490 | -0.36 | -1.61 |
| 46 | 850 | 0.89 | -1.07 |
| 47 | 770 | -2.90 | -1.81 |
| 48 | 770 | 12.14 | -1.06 |
| 49 | 550 | 9.65 | -0.36 |
| 50 | 1230 | 22.74 | -1.55 |
| 51 | 1220 | 20.92 | -4.03 |
| 52 | 850 | 16.74 | -1.04 |
| 53 | 1080 | 2.68 | -1.74 |
| 54 | 820 | 16.03 | -0.34 |
| 55 | 2500 | 0.61 | -1.63 |
| 56 | 1260 | 5.60 | -1.20 |
| 57 | 1020 | 11.02 | -2.23 |
| 58 | 1010 | 10.39 | -2.62 |
| 59 | 840 | 14.82 | -2.49 |
| 60 | 2390 | 6.59 | -1.46 |
| 61 | 4250 | 2.56 | -1.57 |
| 62 | 1730 | 12.56 | -0.50 |
| 63 | 2400 | 22.09 | -4.35 |
| 64 | 1930 | 15.12 | -1.50 |
| 65 | 2800 | 3.40 | -1.68 |
| 66 | 4550 | 5.24 | -1.43 |
| 67 | 1760 | 8.84 | -2.65 |
| 68 | 2420 | 22.62 | -2.02 |
| 69 | 1810 | 17.04 | -1.44 |
| 70 | 590 | 11.44 | -1.41 |
| 71 | 600 | 5.27 | -3.15 |
| 72 | 680 | 1.17 | -1.71 |
| 73 | 2400 | -0.13 | -1.59 |
| 74 | 410 | 5.67 | -1.37 |
| 75 | 600 | 0.78 | -1.69 |
| 76 | 600 | 13.09 | -0.79 |
| 77 | 690 | 1.25 | -1.41 |
| 78 | 2880 | 2.41 | -0.85 |
| 79 | 420 | 5.28 | -0.39 |
