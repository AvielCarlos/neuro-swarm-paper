# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 1.71.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +1.9% | 1.12 | 8.4% |
| Buy & hold, BTC | +2.7% | 1.42 | 9.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.58 | 1.45 | 3.71 | 0.04 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 2.28 | 1.27 | 3.29 | 0.03 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | past best | formula | 0.68 | 0.00 | 1.36 | 0.00 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 0.50 | 0.50 | 0.50 | 0.01 | 1.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | past best | formula | 0.84 | 1.68 | 0.00 | 0.02 | 0.9% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 7 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 8 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 9 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 283 hall-of-fame genomes: median test Sharpe 0.00, 7% positive. Correlation between validation score and test Sharpe: 0.56 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| News: Hacks & exploits | 0.00 |
| Nasdaq 5d return | 0.00 |
| Permutation entropy 2d | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Return 1d | 0.00 |
| Coinbase premium vs market | 0.00 |
| Hour cos | 0.00 |
| Market dispersion | 0.00 |
| Funding rate | 0.00 |
| Hacker News crypto attention | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Kurtosis 7d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.02·[Return 1h × BTC implied vol (DVOL)] +0.42·[Regression slope 14d] +1.28·[(Weekday cos - XS rank 1d return)] +0.88·[min(Moon phase sin (placebo), VIX level)] (every 4h) | 2.58 | 2% | +0.0% | 0.00 |
| 2 | +0.86·[Correlation to BTC 7d] -1.48·[Moon phase cos (placebo)] +2.18·[(Distance from 7d mean - Funding 7d avg)] -0.14·[Skewness 7d when Regression slope 3d > 0] (every 1d) | 2.28 | 2% | +0.0% | 0.00 |
| 3 | +3.70·[(Lag gap vs BTC 4h - Ichimoku tenkan-kijun)] -2.25·[Return 1d when Elliott leg vs prior same-dir > 0] -1.48·[Relative strength 7d when Ichimoku tenkan-kijun > 0] +5.02·[max(Nasdaq 5d return, Distance from 7d mean)] (every 1d) | 0.68 | 2% | +0.0% | 0.00 |
| 4 | +0.34·[Wikipedia crypto attention when Donchian position > 0] +4.47·[Coinbase premium shift] -10.06·[(DeFi TVL 7d change - Funding rate)] +0.39·[min(News: ETF & institutional, Up vs down volatility 24h)] (every 1d) | 0.50 | 2% | +0.0% | 0.00 |
| 5 | -1.75·[min(News: Regulation, Buying pressure 4h)] +0.72·[Return 1d when Regression slope 3d > 0] -5.96·[min(Coin Wikipedia attention, Coinbase premium shift)] +3.76·[VIX 5d change] (every 1d) | 0.84 | 2% | +0.0% | 0.00 |
| 6 | -3.98·[News: Adoption & partnerships × Headline volume 24h] -1.93·[max(Regression slope 14d, Elliott leg extension)] +3.79·[Funding rate × News: Adoption & partnerships] +10.33·[Coinbase premium vs market × Hour cos] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 7 | -2.63·[Moon phase sin (placebo) when Wikipedia crypto attention > 0] -3.07·[Implied minus realised vol] -7.91·[max(News tone shift (24h vs 7d), News: Hacks & exploits)] +1.26·[Return 4h × Relative strength 1d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 8 | -0.49·[(DeFi TVL 7d change - BTC on-chain transactions 7d change)] +0.82·[max(Relative strength 1d, BTC 1h move)] -8.61·[Regression projection 14d->3d when Volatility of volatility > 0] -8.99·[max(News tone shift (24h vs 7d), Regression projection 3d->1d)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | -1.90·[Elliott phase sin × OBV trend] -7.56·[min(DI+ minus DI-, Fear & Greed 7d change)] -7.01·[max(VIX 5d change, News: Regulation)] +1.13·[max(Fear & Greed level, ADX trend strength)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +4.02·[max(Hour cos, Weekday cos)] +1.58·[max(Coinbase premium vs market, Buying pressure 1h)] +1.74·[min(Ichimoku tenkan-kijun, Skewness 7d)] +2.81·[Weekday cos] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |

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
| Implied minus realised vol | low | 255 | -0.08% | 2.01x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.90x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| News: Hacks & exploits | high | 68 | +0.06% | 1.21x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |
| Headline volume 24h | high | 85 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

483 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 416 |
| val drawdown | big losses in practice | 75 |
| exposure | barely trading | 286 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 354 |
| months won | one lucky month carrying the rest | 483 |
| up and down markets | only winning in one market direction | 416 |
| deflated Sharpe | best-of-many-tries luck | 483 |
| enough trades | too few bets to judge | 283 |
| t-stat | returns not clearly above zero | 483 |
| both coin groups | edge on only a few coins | 391 |
| early and late | edge in only one stretch of time | 433 |
| reality check | luck from trying thousands of genomes (White's reality check) | 483 |
| beats null | scores luck alone reaches on scrambled history | 478 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 1.52 | 2.34 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 100 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Weekday sin + XS rank 30d return (+0.00); Moon phase sin (placebo) + Spot ETF net flows 5d (+0.00); Distance from 1d mean + Fear & Greed level (+0.00); BTC implied vol (DVOL) + Coin news mentions 7d (+0.00); News: Fed & macro + News: Lawsuits & fraud (+0.00).

Did not work: DI+ minus DI- + Donchian position (-143.73); Market dispersion + News tone 24h (-98.17); Fibonacci level gap + Return 3d (-90.04); ADX trend strength + Return 3d (-85.67); Lag gap vs BTC 4h + News tone 24h (-81.71); Halving cycle sin + News tone 24h (-79.22).

**Placebo check:** moon-phase inputs rank 20 and 44 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Relative strength 1d, Coin news mentions 7d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 710 | 48.06 | -14.91 |
| 11 | 750 | 44.84 | -14.52 |
| 12 | 650 | 0.83 | -3.00 |
| 13 | 1470 | 16.28 | -8.37 |
| 14 | 1030 | 1.27 | -3.00 |
| 15 | 2090 | 12.77 | -7.46 |
| 16 | 450 | 1.30 | -3.00 |
| 17 | 2070 | 9.32 | -7.53 |
| 18 | 440 | 14.00 | -3.00 |
| 19 | 430 | -0.43 | -3.00 |
