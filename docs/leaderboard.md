# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.76.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.2% | 1.87 | 3.7% |
| Buy & hold, all 20 equal weight | -41.0% | -4.15 | 50.7% |
| Buy & hold, BTC | -43.8% | -5.00 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Recent alts 66 (formula) | formula | 1.87 | 1.97 | 1.77 | 0.90 | 13.6% | +24.0% | 4.86 | 8.1% | 82% | -0.16 | 40% |
| 2 | Core 1h triplet 14 (crossbred) | neural | 2.43 | 2.66 | 2.20 | 0.06 | 12.8% | -0.5% | -0.05 | 11.5% | 87% | 0.08 | 45% |
| 3 | Majors 4h 39 (crossbred) | neural | 2.05 | 2.23 | 1.88 | 0.02 | 13.4% | +10.2% | 2.66 | 6.3% | 84% | -0.18 | 47% |
| 4 | past best | neural | 1.89 | 1.97 | 1.82 | 0.01 | 13.6% | -8.5% | -1.93 | 15.8% | 74% | 0.30 | 47% |
| 5 | Core 1h 4 (crossbred) | neural | 1.85 | 1.85 | 1.85 | 0.00 | 11.2% | -3.8% | -1.00 | 7.1% | 76% | 0.13 | 48% |
| 6 | past best | neural | 2.04 | 1.78 | 2.31 | 0.00 | 13.2% | +11.2% | 2.69 | 6.6% | 82% | -0.01 | 46% |
| 7 | Alts 1h 44 (crossbred) | neural | 2.04 | 2.02 | 2.06 | 0.01 | 12.4% | -7.9% | -2.30 | 14.9% | 84% | 0.11 | 51% |
| 8 | Majors 1h 34 (crossbred) | neural | 2.24 | 2.63 | 1.86 | 0.05 | 11.5% | -12.5% | -3.58 | 17.5% | 82% | 0.27 | 45% |
| 9 | 4h swing twin 29 (crossbred) | neural | 1.87 | 1.71 | 2.04 | 0.00 | 11.3% | +7.5% | 2.53 | 5.8% | 74% | 0.01 | 46% |
| 10 | past best | neural | 2.51 | 2.24 | 2.78 | 0.02 | 10.6% | -8.7% | -2.14 | 16.3% | 84% | 0.29 | 44% |
| 11 | Alts 1h 44 (crossbred) | neural | 1.92 | 1.99 | 1.84 | 0.01 | 10.6% | -5.3% | -1.69 | 10.6% | 87% | 0.16 | 46% |
| 12 | past best | neural | 2.00 | 2.38 | 1.61 | 0.03 | 9.1% | +0.3% | 0.19 | 7.8% | 82% | 0.10 | 35% |
| 13 | Majors 1h 34 (crossbred) | neural | 2.22 | 2.59 | 1.84 | 0.05 | 11.9% | -0.1% | 0.08 | 9.6% | 84% | -0.06 | 46% |
| 14 | past best | neural | 1.61 | 1.66 | 1.56 | 0.00 | 11.6% | -7.6% | -2.48 | 13.8% | 79% | 0.18 | 45% |
| 15 | Majors 1h 34 (crossbred) | neural | 1.88 | 1.91 | 1.86 | 0.01 | 13.9% | -3.4% | -0.79 | 11.9% | 79% | -0.04 | 46% |

