# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.10.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.2% | 5.88 | 0.1% |
| Buy & hold, all 6 equal weight | +7.7% | 3.55 | 10.6% |
| Buy & hold, BTC | +6.0% | 2.75 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 3 (formula) | formula | 2.41 | 2.08 | 2.75 | 0.08 | 1.2% | +0.4% | 4.80 | 0.3% | 6% | 0.01 | 1% |
| 2 | HF 5m 3 (formula) | formula | 2.32 | 3.30 | 1.34 | 0.25 | 1.1% | +0.8% | 7.12 | 0.3% | 5% | 0.02 | 2% |
| 3 | HF 5m 3 (formula) | formula | 2.32 | 0.92 | 3.73 | 0.02 | 0.4% | -0.1% | -1.72 | 0.2% | 2% | 0.00 | 0% |
| 4 | HF 5m 3 (formula) | formula | 1.51 | 1.60 | 1.41 | 0.05 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m 3 (formula) | formula | 1.87 | 2.51 | 1.23 | 0.12 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | past best | formula | 2.26 | 1.44 | 3.07 | 0.04 | 0.3% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 7 | HF 5m 3 (formula) | formula | 2.51 | 1.68 | 3.33 | 0.05 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 5m 3 (formula) | formula | 1.89 | 0.97 | 2.80 | 0.02 | 0.4% | -0.1% | -1.62 | 0.4% | 3% | 0.01 | 1% |
| 9 | HF 5m styles 7 (formula) | formula | 2.25 | 4.49 | 0.00 | 0.51 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 10 | HF 5m 3 (formula) | formula | 1.66 | 1.22 | 2.11 | 0.03 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m 3 (formula) | formula | 1.63 | 2.43 | 0.84 | 0.11 | 1.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 5m 3 (formula) | formula | 1.97 | 3.45 | 0.49 | 0.27 | 0.5% | -0.1% | -5.62 | 0.1% | 4% | 0.00 | 0% |
| 13 | HF 5m 3 (formula) | formula | 1.23 | 0.85 | 1.61 | 0.02 | 1.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m 3 (formula) | formula | 1.31 | 1.76 | 0.86 | 0.06 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 5m 3 (formula) | formula | 1.26 | 0.44 | 2.08 | 0.01 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 276 hall-of-fame genomes: median test Sharpe 0.00, 14% positive. Correlation between validation score and test Sharpe: 0.35 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Return 7d | 0.00 |
| Return 1d | 0.00 |
| Donchian position | 0.00 |
| Return 4h | 0.00 |
| Funding rate | 0.00 |
| S&P 500 5d return | 0.00 |
| BTC buying pressure 4h | 0.00 |
| Open interest 1d change | 0.00 |
| Market dispersion | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Halving cycle sin | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Hour cos | 0.00 |
| Nasdaq 5d return | 0.00 |
| Funding carry vs market | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.2% return, Sharpe 5.88, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -5.92·[(Elliott leg extension - Regression slope 3d)] +3.39·[Relative strength 7d when Kaufman efficiency > 0] +1.93·[Lag gap vs BTC 4h when Open interest 1d change > 0] +7.64·[Regression slope 14d] (every 1d) | 2.41 | 6% | +0.4% | 4.80 |
| 2 | -1.56·[Stablecoin supply 7d change] -3.70·[Funding carry vs market] +0.94·[(Buying pressure 1h - 10y yield 5d change)] +3.40·[(Lag gap vs BTC 4h - Elliott leg extension)] (every 1d) | 2.32 | 5% | +0.8% | 7.12 |
| 3 | -4.59·[min(Volume surprise, Headline volume 24h)] +0.89·[(News: ETF & institutional - Permutation entropy 2d)] +0.92·[(News tone shift (24h vs 7d) - Quarter-hour buying pressure 4h)] +4.94·[Buying pressure 24h when Ichimoku tenkan-kijun > 0] (every 1d) | 2.32 | 2% | -0.1% | -1.72 |
| 4 | -7.88·[max(Return 3d, News: Regulation)] -0.63·[Fibonacci level gap] -4.59·[max(DeFi TVL 7d change, Regression projection 3d->1d)] +4.33·[(Autocorrelation 3d - Coinbase premium vs market)] (every 1d) | 1.51 | 2% | +0.0% | 0.00 |
| 5 | +3.30·[BTC 1h move] -3.33·[max(MACD hist, S&P 500 5d return)] +2.75·[Spot ETF net flows 5d × Headline volume 24h] +0.85·[min(Regression slope 14d, Volatility regime)] (every 1d) | 1.87 | 2% | +0.0% | 0.00 |
| 6 | -1.84·[Trend 30d (vol-scaled)] +0.09·[(News tone 24h - Kurtosis 7d)] +5.44·[BTC on-chain transactions 7d change when News tone shift (24h vs 7d) > 0] -1.97·[US dollar 5d change] (every bar) | 2.26 | 6% | +0.0% | 0.00 |
| 7 | +0.86·[(XS rank 30d return - BTC buying pressure 4h)] +3.34·[News tone shift (24h vs 7d)] +1.57·[max(Buying pressure 4h, Coin Wikipedia attention)] +1.90·[Weekday sin when Fibonacci level gap > 0] (every 1d) | 2.51 | 2% | +0.0% | 0.00 |
| 8 | +0.57·[(Coin news tone 7d - Donchian position)] +1.90·[XS rank 30d return × News: Adoption & partnerships] +3.85·[(Options skew 25d - Relative strength 7d)] +3.14·[min(News: Fed & macro, VIX 5d change)] (every 1d) | 1.89 | 3% | -0.1% | -1.62 |
| 9 | +3.49·[min(Halving cycle cos, Elliott phase sin)] +0.63·[(Elliott leg extension - Elliott leg vs prior same-dir)] +13.14·[(Kaufman efficiency - Buying pressure 1h)] +0.36·[Coinbase premium shift when Weekday sin > 0] (every 1d) | 2.25 | 1% | +0.0% | 0.00 |
| 10 | +3.78·[Coin news tone 7d when Weekday cos > 0] -0.56·[Halving cycle sin when Elliott leg extension > 0] +0.99·[Buying pressure 24h] +1.19·[Funding rate × Weekday cos] (every 1d) | 1.66 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +7.88·Moving-average trend +7.26·Breakout +4.72·Pairs / relative value -3.66·Funding carry -2.79·Grid (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +18.84·Breakout -8.90·Momentum rotation +6.41·Moving-average trend +5.59·Mean reversion -4.69·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +13.38·Breakout +8.90·Mean reversion +5.80·Moving-average trend +4.51·BTC lead-lag -2.43·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +17.05·Breakout -10.70·Grid +9.06·Mean reversion +7.70·Moving-average trend -4.50·DCA (buy the dip) (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +13.79·Breakout +6.01·Moving-average trend -5.18·Grid +5.02·BTC lead-lag +4.64·Mean reversion (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +13.41·Breakout -10.87·Grid +7.78·Moving-average trend +5.49·Mean reversion +3.97·BTC lead-lag (every 1d) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +13.43·Breakout +7.33·Moving-average trend +6.05·Mean reversion -5.12·Grid +3.61·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +13.34·Breakout +7.89·Moving-average trend +5.92·Mean reversion -5.07·Cascade fade -3.82·DCA (buy the dip) (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +11.77·Breakout -6.69·Grid +6.04·Moving-average trend +5.52·Mean reversion +4.01·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +13.41·Breakout +8.42·Mean reversion +5.76·Moving-average trend +4.21·BTC lead-lag -3.92·Cascade fade (every 1d) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +0.4% | +0.4% | +0.4% | +0.4% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.2%; style +0.0%.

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

476 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 384 |
| val drawdown | big losses in practice | 52 |
| exposure | barely trading | 356 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 359 |
| months won | one lucky month carrying the rest | 468 |
| up and down markets | only winning in one market direction | 404 |
| deflated Sharpe | best-of-many-tries luck | 476 |
| enough trades | too few bets to judge | 356 |
| t-stat | returns not clearly above zero | 443 |
| both coin groups | edge on only a few coins | 402 |
| early and late | edge in only one stretch of time | 414 |
| reality check | luck from trying thousands of genomes (White's reality check) | 476 |
| beats null | scores luck alone reaches on scrambled history | 430 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.11 | 0.00 | 3.54 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 63 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+2.32); Long/short account ratio + Stablecoin supply 7d change (+0.69); Long/short account ratio + News: Adoption & partnerships (+0.48); BTC implied vol (DVOL) + Stablecoin supply 7d change (+0.33); Long/short account ratio + S&P 500 5d return (+0.14); Funding carry vs market + Long/short account ratio (+0.13).

Did not work: Elliott leg vs prior same-dir + Same-hour seasonality 60d (-186.73); BTC 1h move + News: Hacks & exploits (-96.81); ADX trend strength + DeFi TVL 7d change (-89.70); 10y yield 5d change + Same-hour seasonality 60d (-80.20); Last 15 min push + XS rank 30d return (-77.74); Buying pressure 1h + Daily pivot distance (-76.54).

**Placebo check:** moon-phase inputs rank 10 and 26 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 670 | 23.29 | -12.28 |
| 1 | 750 | 46.53 | -14.87 |
| 2 | 640 | 2.66 | -3.00 |
| 3 | 2580 | 2.05 | -1.50 |
| 4 | 1000 | 2.88 | -3.00 |
| 5 | 1480 | 12.46 | -6.66 |
| 6 | 750 | -2.90 | -3.00 |
| 7 | 2400 | 8.05 | -2.18 |
| 8 | 770 | -2.90 | -3.00 |
| 9 | 900 | 8.25 | -3.00 |
