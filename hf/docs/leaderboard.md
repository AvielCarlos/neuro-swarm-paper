# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-02 to 2026-12-12 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-12 to 2026-12-26** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.36.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.3% | -4.16 | 0.5% |
| Buy & hold, all 6 equal weight | +5.3% | 2.54 | 10.6% |
| Buy & hold, BTC | +3.2% | 1.63 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 3.62 | 3.56 | 3.69 | 0.29 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 3.73 | 2.84 | 4.62 | 0.17 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 2.05 | 1.99 | 2.12 | 0.07 | 0.3% | -1.1% | -3.44 | 2.5% | 2% | 0.03 | 8% |
| 4 | HF 5m styles 7 (formula) | formula | 2.14 | 2.49 | 1.79 | 0.13 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m styles 7 (formula) | formula | 2.19 | 3.51 | 0.87 | 0.26 | 2.4% | -0.2% | -4.82 | 0.3% | 3% | 0.00 | 3% |
| 6 | HF 5m styles 7 (formula) | formula | 1.84 | 1.37 | 2.32 | 0.03 | 1.2% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 7 | HF 5m styles 7 (formula) | formula | 2.84 | 3.34 | 2.34 | 0.24 | 0.3% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 8 | HF 5m styles 7 (formula) | formula | 2.90 | 4.13 | 1.67 | 0.41 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 1.72 | 2.14 | 1.30 | 0.09 | 4.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m styles 7 (formula) | formula | 1.59 | 1.97 | 1.21 | 0.07 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m styles 7 (formula) | formula | 1.74 | 0.91 | 2.56 | 0.02 | 0.5% | +0.7% | 3.66 | 0.9% | 6% | -0.06 | 12% |
| 12 | HF 5m styles 7 (formula) | formula | 1.49 | 1.71 | 1.26 | 0.05 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 1.80 | 2.94 | 0.65 | 0.18 | 2.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | past best | formula | 1.93 | 1.36 | 2.49 | 0.04 | 0.6% | -0.4% | -4.80 | 0.5% | 2% | 0.00 | 4% |
| 15 | HF 5m styles 7 (formula) | formula | 2.12 | 4.23 | 0.00 | 0.44 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 275 hall-of-fame genomes: median test Sharpe 0.00, 13% positive. Correlation between validation score and test Sharpe: 0.50 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Hacker News crypto attention | 0.00 |
| Skewness 7d | 0.00 |
| Buying pressure 4h | 0.00 |
| Nasdaq 5d return | 0.00 |
| Permutation entropy 2d | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Hour cos | 0.00 |
| News: Hacks & exploits | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Return 1d | 0.00 |
| Coinbase premium vs market | 0.00 |
| News tone 24h | 0.00 |
| Coinbase premium shift | 0.00 |
| Donchian position | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.3% return, Sharpe -4.16, max drawdown 0.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +2.94·[Volatility of volatility when Relative strength 7d > 0] +1.95·[Wikipedia crypto attention when DI+ minus DI- > 0] -1.46·[Long/short account ratio when Lag gap vs BTC 4h > 0] +9.61·[min(BTC 1h move, Return 4h)] (every 1d) | 3.62 | 2% | +0.0% | 0.00 |
| 2 | -2.15·[max(Volatility regime, Buying pressure vs market 24h)] -5.84·[min(Distance from 7d mean, Wikipedia attention 7d change)] -0.09·[(Variance ratio (Hurst proxy) - Ichimoku tenkan-kijun)] +1.12·[(Same-hour seasonality 60d - News: Adoption & partnerships)] (every 1d) | 3.73 | 2% | +0.0% | 0.00 |
| 3 | +2.16·[Binance volume surprise] +0.79·[max(Elliott phase sin, Buying pressure vs market 24h)] +2.95·[(Buying pressure 1h - News: ETF & institutional)] +0.21·[(US dollar 5d change - Volume surprise)] (every 1d) | 2.05 | 2% | -1.1% | -3.44 |
| 4 | -2.89·[(News: Adoption & partnerships - Cascade shock (decaying))] +3.81·[min(Funding 7d avg, Regression slope 3d)] -0.57·[(News: Regulation - BTC on-chain transactions 7d change)] -3.23·[(XS rank 30d return - Autocorrelation 3d)] (every 1d) | 2.14 | 2% | +0.0% | 0.00 |
| 5 | +0.08·[min(Halving cycle cos, Funding 7d avg)] -0.52·[XS rank 1d return × ADX trend strength] -3.04·[Stablecoin supply 7d change] -5.70·[min(Return 3d, Distance from 1d mean)] (every 1d) | 2.19 | 3% | -0.2% | -4.82 |
| 6 | -3.44·[max(Kaufman efficiency, Daily pivot distance)] +4.64·[(News: ETF & institutional - Return 3d)] +0.35·[min(Hour cos, Long/short account ratio)] -6.32·[Funding carry vs market when Kurtosis 7d > 0] (every 1d) | 1.84 | 4% | +0.0% | 0.00 |
| 7 | +1.99·[min(US dollar 5d change, XS rank 1d return)] +1.49·[max(Wikipedia attention 7d change, BTC on-chain transactions 7d change)] -0.77·[(News: ETF & institutional - Same-hour seasonality 60d)] -5.84·[max(XS rank 30d return, Ichimoku cloud distance)] (every 1d) | 2.84 | 4% | +0.0% | 0.00 |
| 8 | -1.97·[(Donchian position - Buying pressure 1h)] +1.75·[(Kaufman efficiency - DeFi TVL 7d change)] -0.31·[Return 3d when Same-hour seasonality 60d > 0] -3.39·[News: ETF & institutional] (every 1d) | 2.90 | 2% | +0.0% | 0.00 |
| 9 | -0.75·[max(News tone shift (24h vs 7d), News tone shift (24h vs 7d))] +4.82·[(Relative strength 1d - Regression projection 14d->3d)] -3.01·[max(DeFi TVL 7d change, Hour cos)] (every 1d) | 1.72 | 2% | +0.0% | 0.00 |
| 10 | -4.63·[(Nasdaq 5d return - Same-hour seasonality 60d)] +2.38·[max(Fear & Greed level, Buying pressure 24h)] -2.50·[(Funding 7d avg - Return 1d)] -0.97·[(Funding carry vs market - Variance ratio (Hurst proxy))] (every 1d) | 1.59 | 2% | +0.0% | 0.00 |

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
| HF 5m styles (all 5m) | -0.4% | -0.4% | -0.4% | -0.4% |