Across all 1939 hall-of-fame genomes: median test Sharpe -1.99, 33% positive. Correlation between validation score and test Sharpe: -0.13 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| MACD hist | 1.00 |
| Skewness 7d | 1.00 |
| Fibonacci level gap | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Distance from 7d mean | 1.00 |
| Open interest 1d change | 1.00 |
| Trend 30d (vol-scaled) | 0.98 |
| VIX level | 0.96 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.4% return, Sharpe 2.74, max drawdown 5.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.87 | 82% | +24.0% | 4.86 |
| 2 | -1.23·[max(Weekday cos, S&P 500 5d return)] +2.95·[min(News: ETF & institutional, Fibonacci level gap)] -29.15·[(10y yield 5d change - Weekday sin)] +0.79·[Coin news mentions 7d × Relative strength 7d] | 1.15 | 66% | -0.3% | 0.07 |
| 3 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.52 | 71% | +13.1% | 3.50 |
| 4 | +1.99·[min(Wikipedia attention 7d change, OBV trend)] +4.46·[Regression slope 14d] -32.49·[(10y yield 5d change - Weekday sin)] +2.22·[Nasdaq 5d return when Long/short account ratio > 0] | 1.05 | 68% | +4.8% | 1.44 |
| 5 | -0.65·[min(Regression slope 14d, BTC 1d move)] -0.09·[max(Return 1d, Regression slope 3d)] -41.47·[(10y yield 5d change - Wikipedia crypto attention)] -2.25·[(Fear & Greed level - Moon phase sin (placebo))] | 1.42 | 71% | +0.5% | 0.24 |
| 6 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.11 | 58% | +5.7% | 1.42 |
| 7 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.13 | 61% | -7.6% | -1.74 |
| 8 | -11.39·[(10y yield 5d change - Wikipedia crypto attention)] +1.16·[min(Volatility of volatility, Fear & Greed level)] -0.62·[Autocorrelation 3d] +3.75·[max(News tone shift (24h vs 7d), Elliott phase cos)] | 1.11 | 68% | +0.3% | 0.20 |
| 9 | +0.82·[min(VIX level, Regression slope 14d)] +1.04·[min(News: Adoption & partnerships, Regression slope 3d)] -20.05·[(10y yield 5d change - Wikipedia crypto attention)] +1.71·[max(Variance ratio (Hurst proxy), DeFi TVL 7d change)] | 1.35 | 68% | +2.4% | 0.74 |
| 10 | -0.89·[min(News: Fed & macro, Kurtosis 7d)] +0.81·[S&P 500 20d return when Volatility of volatility > 0] -17.87·[(10y yield 5d change - Wikipedia crypto attention)] | 1.50 | 71% | +2.4% | 0.83 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -7.4% return, Sharpe -5.27, max drawdown 8.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +21.85·Funding carry -11.37·Trend-following +7.64·Moving-average trend +3.53·Mean reversion +2.36·Momentum rotation | Bot styles | 0.85 | 53% | +0.4% | 0.40 |
| 2 | -12.17·Funding carry -6.64·Trend-following +3.13·Moving-average trend +2.05·Pairs / relative value +1.84·Mean reversion | Past best | 0.55 | 55% | -11.8% | -5.63 |
| 3 | -13.58·Funding carry -5.08·Trend-following +3.43·Moving-average trend +2.83·Mean reversion +1.42·Pairs / relative value | Past best | 0.62 | 50% | -11.6% | -5.59 |
| 4 | -9.70·Funding carry -4.72·Trend-following +3.91·Moving-average trend +2.20·Mean reversion +1.63·Pairs / relative value | Past best | 0.51 | 50% | -10.9% | -5.75 |
| 5 | +15.41·Funding carry -10.77·Trend-following +6.17·Moving-average trend +3.10·Mean reversion +2.21·DCA (buy the dip) | Past best | 0.72 | 58% | -2.9% | -2.55 |
| 6 | -11.87·Funding carry -6.11·Trend-following +4.59·Moving-average trend +2.96·Pairs / relative value +2.78·Mean reversion | Past best | 0.35 | 45% | -11.1% | -5.69 |
| 7 | +12.71·Funding carry -10.65·Trend-following +3.29·Moving-average trend -1.80·Cascade fade -1.52·Grid | Past best | 0.46 | 53% | -6.5% | -5.66 |
| 8 | +11.53·Funding carry -11.05·Trend-following +4.37·Moving-average trend -2.17·Cascade fade -1.81·Grid | Past best | 0.41 | 47% | -12.2% | -4.89 |
| 9 | -13.55·Funding carry -5.89·Trend-following +5.40·Moving-average trend +3.29·Mean reversion +1.47·Pairs / relative value | Past best | 0.41 | 47% | -10.4% | -6.53 |
| 10 | -12.31·Funding carry -4.68·Trend-following +2.58·Mean reversion +2.31·Moving-average trend -1.10·RSI reversion | Past best | 0.58 | 50% | -10.7% | -5.92 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -6.3% | -5.3% | -8.9% | -5.9% |
| Core 1h twin (all 1h) | +2.9% | +3.3% | -0.4% | +4.0% |
| Core 1h triplet (all 1h) | +1.2% | +0.7% | +2.6% | +0.9% |
| Bot styles (all 1h) | -4.8% | -4.3% | -9.5% | -2.1% |
| 4h swing (all 4h) | -3.8% | -3.0% | -5.5% | -2.8% |
| 4h swing twin (all 4h) | +3.9% | +3.6% | +7.8% | +1.8% |
| Majors 1h (majors 1h) | -5.3% | -4.5% | -5.3% | -6.1% |
| Majors 4h (majors 4h) | -5.0% | -5.2% | -6.0% | -4.9% |
| Alts 1h (alts 1h) | -7.8% | -8.3% | -6.4% | -8.2% |
| Alts 4h (alts 4h) | -7.8% | -7.1% | -9.3% | -7.0% |
| Recent year 1h (all 1h recent) | -11.9% | -9.5% | -15.6% | -9.3% |
| Recent year 4h (all 4h recent) | -16.6% | -16.7% | -19.2% | -16.0% |
| Recent majors (majors 1h recent) | -2.5% | -1.9% | -9.1% | -0.5% |
| Recent alts (alts 1h recent) | +0.5% | +0.2% | -1.8% | +1.0% |
| No mirror 1h (all 1h) | -4.5% | -4.8% | -11.6% | -2.9% |
| No mirror 4h (all 4h) | -1.4% | +0.4% | +0.1% | -2.0% |

