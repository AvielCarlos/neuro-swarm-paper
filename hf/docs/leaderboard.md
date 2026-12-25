# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.36.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.2% | -12.77 | 0.2% |
| Buy & hold, all 6 equal weight | +8.7% | 3.93 | 10.6% |
| Buy & hold, BTC | +6.8% | 3.06 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 3 (formula) | formula | 3.53 | 3.61 | 3.45 | 0.31 | 1.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 2.68 | 3.20 | 2.17 | 0.23 | 0.3% | +0.0% | 0.00 | 0.0% | 8% | 0.00 | 0% |
| 3 | past best | formula | 2.07 | 0.87 | 3.27 | 0.02 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 5m styles 7 (formula) | formula | 1.74 | 2.42 | 1.07 | 0.12 | 0.7% | -1.0% | -12.77 | 1.1% | 3% | 0.01 | 3% |
| 5 | HF 5m styles 7 (formula) | formula | 1.68 | 2.28 | 1.08 | 0.10 | 0.7% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 6 | HF 5m styles 7 (formula) | formula | 2.65 | 1.84 | 3.46 | 0.06 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | past best | formula | 2.21 | 3.72 | 0.70 | 0.33 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 5m 3 (formula) | formula | 1.03 | 1.72 | 0.33 | 0.06 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 9 | past best | formula | 0.80 | 0.00 | 1.60 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 10 | HF 5m styles 7 (formula) | formula | 1.27 | 2.53 | 0.00 | 0.13 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | past best | formula | 0.37 | 0.73 | -0.00 | 0.02 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 12 | HF 5m styles 7 (formula) | formula | 0.86 | 0.00 | 1.72 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 0.52 | 1.04 | 0.00 | 0.03 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m 3 (formula) | formula | 0.34 | 0.68 | 0.00 | 0.01 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 15 | HF 5m styles 7 (formula) | formula | 0.36 | 0.73 | 0.00 | 0.02 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 282 hall-of-fame genomes: median test Sharpe 0.00, 15% positive. Correlation between validation score and test Sharpe: 0.05 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Return 7d | 0.00 |
| Return 1d | 0.00 |
| S&P 500 5d return | 0.00 |
| Funding rate | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Open interest 1d change | 0.00 |
| Donchian position | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Halving cycle sin | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Hour cos | 0.00 |
| Market dispersion | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| BTC buying pressure 4h | 0.00 |
| Return 4h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.2% return, Sharpe -12.77, max drawdown 0.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +4.25·[Fear & Greed 7d change] +6.46·[(BTC 1h move - Fibonacci level gap)] +0.50·[(Elliott leg extension - Fibonacci level gap)] +7.62·[10y yield 5d change] (every 1d) | 3.53 | 3% | +0.0% | 0.00 |
| 2 | +2.81·[Return 12h × News: Fed & macro] +0.34·[min(Permutation entropy 2d, News: Regulation)] -1.38·[(BTC implied vol (DVOL) - Relative strength 1d)] +4.82·[News: Adoption & partnerships] (every 1d) | 2.68 | 8% | +0.0% | 0.00 |
| 3 | +3.72·[(Weekday cos - Distance from 1d mean)] -4.07·[(Regression projection 14d->3d - Margin longs vs shorts 7d change)] +0.24·[max(Lag gap vs BTC 4h, Volatility of volatility)] +5.38·[max(DI+ minus DI-, Bollinger %B)] (every 1d) | 2.07 | 2% | +0.0% | 0.00 |
| 4 | -0.65·[Permutation entropy 2d × Coin news mentions 7d] +5.31·[(RSI - Hour sin)] +2.17·[min(Stablecoin supply 7d change, XS rank 30d return)] +1.41·[max(Bollinger %B, Volume surprise)] (every 1d) | 1.74 | 3% | -1.0% | -12.77 |
| 5 | +4.10·[(News: Hacks & exploits - BTC on-chain transactions 7d change)] +3.03·[(Relative strength 1d - ADX trend strength)] +1.63·[News: Lawsuits & fraud when XS rank 1d return > 0] +4.70·[min(Moon phase cos (placebo), VIX 5d change)] (every 1d) | 1.68 | 3% | +0.0% | 0.00 |
| 6 | -1.36·[Elliott leg vs prior same-dir] +2.19·[Return 12h when Hour cos > 0] +3.11·[(Halving cycle sin - S&P 500 20d return)] +2.71·[BTC 1h move × Return 4h] (every 1d) | 2.65 | 2% | +0.0% | 0.00 |
| 7 | -5.41·[Volatility regime when Fear & Greed 7d change > 0] -6.33·[Margin longs vs shorts 7d change] +3.73·[min(Cascade shock (decaying), Up vs down volatility 24h)] -3.36·[(News: Fed & macro - Elliott phase cos)] (every 1d) | 2.21 | 2% | +0.0% | 0.00 |
| 8 | -1.58·[News: ETF & institutional when MACD hist > 0] +3.03·[min(Margin longs vs shorts 7d change, BTC 1d move)] +1.10·[Regression projection 3d->1d] -2.21·[(Same-hour seasonality 60d - DeFi TVL 7d change)] (every 1d) | 1.03 | 3% | +0.0% | 0.00 |
| 9 | +4.18·[max(Buying pressure 24h, BTC 1d move)] -7.85·[BTC on-chain transactions 7d change when US dollar 5d change > 0] +2.65·[min(Hour sin, Return 1h)] +5.52·[min(Hour cos, Last 15 min push)] (every 1d) | 0.80 | 1% | +0.0% | 0.00 |
| 10 | -1.53·[Fear & Greed 7d change × Trade size surprise] +2.44·[(RSI - Return 7d)] +0.15·[min(VIX level, Cascade shock (decaying))] +1.90·[Kurtosis 7d] (every 1d) | 1.27 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -8.13·Cascade fade +7.45·Hour-of-day seasonality +4.63·BTC lead-lag -4.24·Short-term reversal +4.19·Breakout (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 2 | -8.31·Cascade fade +7.36·Hour-of-day seasonality +5.87·Breakout -5.72·Short-term reversal +4.78·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +8.66·Hour-of-day seasonality -8.48·Cascade fade -5.12·Funding carry +4.94·BTC lead-lag +4.53·Breakout (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +8.88·Hour-of-day seasonality -7.52·Cascade fade +5.54·Breakout -5.46·Funding carry +5.24·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +8.80·Hour-of-day seasonality -7.88·Cascade fade +6.52·Breakout +5.79·BTC lead-lag -5.46·Funding carry (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | -8.08·Cascade fade +6.52·Hour-of-day seasonality +6.34·Breakout -5.49·Short-term reversal -3.60·Momentum rotation (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +7.45·Hour-of-day seasonality -7.23·Cascade fade +4.93·Breakout -4.49·Short-term reversal -4.04·Funding carry (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +8.48·Hour-of-day seasonality -8.25·Cascade fade -5.24·Short-term reversal +4.83·Breakout +4.41·BTC lead-lag (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | -8.26·Cascade fade +8.17·Hour-of-day seasonality +7.07·Breakout +6.47·BTC lead-lag -5.82·Short-term reversal (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | -7.95·Cascade fade +5.70·Hour-of-day seasonality +4.51·BTC lead-lag +4.19·Breakout -3.29·Momentum rotation (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | -0.3% | -0.3% | -0.3% | -0.3% |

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
| Implied minus realised vol | low | 258 | -0.08% | 2.00x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Hacks & exploits | high | 65 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 74 | +0.04% | 0.77x |
| News: Fed & macro | high | 72 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.98x |

## Luck filter (every check a genome must pass before it can go live)

482 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 460 |
| val drawdown | big losses in practice | 11 |
| exposure | barely trading | 362 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 370 |
| months won | one lucky month carrying the rest | 482 |
| up and down markets | only winning in one market direction | 468 |
| deflated Sharpe | best-of-many-tries luck | 482 |
| enough trades | too few bets to judge | 361 |
| t-stat | returns not clearly above zero | 482 |
| both coin groups | edge on only a few coins | 454 |
| early and late | edge in only one stretch of time | 460 |
| reality check | luck from trying thousands of genomes (White's reality check) | 482 |
| beats null | scores luck alone reaches on scrambled history | 464 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 2.12 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 61 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+3.21); Long/short account ratio + Stablecoin supply 7d change (+0.95); Long/short account ratio + News: Adoption & partnerships (+0.66); BTC implied vol (DVOL) + Stablecoin supply 7d change (+0.45); Long/short account ratio + S&P 500 5d return (+0.19); Funding carry vs market + Long/short account ratio (+0.18).

Did not work: ADX trend strength + DeFi TVL 7d change (-124.15); Last 15 min push + XS rank 30d return (-107.60); Buying pressure 1h + Daily pivot distance (-105.93); Long/short account ratio + XS rank 30d return (-105.83); News: Fed & macro + Spot ETF net flows 5d (-79.85); Elliott leg vs prior same-dir + Same-hour seasonality 60d (-78.89).

**Placebo check:** moon-phase inputs rank 5 and 13 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 360 | 35.53 | -11.41 |
| 1 | 370 | 30.17 | -13.26 |
| 2 | 380 | 3.83 | -3.00 |
| 3 | 1710 | -2.90 | -1.59 |
| 4 | 420 | -2.90 | -3.00 |
| 5 | 670 | 10.28 | -11.15 |
| 6 | 440 | -0.35 | -3.00 |
| 7 | 2020 | 4.43 | -1.71 |
| 8 | 530 | 17.38 | -3.00 |
| 9 | 410 | -2.90 | -3.00 |
