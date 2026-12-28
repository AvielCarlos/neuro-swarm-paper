# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.94.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.1% | 3.27 | 0.2% |
| Buy & hold, all 6 equal weight | +1.6% | 1.00 | 9.0% |
| Buy & hold, BTC | +2.9% | 1.49 | 9.8% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m styles 7 (formula) | formula | 2.12 | 2.85 | 1.40 | 0.16 | 0.4% | +0.2% | 1.67 | 0.7% | 5% | -0.01 | 4% |
| 2 | HF 5m 3 (formula) | formula | 2.18 | 1.72 | 2.63 | 0.05 | 1.0% | -0.2% | -3.31 | 0.2% | 3% | 0.00 | 4% |
| 3 | HF 5m 3 (formula) | formula | 2.14 | 1.37 | 2.91 | 0.03 | 0.8% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 5m styles 7 (formula) | formula | 2.15 | 2.43 | 1.87 | 0.03 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m 3 (formula) | formula | 2.69 | 3.80 | 1.59 | 0.34 | 0.7% | +0.5% | 4.24 | 0.4% | 3% | 0.01 | 5% |
| 6 | HF 5m 3 (formula) | formula | 2.48 | 3.68 | 1.28 | 0.33 | 1.3% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 7 | HF 5m styles 7 (formula) | formula | 1.75 | 1.95 | 1.55 | 0.05 | 0.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 8 | HF 5m styles 7 (formula) | formula | 1.96 | 2.02 | 1.90 | 0.08 | 0.8% | -0.2% | -6.13 | 0.4% | 2% | 0.00 | 0% |
| 9 | HF 5m 3 (formula) | formula | 1.97 | 2.96 | 0.97 | 0.12 | 0.2% | -0.4% | -3.58 | 0.9% | 4% | -0.01 | 2% |
| 10 | HF 5m styles 7 (formula) | formula | 1.50 | 1.85 | 1.14 | 0.06 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m styles 7 (formula) | formula | 2.34 | 2.72 | 1.97 | 0.14 | 1.7% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 12 | past best | formula | 1.99 | 3.16 | 0.83 | 0.21 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 1.84 | 0.96 | 2.72 | 0.02 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 1.94 | 2.10 | 1.79 | 0.09 | 0.5% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 15 | HF 5m styles 7 (formula) | formula | 1.59 | 1.59 | 1.59 | 0.04 | 1.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 276 hall-of-fame genomes: median test Sharpe 0.00, 14% positive. Correlation between validation score and test Sharpe: 0.39 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Permutation entropy 2d | 0.00 |
| News: Hacks & exploits | 0.00 |
| Nasdaq 5d return | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Hour cos | 0.00 |
| OBV trend | 0.00 |
| Return 1d | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Coinbase premium vs market | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Hacker News crypto attention | 0.00 |
| Return 4h | 0.00 |
| Funding 7d avg | 0.00 |
| Regression slope 14d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.1% return, Sharpe 3.27, max drawdown 0.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[Trend 30d (vol-scaled) when Correlation to BTC 7d > 0] +1.95·[(Coinbase premium shift - Return 7d)] -3.43·[Wikipedia attention 7d change] +4.95·[(VIX 5d change - Bollinger %B)] (every 1d) | 2.12 | 5% | +0.2% | 1.67 |
| 2 | -2.63·[Implied minus realised vol] +1.16·[max(Quarter-hour buying pressure 4h, Spot ETF net flows 5d)] +6.94·[Return 7d] -2.03·[Ichimoku cloud distance × Regression projection 3d->1d] (every 1d) | 2.18 | 3% | -0.2% | -3.31 |
| 3 | -2.97·[Coinbase premium vs market when Binance volume surprise > 0] -3.24·[(DeFi TVL 7d change - Kaufman efficiency)] +7.73·[Permutation entropy 2d] -0.94·[(Elliott leg extension - Regression slope 3d)] (every 1d) | 2.14 | 2% | +0.0% | 0.00 |
| 4 | -1.75·[min(News: Regulation, Buying pressure 4h)] +0.72·[Return 1d when Regression slope 3d > 0] -5.96·[min(Coin Wikipedia attention, Coinbase premium shift)] +3.76·[VIX 5d change] (every 1d) | 2.15 | 2% | +0.0% | 0.00 |
| 5 | +2.11·[(Hour cos - Up vs down volatility 24h)] -3.54·[max(Elliott leg vs prior same-dir, Volatility of volatility)] +4.78·[(Ichimoku cloud distance - OBV trend)] -0.95·[DI+ minus DI- when Hour cos > 0] (every 1d) | 2.69 | 3% | +0.5% | 4.24 |
| 6 | -3.82·[(BTC buying pressure 4h - Implied minus realised vol)] +1.73·[Margin longs vs shorts 7d change] +8.02·[min(Return 1d, Buying pressure 4h)] -1.21·[Volume surprise when Cascade shock (decaying) > 0] (every 1d) | 2.48 | 4% | +0.0% | 0.00 |
| 7 | -3.28·[DeFi TVL 7d change] -0.55·[min(Donchian position, Distance from 7d mean)] +1.39·[min(Hour sin, Coinbase premium vs market)] +2.98·[Distance from 7d mean when Wikipedia crypto attention > 0] (every 1d) | 1.75 | 3% | +0.0% | 0.00 |
| 8 | -7.58·[Wikipedia attention 7d change] +2.59·[min(Headline volume 24h, Correlation to BTC 7d)] +2.51·[min(VIX 5d change, Quarter-hour buying pressure 4h)] -1.28·[min(Wikipedia attention 7d change, Bollinger %B)] (every 1d) | 1.96 | 2% | -0.2% | -6.13 |
| 9 | +8.45·[Binance volume surprise × VIX 5d change] +1.89·[max(Lag gap vs BTC 4h, News tone 24h)] +6.42·[Volatility regime] +1.88·[Lag gap vs BTC 4h when VIX 5d change > 0] (every 1d) | 1.97 | 4% | -0.4% | -3.58 |
| 10 | +10.43·[min(Wikipedia attention 7d change, News: Hacks & exploits)] +2.24·[(Hour cos - Open interest 1d change)] +1.47·[min(Regression projection 14d->3d, Skewness 7d)] +4.86·[(Buying pressure vs market 24h - Volatility of volatility)] (every 1d) | 1.50 | 2% | +0.0% | 0.00 |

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
| HF 5m (all 5m) | +0.1% | +0.1% | +0.1% | +0.1% |
| HF 5m styles (all 5m) | +0.1% | +0.1% | +0.1% | +0.1% |

