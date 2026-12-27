# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-03 to 2026-12-13 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-13 to 2026-12-27** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.24.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | -4.61 | 0.1% |
| Buy & hold, all 6 equal weight | +4.4% | 2.19 | 10.6% |
| Buy & hold, BTC | +2.7% | 1.44 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 0.68 | 1.36 | 0.00 | 0.03 | 0.3% | -0.4% | -4.61 | 0.7% | 1% | 0.01 | 1% |
| 2 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 3 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 4 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 5 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 6 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 7 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 8 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 9 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 281 hall-of-fame genomes: median test Sharpe 0.00, 11% positive. Correlation between validation score and test Sharpe: 0.27 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Permutation entropy 2d | 0.00 |
| Funding carry vs market | 0.00 |
| Nasdaq 5d return | 0.00 |
| News: Hacks & exploits | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Hour cos | 0.00 |
| Buying pressure 4h | 0.00 |
| Return 1d | 0.00 |
| Donchian position | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Bollinger %B | 0.00 |
| Headline volume 24h | 0.00 |
| OBV trend | 0.00 |
| News tone 24h | 0.00 |
| Same-hour seasonality 60d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.1% return, Sharpe -4.61, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.64·[max(Market dispersion, Nasdaq 5d return)] +0.88·[min(Trend 30d (vol-scaled), Regression projection 14d->3d)] -2.18·[min(News: ETF & institutional, News: Lawsuits & fraud)] -2.65·[Skewness 7d] (every 1d) | 0.68 | 1% | -0.4% | -4.61 |
| 2 | -0.75·[S&P 500 20d return × News: Regulation] +0.39·[max(Implied minus realised vol, Stablecoin supply 7d change)] +1.11·[(Options skew 25d - XS rank 1d return)] -0.88·[Moon phase cos (placebo) × OBV trend] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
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
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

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
| Implied minus realised vol | high | 46 | -0.05% | 0.78x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Hacker News crypto attention | low | 43 | -0.03% | 1.05x |

## Luck filter (every check a genome must pass before it can go live)

481 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 384 |
| val drawdown | big losses in practice | 85 |
| exposure | barely trading | 282 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 347 |
| months won | one lucky month carrying the rest | 480 |
| up and down markets | only winning in one market direction | 404 |
| deflated Sharpe | best-of-many-tries luck | 481 |
| enough trades | too few bets to judge | 281 |
| t-stat | returns not clearly above zero | 477 |
| both coin groups | edge on only a few coins | 402 |
| early and late | edge in only one stretch of time | 440 |
| reality check | luck from trying thousands of genomes (White's reality check) | 481 |
| beats null | scores luck alone reaches on scrambled history | 480 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | - | 0.00 |
| formula | 0.00 | - | 1.37 |
| style | 0.00 | - | 0.00 |

## What works with what (ledger after 79 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.04); Long/short account ratio + S&P 500 5d return (+0.01); Coin news mentions 7d + Long/short account ratio (+0.00); 10y yield 5d change + S&P 500 20d return (+0.00); Long/short account ratio + Return 4h (+0.00); Hour cos + VIX level (+0.00).

Did not work: DI+ minus DI- + Regression slope 3d (-197.14); Regression projection 14d->3d + S&P 500 5d return (-190.92); News: Adoption & partnerships + Return 1h (-188.18); Permutation entropy 2d + XS rank 1d return (-172.26); Coin Wikipedia attention + Return 3d (-171.38); News tone shift (24h vs 7d) + Permutation entropy 2d (-164.45).

**Placebo check:** moon-phase inputs rank 5 and 26 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 430 | 41.55 | -13.06 |
| 1 | 470 | 44.08 | -12.28 |
| 2 | 360 | -2.90 | -3.00 |
| 3 | 1690 | 16.81 | -7.46 |
| 4 | 420 | 3.73 | -3.00 |
| 5 | 1300 | 11.98 | -6.08 |
| 6 | 630 | -2.90 | -3.00 |
| 7 | 2110 | 19.26 | -6.95 |
| 8 | 640 | 18.29 | -3.00 |
| 9 | 690 | 7.97 | -3.00 |
