# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.03.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.1% | 7.48 | 0.0% |
| Buy & hold, all 6 equal weight | +2.2% | 1.25 | 9.0% |
| Buy & hold, BTC | +2.9% | 1.50 | 9.8% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 2.95 | 2.92 | 2.98 | 0.18 | 0.2% | +0.5% | 7.48 | 0.1% | 2% | -0.00 | 2% |
| 2 | HF 15m formulas 17 (formula) | formula | 3.23 | 2.21 | 4.26 | 0.09 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 15m formulas 15 (formula) | formula | 2.82 | 3.64 | 2.01 | 0.32 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 15m formulas 15 (formula) | formula | 2.63 | 2.82 | 2.43 | 0.16 | 0.4% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 5 | past best | formula | 3.75 | 3.74 | 3.77 | 0.33 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 17 (formula) | formula | 2.53 | 2.20 | 2.86 | 0.09 | 0.1% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 7 | HF 15m formulas 17 (formula) | formula | 2.45 | 2.17 | 2.72 | 0.08 | 0.2% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 8 | HF 15m formulas 15 (formula) | formula | 2.10 | 2.26 | 1.94 | 0.10 | 1.2% | +0.4% | 0.95 | 2.1% | 3% | -0.04 | 6% |
| 9 | HF 15m formulas 15 (formula) | formula | 2.51 | 2.06 | 2.96 | 0.08 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 15m formulas 17 (formula) | formula | 2.32 | 2.79 | 1.85 | 0.16 | 0.4% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 11 | HF 15m formulas 17 (formula) | formula | 2.55 | 2.18 | 2.91 | 0.09 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 15m formulas 15 (formula) | formula | 2.34 | 2.57 | 2.12 | 0.14 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 13 | HF 15m formulas 15 (formula) | formula | 2.05 | 1.78 | 2.32 | 0.05 | 0.1% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 14 | HF 15m formulas 15 (formula) | formula | 2.35 | 1.95 | 2.74 | 0.07 | 0.4% | -0.8% | -4.48 | 1.7% | 2% | 0.00 | 7% |
| 15 | HF 15m formulas 15 (formula) | formula | 2.22 | 2.95 | 1.49 | 0.19 | 0.2% | -0.2% | -4.77 | 0.4% | 4% | -0.00 | 0% |

