# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.57.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +3.1% | 1.63 | 10.6% |
| Buy & hold, BTC | +1.9% | 1.09 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 3 (formula) | formula | 2.79 | 2.61 | 2.97 | 0.13 | 1.7% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 2 | HF 5m 3 (formula) | formula | 2.95 | 2.19 | 3.71 | 0.09 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m 3 (formula) | formula | 2.80 | 3.10 | 2.50 | 0.21 | 1.2% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 4 | HF 5m 3 (formula) | formula | 2.04 | 1.98 | 2.11 | 0.06 | 2.5% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 5 | past best | style | 2.72 | 3.00 | 2.44 | 0.24 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 5m 3 (formula) | formula | 1.94 | 1.46 | 2.42 | 0.04 | 1.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 5m 3 (formula) | formula | 2.71 | 2.59 | 2.83 | 0.14 | 1.1% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 8 | HF 5m styles 7 (formula) | formula | 1.98 | 1.81 | 2.16 | 0.06 | 0.2% | +0.3% | 4.91 | 0.3% | 3% | -0.01 | 2% |
| 9 | HF 5m styles 7 (formula) | formula | 2.04 | 2.87 | 1.21 | 0.18 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m 3 (formula) | formula | 1.85 | 2.68 | 1.02 | 0.15 | 0.8% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m 3 (formula) | formula | 2.02 | 0.71 | 3.34 | 0.01 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 5m 3 (formula) | formula | 1.93 | 2.60 | 1.26 | 0.14 | 1.2% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 13 | HF 5m 3 (formula) | formula | 2.10 | 1.75 | 2.45 | 0.06 | 1.1% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 2.15 | 2.10 | 2.20 | 0.09 | 0.3% | +0.0% | 0.00 | 0.0% | 7% | 0.00 | 0% |
| 15 | HF 5m 3 (formula) | formula | 1.82 | 1.84 | 1.81 | 0.06 | 0.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |

Across all 299 hall-of-fame genomes: median test Sharpe 0.00, 10% positive. Correlation between validation score and test Sharpe: 0.37 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Hour sin | 0.00 |
| Permutation entropy 2d | 0.00 |
| Return 1d | 0.00 |
| BTC hash rate 14d change | 0.00 |
| News: Hacks & exploits | 0.00 |
| Stablecoin supply 7d change | 0.00 |
| Same-hour seasonality 60d | 0.00 |
| Daily pivot distance | 0.00 |
| News: Regulation | 0.00 |
| Last 15 min push | 0.00 |
| BTC on-chain transactions 7d change | 0.00 |
| S&P 500 5d return | 0.00 |
| Kurtosis 7d | 0.00 |
| Implied minus realised vol | 0.00 |
| Binance volume surprise | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.88·[Coin Wikipedia attention] -0.28·[Spot ETF net flows 5d] +0.38·[Buying pressure 4h × Fear & Greed level] -1.94·[min(Bollinger %B, Coinbase premium vs market)] (every 1d) | 2.79 | 5% | +0.0% | 0.00 |
| 2 | -1.62·[Halving cycle cos when Long/short account ratio > 0] -1.66·[Autocorrelation 3d when Donchian position > 0] -0.55·[Same-hour seasonality 60d] -1.11·[US dollar 5d change × Implied minus realised vol] (every 1d) | 2.95 | 2% | +0.0% | 0.00 |
| 3 | -8.90·[(Ichimoku cloud distance - S&P 500 5d return)] -4.58·[min(Moon phase cos (placebo), Fear & Greed level)] -1.80·[Return 1d when Coin Wikipedia attention > 0] +4.82·[min(Regression projection 3d->1d, News: Regulation)] (every 1d) | 2.80 | 5% | +0.0% | 0.00 |
| 4 | -9.41·[min(DI+ minus DI-, XS rank 1d return)] -1.97·[(Skewness 7d - News: ETF & institutional)] -8.58·[Return 1h × Funding carry vs market] +8.40·[S&P 500 20d return × Volume surprise] (every 1d) | 2.04 | 6% | +0.0% | 0.00 |
| 5 | -1.04·[Halving cycle sin × Fear & Greed 7d change] -2.13·[Nasdaq 5d return × Return 7d] +2.55·[max(VIX 5d change, Stablecoin supply 7d change)] -3.61·[10y yield 5d change] (every 1d) | 1.94 | 2% | +0.0% | 0.00 |
| 6 | -2.35·[(XS rank 1d return - News: Hacks & exploits)] -7.78·[Implied minus realised vol] -1.00·[Daily pivot distance] -2.32·[max(BTC buying pressure 4h, Funding rate)] (every 1d) | 2.71 | 3% | +0.0% | 0.00 |
| 7 | +1.58·[Donchian position × Coinbase premium shift] +1.01·[Binance volume surprise] -2.76·[max(Ichimoku tenkan-kijun, US dollar 5d change)] +0.19·[max(BTC hash rate 14d change, XS rank 1d return)] (every 1d) | 1.98 | 3% | +0.3% | 4.91 |
| 8 | +0.36·[Correlation to BTC 7d × Buying pressure 4h] +2.59·[10y yield 5d change × Regression slope 3d] -2.04·[min(Lag gap vs BTC 4h, DeFi TVL 7d change)] +2.22·[max(Return 3d, Elliott leg extension)] (every 1d) | 2.04 | 2% | +0.0% | 0.00 |
| 9 | -13.46·[BTC 1d move × Hour cos] -7.31·[Trend 30d (vol-scaled)] -1.64·[min(ADX trend strength, Trade size surprise)] -5.97·[Correlation to BTC 7d × BTC hash rate 14d change] (every 1d) | 1.85 | 2% | +0.0% | 0.00 |
| 10 | -4.60·[(Return 12h - Ichimoku tenkan-kijun)] -0.41·[Fear & Greed 7d change × Ichimoku cloud distance] -2.98·[max(MACD hist, Volume surprise)] -2.87·[max(BTC implied vol (DVOL), Headline volume 24h)] (every 1d) | 2.02 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 2.72 | 2% | +0.0% | 0.00 |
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
| HF 5m styles (all 5m) | +0.1% | +0.1% | +0.1% | +0.1% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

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

