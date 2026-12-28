# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.07.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.16 | 0.6% |
| Buy & hold, all 6 equal weight | +1.8% | 1.09 | 10.0% |
| Buy & hold, BTC | +1.9% | 1.09 | 10.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.92 | 3.33 | 2.50 | 0.26 | 4.0% | +0.0% | 0.16 | 3.0% | 6% | -0.07 | 24% |
| 2 | HF 15m formulas 15 (formula) | formula | 3.80 | 3.78 | 3.82 | 0.34 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | past best | formula | 3.87 | 3.89 | 3.86 | 0.36 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 15m formulas 15 (formula) | formula | 3.00 | 3.78 | 2.21 | 0.34 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 15m formulas 15 (formula) | formula | 3.11 | 2.40 | 3.82 | 0.11 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m formulas 15 (formula) | formula | 3.22 | 3.78 | 2.66 | 0.34 | 0.2% | -0.1% | -0.98 | 0.3% | 3% | 0.01 | 2% |
| 7 | HF 15m formulas 15 (formula) | formula | 2.49 | 3.08 | 1.91 | 0.21 | 0.3% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 8 | past best | formula | 2.30 | 2.44 | 2.17 | 0.11 | 0.2% | -0.1% | -2.03 | 0.3% | 3% | 0.00 | 1% |
| 9 | HF 15m formulas 15 (formula) | formula | 0.87 | 1.32 | 0.43 | 0.03 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 15m formulas 15 (formula) | formula | 1.70 | 3.40 | 0.00 | 0.26 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 11 | past best | formula | 1.08 | 0.00 | 2.16 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 12 | past best | formula | 1.15 | 2.29 | 0.00 | 0.10 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 13 | HF 15m formulas 15 (formula) | formula | 0.88 | 0.00 | 1.76 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 14 | past best | formula | 1.07 | 1.46 | 0.67 | 0.04 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | past best | formula | 0.92 | 1.14 | 0.71 | 0.03 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 279 hall-of-fame genomes: median test Sharpe 0.00, 19% positive. Correlation between validation score and test Sharpe: -0.20 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Quarter-hour buying pressure 4h | 0.00 |
| Nasdaq 5d return | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| News: Hacks & exploits | 0.00 |
| Permutation entropy 2d | 0.00 |
| Same-hour seasonality 60d | 0.00 |
| Hacker News crypto attention | 0.00 |
| Coinbase premium shift | 0.00 |
| Funding rate | 0.00 |
| Coinbase premium vs market | 0.00 |
| Implied minus realised vol | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Hour cos | 0.00 |
| VIX level | 0.00 |
| VIX 5d change | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.16, max drawdown 0.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +5.18·[Coin Wikipedia attention × Distance from 7d mean] +1.31·[Volatility regime] -0.70·[(Halving cycle cos - Cascade shock (decaying))] +0.27·[min(Coin news tone 7d, Kurtosis 7d)] (every 1d) | 2.92 | 6% | +0.0% | 0.16 |
| 2 | +2.41·[max(Ichimoku tenkan-kijun, News: Regulation)] +3.00·[min(Trend 30d (vol-scaled), Lag gap vs BTC 4h)] +7.60·[max(Wikipedia crypto attention, News: Adoption & partnerships)] -4.16·[min(ADX trend strength, News: Adoption & partnerships)] (every 1d) | 3.80 | 2% | +0.0% | 0.00 |
| 3 | -2.03·[min(News: Lawsuits & fraud, Fear & Greed 7d change)] -1.15·[Nasdaq 5d return] -2.56·[Permutation entropy 2d × Trend 30d (vol-scaled)] +1.97·[max(Long/short account ratio, BTC on-chain transactions 7d change)] (every 1d) | 3.87 | 2% | +0.0% | 0.00 |
| 4 | +4.41·[(Return 3d - News: Lawsuits & fraud)] -3.46·[Halving cycle sin] -1.69·[max(BTC on-chain transactions 7d change, Coin news mentions 7d)] -5.81·[Volatility of volatility × Coinbase premium shift] (every 1d) | 3.00 | 2% | +0.0% | 0.00 |
| 5 | +4.76·[max(BTC on-chain transactions 7d change, Coin news tone 7d)] +0.60·[Elliott phase sin] +3.04·[Regression slope 3d] -0.39·[(Fibonacci level gap - Return 3d)] (every 1d) | 3.11 | 2% | +0.0% | 0.00 |
| 6 | -1.46·[(Up vs down volatility 24h - Long/short account ratio)] +1.75·[Volatility regime] -0.43·[Ichimoku cloud distance when DeFi TVL 7d change > 0] +3.98·[max(Funding rate, Return 3d)] (every 1d) | 3.22 | 3% | -0.1% | -0.98 |
| 7 | -4.50·[min(MACD hist, News: ETF & institutional)] -1.68·[Relative strength 7d] +2.23·[VIX 5d change] -1.72·[US dollar 5d change × Ichimoku tenkan-kijun] (every 1d) | 2.49 | 6% | +0.0% | 0.00 |
| 8 | -3.45·[(Funding rate - Lag gap vs BTC 4h)] -3.02·[min(Wikipedia attention 7d change, Donchian position)] -0.98·[(Halving cycle cos - Hour cos)] +1.22·[max(Coin Wikipedia attention, Quarter-hour buying pressure 4h)] (every 1d) | 2.30 | 3% | -0.1% | -2.03 |
| 9 | -0.24·[Return 3d] +2.76·[Implied minus realised vol] +7.09·[News: Regulation when Donchian position > 0] -4.05·[min(News: ETF & institutional, Binance volume surprise)] (every 1d) | 0.87 | 2% | +0.0% | 0.00 |
| 10 | -4.14·[Buying pressure 24h × Spot ETF net flows 5d] -4.23·[min(Hour sin, OBV trend)] +2.20·[Daily pivot distance] +2.07·[max(Funding 7d avg, Ichimoku cloud distance)] (every 1d) | 1.70 | 1% | +0.0% | 0.00 |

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
| HF 15m formulas (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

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

479 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 404 |
| val drawdown | big losses in practice | 76 |
| exposure | barely trading | 359 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 331 |
| months won | one lucky month carrying the rest | 479 |
| up and down markets | only winning in one market direction | 403 |
| deflated Sharpe | best-of-many-tries luck | 479 |
| enough trades | too few bets to judge | 359 |
| t-stat | returns not clearly above zero | 479 |
| both coin groups | edge on only a few coins | 440 |
| early and late | edge in only one stretch of time | 440 |
| reality check | luck from trying thousands of genomes (White's reality check) | 479 |
| beats null | scores luck alone reaches on scrambled history | 456 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 3.96 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 94 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Coin news mentions 7d + Long/short account ratio (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00); Weekday sin + XS rank 30d return (+0.00); News: ETF & institutional + Stablecoin supply 7d change (+0.00).

Did not work: Fear & Greed level + Long/short account ratio (-151.07); Moon phase sin (placebo) + News tone shift (24h vs 7d) (-139.30); Ichimoku cloud distance + Ichimoku tenkan-kijun (-136.42); Bollinger %B + US dollar 5d change (-121.20); Ichimoku cloud distance + Weekday cos (-106.37); Bollinger %B + Return 1d (-106.00).

**Placebo check:** moon-phase inputs rank 3 and 38 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 380 | 4.41 | -12.98 |
| 11 | 410 | 37.87 | -11.97 |
| 12 | 380 | -2.90 | -3.00 |
| 13 | 580 | 15.37 | -6.06 |
| 14 | 440 | -2.90 | -3.00 |
| 15 | 2620 | -2.90 | -0.92 |
| 16 | 810 | -1.03 | -3.00 |
| 17 | 2680 | 1.03 | -3.00 |
| 18 | 810 | 17.10 | -3.00 |
| 19 | 1010 | -2.90 | -3.00 |
