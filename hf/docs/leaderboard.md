# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-02 to 2026-12-12 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-12 to 2026-12-26** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.77.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | -5.23 | 0.1% |
| Buy & hold, all 6 equal weight | +5.6% | 2.67 | 10.6% |
| Buy & hold, BTC | +3.6% | 1.80 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 4.25 | 4.23 | 4.27 | 0.44 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 15m formulas 15 (formula) | formula | 4.63 | 4.94 | 4.33 | 0.63 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 3 | HF 15m formulas 17 (formula) | formula | 2.31 | 1.54 | 3.09 | 0.04 | 0.7% | -0.3% | -5.24 | 0.4% | 4% | -0.00 | 4% |
| 4 | HF 15m formulas 17 (formula) | formula | 2.76 | 3.61 | 1.90 | 0.27 | 0.6% | -0.3% | -3.07 | 0.4% | 2% | -0.00 | 5% |
| 5 | HF 15m formulas 17 (formula) | formula | 1.98 | 1.37 | 2.59 | 0.04 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 17 (formula) | formula | 1.26 | 1.62 | 0.89 | 0.04 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 15m formulas 17 (formula) | formula | 1.74 | 0.66 | 2.83 | 0.01 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 15m formulas 17 (formula) | formula | 1.14 | 1.22 | 1.07 | 0.03 | 0.7% | +0.1% | 1.14 | 0.9% | 3% | 0.00 | 7% |
| 9 | HF 15m formulas 17 (formula) | formula | 1.30 | 1.67 | 0.92 | 0.05 | 0.2% | +0.9% | 4.96 | 0.4% | 2% | 0.02 | 2% |
| 10 | HF 15m formulas 17 (formula) | formula | 1.96 | 0.00 | 3.93 | 0.00 | 0.1% | +0.6% | 12.28 | 0.1% | 2% | 0.00 | 1% |
| 11 | HF 15m formulas 17 (formula) | formula | 1.82 | 3.64 | 0.00 | 0.31 | 0.1% | -0.1% | -2.07 | 0.4% | 1% | 0.01 | 1% |
| 12 | HF 15m formulas 17 (formula) | formula | 1.60 | 0.19 | 3.01 | 0.01 | 0.2% | +0.0% | 0.28 | 0.6% | 2% | 0.01 | 1% |
| 13 | HF 15m formulas 17 (formula) | formula | 1.18 | 1.76 | 0.60 | 0.06 | 0.8% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 14 | HF 15m formulas 17 (formula) | formula | 1.07 | 0.95 | 1.19 | 0.01 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 15m formulas 17 (formula) | formula | 1.47 | 2.93 | 0.00 | 0.18 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |

