# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 1.90.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.0% | -0.23 | 0.0% |
| Buy & hold, all 6 equal weight | +3.3% | 1.69 | 7.7% |
| Buy & hold, BTC | +3.9% | 1.91 | 9.0% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 15 (formula) | formula | 3.59 | 4.28 | 2.91 | 0.46 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 15m formulas 15 (formula) | formula | 2.00 | 0.90 | 3.10 | 0.02 | 0.3% | -0.0% | -0.23 | 0.2% | 3% | 0.00 | 1% |
| 3 | HF 15m formulas 15 (formula) | formula | 2.12 | 1.71 | 2.54 | 0.05 | 0.7% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 4 | HF 15m formulas 15 (formula) | formula | 1.34 | 1.34 | 1.35 | 0.03 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 15m formulas 15 (formula) | formula | 1.92 | 2.81 | 1.03 | 0.16 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 15 (formula) | formula | 1.68 | 0.00 | 3.36 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 7 | HF 15m formulas 15 (formula) | formula | 1.50 | 0.00 | 3.00 | 0.00 | 0.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 8 | HF 15m formulas 15 (formula) | formula | 1.48 | 0.00 | 2.97 | 0.00 | 0.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 9 | HF 15m formulas 15 (formula) | formula | 1.11 | 1.60 | 0.61 | 0.05 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 15m formulas 15 (formula) | formula | 1.73 | 2.97 | 0.50 | 0.19 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 15m formulas 15 (formula) | formula | 1.83 | 3.65 | 0.00 | 0.31 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 12 | HF 15m formulas 15 (formula) | formula | 1.70 | 3.41 | 0.00 | 0.26 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 15m formulas 15 (formula) | formula | 1.49 | 0.00 | 2.99 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 14 | past best | formula | 2.74 | 5.12 | 0.36 | 0.68 | 0.1% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 15 | HF 15m formulas 15 (formula) | formula | 1.35 | 0.00 | 2.70 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |

Across all 282 hall-of-fame genomes: median test Sharpe 0.00, 12% positive. Correlation between validation score and test Sharpe: 0.16 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Permutation entropy 2d | 0.00 |
| News: Hacks & exploits | 0.00 |
| Return 1d | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Nasdaq 5d return | 0.00 |
| Regression slope 14d | 0.00 |
| Hour cos | 0.00 |
| Return 4h | 0.00 |
| Market dispersion | 0.00 |
| Kurtosis 7d | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Coinbase premium shift | 0.00 |
| Regression projection 14d->3d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.0% return, Sharpe -0.23, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +3.75·[(Up vs down volatility 24h - BTC buying pressure 4h)] +1.68·[Correlation to BTC 7d] +1.46·[News: Regulation × Correlation to BTC 7d] -1.86·[(News: Hacks & exploits - XS rank 1d return)] (every 1d) | 3.59 | 2% | +0.0% | 0.00 |
| 2 | +0.36·[min(Moon phase cos (placebo), RSI)] -1.21·[(Coin Wikipedia attention - Regression slope 14d)] +0.72·[min(Regression projection 3d->1d, Weekday cos)] -1.31·[min(News: Hacks & exploits, News: Hacks & exploits)] (every 1d) | 2.00 | 3% | -0.0% | -0.23 |
| 3 | +1.08·[(Buying pressure vs market 24h - Wikipedia crypto attention)] -1.28·[XS rank 1d return × US dollar 5d change] -2.39·[BTC hash rate 14d change when Stablecoin supply 7d change > 0] -0.11·[Regression projection 3d->1d when Up vs down volatility 24h > 0] (every 1d) | 2.12 | 3% | +0.0% | 0.00 |
| 4 | +2.32·[Ichimoku cloud distance when Autocorrelation 3d > 0] +4.89·[Weekday cos × Ichimoku tenkan-kijun] +1.57·[Donchian position when Weekday cos > 0] +0.71·[Correlation to BTC 7d × Return 3d] (every 1d) | 1.34 | 2% | +0.0% | 0.00 |
| 5 | +6.07·[(Regression projection 14d->3d - Skewness 7d)] +0.67·[min(Volatility regime, MACD hist)] +0.84·[(XS rank 30d return - Open interest 1d change)] -4.74·[BTC hash rate 14d change] (every 1d) | 1.92 | 2% | +0.0% | 0.00 |
| 6 | +0.63·[Coinbase premium vs market × Volatility regime] +5.21·[Return 4h × S&P 500 20d return] +1.56·[Ichimoku cloud distance × Volatility regime] +3.03·[Moon phase sin (placebo) when Volatility of volatility > 0] (every 1d) | 1.68 | 1% | +0.0% | 0.00 |
| 7 | +5.36·[Hour cos when Options skew 25d > 0] +5.76·[min(Spot ETF net flows 5d, Relative strength 7d)] +1.70·[US dollar 5d change] -2.61·[Skewness 7d × Return 12h] (every 1d) | 1.50 | 1% | +0.0% | 0.00 |
| 8 | -0.57·[Kaufman efficiency × Elliott phase sin] +2.97·[Correlation to BTC 7d] -0.49·[US dollar 5d change when Fear & Greed 7d change > 0] +0.75·[Ichimoku cloud distance when Headline volume 24h > 0] (every 1d) | 1.48 | 1% | +0.0% | 0.00 |
| 9 | -0.97·[min(Volatility of volatility, Implied minus realised vol)] +1.66·[min(Ichimoku cloud distance, US dollar 5d change)] -0.87·[min(Distance from 1d mean, Return 12h)] -0.35·[XS rank 1d return × Kaufman efficiency] (every 1d) | 1.11 | 2% | +0.0% | 0.00 |
| 10 | +5.78·[min(Halving cycle sin, Regression projection 14d->3d)] +2.15·[Up vs down volatility 24h × Donchian position] +2.28·[Volatility regime when Wikipedia crypto attention > 0] -3.00·[BTC buying pressure 4h] (every 1d) | 1.73 | 2% | +0.0% | 0.00 |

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
| HF 15m formulas (all 15m) | -0.0% | -0.0% | -0.0% | -0.0% |

