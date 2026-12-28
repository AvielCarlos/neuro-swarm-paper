# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.38.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.0% | -2.19 | 0.2% |
| Buy & hold, all 6 equal weight | +2.1% | 1.21 | 9.0% |
| Buy & hold, BTC | +2.9% | 1.50 | 9.8% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.32 | 2.20 | 2.43 | 0.09 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 3.10 | 3.13 | 3.07 | 0.21 | 0.1% | -0.1% | -1.16 | 0.6% | 5% | 0.02 | 2% |
| 3 | HF 5m styles 7 (formula) | formula | 3.60 | 6.10 | 1.10 | 0.84 | 0.2% | -0.0% | -0.23 | 0.1% | 4% | 0.01 | 1% |
| 4 | HF 5m styles 7 (formula) | formula | 2.52 | 2.29 | 2.75 | 0.11 | 0.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 5 | HF 5m styles 7 (formula) | formula | 1.59 | 1.54 | 1.63 | 0.04 | 0.4% | -0.1% | -4.16 | 0.3% | 3% | -0.00 | 0% |
| 6 | HF 5m styles 7 (formula) | formula | 1.86 | 2.39 | 1.34 | 0.09 | 0.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 7 | HF 5m styles 7 (formula) | formula | 2.02 | 2.89 | 1.14 | 0.17 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 5m styles 7 (formula) | formula | 1.73 | 1.98 | 1.49 | 0.07 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 1.98 | 3.24 | 0.72 | 0.24 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | past best | formula | 1.77 | 1.63 | 1.90 | 0.05 | 0.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 11 | HF 5m styles 7 (formula) | formula | 1.45 | 1.30 | 1.61 | 0.03 | 0.4% | -0.2% | -2.82 | 0.5% | 4% | 0.00 | 3% |
| 12 | HF 5m styles 7 (formula) | formula | 1.91 | 1.48 | 2.34 | 0.04 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 1.81 | 1.50 | 2.12 | 0.04 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 2.40 | 1.25 | 3.55 | 0.03 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | past best | formula | 1.65 | 1.29 | 2.01 | 0.03 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 279 hall-of-fame genomes: median test Sharpe 0.00, 9% positive. Correlation between validation score and test Sharpe: 0.53 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Quarter-hour buying pressure 4h | 0.00 |
| News: Hacks & exploits | 0.00 |
| Nasdaq 5d return | 0.00 |
| Permutation entropy 2d | 0.00 |
| Return 1d | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Fear & Greed 7d change | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Hour cos | 0.00 |
| Coinbase premium vs market | 0.00 |
| Kurtosis 7d | 0.00 |
| Hacker News crypto attention | 0.00 |
| Regression slope 14d | 0.00 |
| VIX level | 0.00 |
| Buying pressure vs market 24h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.0% return, Sharpe -2.19, max drawdown 0.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.95·[Hacker News crypto attention × News: Hacks & exploits] +10.28·[(Volatility of volatility - Relative strength 7d)] +0.11·[max(News: ETF & institutional, Buying pressure 4h)] -3.26·[max(Ichimoku tenkan-kijun, News tone shift (24h vs 7d))] (every 1d) | 2.32 | 2% | +0.0% | 0.00 |
| 2 | +0.87·[Hour cos when Fear & Greed 7d change > 0] +3.32·[News: Fed & macro × Regression projection 14d->3d] +2.28·[Halving cycle cos × Regression projection 14d->3d] +0.70·[Nasdaq 5d return × RSI] (every 1d) | 3.10 | 5% | -0.1% | -1.16 |
| 3 | +3.75·[(Distance from 7d mean - Headline volume 24h)] -0.14·[min(Market dispersion, BTC buying pressure 4h)] -0.64·[OBV trend × Variance ratio (Hurst proxy)] +3.32·[Return 1d when Nasdaq 5d return > 0] (every 1d) | 3.60 | 4% | -0.0% | -0.23 |
| 4 | +2.57·[(Regression slope 3d - Wikipedia attention 7d change)] +1.57·[max(US dollar 5d change, News: Regulation)] +4.51·[News tone 24h × XS rank 30d return] +1.24·[max(Return 3d, Donchian position)] (every 1d) | 2.52 | 3% | +0.0% | 0.00 |
| 5 | +5.08·[Regression projection 14d->3d × Permutation entropy 2d] -0.46·[max(Halving cycle cos, Binance volume surprise)] -1.45·[Wikipedia attention 7d change × Ichimoku cloud distance] +1.52·[max(DI+ minus DI-, OBV trend)] (every 1d) | 1.59 | 3% | -0.1% | -4.16 |
| 6 | +4.43·[(Fibonacci level gap - Binance volume surprise)] -1.68·[(Return 1d - Open interest 1d change)] -3.68·[(Return 3d - Coin Wikipedia attention)] +5.18·[Margin longs vs shorts 7d change] (every 1d) | 1.86 | 3% | +0.0% | 0.00 |
| 7 | +3.38·[min(News: Regulation, News: Adoption & partnerships)] +0.45·[News: Fed & macro] -2.09·[(Relative strength 7d - Daily pivot distance)] +0.40·[Return 12h × Fear & Greed 7d change] (every 1d) | 2.02 | 2% | +0.0% | 0.00 |
| 8 | -3.27·[Buying pressure 24h] +2.96·[Long/short account ratio when Volatility of volatility > 0] -0.98·[(Hour cos - Moon phase cos (placebo))] +2.42·[S&P 500 20d return × S&P 500 5d return] (every 1d) | 1.73 | 2% | +0.0% | 0.00 |
| 9 | +0.51·[Fibonacci level gap × Funding 7d avg] +2.82·[VIX level when Regression slope 14d > 0] +2.29·[min(Wikipedia crypto attention, Relative strength 1d)] +2.14·[VIX level] (every 1d) | 1.98 | 2% | +0.0% | 0.00 |
| 10 | +7.34·[Buying pressure 24h × Wikipedia crypto attention] +0.72·[DI+ minus DI-] +6.10·[max(News: ETF & institutional, S&P 500 20d return)] -0.91·[(BTC 1d move - Volatility of volatility)] (every 1d) | 1.77 | 3% | +0.0% | 0.00 |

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
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | -0.0% | -0.0% | -0.0% | -0.0% |