Species teams on the test window: neural +1.9%; formula +8.4%; style -7.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| Headline volume 24h | high | 55 | +0.69% | 1.25x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| News: Lawsuits & fraud | high | 100 | +0.36% | 0.98x |
| News: Adoption & partnerships | high | 98 | +0.35% | 0.98x |
| Hacker News crypto attention | high | 23 | -0.34% | 1.24x |
| News: ETF & institutional | high | 109 | +0.25% | 0.95x |
| News: Fed & macro | high | 121 | +0.21% | 1.00x |
| News: Hacks & exploits | high | 90 | +0.17% | 0.97x |
| News tone shift (24h vs 7d) | low | 19 | -0.16% | 1.48x |
| News: Regulation | high | 103 | +0.16% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1603 |
| val drawdown | big losses in practice | 650 |
| exposure | barely trading | 439 |
| months won | one lucky month carrying the rest | 1705 |
| up and down markets | only winning in one market direction | 706 |
| deflated Sharpe | best-of-many-tries luck | 3172 |
| enough trades | too few bets to judge | 52 |
| t-stat | returns not clearly above zero | 2571 |
| both coin groups | edge on only a few coins | 658 |
| early and late | edge in only one stretch of time | 1835 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3177 |
| beats null | scores luck alone reaches on scrambled history | 2446 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.42 (Sharpe 0.17); Core 1h triplet reached val score -2.86 (Sharpe 0.40); 4h swing twin reached val score -2.40 (Sharpe -0.09); Majors 1h reached val score -1.26 (Sharpe 0.81). **The bar for real genomes: val score above -1.26.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.00 | 2.60 | 1.50 |
| formula | 2.95 | -0.11 | 1.93 |
| style | 1.37 | -0.49 | 0.85 |

## What works with what (ledger after 19 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+265.97); Fear & Greed 7d change + S&P 500 5d return (+179.61); Halving cycle sin + S&P 500 5d return (+176.42); Market dispersion + S&P 500 5d return (+122.78); Nasdaq 5d return + S&P 500 5d return (+107.24); Nasdaq 5d return + Wikipedia crypto attention (+93.57).

Did not work: 10y yield 5d change + VIX 5d change (-1794.40); Nasdaq 5d return + US dollar 5d change (-1682.56); 10y yield 5d change + Wikipedia crypto attention (-1589.74); 10y yield 5d change + US dollar 5d change (-1461.11); S&P 500 5d return + US dollar 5d change (-1010.85); 10y yield 5d change + Moon phase sin (placebo) (-972.62).

**Placebo check:** moon-phase inputs rank 11 and 22 of 93 (attention 1.00 / 0.38). A high rank would mean genomes are fitting noise.

