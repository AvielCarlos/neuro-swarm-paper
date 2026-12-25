# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.20.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.2% | -6.87 | 0.2% |
| Buy & hold, all 6 equal weight | +8.7% | 3.96 | 10.6% |
| Buy & hold, BTC | +7.7% | 3.41 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.04 | 1.82 | 2.25 | 0.06 | 0.8% | -0.8% | -6.91 | 0.8% | 2% | 0.00 | 10% |
| 2 | HF 5m 3 (formula) | formula | 2.47 | 2.28 | 2.65 | 0.10 | 1.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 2.43 | 2.09 | 2.78 | 0.08 | 1.1% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 4 | HF 5m 3 (formula) | formula | 2.03 | 2.19 | 1.87 | 0.08 | 1.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m 3 (formula) | formula | 3.57 | 3.18 | 3.97 | 0.23 | 0.1% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 6 | HF 5m styles 7 (formula) | formula | 2.46 | 3.59 | 1.33 | 0.30 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 5m 3 (formula) | formula | 2.75 | 3.39 | 2.11 | 0.25 | 0.1% | +0.5% | 6.43 | 0.3% | 2% | 0.00 | 2% |
| 8 | HF 5m 3 (formula) | formula | 2.19 | 1.92 | 2.46 | 0.07 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | past best | formula | 1.79 | 2.21 | 1.37 | 0.09 | 0.8% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m 3 (formula) | formula | 2.43 | 3.51 | 1.36 | 0.29 | 0.2% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 11 | HF 5m 3 (formula) | formula | 2.53 | 1.78 | 3.28 | 0.03 | 0.1% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 12 | HF 5m 3 (formula) | formula | 1.61 | 1.47 | 1.75 | 0.03 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 13 | HF 5m 3 (formula) | formula | 2.10 | 2.19 | 2.02 | 0.09 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | past best | style | 2.76 | 3.28 | 2.24 | 0.30 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 5m 3 (formula) | formula | 1.74 | 2.86 | 0.63 | 0.17 | 0.2% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |

