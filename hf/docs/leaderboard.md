# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-02 to 2026-12-12 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-12 to 2026-12-26** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.02.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | -5.25 | 0.1% |
| Buy & hold, all 6 equal weight | +4.6% | 2.27 | 10.6% |
| Buy & hold, BTC | +2.5% | 1.33 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 1.90 | 3.79 | 0.00 | 0.31 | 0.5% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 2 | past best | formula | 2.11 | 4.21 | 0.00 | 0.43 | 0.2% | -0.3% | -4.16 | 0.5% | 1% | 0.01 | 1% |
| 3 | HF 15m formulas 17 (formula) | formula | 0.87 | 0.60 | 1.14 | 0.01 | 0.0% | -0.1% | -7.18 | 0.2% | 2% | -0.00 | 0% |
| 4 | past best | formula | 1.08 | 2.16 | 0.00 | 0.08 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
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

Across all 278 hall-of-fame genomes: median test Sharpe 0.00, 4% positive. Correlation between validation score and test Sharpe: 0.70 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| News: Hacks & exploits | 0.00 |
| Hour cos | 0.00 |
| Skewness 7d | 0.00 |
| Permutation entropy 2d | 0.00 |
| Buying pressure 4h | 0.00 |
| Nasdaq 5d return | 0.00 |
| Spot ETF net flows 5d | 0.00 |
| Coinbase premium vs market | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Coinbase premium shift | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Regression slope 14d | 0.00 |
| Headline volume 24h | 0.00 |
| News tone 24h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.1% return, Sharpe -5.25, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.19·[VIX 5d change] -0.26·[Funding 7d avg when Stablecoin supply 7d change > 0] -4.61·[News: ETF & institutional when Weekday sin > 0] -3.21·[min(Volatility of volatility, Ichimoku cloud distance)] (every 1d) | 1.90 | 1% | +0.0% | 0.00 |
| 2 | +1.64·[max(Market dispersion, Nasdaq 5d return)] +0.88·[min(Trend 30d (vol-scaled), Regression projection 14d->3d)] -2.18·[min(News: ETF & institutional, News: Lawsuits & fraud)] -2.65·[Skewness 7d] (every 1d) | 2.11 | 1% | -0.3% | -4.16 |
| 3 | -1.28·[Hour cos] +0.69·[Options skew 25d] (every 1d) | 0.87 | 2% | -0.1% | -7.18 |
| 4 | -1.97·[(Donchian position - Buying pressure 1h)] +1.75·[(Kaufman efficiency - DeFi TVL 7d change)] -0.31·[Return 3d when Same-hour seasonality 60d > 0] -3.39·[News: ETF & institutional] (every 1d) | 1.08 | 1% | +0.0% | 0.00 |
| 5 | +3.89·[(XS rank 1d return - ADX trend strength)] -0.17·[(Skewness 7d - Trade size surprise)] +18.73·[min(Regression projection 14d->3d, Moon phase cos (placebo))] -1.25·[min(News: ETF & institutional, Halving cycle sin)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +3.60·[Nasdaq 5d return × Relative strength 7d] +1.58·[Kurtosis 7d] +17.76·[OBV trend] +2.40·[(Market dispersion - Permutation entropy 2d)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +3.57·[Implied minus realised vol when Fibonacci level gap > 0] +0.38·[Correlation to BTC 7d × Relative strength 1d] +17.05·[(Kaufman efficiency - MACD hist)] -1.10·[min(Funding carry vs market, Elliott leg extension)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +4.38·[max(Fear & Greed level, S&P 500 5d return)] +1.34·[max(Regression projection 3d->1d, Elliott leg vs prior same-dir)] +22.87·[max(Permutation entropy 2d, News: Regulation)] +1.56·[(Fear & Greed 7d change - Daily pivot distance)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +0.09·[Moon phase sin (placebo) × VIX 5d change] -0.79·[max(OBV trend, Elliott phase cos)] +24.30·[min(Regression projection 14d->3d, S&P 500 5d return)] -0.24·[Market dispersion × Fibonacci level gap] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +0.94·[S&P 500 20d return when DeFi TVL 7d change > 0] +1.10·[Variance ratio (Hurst proxy)] +23.83·[Autocorrelation 3d × Regression projection 14d->3d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |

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
| HF 15m formulas (all 15m) | -0.0% | -0.0% | -0.0% | -0.0% |

Species teams on the test window: neural +0.0%; formula -0.1%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.12x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| News tone shift (24h vs 7d) | high | 16 | +0.08% | 0.90x |
| Implied minus realised vol | low | 256 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.22x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Fed & macro | high | 72 | +0.04% | 1.22x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Hacker News crypto attention | low | 43 | -0.03% | 1.05x |

## Luck filter (every check a genome must pass before it can go live)

478 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 391 |
| val drawdown | big losses in practice | 110 |
| exposure | barely trading | 328 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 355 |
| months won | one lucky month carrying the rest | 475 |
| up and down markets | only winning in one market direction | 412 |
| deflated Sharpe | best-of-many-tries luck | 478 |
| enough trades | too few bets to judge | 323 |
| t-stat | returns not clearly above zero | 476 |
| both coin groups | edge on only a few coins | 407 |
| early and late | edge in only one stretch of time | 430 |
| reality check | luck from trying thousands of genomes (White's reality check) | 478 |
| beats null | scores luck alone reaches on scrambled history | 474 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 4.34 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 76 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.06); Long/short account ratio + S&P 500 5d return (+0.02); Coin news mentions 7d + Long/short account ratio (+0.01); 10y yield 5d change + S&P 500 20d return (+0.00); Long/short account ratio + Return 4h (+0.00); Hour cos + VIX level (+0.00).

Did not work: Bollinger %B + Donchian position (-165.00); Ichimoku tenkan-kijun + S&P 500 5d return (-160.04); Ichimoku cloud distance + RSI (-140.95); DI+ minus DI- + Regression slope 3d (-138.67); Ichimoku tenkan-kijun + Relative strength 1d (-134.16); Donchian position + Ichimoku cloud distance (-133.58).

**Placebo check:** moon-phase inputs rank 9 and 20 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 630 | 33.03 | -13.21 |
| 11 | 640 | 32.89 | -12.63 |
| 12 | 630 | 2.37 | -3.00 |
| 13 | 1230 | 15.19 | -7.76 |
| 14 | 1000 | -2.90 | -3.00 |
| 15 | 2660 | 12.07 | -3.00 |
| 16 | 810 | -2.90 | -3.00 |
| 17 | 2620 | 11.57 | -2.52 |
| 18 | 810 | -2.90 | -3.00 |
| 19 | 1010 | -2.90 | -3.00 |