Species teams on the test window: neural +0.0%; formula -0.3%; style +0.0%.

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
| Implied minus realised vol | high | 43 | -0.05% | 0.82x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Fed & macro | high | 72 | +0.04% | 1.22x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

475 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 396 |
| val drawdown | big losses in practice | 53 |
| exposure | barely trading | 355 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 375 |
| months won | one lucky month carrying the rest | 475 |
| up and down markets | only winning in one market direction | 439 |
| deflated Sharpe | best-of-many-tries luck | 475 |
| enough trades | too few bets to judge | 355 |
| t-stat | returns not clearly above zero | 475 |
| both coin groups | edge on only a few coins | 439 |
| early and late | edge in only one stretch of time | 454 |
| reality check | luck from trying thousands of genomes (White's reality check) | 475 |
| beats null | scores luck alone reaches on scrambled history | 427 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 5.14 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 75 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.07); Long/short account ratio + S&P 500 5d return (+0.02); Coin news mentions 7d + Long/short account ratio (+0.01); 10y yield 5d change + S&P 500 20d return (+0.00); Long/short account ratio + Return 4h (+0.00); Hour cos + VIX level (+0.00).

Did not work: Ichimoku tenkan-kijun + S&P 500 5d return (-188.28); Donchian position + Ichimoku cloud distance (-157.15); Cascade shock (decaying) + Regression slope 3d (-124.35); Regression projection 3d->1d + Same-hour seasonality 60d (-122.38); Moon phase cos (placebo) + Regression projection 3d->1d (-114.74); Ichimoku tenkan-kijun + Regression projection 3d->1d (-113.04).

**Placebo check:** moon-phase inputs rank 6 and 9 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 600 | 19.08 | -11.10 |
| 1 | 650 | 29.16 | -16.66 |
| 2 | 590 | -2.90 | -3.00 |
| 3 | 1930 | -0.61 | -3.00 |
| 4 | 820 | -2.90 | -3.00 |
| 5 | 1390 | 17.64 | -6.88 |
| 6 | 640 | -2.90 | -3.00 |
| 7 | 2350 | 5.02 | -1.56 |
| 8 | 640 | 13.33 | -3.00 |
| 9 | 720 | -2.90 | -3.00 |
