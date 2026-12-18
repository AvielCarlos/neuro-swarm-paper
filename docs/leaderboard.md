# Overnight research leaderboard

Train 2025-11-27 to 2026-09-04 (280 days), validation 2026-09-04 to 2026-10-19, **test 2026-10-19 to 2026-12-18** (60 days that no island ever saw). 10 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -9.9% | -1.70 | 16.7% |
| Buy & hold, all 10 equal weight | -41.7% | -4.36 | 49.9% |
| Buy & hold, BTC | -45.9% | -5.39 | 51.3% |

## Top genomes (ranked by validation, then scored on test)

| Rank | Island | Generation | Val Sharpe | Val DD | Test return | Test Sharpe | Test DD |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 1 | 25 | 1.51 | 21.2% | -17.3% | -2.57 | 22.1% |
| 2 | 1 | 25 | 1.36 | 20.8% | -17.6% | -2.77 | 22.1% |
| 3 | 2 | 50 | 1.35 | 20.6% | -17.1% | -2.67 | 21.7% |
| 4 | 2 | 75 | 1.33 | 20.3% | -16.8% | -2.73 | 21.2% |
| 5 | 2 | 75 | 1.34 | 20.7% | -17.0% | -2.67 | 21.5% |
| 6 | 2 | 50 | 1.32 | 20.8% | -16.9% | -2.69 | 21.3% |
| 7 | 2 | 75 | 1.30 | 20.2% | -16.6% | -2.71 | 21.0% |
| 8 | 2 | 75 | 1.33 | 21.0% | -17.3% | -2.69 | 21.9% |
| 9 | 1 | 50 | 1.29 | 20.0% | -16.4% | -2.70 | 20.9% |
| 10 | 2 | 75 | 1.30 | 20.2% | -16.5% | -2.67 | 21.0% |
| 11 | 1 | 75 | 1.31 | 21.0% | -17.2% | -2.69 | 21.8% |
| 12 | 2 | 25 | 1.30 | 20.8% | -17.0% | -2.68 | 21.6% |
| 13 | 2 | 75 | 1.29 | 20.7% | -17.0% | -2.73 | 21.4% |
| 14 | 1 | 75 | 1.27 | 20.2% | -16.7% | -2.71 | 21.1% |
| 15 | 2 | 75 | 1.29 | 20.9% | -17.2% | -2.71 | 21.8% |

Across all 120 hall-of-fame genomes: median test Sharpe -2.65, 48% positive. Correlation between validation score and test Sharpe: -0.79 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| VIX level | 0.11 |
| Return 4h | 0.07 |
| Donchian position | 0.03 |
| Ichimoku tenkan-kijun | 0.03 |
| Kaufman efficiency | 0.03 |
| Regression slope 14d | 0.02 |
| Return 7d | 0.02 |
| Distance from 1d mean | 0.02 |
| Relative strength 1d | 0.02 |
| Fear & Greed level | 0.02 |
| Hour cos | 0.02 |
| Wikipedia crypto attention | 0.02 |
| S&P 500 5d return | 0.02 |
| Fibonacci level gap | 0.02 |
| US dollar 5d change | 0.02 |

Least used: MACD hist, Elliott phase cos, Volatility regime, Distance from 7d mean, Nasdaq 5d return, Bollinger %B.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 75 | -0.00 | 0.81 |
| 1 | 200 | -0.00 | 1.18 |
| 2 | 100 | -0.00 | 1.03 |
| 3 | 75 | -0.00 | -2.23 |
