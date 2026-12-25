# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.45.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +7.0% | 3.27 | 10.6% |
| Buy & hold, BTC | +5.9% | 2.71 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 17 (formula) | formula | 3.82 | 3.83 | 3.81 | 0.36 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 15m formulas 17 (formula) | formula | 2.97 | 2.72 | 3.22 | 0.21 | 1.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 15m formulas 15 (formula) | formula | 1.99 | 2.04 | 1.94 | 0.08 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | style | 2.70 | 3.36 | 2.04 | 0.31 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | past best | formula | 1.96 | 2.07 | 1.85 | 0.07 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 15 (formula) | formula | 2.30 | 2.95 | 1.64 | 0.19 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 15m formulas 15 (formula) | formula | 1.74 | 1.22 | 2.26 | 0.03 | 0.5% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 8 | HF 15m formulas 15 (formula) | formula | 2.06 | 2.77 | 1.34 | 0.15 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 15m formulas 15 (formula) | formula | 1.75 | 1.92 | 1.58 | 0.07 | 0.3% | -0.0% | -1.72 | 0.2% | 2% | -0.00 | 0% |
| 10 | HF 15m formulas 15 (formula) | formula | 1.39 | 1.54 | 1.25 | 0.08 | 4.7% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 11 | HF 15m formulas 15 (formula) | formula | 1.94 | 3.03 | 0.86 | 0.20 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 15m formulas 15 (formula) | formula | 1.25 | 1.23 | 1.27 | 0.03 | 0.9% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 13 | HF 15m formulas 15 (formula) | formula | 1.43 | 2.07 | 0.78 | 0.08 | 1.7% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 14 | HF 15m formulas 15 (formula) | formula | 1.94 | 3.27 | 0.61 | 0.24 | 0.2% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 15 | HF 15m formulas 15 (formula) | formula | 1.55 | 0.92 | 2.19 | 0.02 | 0.2% | -0.7% | -4.79 | 1.0% | 2% | -0.00 | 11% |

