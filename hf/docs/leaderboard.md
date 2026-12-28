# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.35.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.2% | -3.07 | 0.4% |
| Buy & hold, all 6 equal weight | +0.4% | 0.48 | 9.7% |
| Buy & hold, BTC | +0.9% | 0.68 | 10.4% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 3 (formula) | formula | 4.67 | 4.61 | 4.72 | 0.54 | 0.6% | -0.9% | -4.09 | 1.6% | 2% | 0.01 | 9% |
| 2 | HF 5m styles 7 (formula) | formula | 3.29 | 3.25 | 3.32 | 0.24 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m 3 (formula) | formula | 3.29 | 3.25 | 3.32 | 0.24 | 0.3% | -0.1% | -0.82 | 0.9% | 2% | -0.03 | 11% |
| 4 | HF 5m styles 7 (formula) | formula | 3.28 | 3.25 | 3.32 | 0.23 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m styles 7 (formula) | formula | 3.32 | 3.68 | 2.96 | 0.30 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 5m styles 7 (formula) | formula | 3.28 | 3.25 | 3.32 | 0.23 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 5m 3 (formula) | formula | 2.29 | 2.47 | 2.12 | 0.12 | 2.1% | +0.1% | 0.31 | 1.9% | 4% | -0.05 | 22% |
| 8 | HF 5m styles 7 (formula) | formula | 3.28 | 3.25 | 3.32 | 0.23 | 0.1% | +0.2% | 2.68 | 0.5% | 2% | 0.01 | 1% |
| 9 | HF 5m 3 (formula) | formula | 3.00 | 2.23 | 3.77 | 0.09 | 0.6% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 10 | HF 5m styles 7 (formula) | formula | 2.67 | 2.74 | 2.60 | 0.15 | 0.6% | +0.2% | 3.95 | 0.3% | 5% | 0.01 | 1% |
| 11 | HF 5m styles 7 (formula) | formula | 2.66 | 2.64 | 2.68 | 0.14 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 5m styles 7 (formula) | formula | 2.76 | 2.20 | 3.32 | 0.09 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 3.28 | 3.25 | 3.32 | 0.23 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 2.66 | 3.24 | 2.07 | 0.23 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 5m styles 7 (formula) | formula | 2.29 | 2.51 | 2.08 | 0.12 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 273 hall-of-fame genomes: median test Sharpe 0.00, 9% positive. Correlation between validation score and test Sharpe: 0.48 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Nasdaq 5d return | 0.00 |
| News: Hacks & exploits | 0.00 |
| Permutation entropy 2d | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Coinbase premium vs market | 0.00 |
| Hour cos | 0.00 |
| Hacker News crypto attention | 0.00 |
| Same-hour seasonality 60d | 0.00 |
| Return 1d | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Funding rate | 0.00 |
| VIX 5d change | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Regression slope 14d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.2% return, Sharpe -3.07, max drawdown 0.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +5.32·[Volatility of volatility when Quarter-hour buying pressure 4h > 0] +0.16·[Volatility regime when Funding 7d avg > 0] -2.91·[min(Elliott leg extension, DI+ minus DI-)] +1.65·[(Regression slope 3d - DI+ minus DI-)] (every 1d) | 4.67 | 2% | -0.9% | -4.09 |
| 2 | +0.16·[(News: ETF & institutional - BTC 1h move)] +1.74·[Return 7d × Volatility of volatility] -1.26·[max(Spot ETF net flows 5d, Hour cos)] (every 1d) | 3.29 | 2% | +0.0% | 0.00 |
| 3 | -3.05·[(Relative strength 1d - Volatility of volatility)] -0.16·[(Funding rate - Return 1h)] -0.62·[max(News: Hacks & exploits, OBV trend)] +0.31·[max(News: ETF & institutional, Distance from 7d mean)] (every 1d) | 3.29 | 2% | -0.1% | -0.82 |
| 4 | +0.23·[Weekday cos when S&P 500 20d return > 0] +2.78·[min(Regression slope 3d, S&P 500 20d return)] -1.79·[Ichimoku tenkan-kijun × News: Adoption & partnerships] +0.90·[max(News: Hacks & exploits, 10y yield 5d change)] (every 1d) | 3.28 | 2% | +0.0% | 0.00 |
| 5 | -0.81·[max(News: ETF & institutional, Wikipedia attention 7d change)] -1.91·[min(Regression slope 14d, Donchian position)] -0.06·[(Cascade shock (decaying) - Moon phase cos (placebo))] -2.66·[Trend 30d (vol-scaled) × Market dispersion] (every 1d) | 3.32 | 2% | +0.0% | 0.00 |
| 6 | +1.08·[Market dispersion × DeFi TVL 7d change] +4.34·[Distance from 7d mean when Return 7d > 0] +2.42·[Autocorrelation 3d × News tone shift (24h vs 7d)] +2.43·[(Cascade shock (decaying) - 10y yield 5d change)] (every 1d) | 3.28 | 2% | +0.0% | 0.00 |
| 7 | +1.30·[min(Long/short account ratio, Regression slope 3d)] -5.19·[BTC 1d move × News tone shift (24h vs 7d)] +5.20·[(Return 7d - Ichimoku tenkan-kijun)] +3.16·[min(Permutation entropy 2d, Options skew 25d)] (every 1d) | 2.29 | 4% | +0.1% | 0.31 |
| 8 | +0.20·[Regression projection 14d->3d when Elliott phase sin > 0] +3.08·[Ichimoku tenkan-kijun] +1.23·[max(Skewness 7d, Stablecoin supply 7d change)] +1.66·[Implied minus realised vol when Regression slope 14d > 0] (every 1d) | 3.28 | 2% | +0.2% | 2.68 |
| 9 | +0.93·[Halving cycle cos] -3.67·[min(BTC 1d move, Elliott phase sin)] -0.17·[max(Return 7d, Halving cycle sin)] +3.53·[max(Coinbase premium vs market, Headline volume 24h)] (every 1d) | 3.00 | 4% | +0.0% | 0.00 |
| 10 | +2.46·[max(Relative strength 1d, Donchian position)] +7.77·[max(Binance volume surprise, Hour sin)] +4.21·[Distance from 7d mean] +1.22·[(Bollinger %B - Volume surprise)] (every 1d) | 2.67 | 5% | +0.2% | 3.95 |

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
| HF 5m (all 5m) | -0.3% | -0.3% | -0.3% | -0.3% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula -0.2%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
| Long/short account ratio | low | 19 | +0.12% | 1.23x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.90x |
| Implied minus realised vol | low | 256 | -0.08% | 2.02x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 68 | +0.06% | 1.22x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.05x |
| Headline volume 24h | high | 85 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