Across all 280 hall-of-fame genomes: median test Sharpe 0.00, 15% positive. Correlation between validation score and test Sharpe: 0.06 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Up vs down volatility 24h | 0.00 |
| Return 4h | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Options skew 25d | 0.00 |
| News: Fed & macro | 0.00 |
| Funding 7d avg | 0.00 |
| Buying pressure 4h | 0.00 |
| Return 7d | 0.00 |
| Return 3d | 0.00 |
| Binance volume surprise | 0.00 |
| Regression slope 14d | 0.00 |
| Wikipedia attention 7d change | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Hacker News crypto attention | 0.00 |
| XS rank 1d return | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.2% return, Sharpe -6.87, max drawdown 0.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +9.42·[min(BTC 1d move, Correlation to BTC 7d)] +11.01·[VIX 5d change] -1.30·[Buying pressure 1h × Implied minus realised vol] -7.68·[(Trend 30d (vol-scaled) - Return 7d)] (every 1d) | 2.04 | 2% | -0.8% | -6.91 |
| 2 | -3.94·[min(News: ETF & institutional, DI+ minus DI-)] -0.76·[Open interest 1d change] +1.72·[Relative strength 1d] -0.47·[10y yield 5d change × DI+ minus DI-] (every 1d) | 2.47 | 3% | +0.0% | 0.00 |
| 3 | +5.70·[min(News: Hacks & exploits, Stablecoin supply 7d change)] -1.04·[min(BTC buying pressure 4h, Funding carry vs market)] +28.89·[Last 15 min push] -6.01·[S&P 500 20d return × US dollar 5d change] (every 1d) | 2.43 | 4% | +0.0% | 0.00 |
| 4 | -3.60·[Moon phase cos (placebo)] +1.93·[Coin news tone 7d when Volatility of volatility > 0] -2.99·[OBV trend] -0.81·[(DeFi TVL 7d change - Elliott leg vs prior same-dir)] (every 1d) | 2.03 | 2% | +0.0% | 0.00 |
| 5 | -0.14·[min(Halving cycle sin, Kurtosis 7d)] +2.00·[(News: Fed & macro - Spot ETF net flows 5d)] -2.69·[News tone 24h when Funding carry vs market > 0] (every 0.5h) | 3.57 | 3% | +0.0% | 0.00 |
| 6 | +0.94·[Kaufman efficiency] +0.26·[max(Buying pressure 24h, Fear & Greed level)] -2.79·[Ichimoku tenkan-kijun when Weekday cos > 0] -0.69·[US dollar 5d change] (every 1d) | 2.46 | 2% | +0.0% | 0.00 |
| 7 | +3.51·[max(Stablecoin supply 7d change, Relative strength 7d)] -0.71·[BTC implied vol (DVOL)] +1.98·[RSI × Kaufman efficiency] +2.47·[(News tone shift (24h vs 7d) - Return 12h)] (every 1d) | 2.75 | 2% | +0.5% | 6.43 |
| 8 | -0.29·[Lag gap vs BTC 4h × Correlation to BTC 7d] +1.47·[Wikipedia crypto attention] +3.64·[(News tone shift (24h vs 7d) - Permutation entropy 2d)] +2.72·[Elliott leg vs prior same-dir when News: Hacks & exploits > 0] (every 1d) | 2.19 | 2% | +0.0% | 0.00 |
| 9 | -4.34·[News: ETF & institutional when Elliott leg extension > 0] +0.46·[Headline volume 24h × BTC 1d move] +1.98·[max(DeFi TVL 7d change, Funding 7d avg)] +1.64·[min(News tone shift (24h vs 7d), Daily pivot distance)] (every 1d) | 1.79 | 2% | +0.0% | 0.00 |
| 10 | -1.13·[Relative strength 1d when Stablecoin supply 7d change > 0] +5.79·[Hour sin] +3.92·[OBV trend] +4.59·[min(Return 4h, ADX trend strength)] (every 1d) | 2.43 | 4% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 2.76 | 2% | +0.0% | 0.00 |
| 2 | -8.13·Cascade fade +7.45·Hour-of-day seasonality +4.63·BTC lead-lag -4.24·Short-term reversal +4.19·Breakout (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 3 | -8.31·Cascade fade +7.36·Hour-of-day seasonality +5.87·Breakout -5.72·Short-term reversal +4.78·BTC lead-lag (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +8.66·Hour-of-day seasonality -8.48·Cascade fade -5.12·Funding carry +4.94·BTC lead-lag +4.53·Breakout (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +8.88·Hour-of-day seasonality -7.52·Cascade fade +5.54·Breakout -5.46·Funding carry +5.24·BTC lead-lag (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +8.80·Hour-of-day seasonality -7.88·Cascade fade +6.52·Breakout +5.79·BTC lead-lag -5.46·Funding carry (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 7 | -8.08·Cascade fade +6.52·Hour-of-day seasonality +6.34·Breakout -5.49·Short-term reversal -3.60·Momentum rotation (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +7.45·Hour-of-day seasonality -7.23·Cascade fade +4.93·Breakout -4.49·Short-term reversal -4.04·Funding carry (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +8.48·Hour-of-day seasonality -8.25·Cascade fade -5.24·Short-term reversal +4.83·Breakout +4.41·BTC lead-lag (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 10 | -8.26·Cascade fade +8.17·Hour-of-day seasonality +7.07·Breakout +6.47·BTC lead-lag -5.82·Short-term reversal (every 1h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula -0.2%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| Implied minus realised vol | high | 34 | -0.09% | 0.90x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.98x |
| Implied minus realised vol | low | 258 | -0.07% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: Hacks & exploits | high | 65 | +0.06% | 1.21x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 74 | +0.04% | 0.77x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.98x |

## Luck filter (every check a genome must pass before it can go live)

480 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 380 |
| val drawdown | big losses in practice | 30 |
| exposure | barely trading | 372 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 338 |
| months won | one lucky month carrying the rest | 479 |
| up and down markets | only winning in one market direction | 426 |
| deflated Sharpe | best-of-many-tries luck | 480 |
| enough trades | too few bets to judge | 368 |
| t-stat | returns not clearly above zero | 459 |
| both coin groups | edge on only a few coins | 422 |
| early and late | edge in only one stretch of time | 436 |
| reality check | luck from trying thousands of genomes (White's reality check) | 480 |
| beats null | scores luck alone reaches on scrambled history | 421 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 11.51 | 4.71 |
| style | 0.00 | 0.00 | 3.39 |

## What works with what (ledger after 59 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+4.44); Long/short account ratio + Stablecoin supply 7d change (+1.31); Long/short account ratio + News: Adoption & partnerships (+0.92); BTC implied vol (DVOL) + Stablecoin supply 7d change (+0.63); Long/short account ratio + S&P 500 5d return (+0.27); Funding carry vs market + Long/short account ratio (+0.25).

Did not work: Long/short account ratio + XS rank 30d return (-146.48); News: Fed & macro + Spot ETF net flows 5d (-101.24); Return 3d + Return 4h (-92.84); Elliott phase cos + Return 4h (-92.39); Elliott leg vs prior same-dir + Return 3d (-87.23); BTC hash rate 14d change + Spot ETF net flows 5d (-86.93).

**Placebo check:** moon-phase inputs rank 3 and 13 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 780 | 29.87 | -12.80 |
| 1 | 780 | 37.22 | -10.86 |
| 2 | 790 | 4.38 | -3.00 |
| 3 | 2840 | 3.54 | -1.62 |
| 4 | 1440 | 14.98 | -3.00 |
| 5 | 700 | 7.69 | -3.00 |
| 6 | 450 | -2.90 | -3.00 |
| 7 | 2150 | 6.39 | -1.63 |
| 8 | 450 | -2.50 | -3.00 |
| 9 | 420 | -2.90 | -3.00 |
