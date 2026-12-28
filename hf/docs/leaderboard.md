# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.54.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +3.2% | 1.66 | 10.0% |
| Buy & hold, BTC | +2.8% | 1.45 | 11.1% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 3 (formula) | formula | 3.69 | 3.33 | 4.06 | 0.21 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 5m 3 (formula) | formula | 2.56 | 2.62 | 2.51 | 0.13 | 0.8% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 2.46 | 2.44 | 2.48 | 0.12 | 3.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 5m styles 7 (formula) | formula | 2.36 | 2.30 | 2.43 | 0.10 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m styles 7 (formula) | formula | 2.79 | 2.72 | 2.87 | 0.14 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 5m 3 (formula) | formula | 2.60 | 2.79 | 2.41 | 0.11 | 0.5% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 7 | HF 5m 3 (formula) | formula | 2.76 | 3.99 | 1.53 | 0.39 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 5m styles 7 (formula) | formula | 2.85 | 3.51 | 2.19 | 0.29 | 0.4% | -0.2% | -2.30 | 0.7% | 2% | -0.02 | 2% |
| 9 | HF 5m 3 (formula) | formula | 2.05 | 2.35 | 1.75 | 0.10 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m 3 (formula) | formula | 2.38 | 2.00 | 2.77 | 0.07 | 0.7% | +0.8% | 4.72 | 0.5% | 3% | 0.00 | 10% |
| 11 | HF 5m styles 7 (formula) | formula | 2.53 | 3.45 | 1.61 | 0.28 | 1.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 12 | HF 5m styles 7 (formula) | formula | 1.86 | 1.95 | 1.78 | 0.07 | 0.5% | -0.1% | -5.01 | 0.2% | 4% | 0.00 | 2% |
| 13 | HF 5m 3 (formula) | formula | 2.25 | 1.04 | 3.46 | 0.02 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 14 | HF 5m 3 (formula) | formula | 1.97 | 3.44 | 0.51 | 0.24 | 1.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 15 | HF 5m styles 7 (formula) | formula | 1.90 | 1.42 | 2.38 | 0.04 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 278 hall-of-fame genomes: median test Sharpe 0.00, 15% positive. Correlation between validation score and test Sharpe: -0.12 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Permutation entropy 2d | 0.00 |
| Nasdaq 5d return | 0.00 |
| News: Hacks & exploits | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Coinbase premium vs market | 0.00 |
| Hacker News crypto attention | 0.00 |
| Return 4h | 0.00 |
| Return 1d | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Funding rate | 0.00 |
| VIX 5d change | 0.00 |
| Regression slope 14d | 0.00 |
| Hour cos | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| VIX level | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +2.06·[OBV trend when Elliott leg vs prior same-dir > 0] -7.37·[Relative strength 7d × Implied minus realised vol] +2.74·[Wikipedia attention 7d change when Kaufman efficiency > 0] (every 1d) | 3.69 | 2% | +0.0% | 0.00 |
| 2 | -4.75·[min(Fibonacci level gap, Relative strength 1d)] +0.45·[Relative strength 7d] -5.37·[(Fear & Greed 7d change - Regression slope 14d)] -13.86·[min(BTC 1d move, Relative strength 7d)] (every 1d) | 2.56 | 2% | +0.0% | 0.00 |
| 3 | -1.90·[XS rank 30d return when Wikipedia attention 7d change > 0] +3.14·[Long/short account ratio] +4.95·[(Implied minus realised vol - Funding carry vs market)] -2.41·[S&P 500 20d return when Funding carry vs market > 0] (every 1d) | 2.46 | 2% | +0.0% | 0.00 |
| 4 | -0.72·[(US dollar 5d change - RSI)] -1.05·[Wikipedia crypto attention × BTC implied vol (DVOL)] +0.24·[min(Weekday cos, Kurtosis 7d)] +1.63·[Relative strength 1d when Coin news mentions 7d > 0] (every 1d) | 2.36 | 2% | +0.0% | 0.00 |
| 5 | +0.86·[max(News: Fed & macro, Regression projection 3d->1d)] +0.77·[News: Lawsuits & fraud] +1.49·[Permutation entropy 2d] +7.77·[min(Nasdaq 5d return, XS rank 1d return)] (every 1d) | 2.79 | 2% | +0.0% | 0.00 |
| 6 | -2.57·[min(Donchian position, News: Regulation)] -0.88·[min(Market dispersion, Wikipedia crypto attention)] -0.26·[min(News: Fed & macro, DeFi TVL 7d change)] -2.58·[Halving cycle sin when Funding 7d avg > 0] (every 1d) | 2.60 | 3% | +0.0% | 0.00 |
| 7 | +0.69·[(BTC implied vol (DVOL) - Weekday cos)] -0.15·[min(Coinbase premium vs market, Skewness 7d)] -12.48·[max(Elliott leg vs prior same-dir, Weekday cos)] -1.60·[Trend 30d (vol-scaled)] (every 1d) | 2.76 | 2% | +0.0% | 0.00 |
| 8 | +7.42·[VIX 5d change × Correlation to BTC 7d] -2.21·[(Return 4h - Permutation entropy 2d)] +0.98·[Buying pressure vs market 24h] +6.28·[Halving cycle sin] (every 1d) | 2.85 | 2% | -0.2% | -2.30 |
| 9 | +4.37·[(Ichimoku cloud distance - Ichimoku tenkan-kijun)] +0.78·[Coin Wikipedia attention] -9.73·[Margin longs vs shorts 7d change] +3.72·[min(10y yield 5d change, Moon phase sin (placebo))] (every 1d) | 2.05 | 2% | +0.0% | 0.00 |
| 10 | +4.20·[Margin longs vs shorts 7d change] +1.56·[min(S&P 500 20d return, Relative strength 7d)] -7.47·[min(XS rank 30d return, Weekday cos)] +0.24·[Funding 7d avg × DeFi TVL 7d change] (every 1d) | 2.38 | 3% | +0.8% | 4.72 |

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
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.89x |
| Implied minus realised vol | low | 256 | -0.08% | 2.02x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.22x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Hacker News crypto attention | low | 43 | -0.03% | 1.05x |
| Headline volume 24h | high | 85 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

