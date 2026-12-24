# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.20.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.4% | -5.64 | 0.6% |
| Buy & hold, all 6 equal weight | +0.9% | 0.71 | 12.1% |
| Buy & hold, BTC | -1.8% | -0.44 | 12.9% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m styles 7 (formula) | formula | 2.84 | 2.88 | 2.81 | 0.19 | 0.8% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 2.66 | 2.80 | 2.52 | 0.17 | 6.7% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 1.71 | 2.18 | 1.25 | 0.09 | 1.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 1.96 | 1.57 | 2.35 | 0.05 | 1.0% | -2.1% | -5.61 | 3.0% | 2% | 0.03 | 24% |
| 5 | HF 5m styles 7 (formula) | formula | 2.70 | 2.44 | 2.97 | 0.12 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 5m styles 7 (formula) | formula | 1.94 | 1.36 | 2.53 | 0.03 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 5m styles 7 (formula) | formula | 2.60 | 1.94 | 3.26 | 0.07 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | past best | formula | 1.73 | 1.32 | 2.14 | 0.04 | 0.0% | +0.0% | 2.42 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 2.74 | 0.00 | 5.49 | 0.00 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m styles 7 (formula) | formula | 0.90 | 0.65 | 1.14 | 0.01 | 3.6% | -0.7% | -2.70 | 1.3% | 6% | -0.01 | 14% |
| 11 | HF 5m styles 7 (formula) | formula | 1.65 | 1.49 | 1.82 | 0.04 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 5m styles 7 (formula) | formula | 1.31 | 1.24 | 1.38 | 0.03 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 1.67 | 2.77 | 0.58 | 0.16 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 0.92 | 1.20 | 0.64 | 0.03 | 5.5% | -0.3% | -0.70 | 2.1% | 4% | -0.05 | 33% |
| 15 | HF 5m styles 7 (formula) | formula | 1.39 | 2.04 | 0.74 | 0.08 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe 0.00, 12% positive. Correlation between validation score and test Sharpe: 0.31 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Long/short account ratio | 1.00 |
| Donchian position | 0.15 |
| Regression projection 3d->1d | 0.05 |
| Margin longs vs shorts 7d change | 0.05 |
| Wikipedia attention 7d change | 0.04 |
| OBV trend | 0.03 |
| Buying pressure 24h | 0.03 |
| Regression projection 14d->3d | 0.03 |
| VIX 5d change | 0.03 |
| S&P 500 5d return | 0.03 |
| Skewness 7d | 0.03 |
| Distance from 7d mean | 0.03 |
| Volatility regime | 0.02 |
| Spot ETF net flows 5d | 0.02 |
| Coinbase premium vs market | 0.02 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.4% return, Sharpe -5.64, max drawdown 0.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +4.29·[Lag gap vs BTC 4h × VIX 5d change] +3.87·[OBV trend when Skewness 7d > 0] -5.40·[min(Ichimoku cloud distance, Margin longs vs shorts 7d change)] -4.51·[(Implied minus realised vol - Volatility of volatility)] (every 1d) | 2.84 | 3% | +0.0% | 0.00 |
| 2 | -8.68·[Elliott leg extension × Coinbase premium vs market] -1.39·[max(Ichimoku tenkan-kijun, Funding rate)] +4.06·[min(DI+ minus DI-, Buying pressure 4h)] +0.35·[(S&P 500 5d return - Up vs down volatility 24h)] (every 1d) | 2.66 | 3% | +0.0% | 0.00 |
| 3 | +5.70·[Ichimoku cloud distance] -6.01·[RSI × Moon phase sin (placebo)] -4.04·[Trade size surprise] +2.13·[BTC on-chain transactions 7d change × Coinbase premium vs market] (every 1d) | 1.71 | 2% | +0.0% | 0.00 |
| 4 | +0.87·[max(Fear & Greed level, Weekday cos)] -0.36·[Open interest 1d change] -0.54·[Spot ETF net flows 5d × Elliott leg vs prior same-dir] -0.22·[Wikipedia attention 7d change] (every bar) | 1.96 | 2% | -2.1% | -5.61 |
| 5 | -0.11·[Last 15 min push when BTC on-chain transactions 7d change > 0] -6.14·[min(Regression projection 3d->1d, Coin news mentions 7d)] +2.44·[min(XS rank 30d return, News tone 24h)] +3.10·[max(Distance from 7d mean, XS rank 30d return)] (every 1d) | 2.70 | 2% | +0.0% | 0.00 |
| 6 | +3.71·[(Correlation to BTC 7d - Regression projection 3d->1d)] +1.07·[(Fear & Greed 7d change - Funding 7d avg)] +1.52·[(Correlation to BTC 7d - News: Adoption & partnerships)] +1.75·[DI+ minus DI- when Open interest 1d change > 0] (every 1d) | 1.94 | 2% | +0.0% | 0.00 |
| 7 | -0.25·[Long/short account ratio × Relative strength 1d] +4.90·[Regression projection 3d->1d × Wikipedia attention 7d change] +2.73·[Market dispersion when Ichimoku tenkan-kijun > 0] -7.06·[Return 3d when Long/short account ratio > 0] (every 1d) | 2.60 | 2% | +0.0% | 0.00 |
| 8 | -0.62·[10y yield 5d change] +10.76·[BTC implied vol (DVOL) when Moon phase cos (placebo) > 0] -0.54·[News: Hacks & exploits] -1.63·[Halving cycle sin when Regression slope 14d > 0] (every bar) | 1.73 | 2% | +0.0% | 2.42 |
| 9 | -0.07·[XS rank 1d return × Halving cycle cos] +4.00·[(Regression projection 14d->3d - Funding carry vs market)] +0.98·[News tone shift (24h vs 7d)] -10.96·[Regression projection 14d->3d when Last 15 min push > 0] (every 1d) | 2.74 | 2% | +0.0% | 0.00 |
| 10 | +3.83·[(Halving cycle cos - Fear & Greed level)] -5.76·[(Daily pivot distance - RSI)] +3.41·[Volatility of volatility when Halving cycle sin > 0] -2.60·[Margin longs vs shorts 7d change × News: Adoption & partnerships] (every 1d) | 0.90 | 6% | -0.7% | -2.70 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 1.47 | 2% | +0.0% | 0.00 |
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
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula -0.4%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.21x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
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
| val Sharpe | weak practice score | 399 |
| val drawdown | big losses in practice | 9 |
| exposure | barely trading | 379 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 355 |
| months won | one lucky month carrying the rest | 500 |
| up and down markets | only winning in one market direction | 427 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 379 |
| t-stat | returns not clearly above zero | 479 |
| both coin groups | edge on only a few coins | 427 |
| early and late | edge in only one stretch of time | 451 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 442 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 22.09 | 0.00 | 3.60 |
| style | 0.00 | 0.00 | 2.17 |

