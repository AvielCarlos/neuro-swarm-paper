# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-02 to 2026-12-12 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-12 to 2026-12-26** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.58.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +4.9% | 2.38 | 10.6% |
| Buy & hold, BTC | +3.2% | 1.61 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.73 | 2.74 | 2.72 | 0.16 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 1.52 | 2.06 | 0.97 | 0.08 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | past best | formula | 1.40 | -0.01 | 2.80 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 4 | past best | formula | 0.59 | 0.49 | 0.68 | 0.01 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | past best | formula | 0.87 | 0.00 | 1.75 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 6 | past best | formula | 0.17 | 0.00 | 0.33 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 7 | past best | formula | 0.22 | 0.45 | 0.00 | 0.01 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 8 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 9 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 286 hall-of-fame genomes: median test Sharpe 0.00, 16% positive. Correlation between validation score and test Sharpe: -0.11 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 0.00 |
| Buying pressure 4h | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Permutation entropy 2d | 0.00 |
| Hour cos | 0.00 |
| Halving cycle sin | 0.00 |
| Nasdaq 5d return | 0.00 |
| News: Hacks & exploits | 0.00 |
| Return 1d | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Implied minus realised vol | 0.00 |
| News tone 24h | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Hacker News crypto attention | 0.00 |
| Headline volume 24h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +3.75·[Hacker News crypto attention when Funding 7d avg > 0] -2.49·[(Market dispersion - Return 3d)] +1.49·[(Moon phase sin (placebo) - XS rank 1d return)] -3.28·[min(Donchian position, News tone 24h)] (every 1d) | 2.73 | 2% | +0.0% | 0.00 |
| 2 | +2.68·[Hacker News crypto attention] +4.83·[Elliott leg extension × Quarter-hour buying pressure 4h] +1.58·[Wikipedia attention 7d change × Halving cycle sin] +0.59·[min(Cascade shock (decaying), ADX trend strength)] (every 1d) | 1.52 | 2% | +0.0% | 0.00 |
| 3 | -1.86·[News tone 24h] +3.97·[News: ETF & institutional × Coinbase premium shift] +1.10·[Donchian position × BTC implied vol (DVOL)] +5.30·[Fibonacci level gap × Coin news mentions 7d] (every 1d) | 1.40 | 1% | +0.0% | 0.00 |
| 4 | +3.24·[(Cascade shock (decaying) - VIX 5d change)] -0.71·[Halving cycle cos when Autocorrelation 3d > 0] -2.87·[(Long/short account ratio - News: Lawsuits & fraud)] +1.39·[Wikipedia crypto attention] (every 1d) | 0.59 | 2% | +0.0% | 0.00 |
| 5 | +5.44·[Regression slope 3d when S&P 500 20d return > 0] +3.77·[BTC hash rate 14d change × News: Regulation] +3.31·[(DeFi TVL 7d change - Moon phase sin (placebo))] +1.22·[DI+ minus DI- when BTC buying pressure 4h > 0] (every 1d) | 0.87 | 1% | +0.0% | 0.00 |
| 6 | +2.62·[News: Hacks & exploits × Cascade shock (decaying)] -0.70·[RSI when Funding 7d avg > 0] +0.56·[Regression slope 14d when S&P 500 20d return > 0] +2.25·[min(Return 12h, News: Hacks & exploits)] (every 1d) | 0.17 | 1% | +0.0% | 0.00 |
| 7 | +3.04·[min(XS rank 30d return, Return 4h)] +3.48·[Regression slope 14d × News: Fed & macro] -1.50·[(XS rank 30d return - VIX level)] +3.64·[BTC 1h move × BTC 1d move] (every 1d) | 0.22 | 1% | +0.0% | 0.00 |
| 8 | -2.34·[Regression projection 14d->3d] -0.64·[News tone 24h] +3.17·[S&P 500 20d return × Hour cos] -1.41·[(Up vs down volatility 24h - Cascade shock (decaying))] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +4.82·[BTC buying pressure 4h when Market dispersion > 0] +7.24·[Market dispersion when Daily pivot distance > 0] -0.26·[(Elliott leg vs prior same-dir - Lag gap vs BTC 4h)] +8.21·[Relative strength 7d × Same-hour seasonality 60d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +0.67·[(Relative strength 7d - Volatility of volatility)] -1.22·[News: Hacks & exploits] +3.44·[Long/short account ratio × Volume surprise] +2.26·[(Return 7d - Coin news mentions 7d)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |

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
| Hacker News crypto attention | high | 31 | +0.20% | 1.12x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.09% | 0.91x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| Implied minus realised vol | low | 256 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.22x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| Implied minus realised vol | high | 41 | -0.04% | 0.80x |
| News: Fed & macro | high | 72 | +0.04% | 1.22x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

486 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 368 |
| val drawdown | big losses in practice | 84 |
| exposure | barely trading | 291 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 307 |
| months won | one lucky month carrying the rest | 482 |
| up and down markets | only winning in one market direction | 375 |
| deflated Sharpe | best-of-many-tries luck | 486 |
| enough trades | too few bets to judge | 285 |
| t-stat | returns not clearly above zero | 482 |
| both coin groups | edge on only a few coins | 365 |
| early and late | edge in only one stretch of time | 396 |
| reality check | luck from trying thousands of genomes (White's reality check) | 486 |
| beats null | scores luck alone reaches on scrambled history | 479 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 0.00 | 0.00 |
| formula | - | 10.68 | 1.42 |
| style | - | 0.00 | 0.00 |

## What works with what (ledger after 73 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+0.46); Long/short account ratio + News: Adoption & partnerships (+0.09); Long/short account ratio + S&P 500 5d return (+0.03); Coin news mentions 7d + Long/short account ratio (+0.01); 10y yield 5d change + S&P 500 20d return (+0.01); Long/short account ratio + Return 4h (+0.01).

Did not work: Donchian position + Ichimoku cloud distance (-205.91); Moon phase cos (placebo) + Regression projection 3d->1d (-158.81); Donchian position + Return 3d (-155.57); Kurtosis 7d + Regression projection 3d->1d (-137.37); Ichimoku tenkan-kijun + Regression slope 3d (-124.83); Ichimoku tenkan-kijun + S&P 500 5d return (-122.57).

**Placebo check:** moon-phase inputs rank 3 and 10 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 440 | 30.00 | -14.44 |
| 1 | 480 | 40.23 | -13.89 |
| 2 | 370 | -2.90 | -3.00 |
| 3 | 1730 | 15.16 | -6.16 |
| 4 | 430 | -1.30 | -3.00 |
| 5 | 2220 | 23.08 | -7.66 |
| 6 | 950 | 4.20 | -3.00 |
| 7 | 3430 | 14.39 | -6.79 |
| 8 | 960 | -1.24 | -3.00 |
| 9 | 1390 | -2.90 | -3.00 |