Least used: Return 4h, Wikipedia attention 7d change, Relative strength 1d, Regression projection 3d->1d, ADX trend strength, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 980 | 12.20 | -1.02 |
| 1 | 970 | 5.65 | -2.99 |
| 2 | 970 | 11.70 | -0.17 |
| 3 | 1450 | 0.22 | -1.72 |
| 4 | 940 | 8.78 | 0.52 |
| 5 | 2710 | 2.76 | -1.77 |
| 6 | 1690 | -2.42 | -1.62 |
| 7 | 1150 | -2.90 | -1.81 |
| 8 | 1130 | 11.31 | -0.51 |
| 9 | 930 | 8.16 | 0.12 |
| 10 | 1630 | 1.05 | -1.75 |
| 11 | 3180 | 1.50 | -1.68 |
| 12 | 1150 | 11.50 | -0.90 |
| 13 | 1310 | -2.90 | -2.86 |
| 14 | 1020 | 8.57 | 0.71 |
| 15 | 3860 | 1.87 | -1.74 |
| 16 | 3880 | 0.13 | -0.99 |
| 17 | 3830 | 1.27 | -2.12 |
| 18 | 7140 | 3.36 | -1.55 |
| 19 | 1240 | 7.43 | 0.08 |
| 20 | 1220 | 10.06 | -0.33 |
| 21 | 1220 | 8.39 | -3.39 |
| 22 | 1210 | 11.63 | 0.07 |
| 23 | 2010 | -2.59 | -1.70 |
| 24 | 1360 | 7.48 | 0.12 |
| 25 | 3560 | 1.64 | -1.72 |
| 26 | 2400 | 4.10 | -1.19 |
| 27 | 1450 | -2.90 | -1.75 |
| 28 | 1460 | 5.99 | -2.56 |
| 29 | 1370 | 8.26 | 0.62 |
| 30 | 2010 | 13.48 | -1.48 |
| 31 | 2030 | 7.92 | -3.36 |
| 32 | 2020 | 6.75 | -1.03 |
| 33 | 3280 | 1.58 | -1.65 |
| 34 | 3180 | 7.44 | 0.29 |
| 35 | 6890 | 1.69 | -1.79 |
| 36 | 3480 | 2.14 | -1.33 |
| 37 | 2200 | -0.36 | -1.88 |
| 38 | 2070 | 12.51 | -1.43 |
| 39 | 2560 | 9.66 | 0.15 |
| 40 | 1150 | 11.70 | -0.98 |
| 41 | 1150 | 6.09 | -3.57 |
| 42 | 1140 | 12.21 | -0.08 |
| 43 | 1700 | 0.41 | -1.86 |
| 44 | 1240 | 9.61 | 0.39 |
| 45 | 3560 | -0.68 | -1.77 |
| 46 | 840 | 1.11 | -1.78 |
| 47 | 740 | -2.90 | -1.88 |
| 48 | 740 | 12.81 | -1.33 |
| 49 | 540 | 9.58 | 0.38 |
| 50 | 1420 | 17.48 | -0.71 |
| 51 | 1700 | 21.05 | -3.84 |
| 52 | 1170 | 15.38 | -0.22 |
| 53 | 1970 | 5.37 | -1.77 |
| 54 | 1290 | 15.22 | -0.20 |
| 55 | 2740 | 0.64 | -1.70 |
| 56 | 660 | 3.05 | -1.34 |
| 57 | 600 | 4.87 | -1.88 |
| 58 | 600 | 11.25 | -2.28 |
| 59 | 410 | 12.95 | -0.30 |
| 60 | 2910 | 6.31 | -1.60 |
| 61 | 5040 | 0.69 | -1.71 |
| 62 | 2030 | 15.43 | -0.57 |
| 63 | 2350 | 15.47 | -3.69 |
| 64 | 2310 | 14.25 | -1.21 |
| 65 | 840 | 3.05 | -1.52 |
| 66 | 3360 | 2.66 | 0.73 |
| 67 | 740 | 2.60 | -2.84 |
| 68 | 880 | 17.37 | -0.68 |
| 69 | 540 | 13.05 | -0.40 |
| 70 | 870 | 13.24 | -1.33 |
| 71 | 1050 | 10.35 | -3.15 |
| 72 | 1300 | -0.87 | -1.39 |
| 73 | 2320 | -0.07 | -1.60 |
| 74 | 760 | 8.89 | 0.16 |
| 75 | 1340 | 2.07 | -1.80 |
| 76 | 1320 | 14.64 | -0.77 |
| 77 | 1640 | 0.86 | -1.82 |
| 78 | 3770 | 1.61 | -1.01 |
| 79 | 1070 | 8.36 | 0.03 |