Species teams on the test window: neural +0.0%; formula -0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
| Long/short account ratio | low | 19 | +0.12% | 1.23x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| Implied minus realised vol | low | 255 | -0.08% | 2.01x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.90x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| News: Hacks & exploits | high | 68 | +0.05% | 1.21x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Headline volume 24h | high | 86 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

482 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 354 |
| val drawdown | big losses in practice | 95 |
| exposure | barely trading | 303 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 307 |
| months won | one lucky month carrying the rest | 482 |
| up and down markets | only winning in one market direction | 396 |
| deflated Sharpe | best-of-many-tries luck | 482 |
| enough trades | too few bets to judge | 301 |
| t-stat | returns not clearly above zero | 461 |
| both coin groups | edge on only a few coins | 378 |
| early and late | edge in only one stretch of time | 397 |
| reality check | luck from trying thousands of genomes (White's reality check) | 482 |
| beats null | scores luck alone reaches on scrambled history | 437 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 14.18 | 3.75 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 102 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Weekday sin + XS rank 30d return (+0.00); Moon phase sin (placebo) + Spot ETF net flows 5d (+0.00); BTC implied vol (DVOL) + Coin news mentions 7d (+0.00); News: Fed & macro + News: Lawsuits & fraud (+0.00); S&P 500 5d return + Spot ETF net flows 5d (+0.00).

Did not work: Same-hour seasonality 60d + Stablecoin supply 7d change (-206.76); Fibonacci level gap + Up vs down volatility 24h (-157.21); Ichimoku tenkan-kijun + Margin longs vs shorts 7d change (-153.51); Relative strength 7d + Up vs down volatility 24h (-147.49); Fibonacci level gap + Return 3d (-140.21); Hacker News crypto attention + Stablecoin supply 7d change (-134.05).

**Placebo check:** moon-phase inputs rank 23 and 55 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 440 | 34.20 | -11.25 |
| 11 | 440 | 35.11 | -14.03 |
| 12 | 370 | -2.90 | -3.00 |
| 13 | 570 | 15.56 | -9.27 |
| 14 | 430 | 10.78 | -3.00 |
| 15 | 3040 | 4.70 | -0.91 |
| 16 | 810 | 1.03 | -3.00 |
| 17 | 3040 | 13.27 | -8.10 |
| 18 | 1010 | 19.46 | -3.00 |
| 19 | 1080 | 10.07 | -3.00 |
