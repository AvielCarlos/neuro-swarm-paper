# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.47.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +6.9% | 3.19 | 10.6% |
| Buy & hold, BTC | +5.1% | 2.37 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m styles 7 (formula) | formula | 3.19 | 3.04 | 3.35 | 0.20 | 2.0% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 2.87 | 2.65 | 3.10 | 0.14 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 3.19 | 1.96 | 4.42 | 0.07 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 4 | past best | formula | 2.41 | 2.51 | 2.31 | 0.13 | 2.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | past best | style | 2.71 | 3.27 | 2.15 | 0.29 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 5m styles 7 (formula) | formula | 2.22 | 1.91 | 2.52 | 0.06 | 0.5% | -0.8% | -6.66 | 1.3% | 2% | -0.01 | 8% |
| 7 | HF 5m styles 7 (formula) | formula | 2.08 | 2.38 | 1.79 | 0.11 | 0.4% | -0.4% | -6.23 | 0.4% | 2% | -0.01 | 1% |
| 8 | HF 5m styles 7 (formula) | formula | 1.80 | 2.06 | 1.54 | 0.08 | 1.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 1.73 | 1.88 | 1.59 | 0.07 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | past best | formula | 1.94 | 3.02 | 0.86 | 0.20 | 1.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m styles 7 (formula) | formula | 1.47 | 1.85 | 1.09 | 0.06 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 5m styles 7 (formula) | formula | 1.40 | 1.61 | 1.20 | 0.05 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 1.34 | 1.85 | 0.83 | 0.06 | 1.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 2.01 | 2.35 | 1.67 | 0.11 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 5m styles 7 (formula) | formula | 1.51 | 1.96 | 1.06 | 0.07 | 1.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 299 hall-of-fame genomes: median test Sharpe 0.00, 2% positive. Correlation between validation score and test Sharpe: 0.71 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Return 7d | 0.00 |
| Hour sin | 0.00 |
| Nasdaq 5d return | 0.00 |
| Coin Wikipedia attention | 0.00 |
| XS rank 1d return | 0.00 |
| Lag gap vs BTC 4h | 0.00 |
| Buying pressure 24h | 0.00 |
| Relative strength 7d | 0.00 |
| News tone 24h | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Market dispersion | 0.00 |
| VIX level | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| S&P 500 20d return | 0.00 |
| Volatility regime | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.2% return, Sharpe -6.68, max drawdown 0.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.30·[max(Elliott leg vs prior same-dir, Headline volume 24h)] +3.86·[Funding carry vs market] -2.38·[News: Fed & macro] -4.21·[max(Spot ETF net flows 5d, BTC implied vol (DVOL))] (every 1d) | 3.19 | 3% | +0.0% | 0.00 |
| 2 | +5.33·[Coinbase premium shift × Variance ratio (Hurst proxy)] +2.14·[(DeFi TVL 7d change - VIX level)] -0.46·[(Cascade shock (decaying) - BTC 1h move)] +1.02·[Volume surprise × Kaufman efficiency] (every 1d) | 2.87 | 2% | +0.0% | 0.00 |
| 3 | -2.16·[Kurtosis 7d] +3.72·[(Regression projection 3d->1d - Variance ratio (Hurst proxy))] +6.99·[min(Headline volume 24h, Same-hour seasonality 60d)] +7.83·[max(Relative strength 1d, Donchian position)] (every 1d) | 3.19 | 3% | +0.0% | 0.00 |
| 4 | +1.04·[(Moon phase sin (placebo) - Nasdaq 5d return)] +0.93·[(ADX trend strength - VIX 5d change)] -1.98·[max(Ichimoku cloud distance, News tone 24h)] -5.81·[Elliott leg extension when Ichimoku tenkan-kijun > 0] (every 1d) | 2.41 | 2% | +0.0% | 0.00 |
| 5 | -3.58·[(Kurtosis 7d - DeFi TVL 7d change)] -0.64·[min(XS rank 30d return, News: Hacks & exploits)] +2.75·[(Return 12h - Binance volume surprise)] -2.05·[Permutation entropy 2d] (every 1d) | 2.22 | 2% | -0.8% | -6.66 |
| 6 | -4.55·[Regression projection 14d->3d] +5.01·[News: ETF & institutional] +0.06·[max(OBV trend, Bollinger %B)] +1.47·[DeFi TVL 7d change] (every 1d) | 2.08 | 2% | -0.4% | -6.23 |
| 7 | -6.48·[max(VIX level, Relative strength 7d)] -3.30·[Regression projection 3d->1d] +0.56·[BTC buying pressure 4h] -1.36·[min(Hacker News crypto attention, Funding carry vs market)] (every 1d) | 1.80 | 2% | +0.0% | 0.00 |
| 8 | -2.44·[(VIX 5d change - Buying pressure 24h)] +4.03·[(Margin longs vs shorts 7d change - Regression projection 14d->3d)] +1.84·[(Skewness 7d - Stablecoin supply 7d change)] (every 1d) | 1.73 | 2% | +0.0% | 0.00 |
| 9 | -2.71·[max(Weekday sin, Regression slope 3d)] -2.19·[Volatility of volatility × OBV trend] +4.39·[Correlation to BTC 7d] -5.49·[Ichimoku tenkan-kijun when Hacker News crypto attention > 0] (every 1d) | 1.94 | 2% | +0.0% | 0.00 |
| 10 | -3.37·[min(Relative strength 7d, Up vs down volatility 24h)] -3.91·[(Distance from 7d mean - News tone 24h)] +1.19·[Variance ratio (Hurst proxy) × News: Adoption & partnerships] +0.22·[max(Funding 7d avg, Hour sin)] (every 1d) | 1.47 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 2.71 | 2% | +0.0% | 0.00 |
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

