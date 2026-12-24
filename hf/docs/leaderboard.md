# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.28.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +2.5% | 1.38 | 11.3% |
| Buy & hold, BTC | +0.2% | 0.41 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 3 (formula) | formula | 3.89 | 5.72 | 2.05 | 0.78 | 0.5% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 2 | HF 5m 3 (formula) | formula | 2.57 | 3.07 | 2.07 | 0.20 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 3.31 | 3.34 | 3.27 | 0.25 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 2.38 | 3.01 | 1.76 | 0.19 | 1.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m 3 (formula) | formula | 2.10 | 2.98 | 1.22 | 0.19 | 0.7% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 6 | HF 5m 3 (formula) | formula | 2.37 | 2.32 | 2.43 | 0.07 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 7 | HF 5m 3 (formula) | formula | 2.55 | 1.56 | 3.53 | 0.05 | 0.3% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 8 | HF 5m 3 (formula) | formula | 2.04 | 3.10 | 0.99 | 0.20 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 9 | HF 5m 3 (formula) | formula | 2.75 | 5.35 | 0.15 | 0.73 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m 3 (formula) | formula | 1.50 | 1.55 | 1.46 | 0.04 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m 3 (formula) | formula | 2.67 | 5.34 | 0.00 | 0.73 | 0.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 12 | past best | formula | 1.51 | 1.19 | 1.82 | 0.03 | 0.0% | +0.0% | 2.72 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m 3 (formula) | formula | 2.00 | 1.47 | 2.53 | 0.04 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m 3 (formula) | formula | 2.34 | 0.00 | 4.67 | 0.00 | 0.6% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 15 | HF 5m 3 (formula) | formula | 2.25 | 1.79 | 2.72 | 0.06 | 0.2% | +0.2% | 2.32 | 0.5% | 4% | 0.01 | 1% |

