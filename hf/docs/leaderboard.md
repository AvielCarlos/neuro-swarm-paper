# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.36.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +7.5% | 3.48 | 10.6% |
| Buy & hold, BTC | +6.0% | 2.75 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 3 (formula) | formula | 2.61 | 2.30 | 2.93 | 0.11 | 0.9% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 2.13 | 1.29 | 2.97 | 0.03 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 1.77 | 2.34 | 1.21 | 0.11 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 5m styles 7 (formula) | formula | 1.92 | 3.84 | 0.00 | 0.35 | 0.6% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 5 | HF 5m 3 (formula) | formula | 2.19 | 2.02 | 2.36 | 0.08 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 6 | past best | formula | 1.65 | 0.29 | 3.01 | 0.01 | 0.7% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 7 | HF 5m styles 7 (formula) | formula | 1.45 | 0.99 | 1.90 | 0.02 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 5m styles 7 (formula) | formula | 1.52 | 1.50 | 1.55 | 0.04 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 1.75 | 0.51 | 2.99 | 0.01 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | past best | formula | 1.41 | 1.87 | 0.95 | 0.07 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m 3 (formula) | formula | 1.07 | 1.04 | 1.10 | 0.02 | 0.5% | -0.2% | -3.60 | 0.2% | 2% | -0.00 | 1% |
| 12 | HF 5m 3 (formula) | formula | 2.84 | 3.47 | 2.20 | 0.28 | 2.4% | +0.4% | 1.72 | 1.0% | 3% | -0.00 | 14% |
| 13 | HF 5m 3 (formula) | formula | 1.35 | 0.84 | 1.86 | 0.02 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 1.54 | 2.87 | 0.21 | 0.19 | 1.2% | +0.3% | 2.93 | 0.4% | 4% | 0.00 | 5% |
| 15 | HF 5m styles 7 (formula) | formula | 1.38 | 1.28 | 1.49 | 0.03 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 286 hall-of-fame genomes: median test Sharpe 0.00, 14% positive. Correlation between validation score and test Sharpe: 0.39 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Return 7d | 0.00 |
| Return 1d | 0.00 |
| Nasdaq 5d return | 0.00 |
| Donchian position | 0.00 |
| Return 4h | 0.00 |
| Funding rate | 0.00 |
| XS rank 30d return | 0.00 |
| S&P 500 5d return | 0.00 |
| Fear & Greed level | 0.00 |
| BTC buying pressure 4h | 0.00 |
| Bollinger %B | 0.00 |
| Ichimoku cloud distance | 0.00 |
| DI+ minus DI- | 0.00 |
| Hour cos | 0.00 |
| Moon phase cos (placebo) | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +3.63·[Volatility of volatility × Regression slope 3d] -2.00·[min(Coinbase premium vs market, News: Adoption & partnerships)] +2.09·[Regression projection 14d->3d when News tone 24h > 0] +5.73·[Regression slope 14d] (every 1d) | 2.61 | 4% | +0.0% | 0.00 |
| 2 | -0.85·[Relative strength 7d × Same-hour seasonality 60d] +0.41·[(Return 7d - News: Adoption & partnerships)] +0.90·[DI+ minus DI-] -0.47·[Donchian position × XS rank 1d return] (every 1d) | 2.13 | 2% | +0.0% | 0.00 |
| 3 | -1.86·[(Lag gap vs BTC 4h - VIX 5d change)] +8.62·[min(Ichimoku tenkan-kijun, Wikipedia attention 7d change)] -2.26·[min(News: Fed & macro, DI+ minus DI-)] -2.02·[Fear & Greed level × Open interest 1d change] (every 1d) | 1.77 | 2% | +0.0% | 0.00 |
| 4 | +4.99·[Coin news tone 7d × Wikipedia attention 7d change] +8.78·[Volume surprise when S&P 500 5d return > 0] +0.23·[Coin news mentions 7d] +3.56·[(Correlation to BTC 7d - 10y yield 5d change)] (every 1d) | 1.92 | 3% | +0.0% | 0.00 |
| 5 | +4.99·[News: Regulation when Binance volume surprise > 0] -0.53·[(Elliott phase cos - News: Regulation)] +1.80·[Regression projection 3d->1d when Headline volume 24h > 0] -1.09·[Return 1h × News: Adoption & partnerships] (every 1d) | 2.19 | 3% | +0.0% | 0.00 |
| 6 | +2.73·[(Hour sin - Fear & Greed 7d change)] +3.63·[Buying pressure vs market 24h] +1.21·[max(US dollar 5d change, News tone shift (24h vs 7d))] (every 1d) | 1.65 | 4% | +0.0% | 0.00 |
| 7 | -0.90·[RSI when News: Hacks & exploits > 0] -1.91·[min(Elliott leg extension, Skewness 7d)] +0.91·[min(Coinbase premium shift, Coin Wikipedia attention)] -3.55·[max(Weekday sin, Distance from 7d mean)] (every 1d) | 1.45 | 2% | +0.0% | 0.00 |
| 8 | +0.21·[VIX level × Margin longs vs shorts 7d change] -0.72·[max(ADX trend strength, MACD hist)] -0.78·[Daily pivot distance × Correlation to BTC 7d] +0.28·[(US dollar 5d change - Relative strength 1d)] (every 1d) | 1.52 | 2% | +0.0% | 0.00 |
| 9 | -2.48·[min(BTC on-chain transactions 7d change, Cascade shock (decaying))] -0.65·[(Distance from 7d mean - OBV trend)] +1.40·[min(Donchian position, Donchian position)] +4.99·[max(Stablecoin supply 7d change, Moon phase sin (placebo))] (every 1d) | 1.75 | 2% | +0.0% | 0.00 |
| 10 | +0.99·[min(Elliott phase sin, VIX level)] +0.74·[max(Bollinger %B, Cascade shock (decaying))] -2.68·[max(Trend 30d (vol-scaled), Trend 30d (vol-scaled))] +0.30·[Distance from 7d mean × Weekday cos] (every 1d) | 1.41 | 2% | +0.0% | 0.00 |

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
| HF 5m (all 5m) | -0.1% | -0.1% | -0.1% | -0.1% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| Implied minus realised vol | high | 34 | -0.09% | 0.90x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.98x |
| Implied minus realised vol | low | 256 | -0.08% | 2.00x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.21x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Fed & macro | high | 72 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

