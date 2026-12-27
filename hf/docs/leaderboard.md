# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-03 to 2026-12-13 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-13 to 2026-12-27** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.89.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | -3.94 | 0.1% |
| Buy & hold, all 6 equal weight | +3.2% | 1.69 | 10.6% |
| Buy & hold, BTC | +1.5% | 0.94 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 0.63 | 1.26 | 0.00 | 0.03 | 0.4% | -0.3% | -3.94 | 0.6% | 1% | 0.01 | 1% |
| 2 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 3 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 4 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 5 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 6 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 7 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 8 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 9 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 283 hall-of-fame genomes: median test Sharpe 0.00, 20% positive. Correlation between validation score and test Sharpe: 0.43 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Permutation entropy 2d | 0.00 |
| Buying pressure 1h | 0.00 |
| Nasdaq 5d return | 0.00 |
| Hour cos | 0.00 |
| News: Hacks & exploits | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Headline volume 24h | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Bollinger %B | 0.00 |
| Coinbase premium vs market | 0.00 |
| Lag gap vs BTC 4h | 0.00 |
| Distance from 1d mean | 0.00 |
| Return 1d | 0.00 |
| Funding carry vs market | 0.00 |
| Buying pressure 4h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.1% return, Sharpe -3.07, max drawdown 0.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.64·[max(Market dispersion, Nasdaq 5d return)] +0.88·[min(Trend 30d (vol-scaled), Regression projection 14d->3d)] -2.18·[min(News: ETF & institutional, News: Lawsuits & fraud)] -2.65·[Skewness 7d] (every 1d) | 0.63 | 1% | -0.3% | -3.94 |
| 2 | -0.75·[S&P 500 20d return × News: Regulation] +0.39·[max(Implied minus realised vol, Stablecoin supply 7d change)] +1.11·[(Options skew 25d - XS rank 1d return)] -0.88·[Moon phase cos (placebo) × OBV trend] (every 1d) | 0.00 | 0% | +0.0% | 0.27 |
| 3 | +0.48·[Nasdaq 5d return × Return 12h] -0.20·[Fibonacci level gap] +2.11·[Ichimoku cloud distance] +1.51·[Stablecoin supply 7d change] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +10.05·[(Bollinger %B - News: ETF & institutional)] -0.94·[Moon phase cos (placebo) × BTC hash rate 14d change] +5.07·[(DI+ minus DI- - Coin news mentions 7d)] +1.63·[Volatility of volatility] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +2.59·[(Elliott phase sin - Ichimoku cloud distance)] +2.48·[max(Cascade shock (decaying), Variance ratio (Hurst proxy))] +4.38·[Elliott leg extension] +1.34·[XS rank 1d return when Permutation entropy 2d > 0] (every 1h) | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +2.25·[Elliott leg extension × Funding carry vs market] +2.30·[max(News tone shift (24h vs 7d), Autocorrelation 3d)] +4.46·[Stablecoin supply 7d change] +0.99·[XS rank 1d return when Donchian position > 0] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +1.90·[Bollinger %B when News: Lawsuits & fraud > 0] +1.71·[(Moon phase cos (placebo) - News: Lawsuits & fraud)] -1.22·[MACD hist × BTC buying pressure 4h] +0.69·[Kurtosis 7d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +13.14·[Elliott phase sin] +2.23·[S&P 500 20d return] +2.31·[max(Coinbase premium vs market, Coin news tone 7d)] +6.30·[US dollar 5d change] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +16.58·[Kaufman efficiency] -0.62·[min(Market dispersion, OBV trend)] +4.82·[max(Relative strength 7d, Buying pressure 4h)] +1.12·[min(News tone shift (24h vs 7d), Hour sin)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +12.93·[(DI+ minus DI- - Permutation entropy 2d)] +0.80·[Headline volume 24h when Coin news mentions 7d > 0] +3.16·[min(Elliott leg vs prior same-dir, Relative strength 7d)] -2.48·[Funding carry vs market] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +10.19·Breakout -4.37·Cascade fade +3.94·Moving-average trend -2.83·Short-term reversal +2.08·Pairs / relative value (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +7.88·Moving-average trend +7.26·Breakout +4.72·Pairs / relative value -3.66·Funding carry -2.79·Grid (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +18.84·Breakout -8.90·Momentum rotation +6.41·Moving-average trend +5.59·Mean reversion -4.69·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +13.38·Breakout +8.90·Mean reversion +5.80·Moving-average trend +4.51·BTC lead-lag -2.43·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +17.05·Breakout -10.70·Grid +9.06·Mean reversion +7.70·Moving-average trend -4.50·DCA (buy the dip) (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +13.79·Breakout +6.01·Moving-average trend -5.18·Grid +5.02·BTC lead-lag +4.64·Mean reversion (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +13.41·Breakout -10.87·Grid +7.78·Moving-average trend +5.49·Mean reversion +3.97·BTC lead-lag (every 1d) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +13.43·Breakout +7.33·Moving-average trend +6.05·Mean reversion -5.12·Grid +3.61·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +13.34·Breakout +7.89·Moving-average trend +5.92·Mean reversion -5.07·Cascade fade -3.82·DCA (buy the dip) (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +11.77·Breakout -6.69·Grid +6.04·Moving-average trend +5.52·Mean reversion +4.01·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 15m formulas (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula -0.1%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.13x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.89x |
| Implied minus realised vol | low | 256 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.22x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Hacker News crypto attention | low | 43 | -0.03% | 1.05x |
| Headline volume 24h | high | 85 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

483 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 367 |
| val drawdown | big losses in practice | 105 |
| exposure | barely trading | 241 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 294 |
| months won | one lucky month carrying the rest | 483 |
| up and down markets | only winning in one market direction | 371 |
| deflated Sharpe | best-of-many-tries luck | 483 |
| enough trades | too few bets to judge | 240 |
| t-stat | returns not clearly above zero | 471 |
| both coin groups | edge on only a few coins | 345 |
| early and late | edge in only one stretch of time | 368 |
| reality check | luck from trying thousands of genomes (White's reality check) | 482 |
| beats null | scores luck alone reaches on scrambled history | 482 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 1.29 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 80 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.03); Long/short account ratio + S&P 500 5d return (+0.01); Coin news mentions 7d + Long/short account ratio (+0.00); 10y yield 5d change + S&P 500 20d return (+0.00); Long/short account ratio + Return 4h (+0.00); Hour cos + VIX level (+0.00).

Did not work: DI+ minus DI- + Regression slope 3d (-171.90); Regression projection 14d->3d + S&P 500 5d return (-162.28); News: Adoption & partnerships + Return 1h (-159.95); Permutation entropy 2d + XS rank 1d return (-150.44); Elliott phase sin + News tone 24h (-145.80); Coin Wikipedia attention + Return 3d (-145.67).

**Placebo check:** moon-phase inputs rank 6 and 30 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 400 | 43.87 | -14.40 |
| 11 | 440 | 41.77 | -17.13 |
| 12 | 370 | -0.32 | -3.00 |
| 13 | 570 | 25.94 | -5.78 |
| 14 | 430 | 14.19 | -10.77 |
| 15 | 3350 | 16.72 | -4.89 |
| 16 | 960 | -0.86 | -3.00 |
| 17 | 3400 | 21.13 | -5.58 |
| 18 | 940 | -2.90 | -3.00 |
| 19 | 1360 | 14.99 | -3.00 |
