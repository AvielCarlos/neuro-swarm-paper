# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.60.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +2.3% | 1.29 | 9.0% |
| Buy & hold, BTC | +3.1% | 1.57 | 9.8% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 1.63 | 1.59 | 1.68 | 0.05 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 2.11 | 0.00 | 4.22 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | past best | formula | 1.03 | 0.00 | 2.06 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 4 | past best | formula | 0.77 | 0.00 | 1.55 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 5 | past best | formula | 1.49 | 0.00 | 2.97 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 6 | past best | formula | 0.37 | 0.74 | 0.00 | 0.02 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 7 | past best | formula | 1.92 | 2.20 | 1.65 | 0.09 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | past best | formula | 0.93 | 1.85 | 0.00 | 0.06 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 9 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 285 hall-of-fame genomes: median test Sharpe 0.00, 1% positive. Correlation between validation score and test Sharpe: 0.75 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Nasdaq 5d return | 0.00 |
| Permutation entropy 2d | 0.00 |
| Coinbase premium vs market | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| News: Hacks & exploits | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Hour cos | 0.00 |
| Return 1d | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| OBV trend | 0.00 |
| Kurtosis 7d | 0.00 |
| Hacker News crypto attention | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Buying pressure vs market 24h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +4.15·[min(Hour cos, Return 7d)] +1.96·[min(Permutation entropy 2d, Weekday cos)] -0.51·[OBV trend × Ichimoku tenkan-kijun] +5.66·[Margin longs vs shorts 7d change when Funding rate > 0] (every 1d) | 1.63 | 2% | +0.0% | 0.00 |
| 2 | +0.86·[Correlation to BTC 7d] -1.48·[Moon phase cos (placebo)] +2.18·[(Distance from 7d mean - Funding 7d avg)] -0.14·[Skewness 7d when Regression slope 3d > 0] (every 1d) | 2.11 | 2% | +0.0% | 0.00 |
| 3 | +4.02·[max(Hour cos, Weekday cos)] +1.58·[max(Coinbase premium vs market, Buying pressure 1h)] +1.74·[min(Ichimoku tenkan-kijun, Skewness 7d)] +2.81·[Weekday cos] (every 1d) | 1.03 | 1% | +0.0% | 0.00 |
| 4 | +1.02·[(Funding carry vs market - Coin Wikipedia attention)] -4.01·[max(Buying pressure 24h, News: Adoption & partnerships)] +2.78·[VIX level] (every 1d) | 0.77 | 1% | +0.0% | 0.00 |
| 5 | -0.28·[(Same-hour seasonality 60d - News: Lawsuits & fraud)] +0.88·[Permutation entropy 2d] -0.53·[min(Elliott phase cos, Buying pressure 1h)] +3.30·[Regression projection 3d->1d] (every 1d) | 1.49 | 1% | +0.0% | 0.00 |
| 6 | -2.10·[Elliott leg vs prior same-dir × News: Hacks & exploits] +0.26·[Fear & Greed level × Regression slope 14d] +1.84·[Fear & Greed level × Headline volume 24h] +4.25·[Hour sin when Donchian position > 0] (every 1d) | 0.37 | 1% | +0.0% | 0.00 |
| 7 | -0.75·[max(Return 1h, Halving cycle sin)] +1.04·[min(Ichimoku cloud distance, MACD hist)] -2.26·[Elliott leg vs prior same-dir when Volatility regime > 0] -1.34·[(Hacker News crypto attention - Hour cos)] (every 4h) | 1.92 | 2% | +0.0% | 0.00 |
| 8 | -3.27·[Buying pressure 24h] +2.96·[Long/short account ratio when Volatility of volatility > 0] -0.98·[(Hour cos - Moon phase cos (placebo))] +2.42·[S&P 500 20d return × S&P 500 5d return] (every 1d) | 0.93 | 1% | +0.0% | 0.00 |
| 9 | +2.30·[Kurtosis 7d × News: ETF & institutional] +1.53·[BTC on-chain transactions 7d change when Regression projection 14d->3d > 0] +5.06·[max(Kaufman efficiency, Regression slope 14d)] +5.17·[max(Volume surprise, S&P 500 5d return)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +1.07·[Regression slope 3d when Long/short account ratio > 0] +1.20·[BTC implied vol (DVOL) × Distance from 1d mean] -1.17·[News tone shift (24h vs 7d) × OBV trend] +4.24·[MACD hist × Daily pivot distance] (every 1d) | 0.13 | 1% | +0.0% | 0.00 |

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
| HF 15m (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 15m formulas (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |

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
| News: Hacks & exploits | high | 68 | +0.05% | 1.22x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.05x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Headline volume 24h | high | 85 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

485 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 395 |
| val drawdown | big losses in practice | 103 |
| exposure | barely trading | 286 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 360 |
| months won | one lucky month carrying the rest | 471 |
| up and down markets | only winning in one market direction | 402 |
| deflated Sharpe | best-of-many-tries luck | 485 |
| enough trades | too few bets to judge | 285 |
| t-stat | returns not clearly above zero | 471 |
| both coin groups | edge on only a few coins | 414 |
| early and late | edge in only one stretch of time | 432 |
| reality check | luck from trying thousands of genomes (White's reality check) | 484 |
| beats null | scores luck alone reaches on scrambled history | 477 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 1.61 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 98 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); News: Regulation + S&P 500 5d return (+0.00); Weekday sin + XS rank 30d return (+0.00); Moon phase sin (placebo) + Spot ETF net flows 5d (+0.00); Distance from 1d mean + Fear & Greed level (+0.00); BTC implied vol (DVOL) + Coin news mentions 7d (+0.00).

Did not work: DI+ minus DI- + Donchian position (-167.60); Donchian position + Regression slope 3d (-102.02); ADX trend strength + Return 3d (-101.57); Donchian position + Ichimoku tenkan-kijun (-95.80); Return 12h + Return 3d (-94.12); Ichimoku tenkan-kijun + Regression projection 3d->1d (-91.26).

**Placebo check:** moon-phase inputs rank 6 and 30 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Relative strength 1d, Coin news mentions 7d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 710 | 47.06 | -16.05 |
| 11 | 770 | 43.54 | -13.87 |
| 12 | 650 | -2.90 | -3.00 |
| 13 | 1500 | 21.76 | -8.95 |
| 14 | 1020 | 8.62 | -3.00 |
| 15 | 2050 | 12.83 | -4.92 |
| 16 | 620 | -2.90 | -3.00 |
| 17 | 2120 | 16.42 | -5.52 |
| 18 | 620 | -2.90 | -3.00 |
| 19 | 690 | -2.90 | -3.00 |
