# Overnight research leaderboard

History 2025-03-13 to 2026-10-19 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-19 to 2026-12-18** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.02.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -17.0% | -2.92 | 25.0% |
| Buy & hold, all 20 equal weight | -40.7% | -4.07 | 50.7% |
| Buy & hold, BTC | -44.3% | -5.09 | 51.3% |

## Top genomes (ranked by validation, then scored on test)

| Rank | Island | Generation | Val Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Neutrality gene | Avg exposure |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 54 (crossbred) | 20 | 3.90 | 12.5% | -1.2% | 0.08 | 20.8% | 100% | 0.04 | 0.00 | 62% |
| 2 | 58 (chop) | 90 | 3.94 | 9.8% | -14.0% | -2.72 | 20.4% | 100% | 0.11 | 0.00 | 45% |
| 3 | 58 (chop) | 140 | 3.71 | 5.6% | -17.3% | -4.24 | 21.1% | 100% | 0.20 | 0.00 | 39% |
| 4 | 24 (crossbred) | 20 | 4.05 | 16.9% | -16.0% | -1.89 | 20.2% | 100% | 0.31 | 0.00 | 77% |
| 5 | 54 (crossbred) | 20 | 3.67 | 15.6% | +0.2% | 0.28 | 20.5% | 100% | 0.16 | 0.00 | 75% |
| 6 | 69 (crossbred) | 30 | 3.62 | 19.1% | -2.0% | 0.03 | 20.1% | 100% | 0.10 | 0.00 | 77% |
| 7 | 54 (crossbred) | 70 | 3.59 | 8.6% | -22.2% | -4.51 | 23.2% | 100% | 0.36 | 0.00 | 51% |
| 8 | 54 (crossbred) | 20 | 3.31 | 17.8% | +6.2% | 0.91 | 21.7% | 100% | 0.03 | 0.00 | 76% |
| 9 | 49 (crossbred) | 350 | 3.47 | 18.7% | -1.7% | 0.08 | 20.1% | 100% | 0.25 | 0.00 | 76% |
| 10 | 54 (crossbred) | 10 | 4.20 | 18.9% | -7.4% | -0.73 | 20.5% | 100% | 0.21 | 0.00 | 79% |
| 11 | 4 (crossbred) | 120 | 3.88 | 14.3% | -9.1% | -0.91 | 20.3% | 100% | 0.19 | 0.00 | 71% |
| 12 | 54 (crossbred) | 210 | 3.64 | 6.1% | -19.9% | -4.95 | 21.2% | 100% | 0.31 | 0.00 | 38% |
| 13 | 9 (crossbred) | 60 | 3.11 | 15.0% | -12.1% | -1.62 | 21.8% | 100% | 0.17 | 0.00 | 73% |
| 14 | 58 (chop) | 50 | 3.89 | 14.4% | -12.8% | -2.07 | 20.0% | 100% | 0.10 | 0.00 | 59% |
| 15 | 58 (chop) | 100 | 3.51 | 8.9% | -14.1% | -3.19 | 20.4% | 100% | 0.16 | 0.00 | 39% |