Species teams on the test window: neural +0.0%; formula -0.0%; style +0.0%.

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
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| News: Hacks & exploits | high | 68 | +0.06% | 1.22x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.05x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Headline volume 24h | high | 85 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

479 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 316 |
| val drawdown | big losses in practice | 57 |
| exposure | barely trading | 321 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 276 |
| months won | one lucky month carrying the rest | 468 |
| up and down markets | only winning in one market direction | 348 |
| deflated Sharpe | best-of-many-tries luck | 478 |
| enough trades | too few bets to judge | 320 |
| t-stat | returns not clearly above zero | 474 |
| both coin groups | edge on only a few coins | 374 |
| early and late | edge in only one stretch of time | 400 |
| reality check | luck from trying thousands of genomes (White's reality check) | 479 |
| beats null | scores luck alone reaches on scrambled history | 432 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 12.73 | 6.95 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 97 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00); Weekday sin + XS rank 30d return (+0.00); Moon phase sin (placebo) + Spot ETF net flows 5d (+0.00); Distance from 1d mean + Fear & Greed level (+0.00).

Did not work: DI+ minus DI- + Donchian position (-197.18); Donchian position + Ichimoku tenkan-kijun (-112.71); Ichimoku tenkan-kijun + Regression projection 3d->1d (-107.37); Donchian position + Regression slope 3d (-103.09); Donchian position + Ichimoku cloud distance (-95.12); Donchian position + Fibonacci level gap (-94.85).

**Placebo check:** moon-phase inputs rank 20 and 36 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 630 | 31.79 | -8.83 |
| 1 | 700 | 37.72 | -10.36 |
| 2 | 580 | -2.90 | -3.00 |
| 3 | 1940 | 9.98 | -3.00 |
| 4 | 850 | -2.58 | -3.00 |
| 5 | 1830 | 10.84 | -5.22 |
| 6 | 820 | -2.90 | -3.00 |
| 7 | 3050 | 8.07 | -1.75 |
| 8 | 820 | -2.90 | -3.00 |
| 9 | 1000 | 0.60 | -3.00 |
