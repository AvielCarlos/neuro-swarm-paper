# Overnight research leaderboard

History 2025-03-13 to 2026-10-19 cut into 30-day blocks: every 4th block is validation (4 blocks spread across bull, bear and sideways markets), the other 15 are training. **Test 2026-10-19 to 2026-12-18** (60 days) was never seen by any island. 10 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.33.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -24.4% | -2.63 | 29.0% |
| Buy & hold, all 10 equal weight | -41.7% | -4.36 | 49.9% |
| Buy & hold, BTC | -45.9% | -5.39 | 51.3% |

## Top genomes (ranked by validation, then scored on test)

| Rank | Island | Generation | Val Sharpe | Val DD | Test return | Test Sharpe | Test DD |
|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 2 | 375 | 1.06 | 21.9% | -15.3% | -1.90 | 20.6% |
| 2 | 3 | 275 | 0.89 | 21.5% | -15.7% | -1.66 | 20.1% |
| 3 | 3 | 250 | 0.63 | 21.5% | -15.1% | -2.35 | 20.1% |
| 4 | 2 | 400 | 0.58 | 23.1% | -14.8% | -1.37 | 20.2% |
| 5 | 2 | 400 | 0.56 | 22.4% | -14.9% | -1.39 | 20.2% |
| 6 | 2 | 400 | 0.53 | 23.0% | -14.9% | -1.39 | 20.2% |
| 7 | 2 | 400 | 0.52 | 22.6% | -14.7% | -1.37 | 20.0% |
| 8 | 2 | 400 | 0.50 | 22.5% | -15.0% | -1.41 | 20.3% |
| 9 | 2 | 475 | 0.51 | 23.0% | -14.8% | -1.38 | 20.1% |
| 10 | 2 | 525 | 0.48 | 22.6% | -15.0% | -1.37 | 20.3% |
| 11 | 2 | 450 | 0.50 | 23.2% | -14.8% | -1.34 | 20.1% |
| 12 | 2 | 575 | 0.48 | 22.9% | -14.7% | -1.37 | 20.0% |
| 13 | 2 | 350 | 0.47 | 22.7% | -15.0% | -1.41 | 20.3% |
| 14 | 2 | 475 | 0.49 | 23.3% | -14.7% | -1.38 | 20.1% |
| 15 | 2 | 275 | 0.47 | 22.9% | -14.7% | -1.36 | 20.0% |

Across all 120 hall-of-fame genomes: median test Sharpe -2.65, 0% positive. Correlation between validation score and test Sharpe: 0.85 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| VIX level | 0.91 |
| Nasdaq 5d return | 0.91 |
| Distance from 7d mean | 0.85 |
| 10y yield 5d change | 0.81 |
| US dollar 5d change | 0.68 |
| Fear & Greed level | 0.67 |
| Volatility regime | 0.58 |
| Relative strength 7d | 0.32 |
| VIX 5d change | 0.27 |
| Wikipedia crypto attention | 0.23 |
| ADX trend strength | 0.20 |
| Fear & Greed 7d change | 0.20 |
| Weekday cos | 0.20 |
| Wikipedia attention 7d change | 0.19 |
| Ichimoku tenkan-kijun | 0.19 |

Least used: Return 1h, Bollinger %B, Ichimoku cloud distance, Hour sin, S&P 500 5d return, RSI.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 2625 | -0.49 | -1.83 |
| 1 | 2675 | -1.28 | -1.89 |
| 2 | 2575 | 1.38 | 0.71 |
| 3 | 1300 | 0.25 | 0.54 |
