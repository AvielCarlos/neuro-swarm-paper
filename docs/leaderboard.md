# Overnight research leaderboard

History 2025-03-13 to 2026-10-19 cut into 30-day blocks: every 4th block is validation (4 blocks spread across bull, bear and sideways markets), the other 15 are training. **Test 2026-10-19 to 2026-12-18** (60 days) was never seen by any island. 10 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.25.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.0% | -0.60 | 0.1% |
| Buy & hold, all 10 equal weight | -41.3% | -4.31 | 49.9% |
| Buy & hold, BTC | -45.9% | -5.39 | 51.3% |

## Top genomes (ranked by validation, then scored on test)

| Rank | Island | Generation | Val Sharpe | Val DD | Test return | Test Sharpe | Test DD | Market beta | Neutrality gene |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 225 | 3.91 | 0.1% | +0.1% | 1.07 | 0.1% | -0.00 | 0.78 |
| 2 | 1 | 1125 | 3.42 | 0.3% | -0.1% | -2.49 | 0.1% | 0.00 | 0.59 |
| 3 | 1 | 1800 | 3.42 | 0.3% | -0.1% | -0.91 | 0.3% | -0.00 | 0.62 |
| 4 | 1 | 1375 | 3.34 | 0.3% | -0.0% | -1.43 | 0.1% | 0.00 | 0.61 |
| 5 | 1 | 1800 | 3.26 | 0.3% | +0.0% | 0.00 | 0.0% | 0.00 | 0.60 |
| 6 | 1 | 1600 | 3.25 | 0.3% | +0.0% | 0.00 | 0.0% | 0.00 | 0.61 |
| 7 | 1 | 1875 | 3.16 | 0.3% | +0.0% | 0.00 | 0.0% | 0.00 | 0.61 |
| 8 | 1 | 1850 | 3.15 | 0.3% | -0.1% | -3.48 | 0.2% | 0.00 | 0.62 |
| 9 | 1 | 1150 | 3.15 | 0.3% | +0.6% | 2.98 | 0.3% | -0.01 | 0.60 |
| 10 | 1 | 1125 | 3.13 | 0.3% | -0.2% | -1.29 | 0.4% | -0.00 | 0.61 |
| 11 | 1 | 1100 | 3.11 | 0.3% | -0.2% | -1.66 | 0.4% | 0.00 | 0.59 |
| 12 | 1 | 1200 | 3.06 | 0.3% | -0.1% | -2.61 | 0.1% | 0.00 | 0.59 |
| 13 | 1 | 1200 | 3.03 | 0.3% | -0.0% | -0.29 | 0.1% | 0.00 | 0.59 |
| 14 | 1 | 1775 | 3.02 | 0.3% | +0.0% | 0.00 | 0.0% | 0.00 | 0.62 |
| 15 | 1 | 1425 | 2.97 | 0.3% | -0.1% | -2.41 | 0.1% | 0.00 | 0.62 |

Across all 120 hall-of-fame genomes: median test Sharpe 0.00, 42% positive. Correlation between validation score and test Sharpe: -0.49 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 0.87 |
| Fear & Greed 7d change | 0.77 |
| US dollar 5d change | 0.71 |
| Distance from 1d mean | 0.65 |
| BTC 1d move | 0.64 |
| DI+ minus DI- | 0.64 |
| MACD hist | 0.52 |
| ADX trend strength | 0.44 |
| Distance from 7d mean | 0.37 |
| Regression slope 14d | 0.31 |
| Return 7d | 0.28 |
| S&P 500 5d return | 0.26 |
| Fear & Greed level | 0.21 |
| Elliott phase cos | 0.19 |
| Relative strength 1d | 0.19 |

Least used: Hour cos, Donchian position, Relative strength 7d, Volatility regime, 10y yield 5d change, VIX level.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1950 | 1.95 | 2.86 |
| 1 | 1975 | 2.06 | 3.51 |
| 2 | 1975 | 2.86 | 3.91 |
| 3 | 1500 | 3.93 | 2.95 |
