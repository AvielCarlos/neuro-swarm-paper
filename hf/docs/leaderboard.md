# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-03 to 2026-12-13 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-13 to 2026-12-27** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.05.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.1% | 5.86 | 0.0% |
| Buy & hold, all 6 equal weight | +4.0% | 2.00 | 10.6% |
| Buy & hold, BTC | +2.6% | 1.37 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 2.19 | 1.14 | 3.25 | 0.03 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 2 | HF 15m formulas 15 (formula) | formula | 1.84 | 2.33 | 1.34 | 0.11 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 15m formulas 15 (formula) | formula | 1.25 | 0.80 | 1.71 | 0.02 | 0.1% | +0.4% | 5.86 | 0.2% | 2% | 0.01 | 1% |
| 4 | HF 15m formulas 15 (formula) | formula | 1.08 | 0.00 | 2.16 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 5 | HF 15m formulas 15 (formula) | formula | 0.98 | 0.00 | 1.97 | 0.00 | 0.8% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 6 | HF 15m formulas 15 (formula) | formula | 1.21 | 0.00 | 2.42 | 0.00 | 0.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 7 | HF 15m formulas 15 (formula) | formula | 0.52 | 1.05 | 0.00 | 0.02 | 0.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 8 | HF 15m formulas 15 (formula) | formula | 0.60 | 0.00 | 1.21 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | past best | formula | 0.63 | 1.26 | 0.00 | 0.03 | 0.4% | -0.4% | -3.33 | 0.7% | 1% | -0.02 | 6% |
| 10 | HF 15m formulas 15 (formula) | formula | 0.29 | 0.63 | -0.04 | 0.01 | 3.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 15m formulas 15 (formula) | formula | 0.34 | 0.69 | 0.00 | 0.01 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 12 | HF 15m formulas 15 (formula) | formula | 0.00 | 0.00 | 0.00 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 13 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 277 hall-of-fame genomes: median test Sharpe 0.00, 8% positive. Correlation between validation score and test Sharpe: 0.40 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Nasdaq 5d return | 0.00 |
| Permutation entropy 2d | 0.00 |
| News: Hacks & exploits | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Hour cos | 0.00 |
| Buying pressure 4h | 0.00 |
| Funding carry vs market | 0.00 |
| Headline volume 24h | 0.00 |
| Skewness 7d | 0.00 |
| Bollinger %B | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Donchian position | 0.00 |
| Funding rate | 0.00 |
| News tone 24h | 0.00 |
| Market dispersion | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.1% return, Sharpe 5.86, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.37·[max(Ichimoku tenkan-kijun, Volatility of volatility)] +1.68·[Return 1h] -2.41·[min(Permutation entropy 2d, Regression projection 3d->1d)] -0.52·[min(Margin longs vs shorts 7d change, Implied minus realised vol)] (every 1d) | 2.19 | 3% | +0.0% | 0.00 |
| 2 | +1.21·[Cascade shock (decaying)] +0.41·[Fear & Greed level] +1.33·[Permutation entropy 2d when Relative strength 1d > 0] +0.15·[(Funding rate - Bollinger %B)] (every 1d) | 1.84 | 2% | +0.0% | 0.00 |
| 3 | +0.92·[(Donchian position - Hour sin)] +1.18·[max(Ichimoku cloud distance, BTC on-chain transactions 7d change)] +1.29·[Daily pivot distance × News: Regulation] +1.88·[Halving cycle sin] (every 1d) | 1.25 | 2% | +0.4% | 5.86 |
| 4 | -2.70·[(Hour cos - Hour sin)] -0.43·[Kurtosis 7d] +2.19·[Nasdaq 5d return × Funding 7d avg] +1.77·[Regression slope 14d when News: ETF & institutional > 0] (every 0.5h) | 1.08 | 1% | +0.0% | 0.00 |
| 5 | -0.33·[S&P 500 5d return when VIX 5d change > 0] +1.92·[Kaufman efficiency] -2.33·[(Regression projection 14d->3d - S&P 500 20d return)] -0.80·[Autocorrelation 3d] (every 1d) | 0.98 | 1% | +0.0% | 0.00 |
| 6 | -1.20·[Regression slope 3d] +1.04·[(DeFi TVL 7d change - News: Adoption & partnerships)] -0.60·[max(Autocorrelation 3d, Hour cos)] +1.34·[Daily pivot distance × Volatility of volatility] (every 1d) | 1.21 | 1% | +0.0% | 0.00 |
| 7 | -0.75·[S&P 500 20d return × News: Regulation] +0.39·[max(Implied minus realised vol, Stablecoin supply 7d change)] +1.11·[(Options skew 25d - XS rank 1d return)] -0.88·[Moon phase cos (placebo) × OBV trend] (every 1d) | 0.52 | 1% | +0.0% | 0.00 |
| 8 | -2.34·[Elliott phase sin] -0.73·[Market dispersion × Relative strength 1d] +0.65·[min(XS rank 30d return, Up vs down volatility 24h)] +4.28·[max(Relative strength 7d, Volatility regime)] (every 1d) | 0.60 | 2% | +0.0% | 0.00 |
| 9 | +1.64·[max(Market dispersion, Nasdaq 5d return)] +0.88·[min(Trend 30d (vol-scaled), Regression projection 14d->3d)] -2.18·[min(News: ETF & institutional, News: Lawsuits & fraud)] -2.65·[Skewness 7d] (every 1d) | 0.63 | 1% | -0.4% | -3.33 |
| 10 | +1.07·[(Spot ETF net flows 5d - News: Adoption & partnerships)] -1.94·[max(Kurtosis 7d, Long/short account ratio)] +4.09·[Funding carry vs market × Relative strength 7d] +1.61·[VIX 5d change × BTC implied vol (DVOL)] (every 1d) | 0.29 | 2% | +0.0% | 0.00 |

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
| HF 15m formulas (all 15m) | +0.1% | +0.1% | +0.1% | +0.1% |

