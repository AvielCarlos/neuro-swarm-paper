# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.05.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +2.2% | 1.26 | 10.0% |
| Buy & hold, BTC | +1.8% | 1.06 | 11.1% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 17 (formula) | formula | 3.35 | 3.07 | 3.62 | 0.21 | 1.1% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 2 | HF 15m formulas 17 (formula) | formula | 3.31 | 3.50 | 3.12 | 0.29 | 0.6% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 3 | HF 15m formulas 15 (formula) | formula | 2.79 | 1.99 | 3.59 | 0.07 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 15m formulas 15 (formula) | formula | 2.60 | 2.80 | 2.39 | 0.13 | 1.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 15m formulas 15 (formula) | formula | 2.85 | 3.12 | 2.59 | 0.21 | 1.0% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 6 | HF 15m formulas 15 (formula) | formula | 2.36 | 2.94 | 1.78 | 0.18 | 0.6% | -0.2% | -1.37 | 0.9% | 3% | -0.00 | 8% |
| 7 | HF 15m formulas 17 (formula) | formula | 2.45 | 2.67 | 2.23 | 0.14 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 15m formulas 15 (formula) | formula | 2.71 | 3.75 | 1.66 | 0.33 | 1.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 9 | HF 15m formulas 15 (formula) | formula | 2.82 | 3.50 | 2.15 | 0.29 | 1.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 15m formulas 17 (formula) | formula | 3.24 | 3.08 | 3.40 | 0.21 | 0.3% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 11 | HF 15m formulas 17 (formula) | formula | 2.69 | 2.86 | 2.52 | 0.13 | 1.4% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 12 | HF 15m formulas 15 (formula) | formula | 2.85 | 3.17 | 2.52 | 0.21 | 1.0% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 13 | HF 15m formulas 15 (formula) | formula | 2.24 | 2.12 | 2.36 | 0.08 | 2.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 15m formulas 15 (formula) | formula | 2.10 | 2.32 | 1.88 | 0.11 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 15m formulas 15 (formula) | formula | 2.03 | 2.27 | 1.80 | 0.10 | 2.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |

