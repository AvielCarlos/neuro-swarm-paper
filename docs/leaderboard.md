# Overnight research leaderboard

History 2025-03-13 to 2026-10-19 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-19 to 2026-12-18** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.99.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +14.0% | 3.94 | 4.3% |
| Buy & hold, all 20 equal weight | -41.2% | -4.15 | 50.7% |
| Buy & hold, BTC | -44.3% | -5.10 | 51.3% |

## Top genomes (ranked by validation, then scored on test)

| Rank | Island | Generation | Val Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Neutrality gene | Avg exposure |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 69 (crossbred) | 410 | 2.55 | 19.3% | -0.8% | 0.21 | 22.2% | 100% | 0.06 | 0.00 | 80% |
| 2 | 69 (crossbred) | 650 | 3.97 | 20.1% | -3.4% | -0.17 | 20.6% | 83% | 0.20 | 0.00 | 71% |
| 3 | 69 (crossbred) | 630 | 3.40 | 20.4% | -1.8% | -0.02 | 21.0% | 83% | 0.11 | 0.00 | 65% |
| 4 | 69 (crossbred) | 630 | 2.70 | 20.6% | +0.8% | 0.34 | 20.4% | 67% | 0.17 | 0.00 | 65% |
| 5 | 69 (crossbred) | 680 | 3.61 | 20.9% | -10.5% | -1.13 | 20.3% | 83% | 0.18 | 0.00 | 78% |
| 6 | 11 (bear) | 230 | 1.25 | 6.6% | +20.6% | 4.81 | 3.9% | 100% | -0.29 | 0.15 | 42% |
| 7 | 69 (crossbred) | 730 | 3.44 | 20.8% | -8.0% | -0.82 | 20.1% | 83% | 0.15 | 0.00 | 78% |
| 8 | 69 (crossbred) | 590 | 2.89 | 20.7% | -2.2% | 0.00 | 20.8% | 83% | 0.16 | 0.00 | 73% |
| 9 | 69 (crossbred) | 650 | 3.01 | 23.0% | -14.0% | -1.80 | 20.5% | 83% | 0.23 | 0.00 | 65% |
| 10 | 6 (bear) | 200 | 1.44 | 5.8% | +19.6% | 4.48 | 5.5% | 83% | -0.29 | 0.52 | 54% |
| 11 | 69 (crossbred) | 950 | 2.95 | 20.4% | -9.3% | -1.01 | 23.7% | 67% | 0.15 | 0.00 | 66% |
| 12 | 11 (bear) | 90 | 1.18 | 8.3% | +18.7% | 3.53 | 7.5% | 100% | -0.42 | 0.74 | 49% |
| 13 | 11 (bear) | 90 | 1.87 | 9.1% | +15.3% | 3.47 | 6.0% | 50% | -0.35 | 0.79 | 36% |
| 14 | 69 (crossbred) | 710 | 3.03 | 20.7% | +1.7% | 0.46 | 20.4% | 83% | -0.01 | 0.00 | 66% |
| 15 | 4 (crossbred) | 680 | 2.75 | 20.6% | -18.4% | -2.50 | 21.3% | 67% | 0.17 | 0.00 | 34% |

Across all 3138 hall-of-fame genomes: median test Sharpe -2.32, 28% positive. Correlation between validation score and test Sharpe: 0.11 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Daily pivot distance | 0.98 |
| Nasdaq 5d return | 0.98 |
| 10y yield 5d change | 0.96 |
| Volatility of volatility | 0.95 |
| Ichimoku cloud distance | 0.94 |
| Wikipedia crypto attention | 0.93 |
| Moon phase cos (placebo) | 0.92 |
| Moon phase sin (placebo) | 0.91 |
| Fear & Greed 7d change | 0.90 |
| MACD hist | 0.90 |
| Skewness 7d | 0.89 |
| VIX level | 0.84 |
| VIX 5d change | 0.84 |
| Fibonacci level gap | 0.84 |
| Regression slope 14d | 0.82 |

**Placebo check:** moon-phase inputs rank 7 and 8 of 60 (attention 0.92 / 0.91). A high rank would mean genomes are fitting noise.