Across all 300 hall-of-fame genomes: median test Sharpe 0.00, 16% positive. Correlation between validation score and test Sharpe: 0.06 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| News tone 24h | 0.00 |
| Funding 7d avg | 0.00 |
| Hour cos | 0.00 |
| Options skew 25d | 0.00 |
| BTC hash rate 14d change | 0.00 |
| Regression projection 3d->1d | 0.00 |
| OBV trend | 0.00 |
| Up vs down volatility 24h | 0.00 |
| Spot ETF net flows 5d | 0.00 |
| Return 7d | 0.00 |
| Stablecoin supply 7d change | 0.00 |
| Coinbase premium vs market | 0.00 |
| Return 3d | 0.00 |
| Funding rate | 0.00 |
| Daily pivot distance | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.25·[min(Return 1h, Moon phase cos (placebo))] +0.61·[min(Bollinger %B, Buying pressure 1h)] +2.93·[Return 3d] +3.92·[Autocorrelation 3d] (every 1d) | 3.89 | 5% | +0.0% | 0.00 |
| 2 | -1.01·[ADX trend strength × Weekday cos] +2.90·[Weekday sin × Coinbase premium shift] -6.77·[min(Return 1d, Correlation to BTC 7d)] -0.84·[Funding 7d avg] (every 1d) | 2.57 | 2% | +0.0% | 0.00 |
| 3 | -0.48·[Halving cycle cos] -1.41·[max(Funding carry vs market, VIX level)] +1.69·[(DI+ minus DI- - Regression projection 14d->3d)] (every 1d) | 3.31 | 2% | +0.0% | 0.00 |
| 4 | +7.00·[Cascade shock (decaying)] -1.17·[(Funding carry vs market - BTC 1h move)] +1.70·[min(RSI, VIX 5d change)] +5.16·[(Open interest 1d change - News: ETF & institutional)] (every 1d) | 2.38 | 2% | +0.0% | 0.00 |
| 5 | +0.76·[Skewness 7d when Volatility of volatility > 0] +5.30·[Ichimoku tenkan-kijun when News: Lawsuits & fraud > 0] -3.70·[min(Return 7d, Nasdaq 5d return)] +1.11·[min(Hour sin, Relative strength 7d)] (every 1d) | 2.10 | 3% | +0.0% | 0.00 |
| 6 | +1.13·[Weekday sin] +0.65·[max(Regression projection 14d->3d, Hacker News crypto attention)] +2.82·[Distance from 7d mean] +2.18·[Volume surprise] (every 4h) | 2.37 | 3% | +0.0% | 0.00 |
| 7 | +2.30·[Return 3d] -2.15·[(Funding carry vs market - Correlation to BTC 7d)] -2.54·[(S&P 500 20d return - News: Adoption & partnerships)] -0.05·[Elliott leg vs prior same-dir] (every 1d) | 2.55 | 5% | +0.0% | 0.00 |
| 8 | +0.69·[min(Return 1h, News: Fed & macro)] +3.17·[XS rank 30d return when Kurtosis 7d > 0] +0.63·[min(Skewness 7d, Buying pressure 24h)] +1.63·[min(Coinbase premium shift, DI+ minus DI-)] (every 1d) | 2.04 | 3% | +0.0% | 0.00 |
| 9 | +3.71·[Return 1h] +0.43·[Cascade shock (decaying)] -1.06·[S&P 500 5d return when Halving cycle cos > 0] -1.73·[(Funding 7d avg - BTC 1d move)] (every 1d) | 2.75 | 2% | +0.0% | 0.00 |
| 10 | -2.38·[(Nasdaq 5d return - Wikipedia attention 7d change)] -0.55·[Halving cycle cos] -4.79·[(Weekday sin - Kurtosis 7d)] +2.03·[(Ichimoku tenkan-kijun - BTC 1d move)] (every 1d) | 1.50 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 1.54 | 2% | +0.0% | 0.00 |
| 2 | +6.91·Trend-following -3.64·Moving-average trend -2.87·Grid +1.42·DCA (buy the dip) -1.34·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +6.91·Trend-following -4.25·Moving-average trend -2.84·Grid +1.61·DCA (buy the dip) -1.23·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +21.04·Trend-following -11.73·Moving-average trend +4.72·Grid +4.59·Mean reversion +2.47·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +22.81·Trend-following -11.90·Moving-average trend +8.50·Grid +5.57·Funding carry +3.35·Mean reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +23.80·Trend-following -12.30·Moving-average trend +7.60·Grid +6.43·Funding carry +4.98·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +23.05·Trend-following -10.96·Moving-average trend +8.41·Grid +6.43·Funding carry +3.86·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +23.05·Trend-following -11.12·Moving-average trend +6.78·Grid +6.43·Funding carry +4.46·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +42.63·Trend-following -13.04·Moving-average trend +7.28·Funding carry +5.45·Cascade fade +2.62·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +39.86·Trend-following -13.17·Moving-average trend -9.53·Breakout +8.91·Mean reversion +7.16·Funding carry (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.21x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.90x |
| News: Lawsuits & fraud | low | 25 | +0.09% | 0.97x |
| Implied minus realised vol | high | 33 | -0.09% | 0.90x |
| Implied minus realised vol | low | 259 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Hacks & exploits | high | 64 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.77x |
| News: Regulation | low | 61 | +0.04% | 0.98x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 412 |
| val drawdown | big losses in practice | 45 |
| exposure | barely trading | 368 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 344 |
| months won | one lucky month carrying the rest | 500 |
| up and down markets | only winning in one market direction | 441 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 367 |
| t-stat | returns not clearly above zero | 500 |
| both coin groups | edge on only a few coins | 466 |
| early and late | edge in only one stretch of time | 478 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 447 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 18.80 | 0.00 | 4.15 |
| style | 0.00 | 0.00 | 1.97 |

## What works with what (ledger after 47 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+31.22); Long/short account ratio + Stablecoin supply 7d change (+9.23); Long/short account ratio + News: Adoption & partnerships (+6.45); BTC implied vol (DVOL) + Stablecoin supply 7d change (+4.40); Long/short account ratio + News: Hacks & exploits (+3.10); Long/short account ratio + S&P 500 5d return (+1.87).

Did not work: Halving cycle sin + Ichimoku tenkan-kijun (-174.37); Hour sin + Ichimoku tenkan-kijun (-169.77); Donchian position + MACD hist (-165.86); Donchian position + Regression projection 14d->3d (-151.68); DI+ minus DI- + Ichimoku cloud distance (-144.88); ADX trend strength + Regression slope 3d (-136.39).

**Placebo check:** moon-phase inputs rank 66 and 82 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, News: Adoption & partnerships, Volatility of volatility, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 650 | 20.33 | -11.49 |
| 1 | 700 | 38.86 | -12.91 |
| 2 | 650 | -2.90 | -3.00 |
| 3 | 2110 | 6.28 | -1.23 |
| 4 | 1020 | 16.61 | -3.00 |
| 5 | 1560 | 10.67 | -9.70 |
| 6 | 810 | -2.90 | -3.00 |
| 7 | 2590 | 0.11 | -1.48 |
| 8 | 820 | 21.26 | -3.00 |
| 9 | 1020 | -2.90 | -3.00 |