Across all 2098 hall-of-fame genomes: median test Sharpe -1.31, 24% positive. Correlation between validation score and test Sharpe: -0.26 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Regression slope 14d | 1.00 |
| 10y yield 5d change | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Regression slope 3d | 1.00 |
| Fibonacci level gap | 1.00 |
| VIX level | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Distance from 7d mean | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Daily pivot distance | 1.00 |
| VIX 5d change | 1.00 |
| Moon phase sin (placebo) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +5.3% return, Sharpe 1.47, max drawdown 8.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.51·[max(Kurtosis 7d, Weekday cos)] -11.64·[S&P 500 5d return] -0.97·[Fear & Greed level when Moon phase cos (placebo) > 0] -0.39·[S&P 500 20d return when Regression slope 3d > 0] | 1.93 | 67% | +8.2% | 1.90 |
| 2 | -0.27·[min(XS rank 30d return, DI+ minus DI-)] -9.18·[(Nasdaq 5d return - VIX level)] -1.35·[(VIX level - OBV trend)] +0.07·[Weekday sin] | 1.55 | 83% | +9.1% | 2.09 |
| 3 | +0.41·[max(Halving cycle sin, Distance from 7d mean)] -12.39·[S&P 500 5d return] -0.53·[Fear & Greed level] -0.78·[Wikipedia attention 7d change] | 1.79 | 67% | +2.5% | 0.80 |
| 4 | +0.19·[(Halving cycle cos - Ichimoku tenkan-kijun)] -9.42·[S&P 500 5d return] +1.55·[Skewness 7d when Relative strength 1d > 0] +0.93·[max(Nasdaq 5d return, Regression slope 3d)] | 1.58 | 67% | +3.7% | 1.10 |
| 5 | -11.28·[S&P 500 5d return] +1.25·[10y yield 5d change when VIX 5d change > 0] +0.73·[VIX level] | 1.88 | 83% | +2.9% | 0.88 |
| 6 | +0.23·[min(S&P 500 20d return, Distance from 1d mean)] -11.41·[S&P 500 5d return] +1.21·[min(Moon phase sin (placebo), VIX level)] +0.80·[Nasdaq 5d return when Elliott phase cos > 0] | 1.67 | 83% | +5.7% | 1.39 |
| 7 | -0.10·[Wikipedia attention 7d change when Return 1d > 0] -11.43·[S&P 500 5d return] +1.27·[Moon phase sin (placebo)] +0.50·[(Moon phase cos (placebo) - Regression slope 14d)] | 1.55 | 83% | +3.8% | 1.10 |
| 8 | -1.19·[max(Moon phase sin (placebo), Daily pivot distance)] -11.60·[S&P 500 5d return] -1.25·[(Correlation to BTC 7d - VIX level)] +0.32·[min(VIX 5d change, Kaufman efficiency)] | 1.51 | 83% | +6.3% | 1.58 |
| 9 | -1.12·[(Volatility of volatility - Daily pivot distance)] -10.59·[S&P 500 5d return] -0.19·[(Moon phase cos (placebo) - Kurtosis 7d)] +0.06·[(Wikipedia attention 7d change - Ichimoku tenkan-kijun)] | 1.79 | 83% | +4.1% | 1.01 |
| 10 | +0.32·[S&P 500 5d return × Return 7d] -11.25·[S&P 500 5d return] +1.16·[VIX level when S&P 500 5d return > 0] +1.00·[Nasdaq 5d return] | 1.68 | 67% | +1.0% | 0.39 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -14.5% | -13.7% | -9.7% | -14.7% |
| Core 1h twin (all 1h) | -10.9% | -11.1% | -8.0% | -10.5% |
| Core 1h triplet (all 1h) | -4.1% | -3.2% | +1.8% | -6.2% |
| Bot styles (all 1h) | -7.2% | -9.2% | -12.7% | -9.8% |
| 4h swing (all 4h) | -17.5% | -17.5% | -10.8% | -18.7% |
| 4h swing twin (all 4h) | -9.9% | -11.2% | -8.1% | -11.1% |
| Majors 1h (majors 1h) | -12.3% | -12.6% | -6.5% | -13.8% |
| Majors 4h (majors 4h) | -6.5% | -7.1% | -9.7% | -6.3% |
| Alts 1h (alts 1h) | -11.5% | -9.4% | -7.4% | -12.4% |
| Alts 4h (alts 4h) | -11.0% | -10.8% | -6.8% | -12.0% |
| Recent year 1h (all 1h recent) | -7.7% | -8.6% | -5.4% | -7.4% |
| Recent year 4h (all 4h recent) | -14.7% | -13.5% | -12.6% | -15.9% |
| Recent majors (majors 1h recent) | -18.6% | -19.1% | -17.5% | -17.8% |
| Recent alts (alts 1h recent) | -11.7% | -13.1% | -9.7% | -10.8% |
| No mirror 1h (all 1h) | -12.9% | -14.0% | -3.1% | -14.1% |
| No mirror 4h (all 4h) | -12.7% | -13.8% | -7.3% | -17.3% |

Species teams on the test window: neural -17.0%; formula +5.3%.

## What works with what (ledger after 2 batch(es), older votes fade)

Worked best together: Moon phase sin (placebo) + S&P 500 5d return (+15.56); Halving cycle cos + S&P 500 5d return (+14.12); Moon phase cos (placebo) + S&P 500 5d return (+13.03); S&P 500 5d return + Skewness 7d (+6.20); S&P 500 5d return + Volatility of volatility (+5.72); S&P 500 20d return + S&P 500 5d return (+5.51).

