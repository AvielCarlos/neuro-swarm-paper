# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-02 to 2026-12-12 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-12 to 2026-12-26** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.66.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +5.7% | 2.72 | 10.6% |
| Buy & hold, BTC | +3.8% | 1.88 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 1.40 | 1.45 | 1.35 | 0.04 | 3.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 0.72 | 1.44 | 0.00 | 0.04 | 0.4% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 3 | past best | formula | 0.91 | 1.72 | 0.10 | 0.05 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 0.67 | 1.34 | 0.00 | 0.03 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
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

Across all 283 hall-of-fame genomes: median test Sharpe 0.00, 13% positive. Correlation between validation score and test Sharpe: 0.69 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Nasdaq 5d return | 0.00 |
| Moon phase sin (placebo) | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Correlation to BTC 7d | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Coinbase premium shift | 0.00 |
| Open interest 1d change | 0.00 |
| Return 1d | 0.00 |
| VIX level | 0.00 |
| News: Hacks & exploits | 0.00 |
| Funding rate | 0.00 |
| Buying pressure 4h | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| DeFi TVL 7d change | 0.00 |
| Skewness 7d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.45·[Relative strength 1d × News: ETF & institutional] +0.83·[min(Wikipedia attention 7d change, Buying pressure 24h)] -3.35·[Open interest 1d change × US dollar 5d change] -8.87·[News: Fed & macro × DI+ minus DI-] (every 1d) | 1.40 | 2% | +0.0% | 0.00 |
| 2 | +0.18·[(Elliott leg vs prior same-dir - Regression projection 14d->3d)] -1.59·[min(RSI, Kaufman efficiency)] +3.19·[min(Ichimoku tenkan-kijun, Regression slope 14d)] -5.54·[min(News: ETF & institutional, Implied minus realised vol)] (every 1d) | 0.72 | 1% | +0.0% | 0.00 |
| 3 | -2.88·[Elliott leg extension × US dollar 5d change] +2.29·[(Return 7d - BTC hash rate 14d change)] +1.10·[Open interest 1d change] +1.46·[(Buying pressure vs market 24h - News tone shift (24h vs 7d))] (every 1d) | 0.91 | 2% | +0.0% | 0.00 |
| 4 | +1.23·[BTC buying pressure 4h] +3.03·[max(BTC 1d move, DI+ minus DI-)] -1.13·[OBV trend × BTC 1d move] +0.97·[BTC implied vol (DVOL) when Trade size surprise > 0] (every 1d) | 0.67 | 1% | +0.0% | 0.00 |
| 5 | +1.96·[min(Ichimoku cloud distance, Ichimoku cloud distance)] +4.01·[BTC implied vol (DVOL)] -5.39·[max(Stablecoin supply 7d change, Lag gap vs BTC 4h)] -0.55·[(News tone 24h - DI+ minus DI-)] (every 4h) | 0.00 | 0% | +0.0% | 0.00 |
| 6 | -0.91·[(News: Regulation - Daily pivot distance)] +0.36·[min(News: Fed & macro, S&P 500 20d return)] +1.40·[(VIX 5d change - News: Adoption & partnerships)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 7 | -5.00·[max(Hour sin, Distance from 1d mean)] +0.67·[max(Regression slope 14d, Headline volume 24h)] -6.77·[min(Return 3d, Volatility of volatility)] +0.60·[max(Regression slope 3d, S&P 500 5d return)] (every 1d) | 0.28 | 2% | +0.0% | 0.00 |
| 8 | +2.97·[(Coinbase premium shift - BTC on-chain transactions 7d change)] +2.70·[Distance from 7d mean] -0.60·[Return 4h when Fibonacci level gap > 0] +0.48·[max(DI+ minus DI-, Weekday cos)] (every 1d) | 1.29 | 2% | +0.0% | 0.00 |
| 9 | +1.65·[VIX level] +0.23·[min(Skewness 7d, Return 3d)] +3.60·[(10y yield 5d change - Permutation entropy 2d)] -4.26·[Hacker News crypto attention × BTC implied vol (DVOL)] (every 1d) | 0.73 | 1% | +0.0% | 0.00 |
| 10 | -0.26·[Ichimoku tenkan-kijun] -3.02·[max(Wikipedia attention 7d change, Elliott phase sin)] -11.44·[Distance from 7d mean] +2.81·[max(Coinbase premium vs market, Volume surprise)] (every 1d) | 0.01 | 1% | +0.0% | 0.00 |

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
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| Implied minus realised vol | high | 34 | -0.09% | 0.91x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.98x |
| Implied minus realised vol | low | 256 | -0.08% | 2.00x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.21x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Fed & macro | high | 72 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

483 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 359 |
| val drawdown | big losses in practice | 82 |
| exposure | barely trading | 288 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 346 |
| months won | one lucky month carrying the rest | 483 |
| up and down markets | only winning in one market direction | 385 |
| deflated Sharpe | best-of-many-tries luck | 483 |
| enough trades | too few bets to judge | 281 |
| t-stat | returns not clearly above zero | 475 |
| both coin groups | edge on only a few coins | 385 |
| early and late | edge in only one stretch of time | 393 |
| reality check | luck from trying thousands of genomes (White's reality check) | 483 |
| beats null | scores luck alone reaches on scrambled history | 479 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 0.00 | 1.90 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 69 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+0.87); Long/short account ratio + Stablecoin supply 7d change (+0.26); Long/short account ratio + News: Adoption & partnerships (+0.18); Long/short account ratio + S&P 500 5d return (+0.05); Funding carry vs market + Long/short account ratio (+0.05); Coin news tone 7d + Long/short account ratio (+0.03).

Did not work: Donchian position + Return 3d (-183.26); 10y yield 5d change + Donchian position (-163.76); Elliott phase cos + Hour sin (-116.84); DI+ minus DI- + Ichimoku cloud distance (-111.61); DI+ minus DI- + Return 3d (-105.87); Bollinger %B + Donchian position (-104.33).

**Placebo check:** moon-phase inputs rank 2 and 5 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 880 | 40.90 | -13.99 |
| 1 | 870 | 64.54 | -16.89 |
| 2 | 780 | -2.90 | -3.00 |
| 3 | 2640 | 14.83 | -6.32 |
| 4 | 1420 | -2.90 | -3.00 |
| 5 | 1280 | 22.12 | -7.90 |
| 6 | 610 | -0.59 | -3.00 |
| 7 | 1960 | 18.29 | -7.32 |
| 8 | 670 | -2.90 | -3.00 |
| 9 | 660 | 5.84 | -3.00 |
