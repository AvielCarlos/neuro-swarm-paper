# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-03 to 2026-12-13 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-13 to 2026-12-27** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.56.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.0% | -9.93 | 0.0% |
| Buy & hold, all 6 equal weight | +3.6% | 1.87 | 10.6% |
| Buy & hold, BTC | +2.1% | 1.19 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m styles 7 (formula) | formula | 3.31 | 3.22 | 3.40 | 0.22 | 0.4% | -0.0% | -9.93 | 0.1% | 3% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 2.02 | 2.00 | 2.03 | 0.08 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 1.86 | 2.52 | 1.20 | 0.12 | 0.5% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 4 | HF 5m styles 7 (formula) | formula | 2.06 | 1.10 | 3.01 | 0.03 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m styles 7 (formula) | formula | 2.17 | 0.55 | 3.80 | 0.01 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 6 | HF 5m styles 7 (formula) | formula | 1.26 | 1.08 | 1.45 | 0.02 | 0.8% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 5m styles 7 (formula) | formula | 1.83 | 3.25 | 0.42 | 0.22 | 0.1% | -1.2% | -11.14 | 1.2% | 2% | 0.00 | 10% |
| 8 | HF 5m styles 7 (formula) | formula | 1.71 | 1.59 | 1.82 | 0.05 | 0.7% | -0.4% | -1.48 | 1.3% | 6% | -0.01 | 23% |
| 9 | HF 5m styles 7 (formula) | formula | 1.58 | 2.35 | 0.81 | 0.11 | 0.2% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 10 | HF 5m styles 7 (formula) | formula | 1.70 | 1.47 | 1.92 | 0.04 | 0.5% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 11 | HF 5m styles 7 (formula) | formula | 1.55 | 2.68 | 0.42 | 0.15 | 0.3% | -0.2% | -4.02 | 0.4% | 4% | -0.00 | 1% |
| 12 | HF 5m styles 7 (formula) | formula | 1.56 | 0.79 | 2.34 | 0.02 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 1.70 | 3.40 | 0.00 | 0.25 | 0.2% | -1.5% | -10.36 | 1.5% | 2% | 0.00 | 13% |
| 14 | HF 5m styles 7 (formula) | formula | 1.63 | 3.26 | 0.00 | 0.22 | 0.2% | -0.5% | -6.44 | 0.5% | 1% | 0.00 | 6% |
| 15 | HF 5m styles 7 (formula) | formula | 1.91 | 3.10 | 0.73 | 0.14 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 278 hall-of-fame genomes: median test Sharpe 0.00, 8% positive. Correlation between validation score and test Sharpe: 0.56 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Lag gap vs BTC 4h | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Hour cos | 0.00 |
| Permutation entropy 2d | 0.00 |
| Nasdaq 5d return | 0.00 |
| News: Hacks & exploits | 0.00 |
| XS rank 1d return | 0.00 |
| Buying pressure 4h | 0.00 |
| Funding carry vs market | 0.00 |
| Donchian position | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| News tone 24h | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Headline volume 24h | 0.00 |
| Hacker News crypto attention | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.0% return, Sharpe -9.93, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.28·[Funding rate × Wikipedia crypto attention] -1.77·[(Buying pressure 1h - Regression slope 14d)] +2.11·[US dollar 5d change] +5.29·[(Regression slope 3d - Halving cycle sin)] (every 1d) | 3.31 | 3% | -0.0% | -9.93 |
| 2 | -2.73·[(Stablecoin supply 7d change - Regression slope 3d)] +1.14·[max(Weekday cos, Wikipedia crypto attention)] -2.40·[Wikipedia crypto attention × Funding rate] +1.21·[(Elliott phase sin - Halving cycle sin)] (every 1d) | 2.02 | 2% | +0.0% | 0.00 |
| 3 | -5.23·[News: Hacks & exploits] +2.06·[Fear & Greed level] +2.86·[max(Return 7d, BTC on-chain transactions 7d change)] +2.13·[max(Autocorrelation 3d, Correlation to BTC 7d)] (every 1d) | 1.86 | 3% | +0.0% | 0.00 |
| 4 | +1.57·[min(Elliott leg extension, Trend 30d (vol-scaled))] +1.64·[min(Return 7d, Coin news tone 7d)] +0.64·[Variance ratio (Hurst proxy) × Volatility regime] +3.58·[Weekday cos when Weekday sin > 0] (every 1d) | 2.06 | 2% | +0.0% | 0.00 |
| 5 | -4.39·[max(Return 4h, Weekday cos)] +2.06·[MACD hist] -0.25·[min(Headline volume 24h, Coin Wikipedia attention)] (every 1d) | 2.17 | 3% | +0.0% | 0.00 |
| 6 | +1.17·[(Weekday sin - ADX trend strength)] +2.38·[min(News tone 24h, Nasdaq 5d return)] +0.42·[max(XS rank 1d return, Wikipedia attention 7d change)] +2.02·[Elliott leg extension × Regression projection 3d->1d] (every 1d) | 1.26 | 2% | +0.0% | 0.00 |
| 7 | -1.76·[News: Fed & macro × Correlation to BTC 7d] +2.16·[Return 1d] +1.88·[News tone shift (24h vs 7d) when DeFi TVL 7d change > 0] +4.79·[Regression projection 3d->1d] (every 1d) | 1.83 | 2% | -1.2% | -11.14 |
| 8 | -0.16·[Weekday sin] +0.59·[DeFi TVL 7d change × Hacker News crypto attention] -1.86·[(BTC on-chain transactions 7d change - Halving cycle sin)] +6.98·[(Wikipedia attention 7d change - Bollinger %B)] (every 1d) | 1.71 | 6% | -0.4% | -1.48 |
| 9 | -4.03·[Weekday cos] +1.99·[News: Regulation] -1.85·[Return 4h × Regression projection 14d->3d] +3.98·[max(Buying pressure vs market 24h, Relative strength 7d)] (every 1d) | 1.58 | 6% | +0.0% | 0.00 |
| 10 | +0.82·[Elliott leg vs prior same-dir] +1.36·[News: Hacks & exploits × Same-hour seasonality 60d] -4.16·[Fear & Greed 7d change × News tone shift (24h vs 7d)] +3.70·[max(Regression projection 3d->1d, Return 4h)] (every 1d) | 1.70 | 4% | +0.0% | 0.00 |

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
| HF 5m styles (all 5m) | -0.0% | -0.0% | -0.0% | -0.0% |