Across all 280 hall-of-fame genomes: median test Sharpe 0.00, 17% positive. Correlation between validation score and test Sharpe: -0.03 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Buying pressure 4h | 0.00 |
| Skewness 7d | 0.00 |
| Permutation entropy 2d | 0.00 |
| Nasdaq 5d return | 0.00 |
| Hour cos | 0.00 |
| News: Hacks & exploits | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Hacker News crypto attention | 0.00 |
| Coinbase premium shift | 0.00 |
| News tone 24h | 0.00 |
| Funding carry vs market | 0.00 |
| Headline volume 24h | 0.00 |
| Coinbase premium vs market | 0.00 |
| Trade size surprise | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.1% return, Sharpe -5.23, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.44·[min(Cascade shock (decaying), OBV trend)] +2.08·[BTC 1h move when Donchian position > 0] -1.72·[max(Funding rate, Buying pressure 1h)] +12.95·[(Donchian position - Hour cos)] (every 1d) | 4.25 | 2% | +0.0% | 0.00 |
| 2 | +2.94·[Volatility of volatility when Relative strength 7d > 0] +1.95·[Wikipedia crypto attention when DI+ minus DI- > 0] -1.46·[Long/short account ratio when Lag gap vs BTC 4h > 0] +9.61·[min(BTC 1h move, Return 4h)] (every 1d) | 4.63 | 3% | +0.0% | 0.00 |
| 3 | +0.92·[Spot ETF net flows 5d when Market dispersion > 0] -2.43·[min(Fibonacci level gap, News tone 24h)] +6.16·[(OBV trend - Bollinger %B)] -1.77·[(Weekday sin - Regression slope 3d)] (every 1d) | 2.31 | 4% | -0.3% | -5.24 |
| 4 | -0.20·[max(Relative strength 1d, Buying pressure 4h)] -4.07·[(BTC 1h move - Kurtosis 7d)] +7.80·[Fear & Greed 7d change when Moon phase cos (placebo) > 0] -2.62·[Regression slope 3d] (every 1d) | 2.76 | 2% | -0.3% | -3.07 |
| 5 | +1.11·[Relative strength 1d] -3.13·[(Market dispersion - S&P 500 5d return)] +4.88·[Return 3d when 10y yield 5d change > 0] -2.68·[(Headline volume 24h - Wikipedia crypto attention)] (every 1d) | 1.98 | 2% | +0.0% | 0.00 |
| 6 | +1.54·[Long/short account ratio] +3.95·[XS rank 1d return × Market dispersion] +4.74·[(OBV trend - Volume surprise)] +1.07·[Spot ETF net flows 5d × Autocorrelation 3d] (every 1d) | 1.26 | 2% | +0.0% | 0.00 |
| 7 | +1.53·[BTC implied vol (DVOL)] -2.56·[max(MACD hist, Skewness 7d)] +7.82·[Relative strength 7d] -1.84·[Volatility of volatility × Ichimoku tenkan-kijun] (every 1d) | 1.74 | 2% | +0.0% | 0.00 |
| 8 | +1.61·[Moon phase sin (placebo) × Implied minus realised vol] -3.86·[S&P 500 5d return] +6.39·[Ichimoku cloud distance when Volatility of volatility > 0] +2.65·[max(Buying pressure 1h, Cascade shock (decaying))] (every 1d) | 1.14 | 3% | +0.1% | 1.14 |
| 9 | -0.74·[min(BTC implied vol (DVOL), BTC implied vol (DVOL))] -4.45·[max(XS rank 30d return, Nasdaq 5d return)] +3.86·[(Return 3d - Elliott phase cos)] -2.40·[Return 1h when Market dispersion > 0] (every 1d) | 1.30 | 2% | +0.9% | 4.96 |
| 10 | +3.84·[ADX trend strength] -0.26·[Daily pivot distance × RSI] +1.40·[BTC 1h move] +4.81·[max(Last 15 min push, DI+ minus DI-)] (every 1d) | 1.96 | 2% | +0.6% | 12.28 |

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
| HF 15m formulas (all 15m) | -0.1% | -0.1% | -0.1% | -0.1% |

Species teams on the test window: neural +0.0%; formula -0.1%; style +0.0%.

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
| Implied minus realised vol | high | 42 | -0.05% | 0.82x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Fed & macro | high | 72 | +0.04% | 1.22x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

480 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 390 |
| val drawdown | big losses in practice | 21 |
| exposure | barely trading | 345 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 338 |
| months won | one lucky month carrying the rest | 477 |
| up and down markets | only winning in one market direction | 411 |
| deflated Sharpe | best-of-many-tries luck | 480 |
| enough trades | too few bets to judge | 344 |
| t-stat | returns not clearly above zero | 477 |
| both coin groups | edge on only a few coins | 431 |
| early and late | edge in only one stretch of time | 446 |
| reality check | luck from trying thousands of genomes (White's reality check) | 480 |
| beats null | scores luck alone reaches on scrambled history | 433 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 5.65 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 74 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.08); Long/short account ratio + S&P 500 5d return (+0.02); Coin news mentions 7d + Long/short account ratio (+0.01); 10y yield 5d change + S&P 500 20d return (+0.00); Long/short account ratio + Return 4h (+0.00); Hour cos + VIX level (+0.00).

Did not work: Ichimoku tenkan-kijun + S&P 500 5d return (-221.51); Donchian position + Ichimoku cloud distance (-179.04); Cascade shock (decaying) + Regression slope 3d (-146.29); Regression projection 3d->1d + Same-hour seasonality 60d (-143.97); Moon phase cos (placebo) + Regression projection 3d->1d (-134.99); Donchian position + Return 3d (-132.24).

**Placebo check:** moon-phase inputs rank 7 and 27 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 510 | 4.00 | -15.96 |
| 11 | 550 | 34.77 | -12.90 |
| 12 | 500 | -2.90 | -3.00 |
| 13 | 1020 | 6.85 | -8.02 |
| 14 | 710 | -2.90 | -3.00 |
| 15 | 2430 | 1.90 | -0.75 |
| 16 | 720 | 4.45 | -3.00 |
| 17 | 2450 | 3.32 | -1.80 |
| 18 | 710 | 3.14 | -3.00 |
| 19 | 830 | 1.75 | -3.00 |