Species teams on the test window: neural +0.0%; formula +0.1%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.19% | 1.12x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| News tone shift (24h vs 7d) | high | 16 | +0.08% | 0.89x |
| Implied minus realised vol | low | 256 | -0.08% | 2.01x |
| Implied minus realised vol | high | 44 | -0.07% | 0.79x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.22x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Fed & macro | high | 72 | +0.04% | 1.22x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

477 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 413 |
| val drawdown | big losses in practice | 95 |
| exposure | barely trading | 318 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 358 |
| months won | one lucky month carrying the rest | 476 |
| up and down markets | only winning in one market direction | 420 |
| deflated Sharpe | best-of-many-tries luck | 477 |
| enough trades | too few bets to judge | 317 |
| t-stat | returns not clearly above zero | 473 |
| both coin groups | edge on only a few coins | 418 |
| early and late | edge in only one stretch of time | 442 |
| reality check | luck from trying thousands of genomes (White's reality check) | 477 |
| beats null | scores luck alone reaches on scrambled history | 465 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 0.00 |
| formula | - | - | 2.60 |
| style | - | - | 0.00 |

## What works with what (ledger after 78 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.04); Long/short account ratio + S&P 500 5d return (+0.01); Coin news mentions 7d + Long/short account ratio (+0.00); 10y yield 5d change + S&P 500 20d return (+0.00); Long/short account ratio + Return 4h (+0.00); Hour cos + VIX level (+0.00).

Did not work: DI+ minus DI- + Regression slope 3d (-231.93); Regression projection 14d->3d + S&P 500 5d return (-224.61); News: Adoption & partnerships + Return 1h (-221.38); Coin Wikipedia attention + Return 3d (-201.62); Permutation entropy 2d + XS rank 1d return (-197.93); News tone shift (24h vs 7d) + Permutation entropy 2d (-193.47).

**Placebo check:** moon-phase inputs rank 4 and 31 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 640 | 39.45 | -13.59 |
| 11 | 700 | 36.88 | -9.68 |
| 12 | 640 | 2.82 | -3.00 |
| 13 | 1270 | 11.36 | -9.08 |
| 14 | 1010 | 5.23 | -3.00 |
| 15 | 2150 | -0.19 | -1.91 |
| 16 | 620 | -2.90 | -3.00 |
| 17 | 2100 | 13.44 | -7.17 |
| 18 | 630 | -0.49 | -3.00 |
| 19 | 710 | 6.06 | -3.00 |