Species teams on the test window: neural +0.0%; formula -0.0%; style +0.0%.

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
| Implied minus realised vol | high | 46 | +0.04% | 0.84x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Hacker News crypto attention | low | 43 | -0.03% | 1.05x |

## Luck filter (every check a genome must pass before it can go live)

478 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 407 |
| val drawdown | big losses in practice | 65 |
| exposure | barely trading | 312 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 352 |
| months won | one lucky month carrying the rest | 478 |
| up and down markets | only winning in one market direction | 418 |
| deflated Sharpe | best-of-many-tries luck | 478 |
| enough trades | too few bets to judge | 311 |
| t-stat | returns not clearly above zero | 477 |
| both coin groups | edge on only a few coins | 430 |
| early and late | edge in only one stretch of time | 444 |
| reality check | luck from trying thousands of genomes (White's reality check) | 478 |
| beats null | scores luck alone reaches on scrambled history | 436 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 0.00 | 0.00 |
| formula | - | 0.00 | 4.59 |
| style | - | 0.00 | 0.00 |

## What works with what (ledger after 81 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.03); Long/short account ratio + S&P 500 5d return (+0.01); Coin news mentions 7d + Long/short account ratio (+0.00); 10y yield 5d change + S&P 500 20d return (+0.00); Long/short account ratio + Return 4h (+0.00); Hour cos + VIX level (+0.00).

Did not work: Elliott phase sin + News tone 24h (-166.58); DI+ minus DI- + Regression slope 3d (-159.44); Ichimoku tenkan-kijun + Kaufman efficiency (-158.58); BTC hash rate 14d change + VIX 5d change (-156.59); Funding rate + OBV trend (-155.08); BTC hash rate 14d change + Daily pivot distance (-147.49).

**Placebo check:** moon-phase inputs rank 2 and 11 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 700 | 40.29 | -12.82 |
| 1 | 870 | 79.64 | -14.08 |
| 2 | 650 | -2.90 | -3.00 |
| 3 | 2370 | 10.06 | -6.67 |
| 4 | 1000 | 6.22 | -3.00 |
| 5 | 1720 | 28.65 | -8.19 |
| 6 | 780 | -2.39 | -3.00 |
| 7 | 2900 | 3.96 | -0.71 |
| 8 | 770 | 5.32 | -3.00 |
| 9 | 920 | 9.48 | -3.00 |
