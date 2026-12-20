# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.64.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -9.5% | -2.84 | 14.1% |
| Buy & hold, all 20 equal weight | -41.0% | -4.14 | 50.7% |
| Buy & hold, BTC | -43.3% | -4.93 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Core 1h 2 (chop) | neural | 1.98 | 1.85 | 2.11 | 0.05 | 9.3% | -6.5% | -2.09 | 11.2% | 82% | 0.22 | 38% |
| 2 | past best | neural | 1.98 | 1.90 | 2.06 | 0.06 | 10.8% | -12.2% | -3.40 | 17.0% | 76% | 0.29 | 40% |
| 3 | No mirror 4h 76 (chop) | neural | 2.03 | 2.10 | 1.96 | 0.09 | 9.4% | -9.3% | -2.63 | 14.5% | 79% | 0.28 | 40% |
| 4 | past best | neural | 1.90 | 2.03 | 1.77 | 0.08 | 7.9% | -13.1% | -3.65 | 17.3% | 76% | 0.27 | 38% |
| 5 | past best | neural | 1.84 | 1.96 | 1.72 | 0.06 | 12.0% | -6.5% | -1.86 | 13.0% | 79% | 0.23 | 40% |
| 6 | past best | neural | 2.07 | 1.58 | 2.55 | 0.02 | 8.7% | -10.8% | -3.26 | 14.7% | 74% | 0.25 | 37% |
| 7 | Bot styles 19 (crossbred) | neural | 1.67 | 1.76 | 1.59 | 0.04 | 13.9% | -4.1% | -0.86 | 12.6% | 71% | 0.22 | 49% |
| 8 | past best | neural | 1.66 | 1.75 | 1.57 | 0.04 | 10.0% | -7.5% | -1.77 | 14.8% | 63% | 0.28 | 44% |
| 9 | 4h swing 22 (chop) | neural | 1.74 | 1.69 | 1.80 | 0.03 | 9.0% | +1.3% | 0.47 | 11.5% | 79% | 0.22 | 42% |
| 10 | past best | neural | 1.97 | 1.92 | 2.02 | 0.06 | 10.7% | -12.6% | -4.44 | 16.3% | 74% | 0.23 | 32% |
| 11 | Core 1h 2 (chop) | neural | 1.83 | 1.89 | 1.77 | 0.06 | 13.9% | -13.8% | -3.94 | 17.9% | 76% | 0.28 | 40% |
| 12 | past best | neural | 1.96 | 2.29 | 1.64 | 0.13 | 12.5% | -19.7% | -5.52 | 20.2% | 74% | 0.28 | 34% |
| 13 | past best | neural | 1.89 | 2.26 | 1.51 | 0.13 | 9.3% | -8.3% | -2.96 | 12.2% | 79% | 0.22 | 32% |
| 14 | Core 1h 2 (chop) | neural | 1.92 | 1.93 | 1.92 | 0.06 | 11.9% | -13.4% | -3.35 | 19.8% | 74% | 0.32 | 43% |
| 15 | 4h swing 22 (chop) | neural | 1.90 | 1.77 | 2.04 | 0.04 | 10.3% | -5.6% | -1.18 | 12.1% | 79% | 0.30 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe -2.70, 27% positive. Correlation between validation score and test Sharpe: -0.26 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Skewness 7d | 1.00 |
| Ichimoku cloud distance | 1.00 |
| 10y yield 5d change | 1.00 |
| MACD hist | 1.00 |
| Distance from 7d mean | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Regression slope 3d | 1.00 |
| VIX level | 1.00 |
| Trend 30d (vol-scaled) | 0.92 |
| Fibonacci level gap | 0.91 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.7% return, Sharpe 1.58, max drawdown 6.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.46 | 71% | +12.5% | 3.37 |
| 2 | -11.39·[(10y yield 5d change - Wikipedia crypto attention)] +1.16·[min(Volatility of volatility, Fear & Greed level)] -0.62·[Autocorrelation 3d] +3.75·[max(News tone shift (24h vs 7d), Elliott phase cos)] | 1.13 | 66% | -0.2% | 0.06 |
| 3 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.10 | 63% | +5.8% | 1.44 |
| 4 | -11.26·[Wikipedia attention 7d change] +0.30·[DeFi TVL 7d change] -14.66·[(10y yield 5d change - Moon phase sin (placebo))] | 1.19 | 61% | +1.8% | 0.52 |
| 5 | -0.89·[min(News: Fed & macro, Kurtosis 7d)] +0.81·[S&P 500 20d return when Volatility of volatility > 0] -17.87·[(10y yield 5d change - Wikipedia crypto attention)] | 1.45 | 74% | +2.0% | 0.69 |
| 6 | +0.82·[min(VIX level, Regression slope 14d)] +1.04·[min(News: Adoption & partnerships, Regression slope 3d)] -20.05·[(10y yield 5d change - Wikipedia crypto attention)] +1.71·[max(Variance ratio (Hurst proxy), DeFi TVL 7d change)] | 1.28 | 68% | +2.0% | 0.62 |
| 7 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.16 | 66% | -1.9% | -0.43 |
| 8 | -0.51·[Wikipedia attention 7d change when Volume surprise > 0] +0.47·[Lag gap vs BTC 4h] -20.84·[(10y yield 5d change - Wikipedia crypto attention)] +1.13·[Weekday cos when Implied minus realised vol > 0] | 1.33 | 68% | +2.2% | 0.63 |
| 9 | +1.27·[max(XS rank 1d return, Kurtosis 7d)] -0.14·[MACD hist] -35.46·[(10y yield 5d change - Wikipedia crypto attention)] +0.21·[min(Fear & Greed level, MACD hist)] | 1.32 | 71% | +2.4% | 0.68 |
| 10 | +0.81·[max(News: Adoption & partnerships, DeFi TVL 7d change)] -27.11·[(10y yield 5d change - Wikipedia crypto attention)] -1.07·[Volatility of volatility × Return 4h] | 1.23 | 74% | +2.7% | 0.77 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -6.1% return, Sharpe -4.84, max drawdown 7.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +15.15·Funding carry -10.51·Trend-following +9.09·Moving-average trend +3.79·Grid +2.68·Mean reversion | Past best | 0.47 | 53% | -1.1% | -1.13 |
| 2 | +15.41·Funding carry -10.77·Trend-following +6.17·Moving-average trend +3.10·Mean reversion +2.21·DCA (buy the dip) | Past best | 0.77 | 66% | -2.5% | -2.23 |
| 3 | +11.51·Funding carry -10.35·Trend-following +6.69·Moving-average trend +1.90·Mean reversion +1.39·Pairs / relative value | Past best | 0.62 | 53% | -8.3% | -6.01 |
| 4 | +12.71·Funding carry -10.65·Trend-following +3.29·Moving-average trend -1.80·Cascade fade -1.52·Grid | Past best | 0.51 | 58% | -6.2% | -5.49 |
| 5 | -11.07·Trend-following +6.93·Moving-average trend -2.19·Funding carry +1.79·Mean reversion +0.92·DCA (buy the dip) | Recent year 4h | 0.21 | 45% | -12.3% | -4.36 |
| 6 | +49.89·Funding carry +4.46·Moving-average trend +4.17·Mean reversion -1.83·Momentum rotation +0.73·Breakout | Past best | 0.68 | 68% | +3.9% | 3.12 |
| 7 | +11.53·Funding carry -11.05·Trend-following +4.37·Moving-average trend -2.17·Cascade fade -1.81·Grid | Past best | 0.39 | 50% | -11.9% | -4.76 |
| 8 | +11.66·Funding carry -9.01·Trend-following +6.38·Moving-average trend +2.40·DCA (buy the dip) +1.33·Mean reversion | Past best | 0.67 | 50% | -7.0% | -5.86 |
| 9 | -10.80·Trend-following +9.70·Funding carry +4.06·Moving-average trend -3.99·Cascade fade +2.30·Momentum rotation | Past best | 0.37 | 61% | -10.3% | -5.88 |
| 10 | +49.81·Funding carry -9.93·Trend-following +7.39·Moving-average trend +2.87·Mean reversion -2.36·Cascade fade | Past best | 0.63 | 68% | +2.4% | 2.48 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -11.3% | -11.4% | -13.5% | -10.9% |
| Core 1h twin (all 1h) | -1.1% | -0.9% | -5.6% | +0.6% |
| Core 1h triplet (all 1h) | -0.9% | -0.1% | +1.8% | -3.9% |
| Bot styles (all 1h) | -8.7% | -8.7% | -11.5% | -7.3% |
| 4h swing (all 4h) | -4.9% | -3.8% | -7.3% | -4.1% |
| 4h swing twin (all 4h) | -9.6% | -6.3% | -7.6% | -9.6% |
| Majors 1h (majors 1h) | -5.8% | -5.7% | -6.7% | -5.6% |
| Majors 4h (majors 4h) | -9.0% | -8.1% | -6.8% | -10.2% |
| Alts 1h (alts 1h) | -7.9% | -6.5% | -12.9% | -6.1% |
| Alts 4h (alts 4h) | -10.9% | -13.4% | -17.0% | -9.8% |
| Recent year 1h (all 1h recent) | -17.3% | -16.8% | -19.8% | -17.8% |
| Recent year 4h (all 4h recent) | -10.3% | -10.1% | -13.9% | -10.0% |
| Recent majors (majors 1h recent) | -11.6% | -11.5% | -12.5% | -12.5% |
| Recent alts (alts 1h recent) | -17.6% | -14.8% | -17.1% | -16.2% |
| No mirror 1h (all 1h) | -3.9% | -3.7% | -4.3% | -3.3% |
| No mirror 4h (all 4h) | -12.5% | -11.9% | -15.4% | -11.6% |

