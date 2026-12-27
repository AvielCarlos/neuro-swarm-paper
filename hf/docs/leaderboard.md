# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-03 to 2026-12-13 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-13 to 2026-12-27** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.76.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +5.2% | 2.53 | 10.0% |
| Buy & hold, BTC | +4.3% | 2.07 | 11.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.53 | 2.82 | 2.24 | 0.16 | 1.8% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 0.61 | 0.00 | 1.22 | 0.00 | 0.5% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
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

Across all 289 hall-of-fame genomes: median test Sharpe 0.00, 16% positive. Correlation between validation score and test Sharpe: 0.35 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| News: Hacks & exploits | 0.00 |
| Hour cos | 0.00 |
| Nasdaq 5d return | 0.00 |
| Permutation entropy 2d | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Hacker News crypto attention | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Buying pressure 4h | 0.00 |
| Coinbase premium vs market | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Bollinger %B | 0.00 |
| Correlation to BTC 7d | 0.00 |
| Skewness 7d | 0.00 |
| Variance ratio (Hurst proxy) | 0.00 |
| Open interest 1d change | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +2.32·[(Regression slope 3d - Implied minus realised vol)] +1.14·[Return 1h × Coinbase premium shift] +0.17·[Regression slope 14d] -1.69·[Regression projection 14d->3d] (every 1d) | 2.53 | 2% | +0.0% | 0.00 |
| 2 | +1.38·[Regression slope 14d × Headline volume 24h] -0.32·[Margin longs vs shorts 7d change when News tone shift (24h vs 7d) > 0] +3.10·[Coinbase premium shift when VIX 5d change > 0] +1.67·[Elliott leg extension] (every 1d) | 0.61 | 1% | +0.0% | 0.00 |
| 3 | -2.90·[min(Headline volume 24h, Coin news tone 7d)] -1.01·[max(Moon phase sin (placebo), Market dispersion)] -2.76·[min(Correlation to BTC 7d, Cascade shock (decaying))] +0.54·[Kaufman efficiency × Trend 30d (vol-scaled)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 4 | -2.73·[(Stablecoin supply 7d change - Regression slope 3d)] +1.14·[max(Weekday cos, Wikipedia crypto attention)] -2.40·[Wikipedia crypto attention × Funding rate] +1.21·[(Elliott phase sin - Halving cycle sin)] (every 1d) | 0.38 | 1% | +0.0% | 0.00 |
| 5 | -0.62·[(DI+ minus DI- - Halving cycle cos)] +0.35·[Nasdaq 5d return] +1.62·[min(Fear & Greed 7d change, BTC 1h move)] +5.35·[Regression slope 3d] (every 1d) | 0.67 | 1% | +0.0% | 0.00 |
| 6 | -2.71·[Regression projection 14d->3d] +3.61·[max(Kaufman efficiency, Long/short account ratio)] -1.82·[XS rank 30d return] +5.32·[Weekday cos] (every 1d) | 0.19 | 1% | +0.0% | 0.00 |
| 7 | +0.51·[Lag gap vs BTC 4h] +2.33·[min(Distance from 1d mean, Volatility of volatility)] -1.88·[min(Coin news mentions 7d, DI+ minus DI-)] +5.47·[Regression slope 3d] (every 1d) | -0.43 | 0% | +0.0% | 0.00 |
| 8 | -1.10·[Implied minus realised vol] +2.23·[Ichimoku tenkan-kijun when BTC 1h move > 0] +1.01·[Ichimoku cloud distance × Lag gap vs BTC 4h] +1.86·[min(Binance volume surprise, Relative strength 1d)] (every 1d) | -0.22 | 1% | +0.0% | 0.00 |
| 9 | -0.10·[min(Up vs down volatility 24h, Relative strength 1d)] +0.40·[10y yield 5d change × VIX level] -0.11·[max(Funding 7d avg, Nasdaq 5d return)] +2.51·[Regression projection 3d->1d] (every 1d) | 0.44 | 1% | +0.0% | 0.00 |
| 10 | -1.48·[Regression slope 14d when Variance ratio (Hurst proxy) > 0] -0.25·[(Halving cycle sin - Options skew 25d)] -1.14·[Return 4h when Kaufman efficiency > 0] -1.34·[Last 15 min push] (every 1d) | 0.91 | 2% | +0.0% | 0.00 |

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

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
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

489 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 429 |
| val drawdown | big losses in practice | 126 |
| exposure | barely trading | 233 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 293 |
| months won | one lucky month carrying the rest | 485 |
| up and down markets | only winning in one market direction | 429 |
| deflated Sharpe | best-of-many-tries luck | 489 |
| enough trades | too few bets to judge | 232 |
| t-stat | returns not clearly above zero | 482 |
| both coin groups | edge on only a few coins | 405 |
| early and late | edge in only one stretch of time | 426 |
| reality check | luck from trying thousands of genomes (White's reality check) | 489 |
| beats null | scores luck alone reaches on scrambled history | 487 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 0.00 | 0.00 |
| formula | - | 0.00 | 0.97 |
| style | - | 0.00 | 0.00 |

## What works with what (ledger after 84 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.02); Coin news mentions 7d + Long/short account ratio (+0.00); 10y yield 5d change + S&P 500 20d return (+0.00); Hour cos + VIX level (+0.00); News: Regulation + S&P 500 5d return (+0.00); Regression projection 14d->3d + VIX level (+0.00).

Did not work: Moon phase sin (placebo) + News tone shift (24h vs 7d) (-556.99); Autocorrelation 3d + News tone shift (24h vs 7d) (-410.62); Fear & Greed level + Long/short account ratio (-313.88); Fibonacci level gap + News tone shift (24h vs 7d) (-225.06); News tone shift (24h vs 7d) + Permutation entropy 2d (-220.13); Halving cycle sin + News tone shift (24h vs 7d) (-211.00).

**Placebo check:** moon-phase inputs rank 21 and 38 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 480 | 43.92 | -14.03 |
| 11 | 480 | 50.29 | -12.89 |
| 12 | 360 | -2.90 | -3.00 |
| 13 | 570 | 12.19 | -9.91 |
| 14 | 430 | 29.95 | -10.15 |
| 15 | 2990 | 20.32 | -7.13 |
| 16 | 820 | 23.07 | -3.00 |
| 17 | 3010 | 22.02 | -7.29 |
| 18 | 820 | -2.90 | -3.00 |
| 19 | 1040 | 17.81 | -3.00 |