478 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 371 |
| val drawdown | big losses in practice | 65 |
| exposure | barely trading | 359 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 345 |
| months won | one lucky month carrying the rest | 477 |
| up and down markets | only winning in one market direction | 410 |
| deflated Sharpe | best-of-many-tries luck | 478 |
| enough trades | too few bets to judge | 358 |
| t-stat | returns not clearly above zero | 476 |
| both coin groups | edge on only a few coins | 436 |
| early and late | edge in only one stretch of time | 446 |
| reality check | luck from trying thousands of genomes (White's reality check) | 478 |
| beats null | scores luck alone reaches on scrambled history | 398 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 17.90 | 15.17 | 0.68 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 91 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.01); Coin news mentions 7d + Long/short account ratio (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00); Weekday sin + XS rank 30d return (+0.00); News: ETF & institutional + Stablecoin supply 7d change (+0.00).

Did not work: Fear & Greed level + Long/short account ratio (-245.99); Moon phase sin (placebo) + News tone shift (24h vs 7d) (-226.83); Bollinger %B + US dollar 5d change (-197.36); Ichimoku cloud distance + Ichimoku tenkan-kijun (-189.90); Ichimoku cloud distance + Weekday cos (-173.21); Bollinger %B + Return 1d (-172.60).

**Placebo check:** moon-phase inputs rank 17 and 42 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 730 | 27.23 | -12.98 |
| 1 | 770 | 35.78 | -9.68 |
| 2 | 720 | -2.90 | -3.00 |
| 3 | 2870 | 2.89 | -0.63 |
| 4 | 1300 | -2.90 | -3.00 |
| 5 | 710 | 14.52 | -7.14 |
| 6 | 460 | -2.90 | -3.00 |
| 7 | 2200 | 0.14 | -1.29 |
| 8 | 460 | -2.90 | -3.00 |
| 9 | 430 | 3.81 | -3.00 |