Across all 281 hall-of-fame genomes: median test Sharpe 0.00, 5% positive. Correlation between validation score and test Sharpe: 0.64 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Nasdaq 5d return | 0.00 |
| Coinbase premium vs market | 0.00 |
| News: Hacks & exploits | 0.00 |
| Permutation entropy 2d | 0.00 |
| Hacker News crypto attention | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Funding rate | 0.00 |
| VIX 5d change | 0.00 |
| Regression slope 14d | 0.00 |
| Hour cos | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Return 4h | 0.00 |
| Skewness 7d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +5.18·[Coin Wikipedia attention × Distance from 7d mean] +1.31·[Volatility regime] -0.70·[(Halving cycle cos - Cascade shock (decaying))] +0.27·[min(Coin news tone 7d, Kurtosis 7d)] (every 1d) | 3.35 | 3% | +0.0% | 0.00 |
| 2 | +3.28·[Hacker News crypto attention] +0.14·[max(Fibonacci level gap, BTC 1d move)] +5.58·[Variance ratio (Hurst proxy)] -2.45·[Coin news tone 7d when MACD hist > 0] (every 1d) | 3.31 | 4% | +0.0% | 0.00 |
| 3 | +8.79·[Volume surprise × News tone 24h] +5.02·[Funding 7d avg when Ichimoku tenkan-kijun > 0] +5.94·[Margin longs vs shorts 7d change] +0.05·[Donchian position] (every 1d) | 2.79 | 2% | +0.0% | 0.00 |
| 4 | -0.46·[min(Funding carry vs market, Halving cycle cos)] +2.00·[Implied minus realised vol × Kaufman efficiency] +1.51·[Implied minus realised vol] -1.83·[min(Elliott leg extension, BTC 1h move)] (every 1d) | 2.60 | 2% | +0.0% | 0.00 |
| 5 | +0.36·[Quarter-hour buying pressure 4h × Spot ETF net flows 5d] -0.33·[max(Halving cycle sin, XS rank 30d return)] +4.79·[Implied minus realised vol when Funding carry vs market > 0] +1.11·[Weekday sin when Options skew 25d > 0] (every 1d) | 2.85 | 3% | +0.0% | 0.00 |
| 6 | -0.16·[(Relative strength 1d - Fear & Greed 7d change)] -5.05·[Lag gap vs BTC 4h × Buying pressure 4h] +1.83·[Volatility of volatility] +7.09·[Return 1h when 10y yield 5d change > 0] (every 1d) | 2.36 | 3% | -0.2% | -1.37 |
| 7 | -5.95·[Trend 30d (vol-scaled) when Headline volume 24h > 0] -1.56·[Market dispersion × Buying pressure vs market 24h] -2.02·[max(Weekday cos, Buying pressure 1h)] -10.09·[XS rank 30d return] (every 1d) | 2.45 | 2% | +0.0% | 0.00 |
| 8 | +0.53·[(XS rank 30d return - BTC implied vol (DVOL))] -6.32·[(10y yield 5d change - Elliott leg extension)] +0.76·[BTC 1h move × VIX level] -4.55·[min(Hour sin, Buying pressure vs market 24h)] (every 1d) | 2.71 | 3% | +0.0% | 0.00 |
| 9 | +2.72·[min(Spot ETF net flows 5d, Buying pressure 1h)] +4.87·[Cascade shock (decaying) when Weekday sin > 0] +6.32·[Implied minus realised vol when Correlation to BTC 7d > 0] +0.61·[(XS rank 1d return - Stablecoin supply 7d change)] (every 1d) | 2.82 | 2% | +0.0% | 0.00 |
| 10 | +3.47·[Fear & Greed 7d change when DI+ minus DI- > 0] +6.68·[(Halving cycle sin - Halving cycle cos)] +0.16·[max(Funding rate, Regression projection 14d->3d)] -2.15·[min(Coinbase premium vs market, Weekday sin)] (every 1d) | 3.24 | 6% | +0.0% | 0.00 |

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
| HF 15m formulas (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
| Long/short account ratio | low | 19 | +0.12% | 1.23x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.89x |
| Implied minus realised vol | low | 256 | -0.08% | 2.02x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.22x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.05x |
| Headline volume 24h | high | 85 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

481 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 313 |
| val drawdown | big losses in practice | 46 |
| exposure | barely trading | 372 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 291 |
| months won | one lucky month carrying the rest | 480 |
| up and down markets | only winning in one market direction | 335 |
| deflated Sharpe | best-of-many-tries luck | 481 |
| enough trades | too few bets to judge | 361 |
| t-stat | returns not clearly above zero | 478 |
| both coin groups | edge on only a few coins | 379 |
| early and late | edge in only one stretch of time | 407 |
| reality check | luck from trying thousands of genomes (White's reality check) | 481 |
| beats null | scores luck alone reaches on scrambled history | 392 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 14.42 | 15.62 | 4.05 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 92 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Coin news mentions 7d + Long/short account ratio (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00); Weekday sin + XS rank 30d return (+0.00); News: ETF & institutional + Stablecoin supply 7d change (+0.00).

Did not work: Fear & Greed level + Long/short account ratio (-209.09); Moon phase sin (placebo) + News tone shift (24h vs 7d) (-192.80); Ichimoku cloud distance + Ichimoku tenkan-kijun (-174.52); Bollinger %B + US dollar 5d change (-167.75); Ichimoku cloud distance + Weekday cos (-147.23); Bollinger %B + Return 1d (-146.71).

**Placebo check:** moon-phase inputs rank 24 and 44 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 670 | 47.12 | -17.57 |
| 11 | 740 | 32.28 | -11.15 |
| 12 | 640 | -2.90 | -3.00 |
| 13 | 1240 | 12.81 | -4.92 |
| 14 | 1010 | -2.90 | -3.00 |
| 15 | 3250 | 3.23 | -1.25 |
| 16 | 800 | -2.90 | -3.00 |
| 17 | 3360 | 1.90 | -0.65 |
| 18 | 800 | -2.90 | -3.00 |
| 19 | 1020 | -0.90 | -3.00 |