473 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 384 |
| val drawdown | big losses in practice | 80 |
| exposure | barely trading | 358 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 354 |
| months won | one lucky month carrying the rest | 473 |
| up and down markets | only winning in one market direction | 412 |
| deflated Sharpe | best-of-many-tries luck | 473 |
| enough trades | too few bets to judge | 351 |
| t-stat | returns not clearly above zero | 473 |
| both coin groups | edge on only a few coins | 457 |
| early and late | edge in only one stretch of time | 460 |
| reality check | luck from trying thousands of genomes (White's reality check) | 473 |
| beats null | scores luck alone reaches on scrambled history | 388 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 4.41 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 95 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Coin news mentions 7d + Long/short account ratio (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00); Weekday sin + XS rank 30d return (+0.00); Moon phase sin (placebo) + Spot ETF net flows 5d (+0.00).

Did not work: Fear & Greed level + Long/short account ratio (-128.41); Moon phase sin (placebo) + News tone shift (24h vs 7d) (-118.41); Ichimoku cloud distance + Ichimoku tenkan-kijun (-115.96); Bollinger %B + US dollar 5d change (-105.94); Funding 7d avg + Headline volume 24h (-99.74); Ichimoku cloud distance + Weekday cos (-90.42).

**Placebo check:** moon-phase inputs rank 19 and 49 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 370 | 44.40 | -16.14 |
| 1 | 370 | 33.02 | -11.47 |
| 2 | 370 | -2.90 | -3.00 |
| 3 | 1840 | 5.50 | -0.56 |
| 4 | 430 | -2.90 | -3.00 |
| 5 | 2230 | 12.07 | -9.71 |
| 6 | 940 | -2.90 | -3.00 |
| 7 | 3630 | 8.64 | -0.86 |
| 8 | 950 | -2.33 | -3.00 |
| 9 | 1390 | -2.90 | -3.00 |