Across all 279 hall-of-fame genomes: median test Sharpe 0.00, 5% positive. Correlation between validation score and test Sharpe: 0.72 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Daily pivot distance | 0.00 |
| BTC buying pressure 4h | 0.00 |
| Return 3d | 0.00 |
| Return 4h | 0.00 |
| Coinbase premium vs market | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Return 7d | 0.00 |
| S&P 500 5d return | 0.00 |
| BTC on-chain transactions 7d change | 0.00 |
| XS rank 1d return | 0.00 |
| Buying pressure 4h | 0.00 |
| Coin Wikipedia attention | 0.00 |
| Permutation entropy 2d | 0.00 |
| S&P 500 20d return | 0.00 |
| DI+ minus DI- | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +14.27·[Same-hour seasonality 60d when Elliott phase sin > 0] -2.24·[max(Lag gap vs BTC 4h, Funding rate)] -6.88·[(XS rank 30d return - Skewness 7d)] -1.75·[(Bollinger %B - Last 15 min push)] (every 1d) | 3.82 | 2% | +0.0% | 0.00 |
| 2 | +28.03·[(XS rank 30d return - Long/short account ratio)] +5.81·[Funding 7d avg] -3.94·[DeFi TVL 7d change × Spot ETF net flows 5d] -4.06·[Kurtosis 7d] (every 1d) | 2.97 | 2% | +0.0% | 0.00 |
| 3 | +2.09·[Long/short account ratio] -6.15·[Relative strength 1d when Autocorrelation 3d > 0] -3.40·[max(Hour sin, Trend 30d (vol-scaled))] -5.27·[Regression projection 3d->1d when Autocorrelation 3d > 0] (every 1d) | 1.99 | 2% | +0.0% | 0.00 |
| 4 | +4.88·[min(Return 4h, Moon phase cos (placebo))] +1.37·[max(Relative strength 1d, Skewness 7d)] +0.85·[Quarter-hour buying pressure 4h × Long/short account ratio] +3.93·[BTC hash rate 14d change when Kaufman efficiency > 0] (every 1d) | 1.96 | 2% | +0.0% | 0.00 |
| 5 | +1.75·[Moon phase sin (placebo) when 10y yield 5d change > 0] -7.57·[Regression projection 3d->1d × Autocorrelation 3d] -3.02·[Elliott phase cos] -0.67·[min(Distance from 1d mean, Regression slope 3d)] (every 1d) | 2.30 | 2% | +0.0% | 0.00 |
| 6 | +2.77·[min(XS rank 1d return, Funding carry vs market)] -5.42·[(Elliott leg extension - Ichimoku tenkan-kijun)] +0.66·[Hour cos when S&P 500 5d return > 0] -2.82·[Elliott leg vs prior same-dir] (every 1d) | 1.74 | 3% | +0.0% | 0.00 |
| 7 | -3.54·[(Volatility regime - 10y yield 5d change)] -0.62·[Binance volume surprise] +7.16·[(DeFi TVL 7d change - Regression slope 3d)] -5.14·[min(Daily pivot distance, Kaufman efficiency)] (every 1d) | 2.06 | 2% | +0.0% | 0.00 |
| 8 | -1.22·[Buying pressure 4h] +3.81·[Weekday cos × BTC implied vol (DVOL)] +4.31·[min(Stablecoin supply 7d change, Moon phase cos (placebo))] -4.73·[(10y yield 5d change - BTC 1h move)] (every 1d) | 1.75 | 2% | -0.0% | -1.72 |
| 9 | -4.40·[VIX level when US dollar 5d change > 0] -10.65·[min(Donchian position, Elliott leg extension)] +1.00·[max(Daily pivot distance, Coin news tone 7d)] -8.18·[max(BTC implied vol (DVOL), Distance from 1d mean)] (every 1d) | 1.39 | 6% | +0.0% | 0.00 |
| 10 | +0.29·[DeFi TVL 7d change × Coin news tone 7d] -7.29·[Relative strength 7d] -1.42·[max(Implied minus realised vol, Skewness 7d)] -6.16·[Regression projection 14d->3d] (every 1d) | 1.94 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 2.70 | 2% | +0.0% | 0.00 |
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
| HF 15m formulas (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| Implied minus realised vol | high | 33 | -0.09% | 0.90x |
| News: Lawsuits & fraud | low | 25 | +0.08% | 0.98x |
| Implied minus realised vol | low | 259 | -0.07% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Hacks & exploits | high | 64 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.77x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 45 | -0.03% | 0.90x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.05x |

## Luck filter (every check a genome must pass before it can go live)

479 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 404 |
| val drawdown | big losses in practice | 76 |
| exposure | barely trading | 358 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 344 |
| months won | one lucky month carrying the rest | 479 |
| up and down markets | only winning in one market direction | 409 |
| deflated Sharpe | best-of-many-tries luck | 479 |
| enough trades | too few bets to judge | 358 |
| t-stat | returns not clearly above zero | 479 |
| both coin groups | edge on only a few coins | 452 |
| early and late | edge in only one stretch of time | 464 |
| reality check | luck from trying thousands of genomes (White's reality check) | 479 |
| beats null | scores luck alone reaches on scrambled history | 425 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 2.59 |
| style | 0.00 | 0.00 | 3.44 |

## What works with what (ledger after 56 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+7.23); Long/short account ratio + Stablecoin supply 7d change (+2.14); Long/short account ratio + News: Adoption & partnerships (+1.49); BTC implied vol (DVOL) + Stablecoin supply 7d change (+1.02); Long/short account ratio + News: Hacks & exploits (+0.72); Long/short account ratio + S&P 500 5d return (+0.43).

Did not work: Elliott phase cos + Return 4h (-150.44); Return 3d + Return 4h (-144.55); Elliott leg vs prior same-dir + Return 3d (-142.04); MACD hist + Return 1d (-138.19); Elliott leg extension + Return 7d (-122.19); Elliott leg extension + Return 4h (-121.44).

**Placebo check:** moon-phase inputs rank 6 and 63 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 540 | 45.86 | -15.83 |
| 11 | 630 | 44.08 | -13.86 |
| 12 | 500 | -0.76 | -3.00 |
| 13 | 1010 | 18.35 | -8.05 |
| 14 | 680 | -2.90 | -3.00 |
| 15 | 3260 | 6.19 | -1.65 |
| 16 | 810 | -2.90 | -3.00 |
| 17 | 3030 | 3.96 | -0.50 |
| 18 | 850 | 20.42 | -3.00 |
| 19 | 1010 | -2.90 | -3.00 |