499 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 403 |
| val drawdown | big losses in practice | 46 |
| exposure | barely trading | 370 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 334 |
| months won | one lucky month carrying the rest | 499 |
| up and down markets | only winning in one market direction | 437 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 369 |
| t-stat | returns not clearly above zero | 499 |
| both coin groups | edge on only a few coins | 464 |
| early and late | edge in only one stretch of time | 467 |
| reality check | luck from trying thousands of genomes (White's reality check) | 499 |
| beats null | scores luck alone reaches on scrambled history | 416 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 11.69 | 0.00 | 3.32 |
| style | 0.00 | 0.00 | 3.10 |

## What works with what (ledger after 51 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+16.30); Long/short account ratio + Stablecoin supply 7d change (+4.82); Long/short account ratio + News: Adoption & partnerships (+3.37); BTC implied vol (DVOL) + Stablecoin supply 7d change (+2.30); Long/short account ratio + News: Hacks & exploits (+1.62); Long/short account ratio + S&P 500 5d return (+0.97).

Did not work: MACD hist + Return 1d (-311.45); Ichimoku tenkan-kijun + Return 3d (-252.70); DI+ minus DI- + Volatility regime (-251.90); Elliott phase cos + MACD hist (-206.05); Return 1h + Return 3d (-202.97); DI+ minus DI- + RSI (-199.96).

**Placebo check:** moon-phase inputs rank 43 and 81 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Relative strength 1d, Coin news mentions 7d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 620 | 42.85 | -13.45 |
| 1 | 640 | 45.34 | -12.94 |
| 2 | 510 | -2.90 | -3.00 |
| 3 | 1840 | 6.72 | -1.26 |
| 4 | 720 | -2.90 | -3.00 |
| 5 | 1590 | 11.92 | -8.57 |
| 6 | 820 | -2.90 | -3.00 |
| 7 | 2620 | 7.60 | -1.91 |
| 8 | 810 | 4.36 | -3.00 |
| 9 | 1010 | 5.78 | -3.00 |