## What works with what (ledger after 43 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+59.82); Fear & Greed 7d change + Long/short account ratio (+34.65); Long/short account ratio + Stablecoin supply 7d change (+17.69); Long/short account ratio + News: Adoption & partnerships (+12.35); BTC implied vol (DVOL) + Stablecoin supply 7d change (+8.43); Long/short account ratio + S&P 500 5d return (+6.67).

Did not work: Hour sin + Ichimoku tenkan-kijun (-325.23); Spot ETF net flows 5d + VIX level (-128.34); Open interest 1d change + Same-hour seasonality 60d (-125.50); Funding carry vs market + Spot ETF net flows 5d (-113.62); BTC implied vol (DVOL) + Fear & Greed 7d change (-87.67); Elliott phase sin + Open interest 1d change (-84.99).

**Placebo check:** moon-phase inputs rank 36 and 85 of 106 (attention 0.01 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Weekday cos, Volatility of volatility, Relative strength 1d, Coin news mentions 7d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 400 | 4.00 | -14.98 |
| 1 | 400 | 45.44 | -13.17 |
| 2 | 400 | -2.90 | -3.00 |
| 3 | 1910 | 5.68 | -2.72 |
| 4 | 470 | -2.90 | -3.00 |
| 5 | 1600 | 13.87 | -6.25 |
| 6 | 810 | 9.31 | -3.00 |
| 7 | 2870 | 8.95 | -1.18 |
| 8 | 800 | 19.47 | -3.00 |
| 9 | 1010 | 4.96 | -3.00 |
