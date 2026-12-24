# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.23.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.0% | -0.02 | 0.0% |
| Buy & hold, all 6 equal weight | +5.5% | 2.62 | 10.6% |
| Buy & hold, BTC | +4.4% | 2.10 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | style | 1.70 | 2.05 | 1.36 | 0.11 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 1.78 | 3.55 | 0.00 | 0.28 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 3 | past best | formula | 1.64 | 3.28 | 0.00 | 0.24 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 0.85 | 1.70 | 0.00 | 0.05 | 0.4% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 5 | past best | formula | 0.60 | 0.00 | 1.20 | 0.00 | 0.3% | -0.0% | -0.01 | 0.2% | 1% | 0.00 | 0% |
| 6 | past best | formula | 0.53 | 0.32 | 0.74 | 0.01 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | past best | formula | 0.40 | 0.80 | 0.00 | 0.02 | 0.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 8 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 9 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe 0.00, 10% positive. Correlation between validation score and test Sharpe: 0.13 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC buying pressure 4h | 0.00 |
| Return 4h | 0.00 |
| Spot ETF net flows 5d | 0.00 |
| Volatility regime | 0.00 |
| Funding carry vs market | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| S&P 500 20d return | 0.00 |
| Donchian position | 0.00 |
| News tone 24h | 0.00 |
| Hour cos | 0.00 |
| MACD hist | 0.00 |
| VIX 5d change | 0.00 |
| S&P 500 5d return | 0.00 |
| BTC on-chain transactions 7d change | 0.00 |
| BTC hash rate 14d change | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.0% return, Sharpe -0.02, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +3.69·[(US dollar 5d change - News: Adoption & partnerships)] -2.29·[(Funding rate - US dollar 5d change)] +1.75·[Regression slope 3d × Nasdaq 5d return] +2.73·[Moon phase cos (placebo)] (every 1d) | 1.78 | 1% | +0.0% | 0.00 |
| 2 | +4.51·[min(Relative strength 1d, Regression projection 3d->1d)] +2.96·[Market dispersion × Regression slope 3d] +0.32·[min(Variance ratio (Hurst proxy), BTC hash rate 14d change)] +0.07·[max(Moon phase sin (placebo), Regression projection 14d->3d)] (every 1d) | 1.64 | 2% | +0.0% | 0.00 |
| 3 | -2.91·[(VIX 5d change - BTC implied vol (DVOL))] -2.90·[News: Lawsuits & fraud] +0.77·[(Return 7d - Wikipedia attention 7d change)] -7.02·[OBV trend] (every 1d) | 0.85 | 1% | +0.0% | 0.00 |
| 4 | -0.49·[min(Kurtosis 7d, Regression slope 14d)] +1.41·[(Variance ratio (Hurst proxy) - Coin Wikipedia attention)] +2.00·[max(Volatility of volatility, News: Lawsuits & fraud)] +3.50·[Margin longs vs shorts 7d change when Binance volume surprise > 0] (every 4h) | 0.60 | 1% | -0.0% | -0.01 |
| 5 | -0.48·[Halving cycle cos] -1.41·[max(Funding carry vs market, VIX level)] +1.69·[(DI+ minus DI- - Regression projection 14d->3d)] (every 1d) | 0.53 | 2% | +0.0% | 0.00 |
| 6 | +4.00·[Return 1d] -0.32·[Wikipedia attention 7d change when Coinbase premium vs market > 0] -5.07·[max(News: ETF & institutional, Wikipedia attention 7d change)] -2.62·[S&P 500 20d return] (every 1d) | 0.40 | 1% | +0.0% | 0.00 |
| 7 | -0.60·[Regression slope 14d when Skewness 7d > 0] +2.31·[max(Nasdaq 5d return, Return 12h)] -1.53·[max(Regression slope 14d, BTC hash rate 14d change)] +2.28·[max(Volatility of volatility, Market dispersion)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 8 | -1.49·[(Regression slope 14d - Relative strength 7d)] -1.27·[Buying pressure 1h when Cascade shock (decaying) > 0] +3.25·[Permutation entropy 2d when Distance from 1d mean > 0] +0.13·[Weekday sin × Relative strength 1d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | -0.58·[max(Moon phase sin (placebo), 10y yield 5d change)] +6.85·[DI+ minus DI- when Trade size surprise > 0] +3.46·[Return 1h × Stablecoin supply 7d change] +11.27·[max(Margin longs vs shorts 7d change, Return 4h)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +1.84·[max(Return 4h, S&P 500 20d return)] +7.67·[RSI when Regression slope 3d > 0] +2.57·[MACD hist × Relative strength 1d] +13.34·[max(Elliott leg extension, Ichimoku cloud distance)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 1.70 | 2% | +0.0% | 0.00 |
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

Species teams on the test window: neural +0.0%; formula -0.0%; style +0.0%.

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
| val Sharpe | weak practice score | 449 |
| val drawdown | big losses in practice | 54 |
| exposure | barely trading | 301 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 373 |
| months won | one lucky month carrying the rest | 500 |
| up and down markets | only winning in one market direction | 457 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 294 |
| t-stat | returns not clearly above zero | 500 |
| both coin groups | edge on only a few coins | 466 |
| early and late | edge in only one stretch of time | 478 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 493 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 25.80 | 0.00 | 2.37 |
| style | 0.00 | 0.00 | 2.12 |

## What works with what (ledger after 49 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+22.56); Long/short account ratio + Stablecoin supply 7d change (+6.67); Long/short account ratio + News: Adoption & partnerships (+4.66); BTC implied vol (DVOL) + Stablecoin supply 7d change (+3.18); Long/short account ratio + News: Hacks & exploits (+2.24); Long/short account ratio + S&P 500 5d return (+1.35).

Did not work: Bollinger %B + Return 4h (-163.00); Ichimoku tenkan-kijun + Return 3d (-156.04); DI+ minus DI- + RSI (-148.21); DI+ minus DI- + Ichimoku cloud distance (-148.06); Ichimoku tenkan-kijun + Regression slope 3d (-144.04); Return 12h + Return 1d (-132.49).

**Placebo check:** moon-phase inputs rank 61 and 81 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, News: Adoption & partnerships, Volatility of volatility, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 650 | 39.61 | -13.45 |
| 1 | 740 | 53.81 | -13.91 |
| 2 | 500 | -2.90 | -3.00 |
| 3 | 1620 | 10.73 | -6.37 |
| 4 | 710 | -2.90 | -3.00 |
| 5 | 2190 | 13.74 | -9.08 |
| 6 | 960 | 9.31 | -3.00 |
| 7 | 3160 | 12.99 | -5.73 |
| 8 | 960 | -2.90 | -3.00 |
| 9 | 1370 | 7.05 | -3.00 |