Did not work: Cascade shock (decaying) + Moon phase sin (placebo) (-57.28); Trend 30d (vol-scaled) + VIX level (-53.98); Volatility of volatility + Wikipedia attention 7d change (-50.14); Return 7d + US dollar 5d change (-47.64); Cascade shock (decaying) + Variance ratio (Hurst proxy) (-46.96); Halving cycle cos + OBV trend (-45.37).

**Placebo check:** moon-phase inputs rank 6 and 15 of 70 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: Regression projection 3d->1d, Wikipedia attention 7d change, Elliott phase sin, Return 3d, Relative strength 7d, ADX trend strength.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 500 | 10.48 | 0.36 |
| 1 | 590 | 7.29 | -1.32 |
| 2 | 490 | 8.24 | 1.08 |
| 4 | 340 | 7.31 | 2.28 |
| 5 | 890 | -0.08 | -1.30 |
| 7 | 850 | -0.90 | -1.80 |
| 8 | 990 | 10.53 | 0.92 |
| 9 | 560 | 8.52 | 2.07 |
| 11 | 760 | 2.27 | 0.77 |
| 12 | 520 | 10.49 | 0.34 |
| 13 | 510 | 4.58 | -0.25 |
| 14 | 330 | 7.48 | 1.50 |
| 18 | 2140 | -0.28 | -0.92 |
| 19 | 840 | 8.03 | 1.28 |
| 20 | 460 | 9.46 | 0.94 |
| 21 | 550 | 12.97 | -1.03 |
| 22 | 460 | 8.95 | 1.31 |
| 24 | 320 | 7.20 | 2.20 |
| 25 | 3070 | -0.58 | -0.98 |
| 27 | 1160 | 3.43 | 0.88 |
| 28 | 1180 | 10.14 | 1.18 |
| 29 | 870 | 7.95 | 1.11 |
| 30 | 1350 | 13.11 | -0.04 |
| 31 | 1370 | 11.38 | -0.90 |
| 32 | 1360 | 10.42 | -0.04 |
| 34 | 1440 | 7.37 | 0.13 |
| 35 | 3170 | -0.34 | -1.14 |
| 37 | 1640 | -0.90 | -1.15 |
| 38 | 1660 | 13.55 | -0.63 |
| 39 | 1570 | 7.84 | 1.36 |
| 40 | 560 | 10.63 | 0.96 |
| 41 | 660 | 5.24 | 0.28 |
| 42 | 560 | 8.73 | 1.54 |
| 44 | 410 | 6.84 | 2.15 |
| 45 | 1830 | -0.15 | -1.06 |
| 47 | 590 | -0.90 | -1.76 |
| 48 | 700 | 10.20 | 0.71 |
| 49 | 400 | 8.85 | 2.93 |
| 50 | 1440 | 16.13 | 0.95 |
| 51 | 2120 | 13.36 | -1.75 |
| 52 | 750 | 12.33 | 1.44 |
| 54 | 610 | 10.58 | 3.15 |
| 55 | 1760 | 2.59 | -1.39 |
| 57 | 490 | 2.12 | -0.92 |
| 58 | 500 | 12.45 | 2.92 |
| 59 | 320 | 11.21 | 1.95 |
| 61 | 840 | 0.34 | -0.39 |
| 62 | 800 | 10.24 | 0.33 |
| 63 | 1520 | 7.35 | -1.07 |
| 64 | 550 | 10.41 | 0.17 |
| 66 | 1010 | 0.26 | -0.89 |
| 67 | 1060 | 6.23 | -1.61 |
| 68 | 2000 | 15.07 | 0.78 |
| 69 | 780 | 12.11 | 3.04 |
| 70 | 1740 | 19.70 | 1.17 |
| 71 | 3220 | 18.92 | -1.31 |
| 73 | 1300 | 1.07 | -0.72 |
| 74 | 870 | 10.03 | 1.03 |
| 75 | 520 | 0.69 | -1.93 |
| 76 | 520 | 9.67 | 0.69 |
| 78 | 1990 | 1.09 | -0.84 |
| 79 | 340 | 8.21 | 0.45 |