Least used: Regression projection 3d->1d, Return 4h, Kurtosis 7d, Volume surprise, Return 1h, RSI.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1450 | 11.89 | -2.33 |
| 1 | 1450 | 11.32 | -1.05 |
| 2 | 1460 | -0.90 | -1.41 |
| 3 | 1440 | 4.41 | 0.22 |
| 4 | 840 | 0.99 | 0.55 |
| 5 | 530 | 12.16 | -1.90 |
| 6 | 520 | 8.89 | 0.65 |
| 7 | 520 | -0.90 | -1.39 |
| 8 | 520 | 0.46 | -1.36 |
| 9 | 330 | -0.90 | -1.42 |
| 10 | 540 | 13.83 | -2.10 |
| 11 | 540 | 10.35 | 0.72 |
| 12 | 540 | -0.90 | -1.66 |
| 13 | 540 | -0.90 | -2.25 |
| 14 | 330 | -0.90 | -2.57 |
| 15 | 1470 | 12.60 | -1.90 |
| 16 | 1460 | 13.55 | -0.06 |
| 17 | 1480 | -0.90 | -2.38 |
| 18 | 1470 | 0.26 | -0.27 |
| 19 | 830 | 0.95 | -0.40 |
| 20 | 840 | 8.27 | -1.87 |
| 21 | 840 | 12.49 | -0.62 |
| 22 | 850 | -0.90 | -2.25 |
| 23 | 860 | 4.38 | -1.13 |
| 24 | 510 | -0.90 | -1.25 |
| 25 | 510 | 10.19 | -0.64 |
| 26 | 510 | 10.68 | -1.15 |
| 27 | 510 | 6.19 | -1.78 |
| 28 | 510 | 1.76 | -2.04 |
| 29 | 330 | -0.90 | -2.63 |
| 30 | 530 | 10.02 | -1.85 |
| 31 | 530 | 7.32 | -0.27 |
| 32 | 530 | -0.90 | -1.31 |
| 33 | 530 | -1.62 | -0.92 |
| 34 | 330 | 0.42 | -0.94 |
| 35 | 530 | 12.16 | -1.90 |
| 36 | 530 | 10.51 | -1.04 |
| 37 | 540 | 6.75 | -0.93 |
| 38 | 530 | -0.61 | -0.77 |
| 39 | 330 | 2.67 | 0.41 |
| 40 | 1280 | 12.31 | -1.21 |
| 41 | 1280 | 3.61 | 0.06 |
| 42 | 1330 | 11.69 | 0.13 |
| 43 | 1280 | 1.17 | -2.16 |
| 44 | 750 | -0.90 | -1.19 |
| 45 | 1480 | 11.86 | -2.20 |
| 46 | 1470 | 13.61 | -2.02 |
| 47 | 1480 | -0.90 | -1.45 |
| 48 | 1460 | 4.60 | -0.30 |
| 49 | 820 | 1.09 | -0.21 |
| 50 | 2270 | 14.79 | -0.75 |
| 51 | 2260 | 10.55 | -2.07 |
| 52 | 2270 | 12.10 | 0.20 |
| 53 | 2270 | 5.45 | -1.04 |
| 54 | 1360 | 1.25 | -1.11 |
| 55 | 1260 | 13.26 | -2.41 |
| 56 | 1250 | 11.08 | -0.88 |
| 57 | 1250 | -0.90 | -1.96 |
| 58 | 1280 | 1.16 | -0.83 |
| 59 | 820 | 3.37 | -0.86 |
| 60 | 660 | 10.20 | -2.37 |
| 61 | 660 | 10.56 | -1.33 |
| 62 | 660 | 3.91 | -0.53 |
| 63 | 660 | -0.62 | -0.62 |
| 64 | 450 | 3.36 | -1.14 |
| 65 | 2130 | 13.94 | -1.71 |
| 66 | 2180 | 13.39 | -1.27 |
| 67 | 2200 | 14.33 | -0.19 |
| 68 | 2160 | 6.79 | -0.28 |
| 69 | 1330 | 8.48 | 1.24 |
| 70 | 1390 | 11.26 | -1.16 |
| 71 | 1400 | 14.24 | -2.34 |
| 72 | 1410 | 12.98 | -1.76 |
| 73 | 1370 | 3.45 | -1.07 |
| 74 | 820 | 2.32 | -1.11 |
| 75 | 1040 | 11.88 | -0.64 |
| 76 | 1050 | 15.30 | -0.54 |
| 77 | 1050 | -0.90 | -2.13 |
| 78 | 1040 | 0.84 | -1.01 |
| 79 | 570 | -0.90 | -1.53 |
