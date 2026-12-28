# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 1.57.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 2.44 | 0.1% |
| Buy & hold, all 6 equal weight | +4.5% | 2.23 | 7.4% |
| Buy & hold, BTC | +4.8% | 2.28 | 8.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 1.98 | 0.43 | 3.53 | 0.01 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 1.63 | 0.00 | 3.26 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 3 | past best | formula | 1.65 | 3.36 | -0.06 | 0.25 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 4 | past best | formula | 0.77 | 1.55 | 0.00 | 0.04 | 0.1% | +0.2% | 2.44 | 0.4% | 1% | -0.01 | 2% |
| 5 | past best | formula | 0.60 | 1.21 | 0.00 | 0.03 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 6 | past best | formula | 1.39 | 2.77 | 0.00 | 0.16 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 7 | past best | formula | 0.44 | 0.88 | 0.00 | 0.02 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | past best | formula | 0.34 | 0.68 | 0.00 | 0.01 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 282 hall-of-fame genomes: median test Sharpe 0.00, 23% positive. Correlation between validation score and test Sharpe: -0.62 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Quarter-hour buying pressure 4h | 0.00 |
| Permutation entropy 2d | 0.00 |
| Bollinger %B | 0.00 |
| News: Hacks & exploits | 0.00 |
| Nasdaq 5d return | 0.00 |
| Market dispersion | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Kurtosis 7d | 0.00 |
| Hour cos | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Hacker News crypto attention | 0.00 |
| Return 1d | 0.00 |
| Buying pressure 4h | 0.00 |
| Return 4h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 2.44, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +4.69·[min(Trade size surprise, Coin news tone 7d)] +1.35·[Coinbase premium shift when Hour sin > 0] +1.04·[min(Coin Wikipedia attention, Spot ETF net flows 5d)] +5.67·[News tone 24h × Return 7d] (every 1d) | 1.98 | 2% | +0.0% | 0.00 |
| 2 | -0.57·[Kaufman efficiency × Elliott phase sin] +2.97·[Correlation to BTC 7d] -0.49·[US dollar 5d change when Fear & Greed 7d change > 0] +0.75·[Ichimoku cloud distance when Headline volume 24h > 0] (every 1d) | 1.63 | 1% | +0.0% | 0.00 |
| 3 | +2.65·[(News tone 24h - News: ETF & institutional)] +2.25·[Cascade shock (decaying) when Hour sin > 0] +2.65·[Ichimoku cloud distance when MACD hist > 0] +5.81·[Weekday sin] (every 1d) | 1.65 | 1% | +0.0% | 0.00 |
| 4 | -2.41·[Weekday cos × News: ETF & institutional] +0.40·[(News: Hacks & exploits - Cascade shock (decaying))] +7.26·[min(Elliott phase sin, Halving cycle cos)] (every 1d) | 0.77 | 1% | +0.2% | 2.44 |
| 5 | -0.97·[min(Volatility of volatility, Implied minus realised vol)] +1.66·[min(Ichimoku cloud distance, US dollar 5d change)] -0.87·[min(Distance from 1d mean, Return 12h)] -0.35·[XS rank 1d return × Kaufman efficiency] (every 1d) | 0.60 | 1% | +0.0% | 0.00 |
| 6 | +7.09·[Regression projection 14d->3d] +4.17·[min(Bollinger %B, Spot ETF net flows 5d)] +2.68·[(News: ETF & institutional - BTC 1h move)] -0.34·[News: Hacks & exploits × News: Regulation] (every 1d) | 1.39 | 1% | +0.0% | 0.00 |
| 7 | -2.69·[Donchian position × Funding 7d avg] +5.07·[max(Elliott leg extension, Skewness 7d)] -3.41·[Hour cos when Regression slope 14d > 0] +1.99·[Regression projection 14d->3d] (every 4h) | 0.44 | 2% | +0.0% | 0.00 |
| 8 | +7.05·[Market dispersion when Lag gap vs BTC 4h > 0] +3.70·[max(News tone 24h, Daily pivot distance)] +4.66·[min(Long/short account ratio, Cascade shock (decaying))] +2.83·[Elliott leg vs prior same-dir × Daily pivot distance] (every 1d) | 0.34 | 2% | +0.0% | 0.00 |
| 9 | +1.36·[max(Ichimoku cloud distance, Variance ratio (Hurst proxy))] -3.08·[(News: Hacks & exploits - Regression slope 14d)] +0.26·[min(Return 12h, DI+ minus DI-)] +1.29·[Ichimoku tenkan-kijun when Coin news mentions 7d > 0] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | -2.51·[Distance from 1d mean when Halving cycle cos > 0] -0.55·[max(Distance from 7d mean, Daily pivot distance)] +0.52·[(Fibonacci level gap - BTC on-chain transactions 7d change)] +11.13·[S&P 500 20d return] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +17.94·Moving-average trend -11.41·Mean reversion +6.53·DCA (buy the dip) -5.26·BTC lead-lag +2.73·Breakout (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +15.64·Moving-average trend +12.51·Pairs / relative value -11.46·Mean reversion +7.35·RSI reversion -4.94·Cascade fade (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +15.64·Moving-average trend +12.51·Pairs / relative value -11.04·Mean reversion +7.35·RSI reversion +6.52·DCA (buy the dip) (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +16.86·Pairs / relative value +13.00·Moving-average trend -10.60·Mean reversion -8.79·BTC lead-lag +7.81·RSI reversion (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +16.89·Moving-average trend +15.39·Pairs / relative value -11.01·Mean reversion -8.57·BTC lead-lag +8.35·RSI reversion (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +10.19·Breakout -4.37·Cascade fade +3.94·Moving-average trend -2.83·Short-term reversal +2.08·Pairs / relative value (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +7.88·Moving-average trend +7.26·Breakout +4.72·Pairs / relative value -3.66·Funding carry -2.79·Grid (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +18.84·Breakout -8.90·Momentum rotation +6.41·Moving-average trend +5.59·Mean reversion -4.69·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +13.38·Breakout +8.90·Mean reversion +5.80·Moving-average trend +4.51·BTC lead-lag -2.43·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +17.05·Breakout -10.70·Grid +9.06·Mean reversion +7.70·Moving-average trend -4.50·DCA (buy the dip) (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
| Long/short account ratio | low | 19 | +0.12% | 1.23x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| Implied minus realised vol | low | 255 | -0.08% | 2.01x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.89x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| News: Hacks & exploits | high | 68 | +0.05% | 1.21x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Headline volume 24h | high | 86 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

482 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 410 |
| val drawdown | big losses in practice | 80 |
| exposure | barely trading | 284 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 334 |
| months won | one lucky month carrying the rest | 482 |
| up and down markets | only winning in one market direction | 435 |
| deflated Sharpe | best-of-many-tries luck | 482 |
| enough trades | too few bets to judge | 282 |
| t-stat | returns not clearly above zero | 481 |
| both coin groups | edge on only a few coins | 418 |
| early and late | edge in only one stretch of time | 441 |
| reality check | luck from trying thousands of genomes (White's reality check) | 482 |
| beats null | scores luck alone reaches on scrambled history | 474 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 2.46 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 103 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Weekday sin + XS rank 30d return (+0.00); Moon phase sin (placebo) + Spot ETF net flows 5d (+0.00); BTC implied vol (DVOL) + Coin news mentions 7d (+0.00); News: Fed & macro + News: Lawsuits & fraud (+0.00); S&P 500 5d return + Spot ETF net flows 5d (+0.00).

Did not work: Same-hour seasonality 60d + Stablecoin supply 7d change (-175.75); Fibonacci level gap + Up vs down volatility 24h (-133.63); Ichimoku tenkan-kijun + Margin longs vs shorts 7d change (-130.49); Relative strength 7d + Up vs down volatility 24h (-125.36); Fibonacci level gap + Return 3d (-125.23); Ichimoku cloud distance + Permutation entropy 2d (-120.51).

**Placebo check:** moon-phase inputs rank 24 and 60 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 800 | 39.87 | -15.50 |
| 1 | 790 | 46.17 | -15.31 |
| 2 | 630 | -1.39 | -3.00 |
| 3 | 2060 | 24.09 | -9.25 |
| 4 | 970 | -2.90 | -3.00 |
| 5 | 700 | 22.64 | -9.20 |
| 6 | 450 | 17.12 | -3.00 |
| 7 | 2080 | 4.96 | -7.93 |
| 8 | 450 | -2.90 | -3.00 |
| 9 | 420 | -2.90 | -3.00 |