Across all 278 hall-of-fame genomes: median test Sharpe 0.00, 15% positive. Correlation between validation score and test Sharpe: 0.19 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Permutation entropy 2d | 0.00 |
| Nasdaq 5d return | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| News: Hacks & exploits | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Return 1d | 0.00 |
| Coinbase premium vs market | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Hour cos | 0.00 |
| Regression slope 14d | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Return 4h | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Kurtosis 7d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.1% return, Sharpe 7.48, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.58·[Market dispersion × Weekday sin] +1.99·[Ichimoku cloud distance] -1.05·[max(Donchian position, Permutation entropy 2d)] -2.98·[VIX level × S&P 500 5d return] (every 1d) | 2.95 | 2% | +0.5% | 7.48 |
| 2 | +1.13·[max(Funding 7d avg, News: ETF & institutional)] +6.44·[Bollinger %B × Relative strength 7d] -3.10·[max(Autocorrelation 3d, Hour sin)] +3.48·[Donchian position] (every 1d) | 3.23 | 2% | +0.0% | 0.00 |
| 3 | +0.33·[Kurtosis 7d] -5.58·[min(Hacker News crypto attention, Binance volume surprise)] -3.49·[min(BTC implied vol (DVOL), Long/short account ratio)] +9.29·[(Return 12h - MACD hist)] (every 1d) | 2.82 | 2% | +0.0% | 0.00 |
| 4 | -1.83·[Elliott leg extension × Cascade shock (decaying)] -5.53·[News: ETF & institutional × News: Fed & macro] -0.42·[(Coin news mentions 7d - Buying pressure 4h)] +3.21·[Distance from 7d mean] (every 1d) | 2.63 | 4% | +0.0% | 0.00 |
| 5 | +5.32·[Volatility of volatility when Quarter-hour buying pressure 4h > 0] +0.16·[Volatility regime when Funding 7d avg > 0] -2.91·[min(Elliott leg extension, DI+ minus DI-)] +1.65·[(Regression slope 3d - DI+ minus DI-)] (every 1d) | 3.75 | 2% | +0.0% | 0.00 |
| 6 | +4.25·[ADX trend strength when Skewness 7d > 0] -0.61·[(Long/short account ratio - Ichimoku tenkan-kijun)] -0.90·[(Stablecoin supply 7d change - Correlation to BTC 7d)] +10.31·[min(DI+ minus DI-, Donchian position)] (every 1d) | 2.53 | 3% | +0.0% | 0.00 |
| 7 | +1.35·[(News: Regulation - Return 1d)] +1.72·[News: Fed & macro when VIX level > 0] -0.84·[ADX trend strength when XS rank 30d return > 0] +4.24·[max(Coin news tone 7d, Fibonacci level gap)] (every 1d) | 2.45 | 5% | +0.0% | 0.00 |
| 8 | -8.03·[(Relative strength 7d - VIX 5d change)] +3.18·[max(Regression slope 14d, Relative strength 1d)] -0.22·[Regression slope 14d] +5.63·[BTC 1d move × S&P 500 5d return] (every 1d) | 2.10 | 3% | +0.4% | 0.95 |
| 9 | -0.75·[max(Return 1h, Halving cycle sin)] +1.04·[min(Ichimoku cloud distance, MACD hist)] -2.26·[Elliott leg vs prior same-dir when Volatility regime > 0] -1.34·[(Hacker News crypto attention - Hour cos)] (every 4h) | 2.51 | 2% | +0.0% | 0.00 |
| 10 | +4.85·[Elliott phase cos] -1.67·[max(Coin news tone 7d, Nasdaq 5d return)] -1.04·[Funding 7d avg when Halving cycle sin > 0] +10.39·[min(Return 1d, Hour cos)] (every 1d) | 2.32 | 6% | +0.0% | 0.00 |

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
| HF 15m formulas (all 15m) | +0.2% | +0.2% | +0.2% | +0.2% |

Species teams on the test window: neural +0.0%; formula +0.1%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
| Long/short account ratio | low | 19 | +0.12% | 1.23x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.89x |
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

478 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 346 |
| val drawdown | big losses in practice | 34 |
| exposure | barely trading | 358 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 323 |
| months won | one lucky month carrying the rest | 471 |
| up and down markets | only winning in one market direction | 367 |
| deflated Sharpe | best-of-many-tries luck | 478 |
| enough trades | too few bets to judge | 358 |
| t-stat | returns not clearly above zero | 476 |
| both coin groups | edge on only a few coins | 418 |
| early and late | edge in only one stretch of time | 422 |
| reality check | luck from trying thousands of genomes (White's reality check) | 478 |
| beats null | scores luck alone reaches on scrambled history | 393 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 24.38 | 4.28 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 96 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00); Weekday sin + XS rank 30d return (+0.00); Moon phase sin (placebo) + Spot ETF net flows 5d (+0.00); Distance from 1d mean + Fear & Greed level (+0.00).

Did not work: Fear & Greed level + Long/short account ratio (-109.15); Moon phase sin (placebo) + News tone shift (24h vs 7d) (-100.65); Ichimoku cloud distance + Ichimoku tenkan-kijun (-98.56); Bollinger %B + US dollar 5d change (-94.96); Funding 7d avg + Headline volume 24h (-84.78); BTC 1h move + Headline volume 24h (-77.19).

**Placebo check:** moon-phase inputs rank 12 and 30 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 640 | 6.00 | -12.04 |
| 11 | 640 | 37.82 | -10.73 |
| 12 | 640 | -2.90 | -3.00 |
| 13 | 1250 | 11.63 | -5.25 |
| 14 | 1000 | -2.90 | -3.00 |
| 15 | 3820 | 1.23 | -1.09 |
| 16 | 1040 | 3.98 | -3.00 |
| 17 | 3670 | 6.34 | -1.19 |
| 18 | 1040 | -2.25 | -3.00 |
| 19 | 1480 | -2.90 | -3.00 |
