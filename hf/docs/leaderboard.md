# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-03 to 2026-12-13 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-13 to 2026-12-27** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.94.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +4.0% | 1.99 | 10.0% |
| Buy & hold, BTC | +3.4% | 1.72 | 11.2% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 2 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 3 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 4 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 5 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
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

Across all 282 hall-of-fame genomes: median test Sharpe 0.00, 6% positive. Correlation between validation score and test Sharpe: 0.57 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Permutation entropy 2d | 0.00 |
| Hour cos | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| News: Hacks & exploits | 0.00 |
| Nasdaq 5d return | 0.00 |
| Trade size surprise | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Hacker News crypto attention | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Regression slope 14d | 0.00 |
| Return 1d | 0.00 |
| Donchian position | 0.00 |
| VIX 5d change | 0.00 |
| Buying pressure vs market 24h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +3.60·[max(Margin longs vs shorts 7d change, BTC 1h move)] +2.84·[(Cascade shock (decaying) - BTC 1h move)] +2.25·[max(Up vs down volatility 24h, XS rank 1d return)] +3.70·[(Regression slope 3d - Regression slope 3d)] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +1.93·[max(Ichimoku tenkan-kijun, 10y yield 5d change)] +7.20·[max(Fibonacci level gap, News tone 24h)] +2.60·[min(Elliott phase cos, Headline volume 24h)] +3.13·[Wikipedia crypto attention when Volatility of volatility > 0] (every 0.5h) | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +3.71·[min(Daily pivot distance, News: Regulation)] +3.32·[Halving cycle sin when Funding 7d avg > 0] +2.35·[Fibonacci level gap × Wikipedia crypto attention] +4.13·[min(Autocorrelation 3d, Correlation to BTC 7d)] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +3.29·[Ichimoku tenkan-kijun × Trend 30d (vol-scaled)] +3.17·[min(Return 12h, Lag gap vs BTC 4h)] +2.01·[MACD hist] +4.19·[min(Moon phase cos (placebo), Skewness 7d)] (every 1h) | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +0.53·[(Donchian position - Cascade shock (decaying))] +5.28·[Daily pivot distance] +2.86·[BTC implied vol (DVOL) when Trade size surprise > 0] +9.28·[min(Ichimoku tenkan-kijun, Nasdaq 5d return)] (every 1h) | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +3.06·[min(Bollinger %B, Funding 7d avg)] +2.47·[(Skewness 7d - 10y yield 5d change)] +2.08·[Daily pivot distance] +3.27·[Kurtosis 7d × Skewness 7d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +3.68·[(Permutation entropy 2d - Daily pivot distance)] -0.60·[max(Volatility of volatility, Trend 30d (vol-scaled))] +0.90·[Relative strength 1d × Permutation entropy 2d] +3.50·[max(VIX 5d change, Wikipedia crypto attention)] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +5.15·[Fear & Greed level] +3.88·[min(Market dispersion, 10y yield 5d change)] +1.25·[ADX trend strength] -2.88·[Regression projection 14d->3d when ADX trend strength > 0] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +1.18·[Elliott leg vs prior same-dir when Spot ETF net flows 5d > 0] +3.06·[Daily pivot distance] -1.33·[Weekday cos × XS rank 1d return] +4.53·[min(Wikipedia crypto attention, Volatility of volatility)] (every 1h) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +0.49·[OBV trend × News tone shift (24h vs 7d)] +3.15·[max(BTC 1d move, Volatility of volatility)] +3.28·[Coin Wikipedia attention when Trend 30d (vol-scaled) > 0] +3.84·[Hour cos when Weekday cos > 0] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |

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

482 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 395 |
| val drawdown | big losses in practice | 106 |
| exposure | barely trading | 296 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 339 |
| months won | one lucky month carrying the rest | 481 |
| up and down markets | only winning in one market direction | 396 |
| deflated Sharpe | best-of-many-tries luck | 482 |
| enough trades | too few bets to judge | 294 |
| t-stat | returns not clearly above zero | 479 |
| both coin groups | edge on only a few coins | 403 |
| early and late | edge in only one stretch of time | 445 |
| reality check | luck from trying thousands of genomes (White's reality check) | 482 |
| beats null | scores luck alone reaches on scrambled history | 482 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 0.00 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 90 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.01); Coin news mentions 7d + Long/short account ratio (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00); Weekday sin + XS rank 30d return (+0.00); News: ETF & institutional + Stablecoin supply 7d change (+0.00).

Did not work: Fear & Greed level + Long/short account ratio (-289.40); Moon phase sin (placebo) + News tone shift (24h vs 7d) (-266.86); Ichimoku cloud distance + Ichimoku tenkan-kijun (-214.41); Ichimoku cloud distance + Weekday cos (-185.43); Elliott leg vs prior same-dir + Funding 7d avg (-164.52); Fibonacci level gap + News tone 24h (-162.85).

**Placebo check:** moon-phase inputs rank 3 and 32 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 480 | 31.90 | -15.69 |
| 11 | 480 | 45.00 | -11.37 |
| 12 | 370 | -2.90 | -3.00 |
| 13 | 570 | 19.00 | -11.03 |
| 14 | 440 | 2.84 | -3.00 |
| 15 | 2110 | 14.98 | -3.00 |
| 16 | 450 | 4.96 | -3.00 |
| 17 | 2050 | 13.33 | -8.68 |
| 18 | 490 | -2.90 | -3.00 |
| 19 | 430 | 17.94 | -3.00 |
