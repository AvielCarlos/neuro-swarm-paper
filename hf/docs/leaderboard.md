# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.12.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 3.08 | 0.0% |
| Buy & hold, all 6 equal weight | +6.4% | 3.02 | 10.6% |
| Buy & hold, BTC | +4.1% | 2.01 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 1.50 | 1.20 | 1.80 | 0.03 | 0.0% | +0.0% | 3.08 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | style | 1.44 | 1.81 | 1.08 | 0.08 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | past best | formula | 1.57 | 3.14 | 0.00 | 0.20 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 4 | past best | formula | 0.93 | 1.86 | 0.00 | 0.06 | 3.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 5 | past best | formula | 0.99 | 1.97 | 0.00 | 0.07 | 0.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 6 | past best | formula | 0.20 | 0.39 | 0.00 | 0.01 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 7 | past best | formula | 0.20 | 0.00 | 0.41 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 8 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 9 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe 0.00, 13% positive. Correlation between validation score and test Sharpe: 0.05 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Return 7d | 0.00 |
| Regression projection 3d->1d | 0.00 |
| Regression projection 14d->3d | 0.00 |
| News tone 24h | 0.00 |
| Funding 7d avg | 0.00 |
| Market dispersion | 0.00 |
| Funding carry vs market | 0.00 |
| Options skew 25d | 0.00 |
| OBV trend | 0.00 |
| Coinbase premium shift | 0.00 |
| Fear & Greed level | 0.00 |
| Weekday sin | 0.00 |
| Same-hour seasonality 60d | 0.00 |
| Stablecoin supply 7d change | 0.00 |
| Volatility regime | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 3.08, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.62·[10y yield 5d change] +10.76·[BTC implied vol (DVOL) when Moon phase cos (placebo) > 0] -0.54·[News: Hacks & exploits] -1.63·[Halving cycle sin when Regression slope 14d > 0] (every bar) | 1.50 | 2% | +0.0% | 3.08 |
| 2 | +3.69·[(US dollar 5d change - News: Adoption & partnerships)] -2.29·[(Funding rate - US dollar 5d change)] +1.75·[Regression slope 3d × Nasdaq 5d return] +2.73·[Moon phase cos (placebo)] (every 1d) | 1.57 | 1% | +0.0% | 0.00 |
| 3 | +4.00·[Return 1d] -0.32·[Wikipedia attention 7d change when Coinbase premium vs market > 0] -5.07·[max(News: ETF & institutional, Wikipedia attention 7d change)] -2.62·[S&P 500 20d return] (every 1d) | 0.93 | 1% | +0.0% | 0.00 |
| 4 | +2.55·[(Nasdaq 5d return - Implied minus realised vol)] -1.89·[Halving cycle sin] -4.08·[(Elliott phase cos - Moon phase cos (placebo))] +1.42·[min(Volume surprise, DI+ minus DI-)] (every 1d) | 0.99 | 1% | +0.0% | 0.00 |
| 5 | -0.60·[Regression slope 14d when Skewness 7d > 0] +2.31·[max(Nasdaq 5d return, Return 12h)] -1.53·[max(Regression slope 14d, BTC hash rate 14d change)] +2.28·[max(Volatility of volatility, Market dispersion)] (every 1d) | 0.20 | 1% | +0.0% | 0.00 |
| 6 | -1.49·[(Regression slope 14d - Relative strength 7d)] -1.27·[Buying pressure 1h when Cascade shock (decaying) > 0] +3.25·[Permutation entropy 2d when Distance from 1d mean > 0] +0.13·[Weekday sin × Relative strength 1d] (every 1d) | 0.20 | 1% | +0.0% | 0.00 |
| 7 | -0.58·[max(Moon phase sin (placebo), 10y yield 5d change)] +6.85·[DI+ minus DI- when Trade size surprise > 0] +3.46·[Return 1h × Stablecoin supply 7d change] +11.27·[max(Margin longs vs shorts 7d change, Return 4h)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +1.84·[max(Return 4h, S&P 500 20d return)] +7.67·[RSI when Regression slope 3d > 0] +2.57·[MACD hist × Relative strength 1d] +13.34·[max(Elliott leg extension, Ichimoku cloud distance)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +0.09·[max(Elliott leg extension, News tone shift (24h vs 7d))] +5.96·[DI+ minus DI- × Up vs down volatility 24h] +2.51·[DI+ minus DI- × Ichimoku cloud distance] +16.10·[Ichimoku tenkan-kijun] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +0.19·[VIX 5d change when Up vs down volatility 24h > 0] +6.18·[Volume surprise × Elliott leg extension] +2.96·[Return 12h × Stablecoin supply 7d change] +11.97·[Relative strength 7d when ADX trend strength > 0] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 1.44 | 2% | +0.0% | 0.00 |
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
| val Sharpe | weak practice score | 412 |
| val drawdown | big losses in practice | 28 |
| exposure | barely trading | 316 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 309 |
| months won | one lucky month carrying the rest | 499 |
| up and down markets | only winning in one market direction | 417 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 308 |
| t-stat | returns not clearly above zero | 497 |
| both coin groups | edge on only a few coins | 408 |
| early and late | edge in only one stretch of time | 436 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 493 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 15.26 | 0.00 | 1.93 |
| style | 0.00 | 0.00 | 1.87 |

## What works with what (ledger after 48 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+26.54); Long/short account ratio + Stablecoin supply 7d change (+7.85); Long/short account ratio + News: Adoption & partnerships (+5.48); BTC implied vol (DVOL) + Stablecoin supply 7d change (+3.74); Long/short account ratio + News: Hacks & exploits (+2.64); Long/short account ratio + S&P 500 5d return (+1.59).

Did not work: Ichimoku tenkan-kijun + Regression slope 3d (-169.46); DI+ minus DI- + Ichimoku cloud distance (-157.47); Donchian position + MACD hist (-154.03); Ichimoku cloud distance + Return 4h (-148.52); Halving cycle sin + Ichimoku tenkan-kijun (-148.22); Donchian position + Ichimoku tenkan-kijun (-146.28).

**Placebo check:** moon-phase inputs rank 62 and 82 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, News: Adoption & partnerships, Volatility of volatility, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 850 | 38.01 | -13.04 |
| 11 | 940 | 41.40 | -10.46 |
| 12 | 660 | -2.90 | -3.00 |
| 13 | 1460 | 15.75 | -6.35 |
| 14 | 980 | 4.38 | -3.00 |
| 15 | 2020 | 10.14 | -3.00 |
| 16 | 640 | -1.10 | -3.00 |
| 17 | 1990 | 11.58 | -5.35 |
| 18 | 640 | -1.38 | -3.00 |
| 19 | 690 | -0.60 | -3.00 |
