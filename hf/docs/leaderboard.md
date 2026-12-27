# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-03 to 2026-12-13 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-13 to 2026-12-27** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.70.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +5.0% | 2.43 | 10.0% |
| Buy & hold, BTC | +4.2% | 2.04 | 11.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 1.33 | 0.54 | 2.13 | 0.01 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 0.64 | 0.00 | 1.29 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 3 | past best | formula | 1.09 | -0.04 | 2.22 | 0.00 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 0.09 | 0.00 | 0.18 | 0.00 | 0.4% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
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

Across all 276 hall-of-fame genomes: median test Sharpe 0.00, 10% positive. Correlation between validation score and test Sharpe: 0.38 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Permutation entropy 2d | 0.00 |
| Nasdaq 5d return | 0.00 |
| Hour cos | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| News: Hacks & exploits | 0.00 |
| Buying pressure 4h | 0.00 |
| Return 4h | 0.00 |
| Funding carry vs market | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Headline volume 24h | 0.00 |
| Halving cycle sin | 0.00 |
| Hacker News crypto attention | 0.00 |
| News tone 24h | 0.00 |
| Spot ETF net flows 5d | 0.00 |
| Donchian position | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.16·[Variance ratio (Hurst proxy) × Same-hour seasonality 60d] +1.14·[(S&P 500 20d return - Donchian position)] +1.04·[(XS rank 1d return - Skewness 7d)] +4.57·[min(Elliott leg extension, Buying pressure 24h)] (every 1d) | 1.33 | 2% | +0.0% | 0.00 |
| 2 | +2.32·[(Regression slope 3d - Implied minus realised vol)] +1.14·[Return 1h × Coinbase premium shift] +0.17·[Regression slope 14d] -1.69·[Regression projection 14d->3d] (every 1d) | 0.64 | 1% | +0.0% | 0.00 |
| 3 | -5.23·[News: Hacks & exploits] +2.06·[Fear & Greed level] +2.86·[max(Return 7d, BTC on-chain transactions 7d change)] +2.13·[max(Autocorrelation 3d, Correlation to BTC 7d)] (every 1d) | 1.09 | 2% | +0.0% | 0.00 |
| 4 | -1.10·[Implied minus realised vol] +2.23·[Ichimoku tenkan-kijun when BTC 1h move > 0] +1.01·[Ichimoku cloud distance × Lag gap vs BTC 4h] +1.86·[min(Binance volume surprise, Relative strength 1d)] (every 1d) | 0.09 | 1% | +0.0% | 0.00 |
| 5 | -2.90·[min(Headline volume 24h, Coin news tone 7d)] -1.01·[max(Moon phase sin (placebo), Market dispersion)] -2.76·[min(Correlation to BTC 7d, Cascade shock (decaying))] +0.54·[Kaufman efficiency × Trend 30d (vol-scaled)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +1.38·[Regression slope 14d × Headline volume 24h] -0.32·[Margin longs vs shorts 7d change when News tone shift (24h vs 7d) > 0] +3.10·[Coinbase premium shift when VIX 5d change > 0] +1.67·[Elliott leg extension] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 7 | -1.48·[Regression slope 14d when Variance ratio (Hurst proxy) > 0] -0.25·[(Halving cycle sin - Options skew 25d)] -1.14·[Return 4h when Kaufman efficiency > 0] -1.34·[Last 15 min push] (every 1d) | -0.01 | 1% | +0.0% | 0.00 |
| 8 | -0.80·[(News tone 24h - Fibonacci level gap)] +2.74·[min(Lag gap vs BTC 4h, 10y yield 5d change)] -2.93·[Kurtosis 7d when Correlation to BTC 7d > 0] +1.91·[Volatility of volatility] (every 1d) | 0.06 | 1% | +0.0% | 0.00 |
| 9 | -2.73·[(Stablecoin supply 7d change - Regression slope 3d)] +1.14·[max(Weekday cos, Wikipedia crypto attention)] -2.40·[Wikipedia crypto attention × Funding rate] +1.21·[(Elliott phase sin - Halving cycle sin)] (every 1d) | 0.13 | 1% | +0.0% | 0.00 |
| 10 | -0.75·[Permutation entropy 2d when Moon phase sin (placebo) > 0] +4.45·[Halving cycle sin × News: Adoption & partnerships] -0.37·[(Volatility regime - DeFi TVL 7d change)] +2.10·[Elliott phase cos when Daily pivot distance > 0] (every 1d) | 1.17 | 2% | +0.0% | 0.00 |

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

476 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 424 |
| val drawdown | big losses in practice | 111 |
| exposure | barely trading | 262 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 331 |
| months won | one lucky month carrying the rest | 475 |
| up and down markets | only winning in one market direction | 421 |
| deflated Sharpe | best-of-many-tries luck | 476 |
| enough trades | too few bets to judge | 261 |
| t-stat | returns not clearly above zero | 474 |
| both coin groups | edge on only a few coins | 404 |
| early and late | edge in only one stretch of time | 435 |
| reality check | luck from trying thousands of genomes (White's reality check) | 476 |
| beats null | scores luck alone reaches on scrambled history | 472 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 0.00 | 0.00 |
| formula | - | 0.00 | 0.24 |
| style | - | 0.00 | 0.00 |

## What works with what (ledger after 83 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.02); Long/short account ratio + S&P 500 5d return (+0.01); Coin news mentions 7d + Long/short account ratio (+0.00); 10y yield 5d change + S&P 500 20d return (+0.00); Hour cos + VIX level (+0.00); News: Regulation + S&P 500 5d return (+0.00).

Did not work: Moon phase sin (placebo) + News tone shift (24h vs 7d) (-329.37); Autocorrelation 3d + News tone shift (24h vs 7d) (-297.82); Fibonacci level gap + News tone shift (24h vs 7d) (-242.83); Distance from 1d mean + News tone shift (24h vs 7d) (-241.08); Correlation to BTC 7d + News tone shift (24h vs 7d) (-224.38); Halving cycle sin + News tone shift (24h vs 7d) (-208.19).

**Placebo check:** moon-phase inputs rank 4 and 32 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 470 | 48.07 | -16.43 |
| 1 | 480 | 43.79 | -14.29 |
| 2 | 360 | -2.90 | -3.00 |
| 3 | 1680 | 8.06 | -8.88 |
| 4 | 420 | 13.70 | -3.00 |
| 5 | 1580 | 15.32 | -8.07 |
| 6 | 800 | 15.53 | -3.00 |
| 7 | 2670 | 11.91 | -9.41 |
| 8 | 860 | 10.19 | -3.00 |
| 9 | 980 | 15.17 | -3.00 |
