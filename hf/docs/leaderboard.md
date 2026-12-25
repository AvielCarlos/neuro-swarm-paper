# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.72.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.1% | 3.42 | 0.1% |
| Buy & hold, all 6 equal weight | +7.1% | 3.29 | 10.6% |
| Buy & hold, BTC | +6.0% | 2.72 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 3.92 | 3.93 | 3.91 | 0.38 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 5m 3 (formula) | formula | 3.12 | 3.95 | 2.29 | 0.38 | 1.3% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 2.09 | 1.26 | 2.93 | 0.03 | 1.4% | +0.7% | 3.46 | 0.7% | 6% | -0.01 | 7% |
| 4 | past best | style | 2.46 | 2.98 | 1.93 | 0.24 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m styles 7 (formula) | formula | 3.52 | 4.23 | 2.81 | 0.45 | 0.4% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 6 | HF 5m styles 7 (formula) | formula | 2.13 | 2.86 | 1.40 | 0.17 | 1.8% | +0.2% | 4.29 | 0.2% | 7% | 0.00 | 1% |
| 7 | HF 5m 3 (formula) | formula | 2.09 | 2.06 | 2.12 | 0.08 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 5m 3 (formula) | formula | 1.98 | 1.71 | 2.25 | 0.05 | 0.8% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 2.02 | 2.34 | 1.70 | 0.10 | 2.9% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 10 | HF 5m styles 7 (formula) | formula | 1.70 | 1.86 | 1.54 | 0.07 | 0.9% | +0.9% | 4.65 | 0.8% | 7% | 0.02 | 2% |
| 11 | HF 5m styles 7 (formula) | formula | 2.28 | 1.47 | 3.09 | 0.04 | 0.2% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 12 | HF 5m styles 7 (formula) | formula | 2.19 | 2.84 | 1.54 | 0.17 | 0.9% | +0.2% | 3.37 | 0.2% | 6% | 0.00 | 1% |
| 13 | past best | formula | 1.96 | 1.92 | 2.00 | 0.07 | 0.6% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 2.03 | 2.60 | 1.46 | 0.14 | 0.9% | +0.6% | 4.58 | 0.6% | 7% | 0.01 | 1% |
| 15 | HF 5m 3 (formula) | formula | 1.93 | 1.55 | 2.31 | 0.04 | 0.4% | -0.5% | -6.91 | 0.5% | 3% | -0.00 | 7% |

Across all 295 hall-of-fame genomes: median test Sharpe 0.00, 5% positive. Correlation between validation score and test Sharpe: 0.58 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Return 3d | 0.00 |
| BTC on-chain transactions 7d change | 0.00 |
| Elliott phase cos | 0.00 |
| Regression projection 3d->1d | 0.00 |
| RSI | 0.00 |
| Daily pivot distance | 0.00 |
| S&P 500 5d return | 0.00 |
| Funding 7d avg | 0.00 |
| XS rank 1d return | 0.00 |
| Wikipedia crypto attention | 0.00 |
| Open interest 1d change | 0.00 |
| Buying pressure 4h | 0.00 |
| Coinbase premium shift | 0.00 |
| Hour sin | 0.00 |
| BTC hash rate 14d change | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.2% return, Sharpe 4.00, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.18·[min(Funding 7d avg, Stablecoin supply 7d change)] +0.19·[min(Fibonacci level gap, Coin Wikipedia attention)] +1.90·[Nasdaq 5d return × Fear & Greed level] +1.57·[BTC implied vol (DVOL) when Funding carry vs market > 0] (every 1d) | 3.92 | 2% | +0.0% | 0.00 |
| 2 | -3.10·[RSI × Ichimoku cloud distance] +3.67·[Return 4h when Same-hour seasonality 60d > 0] -0.45·[Regression projection 14d->3d when Hour cos > 0] +2.39·[max(Bollinger %B, Funding 7d avg)] (every 1d) | 3.12 | 4% | +0.0% | 0.00 |
| 3 | +2.37·[Volatility of volatility when BTC on-chain transactions 7d change > 0] +0.21·[Regression projection 14d->3d × Halving cycle sin] +11.77·[max(Return 4h, S&P 500 20d return)] -1.68·[(Fear & Greed 7d change - Return 7d)] (every 1d) | 2.09 | 6% | +0.7% | 3.46 |
| 4 | +4.95·[Regression projection 14d->3d] +6.87·[(Regression slope 3d - Implied minus realised vol)] +13.07·[Return 3d × Autocorrelation 3d] +1.43·[(Regression slope 14d - News: Adoption & partnerships)] (every 1d) | 3.52 | 5% | +0.0% | 0.00 |
| 5 | +1.94·[10y yield 5d change] +5.69·[Elliott leg vs prior same-dir × Funding carry vs market] +12.26·[Return 4h when XS rank 30d return > 0] -0.44·[min(Coin news mentions 7d, 10y yield 5d change)] (every 1d) | 2.13 | 7% | +0.2% | 4.29 |
| 6 | +4.36·[min(Return 12h, DeFi TVL 7d change)] +0.66·[max(DeFi TVL 7d change, Moon phase cos (placebo))] +3.10·[(Permutation entropy 2d - News: Lawsuits & fraud)] +3.37·[News tone shift (24h vs 7d) × Autocorrelation 3d] (every 1d) | 2.09 | 2% | +0.0% | 0.00 |
| 7 | +5.96·[Return 4h when Autocorrelation 3d > 0] +6.49·[min(Regression slope 14d, 10y yield 5d change)] +1.45·[Funding 7d avg] -1.42·[(Halving cycle cos - News: Fed & macro)] (every 1d) | 1.98 | 2% | +0.0% | 0.00 |
| 8 | +0.91·[max(Hour cos, BTC implied vol (DVOL))] -4.94·[Skewness 7d × Hour sin] +13.00·[Return 4h when Elliott phase cos > 0] +2.13·[News tone 24h] (every 1d) | 2.02 | 5% | +0.0% | 0.00 |
| 9 | +0.33·[(Same-hour seasonality 60d - Weekday sin)] +0.29·[max(Relative strength 1d, Autocorrelation 3d)] +11.09·[max(Return 4h, Nasdaq 5d return)] +0.48·[Kaufman efficiency × Return 1d] (every 1d) | 1.70 | 7% | +0.9% | 4.65 |
| 10 | -1.61·[(Elliott leg extension - Hacker News crypto attention)] +7.55·[RSI when Moon phase sin (placebo) > 0] +12.28·[Ichimoku cloud distance when Regression slope 14d > 0] +0.21·[(Variance ratio (Hurst proxy) - News: Lawsuits & fraud)] (every 1d) | 2.28 | 6% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 2.46 | 2% | +0.0% | 0.00 |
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
| HF 5m styles (all 5m) | +0.3% | +0.3% | +0.3% | +0.3% |