Species teams on the test window: neural -9.5%; formula +4.7%; style -6.1%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| News tone shift (24h vs 7d) | low | 15 | -0.87% | 1.59x |
| Headline volume 24h | high | 42 | +0.83% | 1.24x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| News: Adoption & partnerships | high | 70 | +0.47% | 1.01x |
| News: Lawsuits & fraud | high | 76 | +0.40% | 1.00x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| Hacker News crypto attention | high | 23 | -0.34% | 1.24x |
| News tone shift (24h vs 7d) | high | 25 | +0.34% | 0.81x |
| News: Hacks & exploits | high | 68 | +0.22% | 0.96x |
| News: Fed & macro | high | 87 | +0.18% | 1.00x |
| News: ETF & institutional | high | 79 | +0.15% | 0.93x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1743 |
| val drawdown | big losses in practice | 763 |
| exposure | barely trading | 444 |
| months won | one lucky month carrying the rest | 1847 |
| up and down markets | only winning in one market direction | 674 |
| deflated Sharpe | best-of-many-tries luck | 3179 |
| enough trades | too few bets to judge | 25 |
| t-stat | returns not clearly above zero | 2778 |
| both coin groups | edge on only a few coins | 664 |
| early and late | edge in only one stretch of time | 2007 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3180 |
| beats null | scores luck alone reaches on scrambled history | 2452 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.89 (Sharpe -0.29); Core 1h triplet reached val score -2.77 (Sharpe 1.08); 4h swing twin reached val score -1.58 (Sharpe 0.25); Majors 1h reached val score -1.86 (Sharpe 0.31). **The bar for real genomes: val score above -1.58.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.55 | 1.37 | 1.97 |
| formula | 3.58 | -0.12 | 1.21 |
| style | 1.78 | -2.67 | 0.76 |

