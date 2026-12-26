# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-02 to 2026-12-12 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-12 to 2026-12-26** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.85.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | -2.69 | 0.1% |
| Buy & hold, all 6 equal weight | +4.4% | 2.18 | 10.6% |
| Buy & hold, BTC | +2.9% | 1.49 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m styles 7 (formula) | formula | 2.16 | 2.12 | 2.21 | 0.09 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 2.43 | 1.94 | 2.92 | 0.07 | 0.4% | +0.0% | 1.15 | 0.2% | 5% | 0.00 | 1% |
| 3 | HF 5m styles 7 (formula) | formula | 1.64 | 1.77 | 1.52 | 0.06 | 1.3% | -0.1% | -0.99 | 0.4% | 3% | 0.00 | 4% |
| 4 | HF 5m styles 7 (formula) | formula | 2.00 | 2.88 | 1.13 | 0.18 | 0.2% | -0.2% | -4.73 | 0.3% | 2% | -0.01 | 0% |
| 5 | HF 5m styles 7 (formula) | formula | 1.78 | 2.35 | 1.20 | 0.11 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | past best | formula | 1.63 | 1.41 | 1.84 | 0.04 | 0.6% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 7 | HF 5m styles 7 (formula) | formula | 1.64 | 1.34 | 1.95 | 0.03 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 8 | HF 5m styles 7 (formula) | formula | 2.23 | 2.63 | 1.84 | 0.14 | 0.3% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 9 | past best | formula | 1.57 | 0.99 | 2.14 | 0.02 | 2.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m styles 7 (formula) | formula | 2.04 | 2.51 | 1.57 | 0.14 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m styles 7 (formula) | formula | 1.19 | 1.32 | 1.07 | 0.03 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 5m styles 7 (formula) | formula | 2.03 | 2.69 | 1.37 | 0.07 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 1.13 | 1.34 | 0.93 | 0.04 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 1.23 | 1.53 | 0.92 | 0.04 | 0.9% | +0.5% | 3.45 | 0.4% | 2% | 0.00 | 5% |
| 15 | HF 5m styles 7 (formula) | formula | 0.92 | 0.80 | 1.03 | 0.02 | 1.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 276 hall-of-fame genomes: median test Sharpe 0.00, 7% positive. Correlation between validation score and test Sharpe: 0.45 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Moon phase sin (placebo) | 0.00 |
| News: Hacks & exploits | 0.00 |
| Open interest 1d change | 0.00 |
| Nasdaq 5d return | 0.00 |
| Hour cos | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Return 1d | 0.00 |
| Donchian position | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Lag gap vs BTC 4h | 0.00 |
| Buying pressure 4h | 0.00 |
| Headline volume 24h | 0.00 |
| Coinbase premium shift | 0.00 |
| Skewness 7d | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.1% return, Sharpe -2.69, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -4.66·[min(News: Lawsuits & fraud, VIX level)] -2.03·[Variance ratio (Hurst proxy) when Options skew 25d > 0] +5.18·[Elliott leg vs prior same-dir × Stablecoin supply 7d change] +1.30·[Weekday sin when Halving cycle cos > 0] (every 1d) | 2.16 | 2% | +0.0% | 0.00 |
| 2 | +1.09·[min(Volatility regime, Nasdaq 5d return)] -1.16·[Skewness 7d] +2.30·[Return 12h when Volatility of volatility > 0] +0.27·[Permutation entropy 2d when Bollinger %B > 0] (every 1d) | 2.43 | 5% | +0.0% | 1.15 |
| 3 | +6.44·[min(News: ETF & institutional, BTC hash rate 14d change)] +3.14·[Relative strength 7d] +6.30·[RSI × Funding 7d avg] -1.08·[max(Volatility regime, S&P 500 5d return)] (every 1d) | 1.64 | 3% | -0.1% | -0.99 |
| 4 | -1.11·[(Coinbase premium vs market - Hacker News crypto attention)] +2.25·[Options skew 25d when Buying pressure vs market 24h > 0] +4.30·[Headline volume 24h] +0.35·[Permutation entropy 2d × News: Regulation] (every 1d) | 2.00 | 2% | -0.2% | -4.73 |
| 5 | +0.95·[Trade size surprise × RSI] +1.65·[MACD hist] +2.11·[Elliott leg vs prior same-dir × Regression projection 3d->1d] -2.99·[Ichimoku cloud distance when Wikipedia attention 7d change > 0] (every 1d) | 1.78 | 2% | +0.0% | 0.00 |
| 6 | +0.18·[(Elliott leg vs prior same-dir - Regression projection 14d->3d)] -1.59·[min(RSI, Kaufman efficiency)] +3.19·[min(Ichimoku tenkan-kijun, Regression slope 14d)] -5.54·[min(News: ETF & institutional, Implied minus realised vol)] (every 1d) | 1.63 | 3% | +0.0% | 0.00 |
| 7 | +2.49·[Regression slope 3d] +0.23·[max(News: Fed & macro, News: ETF & institutional)] +2.77·[Kaufman efficiency × Regression projection 3d->1d] +1.13·[Elliott leg extension] (every 1d) | 1.64 | 3% | +0.0% | 0.00 |
| 8 | +1.95·[(BTC 1h move - Trend 30d (vol-scaled))] -1.65·[max(Last 15 min push, BTC buying pressure 4h)] +1.36·[max(Ichimoku tenkan-kijun, MACD hist)] (every 1d) | 2.23 | 4% | +0.0% | 0.00 |
| 9 | +2.30·[min(Correlation to BTC 7d, News: Fed & macro)] +0.11·[(Regression slope 14d - News: Fed & macro)] +1.72·[max(S&P 500 5d return, Coin news mentions 7d)] -11.02·[(Fear & Greed 7d change - Elliott leg vs prior same-dir)] (every 1d) | 1.57 | 2% | +0.0% | 0.00 |
| 10 | +0.77·[Permutation entropy 2d] +1.45·[max(Autocorrelation 3d, DI+ minus DI-)] -1.20·[max(Wikipedia crypto attention, News: Adoption & partnerships)] +0.58·[Elliott leg extension] (every 1d) | 2.04 | 2% | +0.0% | 0.00 |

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
| HF 5m styles (all 5m) | -0.0% | -0.0% | -0.0% | -0.0% |