Species teams on the test window: neural +0.0%; formula -0.2%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| News: Lawsuits & fraud | low | 25 | +0.09% | 0.98x |
| Implied minus realised vol | high | 33 | -0.09% | 0.90x |
| Implied minus realised vol | low | 259 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Hacks & exploits | high | 64 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.78x |
| News: Regulation | low | 61 | +0.04% | 0.99x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

499 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 386 |
| val drawdown | big losses in practice | 62 |
| exposure | barely trading | 340 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 330 |
| months won | one lucky month carrying the rest | 499 |
| up and down markets | only winning in one market direction | 404 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 338 |
| t-stat | returns not clearly above zero | 499 |
| both coin groups | edge on only a few coins | 447 |
| early and late | edge in only one stretch of time | 468 |
| reality check | luck from trying thousands of genomes (White's reality check) | 499 |
| beats null | scores luck alone reaches on scrambled history | 447 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 22.15 | 0.00 | 2.50 |
| style | 0.00 | 0.00 | 3.32 |

## What works with what (ledger after 53 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+11.78); Long/short account ratio + Stablecoin supply 7d change (+3.48); Long/short account ratio + News: Adoption & partnerships (+2.43); BTC implied vol (DVOL) + Stablecoin supply 7d change (+1.66); Long/short account ratio + News: Hacks & exploits (+1.17); Long/short account ratio + S&P 500 5d return (+0.70).

Did not work: Return 3d + Return 4h (-228.76); MACD hist + Return 1d (-225.03); Ichimoku tenkan-kijun + Return 3d (-182.57); DI+ minus DI- + Volatility regime (-182.00); Elliott phase cos + MACD hist (-148.87); Return 1h + Return 3d (-146.64).

**Placebo check:** moon-phase inputs rank 48 and 74 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, News: Adoption & partnerships, Volatility of volatility, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 790 | 35.39 | -11.28 |
| 1 | 860 | 48.83 | -13.04 |
| 2 | 660 | 0.65 | -3.00 |
| 3 | 2320 | 12.96 | -6.93 |
| 4 | 1080 | 5.29 | -3.00 |
| 5 | 1590 | 15.49 | -7.33 |
| 6 | 800 | -2.90 | -3.00 |
| 7 | 2770 | 12.66 | -0.84 |
| 8 | 800 | -2.90 | -3.00 |
| 9 | 1000 | 0.04 | -3.00 |
