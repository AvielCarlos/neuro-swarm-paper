# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-03 to 2026-12-13 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-13 to 2026-12-27** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.97.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +5.6% | 2.67 | 10.0% |
| Buy & hold, BTC | +4.6% | 2.20 | 11.3% |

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

Across all 281 hall-of-fame genomes: median test Sharpe 0.00, 8% positive. Correlation between validation score and test Sharpe: 0.50 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Permutation entropy 2d | 0.00 |
| News: Hacks & exploits | 0.00 |
| Hacker News crypto attention | 0.00 |
| Nasdaq 5d return | 0.00 |
| Return 1d | 0.00 |
| Coinbase premium vs market | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Skewness 7d | 0.00 |
| Hour cos | 0.00 |
| Implied minus realised vol | 0.00 |
| Trade size surprise | 0.00 |
| Headline volume 24h | 0.00 |
| Funding carry vs market | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.62·[(BTC 1d move - Return 1d)] +6.89·[max(Regression slope 14d, Hour cos)] +5.20·[Ichimoku cloud distance × Weekday cos] +2.05·[Trade size surprise × Weekday sin] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +1.12·[Elliott phase cos] +7.26·[Ichimoku cloud distance] +1.19·[Elliott phase sin when Last 15 min push > 0] +4.41·[10y yield 5d change × Ichimoku cloud distance] (every 0.5h) | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +1.29·[min(Ichimoku cloud distance, News: ETF & institutional)] +6.54·[Hour cos × Elliott leg vs prior same-dir] +2.66·[BTC implied vol (DVOL) when Last 15 min push > 0] +2.70·[Moon phase cos (placebo) when Lag gap vs BTC 4h > 0] (every 1h) | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +0.76·[Fibonacci level gap × News: ETF & institutional] +6.67·[BTC 1d move] +3.96·[Hour cos] +3.83·[Return 7d × ADX trend strength] (every 0.5h) | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +6.92·[Elliott phase sin × Buying pressure vs market 24h] +1.56·[Open interest 1d change × Quarter-hour buying pressure 4h] +6.11·[max(Volatility regime, Regression slope 3d)] (every 1h) | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +0.23·[Open interest 1d change when Implied minus realised vol > 0] +9.82·[Volume surprise] +1.52·[max(BTC buying pressure 4h, Relative strength 1d)] +5.12·[Bollinger %B] (every 1h) | 0.00 | 0% | +0.0% | 0.00 |
| 7 | -1.39·[DI+ minus DI-] +9.00·[Hour sin when Stablecoin supply 7d change > 0] +1.95·[DeFi TVL 7d change when Hacker News crypto attention > 0] +3.55·[(Relative strength 7d - Funding 7d avg)] (every 1h) | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +0.29·[ADX trend strength] +7.05·[min(Fibonacci level gap, Regression projection 3d->1d)] +1.63·[Implied minus realised vol × Last 15 min push] +1.81·[Relative strength 1d × VIX level] (every 0.25h) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +0.92·[max(Buying pressure vs market 24h, VIX 5d change)] +6.75·[(MACD hist - Elliott phase cos)] +0.67·[Elliott phase cos when Long/short account ratio > 0] +3.44·[Regression slope 14d] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | -0.69·[Ichimoku tenkan-kijun] +6.60·[Regression slope 3d × Options skew 25d] +1.17·[min(Open interest 1d change, Spot ETF net flows 5d)] +2.94·[(Volatility of volatility - Funding 7d avg)] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |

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

481 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 469 |
| val drawdown | big losses in practice | 88 |
| exposure | barely trading | 283 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 366 |
| months won | one lucky month carrying the rest | 481 |
| up and down markets | only winning in one market direction | 457 |
| deflated Sharpe | best-of-many-tries luck | 481 |
| enough trades | too few bets to judge | 281 |
| t-stat | returns not clearly above zero | 481 |
| both coin groups | edge on only a few coins | 456 |
| early and late | edge in only one stretch of time | 467 |
| reality check | luck from trying thousands of genomes (White's reality check) | 481 |
| beats null | scores luck alone reaches on scrambled history | 481 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 0.00 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 88 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.01); Coin news mentions 7d + Long/short account ratio (+0.00); 10y yield 5d change + S&P 500 20d return (+0.00); Hour cos + VIX level (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00).

Did not work: Fear & Greed level + Long/short account ratio (-400.55); Moon phase sin (placebo) + News tone shift (24h vs 7d) (-369.35); Ichimoku cloud distance + Ichimoku tenkan-kijun (-266.93); Ichimoku cloud distance + Weekday cos (-216.73); Autocorrelation 3d + News tone shift (24h vs 7d) (-214.35); Moon phase cos (placebo) + News tone shift (24h vs 7d) (-208.30).

**Placebo check:** moon-phase inputs rank 18 and 47 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 640 | 57.43 | -19.09 |
| 11 | 680 | 55.50 | -15.49 |
| 12 | 480 | -2.90 | -3.00 |
| 13 | 1000 | 19.17 | -8.52 |
| 14 | 690 | 5.97 | -3.00 |
| 15 | 3280 | 16.39 | -9.20 |
| 16 | 960 | 9.96 | -3.00 |
| 17 | 3270 | 22.83 | -9.74 |
| 18 | 960 | -2.90 | -3.00 |
| 19 | 1350 | 16.64 | -3.00 |
