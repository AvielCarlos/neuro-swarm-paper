# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-28 to 2026-12-08 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-08 to 2026-12-22** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 1.23.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.2% | -2.48 | 0.6% |
| Buy & hold, all 6 equal weight | -2.7% | -0.90 | 14.6% |
| Buy & hold, BTC | -4.8% | -1.73 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 3.09 | 3.42 | 2.76 | 0.25 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 2.64 | 1.95 | 3.32 | 0.06 | 1.4% | -1.1% | -2.45 | 3.0% | 2% | 0.00 | 27% |
| 3 | HF 15m formulas 15 (formula) | formula | 2.26 | 2.42 | 2.11 | 0.11 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 2.42 | 2.91 | 1.94 | 0.17 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | past best | formula | 1.97 | 1.19 | 2.75 | 0.03 | 0.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 15 (formula) | formula | 1.75 | 0.87 | 2.63 | 0.02 | 0.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 15m formulas 15 (formula) | formula | 1.18 | 1.13 | 1.22 | 0.02 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 15m formulas 15 (formula) | formula | 1.71 | 2.12 | 1.31 | 0.09 | 0.6% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 9 | past best | formula | 1.13 | 1.11 | 1.14 | 0.03 | 0.1% | +0.0% | 2.25 | 0.0% | 2% | 0.00 | 0% |
| 10 | past best | style | 1.02 | 1.12 | 0.92 | 0.03 | 0.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | past best | formula | 1.62 | 0.00 | 3.24 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 12 | HF 15m formulas 15 (formula) | formula | 1.54 | 0.00 | 3.08 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 13 | HF 15m formulas 15 (formula) | formula | 1.46 | 2.92 | 0.00 | 0.16 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 14 | past best | formula | 1.41 | 2.82 | 0.00 | 0.17 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 15 | HF 15m formulas 15 (formula) | formula | 1.20 | 2.40 | 0.00 | 0.12 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe 1.19, 64% positive. Correlation between validation score and test Sharpe: 0.48 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| Hour cos | 1.00 |
| Elliott leg extension | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 20d return | 1.00 |
| Funding 7d avg | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.2% return, Sharpe -2.48, max drawdown 0.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -7.65·[(Hour cos - Nasdaq 5d return)] -3.04·[min(Hour cos, Ichimoku cloud distance)] -4.64·[News tone 24h × XS rank 30d return] -2.16·[Regression projection 3d->1d when News: Hacks & exploits > 0] | 3.09 | 2% | +0.0% | 0.00 |
| 2 | +0.87·[max(Fear & Greed level, Weekday cos)] -0.36·[Open interest 1d change] -0.54·[Spot ETF net flows 5d × Elliott leg vs prior same-dir] -0.22·[Wikipedia attention 7d change] | 2.64 | 2% | -1.1% | -2.45 |
| 3 | +2.23·[min(Implied minus realised vol, Kurtosis 7d)] -2.31·[min(Permutation entropy 2d, Same-hour seasonality 60d)] +2.37·[max(BTC 1d move, Headline volume 24h)] -1.77·[Funding carry vs market] | 2.26 | 2% | +0.0% | 0.00 |
| 4 | -0.18·[BTC 1d move] +17.01·[(Spot ETF net flows 5d - Funding carry vs market)] +2.82·[min(Stablecoin supply 7d change, Coin Wikipedia attention)] -1.13·[max(Funding 7d avg, ADX trend strength)] | 2.42 | 2% | +0.0% | 0.00 |
| 5 | -0.46·[(Buying pressure 24h - S&P 500 5d return)] -2.98·[min(Halving cycle cos, Trend 30d (vol-scaled))] +1.28·[max(XS rank 30d return, BTC buying pressure 4h)] | 1.97 | 2% | +0.0% | 0.00 |
| 6 | -1.70·[US dollar 5d change × S&P 500 20d return] -0.77·[(DI+ minus DI- - Coin Wikipedia attention)] -3.43·[News: Fed & macro] +0.43·[Coinbase premium vs market when Volatility of volatility > 0] | 1.75 | 2% | +0.0% | 0.00 |
| 7 | -0.26·[max(News tone 24h, Fear & Greed level)] -2.44·[(News: Fed & macro - Implied minus realised vol)] -3.64·[(Market dispersion - Last 15 min push)] -6.93·[min(Donchian position, Kaufman efficiency)] | 1.18 | 2% | +0.0% | 0.00 |
| 8 | -8.87·[BTC 1d move] -1.30·[max(Ichimoku cloud distance, News: Lawsuits & fraud)] -1.80·[Long/short account ratio] -1.69·[(Coin news mentions 7d - Weekday cos)] | 1.71 | 4% | +0.0% | 0.00 |
| 9 | -0.62·[10y yield 5d change] +10.76·[BTC implied vol (DVOL) when Moon phase cos (placebo) > 0] -0.54·[News: Hacks & exploits] -1.63·[Halving cycle sin when Regression slope 14d > 0] | 1.13 | 2% | +0.0% | 2.25 |
| 10 | -1.03·[Regression projection 14d->3d × DI+ minus DI-] +3.68·[(Open interest 1d change - Coinbase premium shift)] +0.29·[max(Hour cos, Relative strength 1d)] -2.96·[max(Donchian position, Stablecoin supply 7d change)] | 1.62 | 1% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout | Past best | 1.02 | 2% | +0.0% | 0.00 |
| 2 | +13.09·DCA (buy the dip) +9.40·Funding carry +7.07·Pairs / relative value -6.24·Momentum rotation +4.91·BTC lead-lag | Past best | 0.52 | 1% | +0.0% | 0.00 |
| 3 | +6.91·Trend-following -3.64·Moving-average trend -2.87·Grid +1.42·DCA (buy the dip) -1.34·Momentum rotation | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +6.91·Trend-following -4.25·Moving-average trend -2.84·Grid +1.61·DCA (buy the dip) -1.23·RSI reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +21.04·Trend-following -11.73·Moving-average trend +4.72·Grid +4.59·Mean reversion +2.47·RSI reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +22.81·Trend-following -11.90·Moving-average trend +8.50·Grid +5.57·Funding carry +3.35·Mean reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +23.80·Trend-following -12.30·Moving-average trend +7.60·Grid +6.43·Funding carry +4.98·Momentum rotation | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +23.05·Trend-following -10.96·Moving-average trend +8.41·Grid +6.43·Funding carry +3.86·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +23.05·Trend-following -11.12·Moving-average trend +6.78·Grid +6.43·Funding carry +4.46·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +42.63·Trend-following -13.04·Moving-average trend +7.28·Funding carry +5.45·Cascade fade +2.62·RSI reversion | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 15m formulas (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +12.6%; formula -0.2%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 31 | -0.20% | 0.79x |
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.21x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| News: Lawsuits & fraud | low | 26 | +0.09% | 1.01x |
| Implied minus realised vol | low | 257 | -0.09% | 2.02x |
| News: Hacks & exploits | high | 64 | +0.07% | 1.20x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Adoption & partnerships | low | 46 | -0.06% | 0.94x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.77x |
| News: Regulation | low | 61 | +0.04% | 0.98x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 225 |
| val drawdown | big losses in practice | 224 |
| exposure | barely trading | 141 |
| months won | one lucky month carrying the rest | 470 |
| up and down markets | only winning in one market direction | 241 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 137 |
| t-stat | returns not clearly above zero | 486 |
| both coin groups | edge on only a few coins | 244 |
| early and late | edge in only one stretch of time | 423 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 332 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -8.85 (Sharpe 2.43). **The bar for real genomes: val score above -8.85.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | -18.70 | 27.54 | 3.65 |
| formula | 0.00 | 15.38 | 4.55 |
| style | 0.00 | 0.00 | 1.50 |

## What works with what (ledger after 41 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+82.79); Fear & Greed 7d change + Long/short account ratio (+47.96); Long/short account ratio + Stablecoin supply 7d change (+24.49); DeFi TVL 7d change + Long/short account ratio (+17.60); Long/short account ratio + News: Adoption & partnerships (+17.09); BTC implied vol (DVOL) + Stablecoin supply 7d change (+11.66).

Did not work: Hour sin + Ichimoku tenkan-kijun (-450.15); Spot ETF net flows 5d + VIX level (-131.99); BTC 1d move + Regression slope 14d (-113.43); Funding carry vs market + Spot ETF net flows 5d (-105.99); BTC 1d move + Return 1d (-103.99); Open interest 1d change + Same-hour seasonality 60d (-103.68).

**Placebo check:** moon-phase inputs rank 65 and 72 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Nasdaq 5d return, Coin news mentions 7d, Options skew 25d, News: Fed & macro, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 1800 | 56.34 | -17.68 |
| 11 | 1840 | 71.29 | -20.37 |
| 12 | 1810 | -7.42 | -7.04 |
| 13 | 3780 | 21.39 | -3.00 |
| 14 | 3180 | 27.17 | -8.42 |
| 15 | 7860 | 3.77 | -1.19 |
| 16 | 2250 | 35.22 | -9.13 |
| 17 | 7400 | 26.18 | -3.00 |
| 18 | 2270 | 18.73 | -10.16 |
| 19 | 3330 | 18.34 | -8.76 |
