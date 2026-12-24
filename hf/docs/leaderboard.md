# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.60.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | -8.15 | 0.1% |
| Buy & hold, all 6 equal weight | -0.4% | 0.13 | 12.1% |
| Buy & hold, BTC | -3.7% | -1.27 | 13.1% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 17 (formula) | formula | 2.77 | 2.86 | 2.68 | 0.17 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 15m formulas 17 (formula) | formula | 2.96 | 3.68 | 2.24 | 0.32 | 0.3% | -0.4% | -8.15 | 0.5% | 5% | 0.01 | 1% |
| 3 | HF 15m formulas 17 (formula) | formula | 1.76 | 2.35 | 1.18 | 0.10 | 0.5% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 4 | HF 15m formulas 17 (formula) | formula | 1.86 | 2.98 | 0.75 | 0.16 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 15m formulas 15 (formula) | formula | 1.50 | 1.64 | 1.36 | 0.05 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 17 (formula) | formula | 2.70 | 2.15 | 3.24 | 0.08 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 7 | HF 15m formulas 15 (formula) | formula | 2.97 | 5.95 | 0.00 | 0.82 | 0.2% | -0.5% | -4.04 | 1.0% | 1% | -0.00 | 11% |
| 8 | HF 15m formulas 15 (formula) | formula | 1.69 | 2.06 | 1.32 | 0.08 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | past best | formula | 1.47 | 1.14 | 1.80 | 0.03 | 0.0% | +0.0% | 2.39 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 15m formulas 15 (formula) | formula | 2.01 | 1.78 | 2.23 | 0.06 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | past best | formula | 1.42 | 0.98 | 1.86 | 0.02 | 1.3% | -1.9% | -5.22 | 3.0% | 2% | 0.03 | 24% |
| 12 | past best | style | 1.96 | 2.69 | 1.22 | 0.18 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 15m formulas 15 (formula) | formula | 1.29 | 1.46 | 1.12 | 0.04 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 15m formulas 17 (formula) | formula | 1.22 | 1.49 | 0.95 | 0.04 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 15m formulas 15 (formula) | formula | 1.98 | 0.21 | 3.75 | 0.01 | 0.7% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe 0.00, 48% positive. Correlation between validation score and test Sharpe: 0.34 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Margin longs vs shorts 7d change | 1.00 |
| Ichimoku cloud distance | 0.99 |
| News: Fed & macro | 0.98 |
| Halving cycle sin | 0.97 |
| Long/short account ratio | 0.95 |
| Regression projection 14d->3d | 0.92 |
| Volatility regime | 0.92 |
| Binance volume surprise | 0.90 |
| Market dispersion | 0.86 |
| VIX 5d change | 0.85 |
| Kurtosis 7d | 0.82 |
| Fear & Greed level | 0.82 |
| Elliott leg extension | 0.79 |
| Coin Wikipedia attention | 0.79 |
| Weekday sin | 0.72 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.1% return, Sharpe -8.15, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -2.69·[max(Last 15 min push, VIX level)] -2.89·[BTC buying pressure 4h × Skewness 7d] -2.82·[max(Fibonacci level gap, Coinbase premium vs market)] -1.04·[Regression slope 14d × Binance volume surprise] (every 1d) | 2.77 | 2% | +0.0% | 0.00 |
| 2 | -4.07·[Elliott leg vs prior same-dir when BTC buying pressure 4h > 0] -0.23·[Halving cycle cos when Weekday cos > 0] -6.45·[min(Wikipedia attention 7d change, VIX 5d change)] -2.56·[min(Elliott phase cos, Donchian position)] (every 1d) | 2.96 | 5% | -0.4% | -8.15 |
| 3 | +0.99·[max(Return 1h, Ichimoku tenkan-kijun)] +3.66·[Regression slope 14d] -3.00·[Lag gap vs BTC 4h × DeFi TVL 7d change] +3.17·[Return 1d] (every 1d) | 1.76 | 4% | +0.0% | 0.00 |
| 4 | -7.79·[BTC buying pressure 4h] +2.94·[max(Halving cycle sin, VIX 5d change)] +2.45·[min(Daily pivot distance, Stablecoin supply 7d change)] -1.40·[News: Regulation] (every 1d) | 1.86 | 2% | +0.0% | 0.00 |
| 5 | -0.53·[max(Hacker News crypto attention, Fibonacci level gap)] +3.00·[Regression projection 3d->1d] +4.22·[Relative strength 7d] +0.70·[min(RSI, BTC 1h move)] (every 1d) | 1.50 | 2% | +0.0% | 0.00 |
| 6 | +1.64·[(OBV trend - Weekday cos)] -2.23·[(RSI - Hour cos)] -0.79·[max(S&P 500 5d return, Coin news mentions 7d)] -2.72·[min(Ichimoku cloud distance, Regression projection 3d->1d)] (every 1d) | 2.70 | 3% | +0.0% | 0.00 |
| 7 | -2.16·[min(News: ETF & institutional, US dollar 5d change)] +4.16·[max(S&P 500 5d return, Wikipedia attention 7d change)] +4.59·[(S&P 500 20d return - Return 7d)] +4.96·[(Volatility regime - VIX level)] (every 1d) | 2.97 | 1% | -0.5% | -4.04 |
| 8 | -0.63·[(News: Adoption & partnerships - Up vs down volatility 24h)] -2.28·[(XS rank 1d return - Hour cos)] +7.49·[(Volatility of volatility - Bollinger %B)] +6.29·[Elliott phase sin × Weekday cos] (every 1d) | 1.69 | 2% | +0.0% | 0.00 |
| 9 | -0.62·[10y yield 5d change] +10.76·[BTC implied vol (DVOL) when Moon phase cos (placebo) > 0] -0.54·[News: Hacks & exploits] -1.63·[Halving cycle sin when Regression slope 14d > 0] (every bar) | 1.47 | 2% | +0.0% | 2.39 |
| 10 | -5.52·[(BTC implied vol (DVOL) - BTC 1h move)] +2.50·[(Donchian position - Correlation to BTC 7d)] +7.60·[max(Regression projection 3d->1d, Weekday sin)] +3.58·[Regression slope 3d when Fear & Greed level > 0] (every 1d) | 2.01 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 1.96 | 2% | +0.0% | 0.00 |
| 2 | +6.91·Trend-following -3.64·Moving-average trend -2.87·Grid +1.42·DCA (buy the dip) -1.34·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +6.91·Trend-following -4.25·Moving-average trend -2.84·Grid +1.61·DCA (buy the dip) -1.23·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +21.04·Trend-following -11.73·Moving-average trend +4.72·Grid +4.59·Mean reversion +2.47·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +22.81·Trend-following -11.90·Moving-average trend +8.50·Grid +5.57·Funding carry +3.35·Mean reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +23.80·Trend-following -12.30·Moving-average trend +7.60·Grid +6.43·Funding carry +4.98·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +23.05·Trend-following -10.96·Moving-average trend +8.41·Grid +6.43·Funding carry +3.86·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +23.05·Trend-following -11.12·Moving-average trend +6.78·Grid +6.43·Funding carry +4.46·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +42.63·Trend-following -13.04·Moving-average trend +7.28·Funding carry +5.45·Cascade fade +2.62·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +39.86·Trend-following -13.17·Moving-average trend -9.53·Breakout +8.91·Mean reversion +7.16·Funding carry (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 15m formulas (all 15m) | -0.1% | -0.1% | -0.1% | -0.1% |

Species teams on the test window: neural +0.0%; formula -0.1%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.21x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.90x |
| News: Lawsuits & fraud | low | 25 | +0.09% | 0.97x |
| Implied minus realised vol | high | 33 | -0.09% | 0.90x |
| Implied minus realised vol | low | 259 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Hacks & exploits | high | 64 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.77x |
| News: Regulation | low | 61 | +0.04% | 0.98x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 228 |
| val drawdown | big losses in practice | 152 |
| exposure | barely trading | 240 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 165 |
| months won | one lucky month carrying the rest | 494 |
| up and down markets | only winning in one market direction | 280 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 239 |
| t-stat | returns not clearly above zero | 475 |
| both coin groups | edge on only a few coins | 302 |
| early and late | edge in only one stretch of time | 320 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 92 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -9.83 (Sharpe 0.05). **The bar for real genomes: val score above -9.83.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 4.48 |
| style | 0.00 | 0.00 | 2.73 |

## What works with what (ledger after 42 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+70.37); Fear & Greed 7d change + Long/short account ratio (+40.77); Long/short account ratio + Stablecoin supply 7d change (+20.81); Long/short account ratio + News: Adoption & partnerships (+14.53); BTC implied vol (DVOL) + Stablecoin supply 7d change (+9.91); DeFi TVL 7d change + Long/short account ratio (+8.96).

Did not work: Hour sin + Ichimoku tenkan-kijun (-382.63); Spot ETF net flows 5d + VIX level (-150.99); Open interest 1d change + Same-hour seasonality 60d (-147.64); Funding carry vs market + Spot ETF net flows 5d (-133.67); BTC implied vol (DVOL) + Fear & Greed 7d change (-103.14); Elliott phase sin + Open interest 1d change (-99.99).

**Placebo check:** moon-phase inputs rank 51 and 77 of 106 (attention 0.22 / 0.08). A high rank would mean genomes are fitting noise.

Least used: Elliott leg vs prior same-dir, Hour sin, Trend 30d (vol-scaled), BTC implied vol (DVOL), Return 1h, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 370 | 28.76 | -12.22 |
| 11 | 370 | 34.55 | -12.72 |
| 12 | 370 | -2.90 | -3.00 |
| 13 | 580 | 7.23 | -5.25 |
| 14 | 430 | -2.90 | -3.00 |
| 15 | 2610 | 6.44 | -2.06 |
| 16 | 740 | 7.85 | -5.80 |
| 17 | 2500 | 0.27 | -1.31 |
| 18 | 740 | 7.48 | -9.83 |
| 19 | 900 | 23.48 | -6.06 |