Species teams on the test window: neural +0.0%; formula +0.2%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| Implied minus realised vol | high | 33 | -0.09% | 0.90x |
| News: Lawsuits & fraud | low | 25 | +0.08% | 0.97x |
| Implied minus realised vol | low | 259 | -0.08% | 2.01x |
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

495 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 345 |
| val drawdown | big losses in practice | 7 |
| exposure | barely trading | 414 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 283 |
| months won | one lucky month carrying the rest | 495 |
| up and down markets | only winning in one market direction | 364 |
| deflated Sharpe | best-of-many-tries luck | 495 |
| enough trades | too few bets to judge | 373 |
| t-stat | returns not clearly above zero | 495 |
| both coin groups | edge on only a few coins | 421 |
| early and late | edge in only one stretch of time | 410 |
| reality check | luck from trying thousands of genomes (White's reality check) | 495 |
| beats null | scores luck alone reaches on scrambled history | 405 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 34.20 | 0.00 | 2.88 |
| style | 0.00 | 0.00 | 3.03 |

## What works with what (ledger after 55 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+8.51); Long/short account ratio + Stablecoin supply 7d change (+2.52); Long/short account ratio + News: Adoption & partnerships (+1.76); BTC implied vol (DVOL) + Stablecoin supply 7d change (+1.20); Long/short account ratio + News: Hacks & exploits (+0.85); Long/short account ratio + S&P 500 5d return (+0.51).

Did not work: Elliott leg vs prior same-dir + Return 3d (-167.11); Return 3d + Return 4h (-165.28); MACD hist + Return 1d (-162.58); Elliott leg extension + Return 7d (-143.75); Ichimoku tenkan-kijun + Return 3d (-131.91); DI+ minus DI- + Volatility regime (-131.50).

**Placebo check:** moon-phase inputs rank 38 and 51 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, News: Adoption & partnerships, Volatility of volatility, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 710 | 19.17 | -12.90 |
| 1 | 860 | 47.50 | -12.89 |
| 2 | 650 | 0.20 | -3.00 |
| 3 | 2520 | 3.93 | -1.20 |
| 4 | 1040 | -2.90 | -3.00 |
| 5 | 1780 | 14.75 | -6.95 |
| 6 | 810 | -2.90 | -3.00 |
| 7 | 3140 | 4.05 | -1.53 |
| 8 | 830 | -2.90 | -3.00 |
| 9 | 990 | 2.73 | -3.00 |