486 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 383 |
| val drawdown | big losses in practice | 58 |
| exposure | barely trading | 367 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 353 |
| months won | one lucky month carrying the rest | 486 |
| up and down markets | only winning in one market direction | 439 |
| deflated Sharpe | best-of-many-tries luck | 486 |
| enough trades | too few bets to judge | 366 |
| t-stat | returns not clearly above zero | 484 |
| both coin groups | edge on only a few coins | 454 |
| early and late | edge in only one stretch of time | 457 |
| reality check | luck from trying thousands of genomes (White's reality check) | 486 |
| beats null | scores luck alone reaches on scrambled history | 397 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 18.63 | 12.14 | 3.87 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 65 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1.68); Long/short account ratio + Stablecoin supply 7d change (+0.50); Long/short account ratio + News: Adoption & partnerships (+0.35); BTC implied vol (DVOL) + Stablecoin supply 7d change (+0.24); Long/short account ratio + S&P 500 5d return (+0.10); Funding carry vs market + Long/short account ratio (+0.09).

Did not work: Elliott leg vs prior same-dir + Same-hour seasonality 60d (-134.91); Distance from 7d mean + Volatility of volatility (-107.64); Fear & Greed 7d change + Ichimoku tenkan-kijun (-80.68); 10y yield 5d change + Same-hour seasonality 60d (-71.78); BTC 1h move + News: Hacks & exploits (-69.94); ADX trend strength + DeFi TVL 7d change (-64.81).

**Placebo check:** moon-phase inputs rank 15 and 19 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 640 | 4.00 | -14.10 |
| 1 | 690 | 55.23 | -16.67 |
| 2 | 640 | -1.63 | -3.00 |
| 3 | 2480 | 5.22 | -1.85 |
| 4 | 990 | -2.90 | -3.00 |
| 5 | 1010 | 1.75 | -8.13 |
| 6 | 530 | -2.90 | -3.00 |
| 7 | 1860 | 4.94 | -1.86 |
| 8 | 520 | -0.80 | -3.00 |
| 9 | 530 | 1.55 | -3.00 |