## What works with what (ledger after 16 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+446.25); Halving cycle sin + S&P 500 5d return (+377.34); Fear & Greed 7d change + S&P 500 5d return (+299.38); S&P 500 5d return + Volatility of volatility (+207.17); Market dispersion + S&P 500 5d return (+202.10); Nasdaq 5d return + S&P 500 5d return (+190.37).

Did not work: 10y yield 5d change + US dollar 5d change (-966.17); 10y yield 5d change + S&P 500 5d return (-925.92); 10y yield 5d change + VIX 5d change (-888.57); Nasdaq 5d return + US dollar 5d change (-858.16); 10y yield 5d change + Wikipedia crypto attention (-761.17); 10y yield 5d change + Nasdaq 5d return (-617.76).

**Placebo check:** moon-phase inputs rank 11 and 20 of 93 (attention 1.00 / 0.83). A high rank would mean genomes are fitting noise.

Least used: Regression projection 3d->1d, Wikipedia attention 7d change, OBV trend, Elliott phase sin, ADX trend strength, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1210 | 14.12 | -1.27 |
| 1 | 1190 | 8.73 | -3.41 |
| 2 | 1210 | 11.74 | 0.33 |
| 3 | 1980 | -2.90 | -1.93 |
| 4 | 1320 | 3.65 | -0.47 |
| 5 | 2750 | -0.48 | -1.72 |
| 6 | 1450 | 0.72 | -1.71 |
| 7 | 1140 | -0.63 | -1.82 |
| 8 | 1020 | 12.10 | -2.50 |
| 9 | 960 | 8.39 | -0.75 |
| 10 | 660 | 1.34 | -1.85 |
| 11 | 2450 | -0.00 | -1.72 |
| 12 | 590 | 11.56 | -0.91 |
| 13 | 590 | -2.90 | -2.77 |
| 14 | 400 | 5.12 | -0.47 |
| 15 | 2740 | -1.66 | -1.82 |
| 16 | 2780 | -2.55 | -1.86 |
| 17 | 2750 | 0.04 | -1.86 |
| 18 | 4720 | 2.25 | -1.73 |
| 19 | 920 | 8.07 | -0.01 |
| 20 | 1220 | 12.34 | -1.33 |
| 21 | 1200 | 5.45 | -3.42 |
| 22 | 1230 | 10.27 | -0.03 |
| 23 | 2030 | 1.81 | -1.82 |
| 24 | 1340 | 7.92 | -0.30 |
| 25 | 2940 | 1.04 | -1.66 |
| 26 | 670 | -0.18 | -1.78 |
| 27 | 600 | 0.16 | -1.83 |
| 28 | 600 | 5.06 | -1.63 |
| 29 | 420 | 5.78 | -0.46 |
| 30 | 1630 | 12.15 | -1.61 |
| 31 | 1630 | 8.68 | -3.41 |
| 32 | 1640 | 5.93 | -2.13 |
| 33 | 2410 | 0.19 | -2.12 |
| 34 | 2250 | 7.25 | -0.56 |
| 35 | 6090 | -1.13 | -1.75 |
| 36 | 3500 | 2.47 | -1.90 |
| 37 | 2170 | -2.90 | -1.84 |
| 38 | 2180 | 13.58 | -0.67 |
| 39 | 2800 | 7.49 | -0.78 |
| 40 | 1160 | 12.83 | -0.42 |
| 41 | 1140 | 9.88 | -3.65 |
| 42 | 1150 | 10.76 | -0.36 |
| 43 | 1760 | 0.80 | -1.85 |
| 44 | 1250 | 8.17 | -0.44 |
| 45 | 3740 | 0.56 | -1.72 |
| 46 | 2110 | -0.31 | -1.34 |
| 47 | 1380 | -2.90 | -1.89 |
| 48 | 1390 | 14.73 | -2.14 |
| 49 | 1320 | 6.70 | 0.01 |
| 50 | 1680 | 20.71 | -1.75 |
| 51 | 2000 | 21.73 | -3.77 |
| 52 | 1170 | 17.24 | -0.75 |
| 53 | 1950 | -0.66 | -2.03 |
| 54 | 1270 | 16.49 | -0.77 |
| 55 | 2530 | 1.94 | -1.53 |
| 56 | 1320 | 2.95 | -1.38 |
| 57 | 1060 | 10.03 | -2.29 |
| 58 | 1010 | 10.90 | -2.58 |
| 59 | 870 | 10.17 | -2.60 |
| 60 | 2500 | 6.51 | -1.29 |
| 61 | 4580 | 1.79 | -1.97 |
| 62 | 1700 | 14.51 | -0.84 |
| 63 | 2880 | 25.06 | -3.72 |
| 64 | 1930 | 13.19 | -1.76 |
| 65 | 2040 | 7.97 | -2.07 |
| 66 | 3640 | 3.18 | -1.43 |
| 67 | 1390 | 14.61 | -1.95 |
| 68 | 1930 | 22.29 | -1.72 |
| 69 | 1290 | 18.71 | -0.70 |
| 70 | 1270 | 11.74 | -2.18 |
| 71 | 1270 | 15.17 | -3.73 |
| 72 | 2310 | 1.52 | -1.70 |
| 73 | 3320 | 0.77 | -1.59 |
| 74 | 1090 | 10.35 | -0.98 |
| 75 | 1360 | 4.01 | -1.95 |
| 76 | 1300 | 14.42 | -0.07 |
| 77 | 1750 | 1.21 | -1.71 |
| 78 | 3470 | 2.43 | -1.20 |
| 79 | 1160 | 6.80 | -0.20 |