Species teams on the test window: neural +0.0%; formula +0.1%; style +0.0%.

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
| Headline volume 24h | high | 85 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

476 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 388 |
| val drawdown | big losses in practice | 76 |
| exposure | barely trading | 343 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 314 |
| months won | one lucky month carrying the rest | 476 |
| up and down markets | only winning in one market direction | 421 |
| deflated Sharpe | best-of-many-tries luck | 476 |
| enough trades | too few bets to judge | 343 |
| t-stat | returns not clearly above zero | 475 |
| both coin groups | edge on only a few coins | 450 |
| early and late | edge in only one stretch of time | 465 |
| reality check | luck from trying thousands of genomes (White's reality check) | 476 |
| beats null | scores luck alone reaches on scrambled history | 390 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 12.20 | 5.03 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 99 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Weekday sin + XS rank 30d return (+0.00); Moon phase sin (placebo) + Spot ETF net flows 5d (+0.00); Distance from 1d mean + Fear & Greed level (+0.00); BTC implied vol (DVOL) + Coin news mentions 7d (+0.00); News: Fed & macro + News: Lawsuits & fraud (+0.00).

Did not work: DI+ minus DI- + Donchian position (-142.46); Fibonacci level gap + Return 3d (-105.93); ADX trend strength + Return 3d (-100.79); Regression projection 3d->1d + Return 4h (-92.95); Donchian position + Regression slope 3d (-86.72); Bollinger %B + Return 1d (-83.52).

**Placebo check:** moon-phase inputs rank 21 and 35 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 490 | 30.95 | -12.99 |
| 1 | 540 | 25.41 | -12.57 |
| 2 | 470 | -2.90 | -3.00 |
| 3 | 1760 | 7.53 | -1.71 |
| 4 | 660 | 7.52 | -3.00 |
| 5 | 1840 | 14.62 | -9.05 |
| 6 | 810 | 6.83 | -3.00 |
| 7 | 3360 | 1.99 | -1.66 |
| 8 | 800 | -2.90 | -3.00 |
| 9 | 1010 | 5.41 | -3.00 |
