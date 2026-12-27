# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-03 to 2026-12-13 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-13 to 2026-12-27** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.47.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +4.8% | 2.35 | 10.0% |
| Buy & hold, BTC | +3.8% | 1.89 | 11.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 2 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 3 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 4 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 5 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 6 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 7 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 8 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 9 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 285 hall-of-fame genomes: median test Sharpe 0.00, 15% positive. Correlation between validation score and test Sharpe: 0.05 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Hour cos | 0.00 |
| Hacker News crypto attention | 0.00 |
| Permutation entropy 2d | 0.00 |
| News: Hacks & exploits | 0.00 |
| Nasdaq 5d return | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Return 4h | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Coinbase premium vs market | 0.00 |
| Binance volume surprise | 0.00 |
| Bollinger %B | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Open interest 1d change | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Skewness 7d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 1.97, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.65·[Variance ratio (Hurst proxy)] -0.47·[Hour cos × Coinbase premium vs market] +12.25·[max(Regression projection 3d->1d, Kaufman efficiency)] -1.55·[(Return 3d - Stablecoin supply 7d change)] (every 1h) | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +0.06·[Autocorrelation 3d] +0.52·[(Relative strength 1d - News: ETF & institutional)] +9.96·[(Regression slope 14d - Coinbase premium shift)] -1.43·[DI+ minus DI- × Autocorrelation 3d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 3 | -0.30·[Hour sin] +1.22·[max(Relative strength 7d, Relative strength 7d)] +9.77·[Regression slope 14d] -3.66·[max(Return 4h, Autocorrelation 3d)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +2.32·[(Regression slope 3d - Implied minus realised vol)] +1.14·[Return 1h × Coinbase premium shift] +0.17·[Regression slope 14d] -1.69·[Regression projection 14d->3d] (every 1d) | 0.00 | 0% | +0.0% | 1.97 |
| 5 | -2.90·[min(Headline volume 24h, Coin news tone 7d)] -1.01·[max(Moon phase sin (placebo), Market dispersion)] -2.76·[min(Correlation to BTC 7d, Cascade shock (decaying))] +0.54·[Kaufman efficiency × Trend 30d (vol-scaled)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 6 | -0.62·[(DI+ minus DI- - Halving cycle cos)] +0.35·[Nasdaq 5d return] +1.62·[min(Fear & Greed 7d change, BTC 1h move)] +5.35·[Regression slope 3d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +0.51·[Lag gap vs BTC 4h] +2.33·[min(Distance from 1d mean, Volatility of volatility)] -1.88·[min(Coin news mentions 7d, DI+ minus DI-)] +5.47·[Regression slope 3d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 8 | -0.10·[min(Up vs down volatility 24h, Relative strength 1d)] +0.40·[10y yield 5d change × VIX level] -0.11·[max(Funding 7d avg, Nasdaq 5d return)] +2.51·[Regression projection 3d->1d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | -1.69·[News: Fed & macro] -1.10·[Return 1h] -1.53·[(News: Hacks & exploits - MACD hist)] +3.04·[max(Regression slope 3d, Regression projection 3d->1d)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +0.48·[Regression slope 14d × Lag gap vs BTC 4h] +1.35·[Ichimoku tenkan-kijun × Wikipedia attention 7d change] +0.50·[(Up vs down volatility 24h - Variance ratio (Hurst proxy))] +3.74·[Funding 7d avg when S&P 500 20d return > 0] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |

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
| Implied minus realised vol | low | 256 | -0.08% | 2.01x |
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

485 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 459 |
| val drawdown | big losses in practice | 78 |
| exposure | barely trading | 269 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 364 |
| months won | one lucky month carrying the rest | 485 |
| up and down markets | only winning in one market direction | 452 |
| deflated Sharpe | best-of-many-tries luck | 485 |
| enough trades | too few bets to judge | 265 |
| t-stat | returns not clearly above zero | 484 |
| both coin groups | edge on only a few coins | 451 |
| early and late | edge in only one stretch of time | 460 |
| reality check | luck from trying thousands of genomes (White's reality check) | 485 |
| beats null | scores luck alone reaches on scrambled history | 485 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 0.00 | 0.00 |
| formula | - | 0.00 | 0.00 |
| style | - | 0.00 | 0.00 |

## What works with what (ledger after 85 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.01); Coin news mentions 7d + Long/short account ratio (+0.00); 10y yield 5d change + S&P 500 20d return (+0.00); Hour cos + VIX level (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00).

Did not work: Moon phase sin (placebo) + News tone shift (24h vs 7d) (-532.25); Fear & Greed level + Long/short account ratio (-430.87); Autocorrelation 3d + News tone shift (24h vs 7d) (-349.03); News tone shift (24h vs 7d) + S&P 500 5d return (-235.77); News tone shift (24h vs 7d) + XS rank 30d return (-207.82); Fibonacci level gap + News tone shift (24h vs 7d) (-191.30).

**Placebo check:** moon-phase inputs rank 14 and 39 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 780 | 4.00 | -16.36 |
| 1 | 780 | 39.82 | -15.27 |
| 2 | 730 | -0.21 | -3.00 |
| 3 | 2570 | 14.89 | -8.96 |
| 4 | 1360 | 11.18 | -3.00 |
| 5 | 720 | 20.76 | -7.90 |
| 6 | 460 | 18.39 | -3.00 |
| 7 | 2130 | 15.72 | -3.00 |
| 8 | 450 | 6.21 | -3.00 |
| 9 | 430 | 2.61 | -3.00 |