Species teams on the test window: neural +0.0%; formula -0.1%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.12x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.98x |
| Implied minus realised vol | high | 35 | -0.08% | 0.85x |
| Implied minus realised vol | low | 256 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.22x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Fed & macro | high | 72 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

476 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 332 |
| val drawdown | big losses in practice | 72 |
| exposure | barely trading | 299 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 281 |
| months won | one lucky month carrying the rest | 474 |
| up and down markets | only winning in one market direction | 361 |
| deflated Sharpe | best-of-many-tries luck | 476 |
| enough trades | too few bets to judge | 296 |
| t-stat | returns not clearly above zero | 469 |
| both coin groups | edge on only a few coins | 382 |
| early and late | edge in only one stretch of time | 369 |
| reality check | luck from trying thousands of genomes (White's reality check) | 476 |
| beats null | scores luck alone reaches on scrambled history | 432 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 9.92 | 2.22 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 71 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+0.63); Long/short account ratio + Stablecoin supply 7d change (+0.19); Long/short account ratio + News: Adoption & partnerships (+0.13); Long/short account ratio + S&P 500 5d return (+0.04); Funding carry vs market + Long/short account ratio (+0.04); Coin news tone 7d + Long/short account ratio (+0.02).

Did not work: Donchian position + Ichimoku cloud distance (-267.87); Donchian position + Return 3d (-215.32); Ichimoku tenkan-kijun + Regression slope 3d (-172.78); DI+ minus DI- + Ichimoku cloud distance (-142.71); Return 1h + Return 3d (-141.81); Ichimoku cloud distance + Return 7d (-137.12).

**Placebo check:** moon-phase inputs rank 1 and 6 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 580 | 36.00 | -10.75 |
| 1 | 610 | 47.37 | -11.50 |
| 2 | 490 | -0.79 | -3.00 |
| 3 | 1580 | 12.68 | -7.78 |
| 4 | 650 | -2.90 | -3.00 |
| 5 | 1270 | 21.78 | -5.93 |
| 6 | 620 | -2.90 | -3.00 |
| 7 | 2130 | 3.16 | -1.60 |
| 8 | 630 | -2.90 | -3.00 |
| 9 | 690 | 4.89 | -3.00 |
