# Overnight research leaderboard

History 2025-03-13 to 2026-10-19 cut into 30-day blocks: every 4th block is validation (4 blocks spread across bull, bear and sideways markets), the other 15 are training. **Test 2026-10-19 to 2026-12-18** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.12.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -10.0% | -4.73 | 13.1% |
| Buy & hold, all 10 equal weight | -42.6% | -4.35 | 50.7% |
| Buy & hold, BTC | -45.6% | -5.33 | 51.3% |

## Top genomes (ranked by validation, then scored on test)

| Rank | Island | Generation | Val Sharpe | Val DD | Test return | Test Sharpe | Test DD | Market beta | Neutrality gene | Avg exposure |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 7 | 2480 | 3.60 | 9.2% | -18.7% | -4.99 | 20.5% | 0.12 | 0.00 | 30% |
| 2 | 1 | 5840 | 3.51 | 5.4% | -3.2% | -1.79 | 6.9% | 0.04 | 0.83 | 100% |
| 3 | 7 | 2870 | 3.50 | 7.6% | -9.8% | -2.68 | 18.8% | 0.11 | 0.00 | 31% |
| 4 | 1 | 5790 | 3.37 | 6.7% | -4.9% | -2.52 | 7.9% | 0.07 | 0.82 | 108% |
| 5 | 1 | 460 | 3.28 | 6.4% | -15.4% | -4.33 | 19.7% | 0.32 | 0.00 | 32% |
| 6 | 7 | 2940 | 3.24 | 9.0% | -19.9% | -7.00 | 21.2% | 0.13 | 0.00 | 22% |
| 7 | 7 | 2220 | 3.24 | 8.2% | -13.0% | -3.79 | 17.6% | 0.11 | 0.00 | 30% |
| 8 | 7 | 2920 | 3.23 | 7.3% | -19.5% | -6.57 | 20.7% | 0.17 | 0.00 | 24% |
| 9 | 7 | 2080 | 3.21 | 8.3% | -15.2% | -4.40 | 19.4% | 0.13 | 0.00 | 31% |
| 10 | 1 | 5830 | 3.18 | 6.5% | -4.6% | -2.12 | 8.0% | 0.05 | 0.79 | 123% |
| 11 | 7 | 2100 | 3.16 | 9.0% | -19.4% | -6.19 | 20.7% | 0.17 | 0.00 | 26% |
| 12 | 7 | 3260 | 3.16 | 7.7% | -6.5% | -1.71 | 16.4% | 0.12 | 0.00 | 31% |
| 13 | 7 | 3180 | 3.11 | 9.3% | -7.2% | -1.53 | 18.8% | 0.15 | 0.00 | 38% |
| 14 | 3 | 2000 | 3.11 | 5.8% | +0.4% | 0.21 | 12.5% | -0.07 | 0.00 | 34% |
| 15 | 7 | 2610 | 3.10 | 7.9% | -6.7% | -1.71 | 16.4% | 0.13 | 0.00 | 32% |

Across all 480 hall-of-fame genomes: median test Sharpe -4.44, 19% positive. Correlation between validation score and test Sharpe: 0.24 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| US dollar 5d change | 0.60 |
| Weekday cos | 0.37 |
| Regression slope 14d | 0.35 |
| Donchian position | 0.30 |
| Regression projection 14d->3d | 0.30 |
| RSI | 0.30 |
| Daily pivot distance | 0.30 |
| Fear & Greed 7d change | 0.30 |
| VIX 5d change | 0.03 |
| Hour cos | 0.02 |
| Hour sin | 0.01 |
| VIX level | 0.01 |
| S&P 500 20d return | 0.01 |
| Return 1h | 0.00 |
| Volume surprise | 0.00 |

Least used: Wikipedia attention 7d change, Nasdaq 5d return, Return 7d, Distance from 7d mean, Distance from 1d mean, 10y yield 5d change.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1380 | -2.91 | 0.11 |
| 1 | 6020 | 6.87 | 3.51 |
| 2 | 1380 | -2.78 | 0.55 |
| 3 | 2570 | 3.43 | 3.11 |
| 4 | 3260 | -2.51 | 0.59 |
| 5 | 3530 | -1.66 | 0.01 |
| 6 | 2640 | -3.40 | 0.78 |
| 7 | 3540 | 3.06 | 3.60 |
| 8 | 1390 | -2.61 | 0.12 |
| 9 | 3540 | 3.46 | 2.10 |
| 10 | 3540 | -2.43 | 0.13 |
| 11 | 2040 | -1.92 | -0.01 |
