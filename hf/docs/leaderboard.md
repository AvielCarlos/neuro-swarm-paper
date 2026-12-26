# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-02 to 2026-12-12 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-12 to 2026-12-26** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -4.22.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 0.00 | 0.0% |
| Buy & hold, all 6 equal weight | +6.9% | 3.24 | 10.6% |
| Buy & hold, BTC | +5.4% | 2.53 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m styles 7 (formula) | formula | 2.35 | 2.12 | 2.57 | 0.08 | 3.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 2.11 | 2.26 | 1.95 | 0.10 | 0.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 3 | HF 5m styles 7 (formula) | formula | 2.05 | 1.97 | 2.12 | 0.07 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 5m styles 7 (formula) | formula | 2.08 | 1.44 | 2.73 | 0.04 | 1.0% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 5 | HF 5m styles 7 (formula) | formula | 2.04 | 2.26 | 1.83 | 0.09 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 5m styles 7 (formula) | formula | 1.55 | 1.65 | 1.45 | 0.05 | 0.5% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 5m styles 7 (formula) | formula | 1.84 | 2.37 | 1.31 | 0.11 | 0.3% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 8 | HF 5m styles 7 (formula) | formula | 1.77 | 2.08 | 1.46 | 0.08 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 1.87 | 2.46 | 1.28 | 0.13 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m styles 7 (formula) | formula | 2.79 | 3.63 | 1.95 | 0.24 | 0.2% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 11 | HF 5m styles 7 (formula) | formula | 1.86 | 2.56 | 1.16 | 0.13 | 0.3% | +0.2% | 3.96 | 0.2% | 5% | -0.01 | 0% |
| 12 | HF 5m styles 7 (formula) | formula | 1.89 | 1.63 | 2.16 | 0.05 | 0.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 1.76 | 1.77 | 1.75 | 0.05 | 0.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 1.44 | 2.87 | 0.00 | 0.18 | 1.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 5m styles 7 (formula) | formula | 1.31 | 1.78 | 0.84 | 0.06 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 286 hall-of-fame genomes: median test Sharpe 0.00, 14% positive. Correlation between validation score and test Sharpe: 0.01 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Moon phase sin (placebo) | 0.00 |
| Nasdaq 5d return | 0.00 |
| Hour cos | 0.00 |
| Open interest 1d change | 0.00 |
| BTC on-chain transactions 7d change | 0.00 |
| Funding rate | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Return 1d | 0.00 |
| Funding 7d avg | 0.00 |
| VIX level | 0.00 |
| Correlation to BTC 7d | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Bollinger %B | 0.00 |
| BTC buying pressure 4h | 0.00 |
| Coinbase premium shift | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.71·[min(BTC 1h move, Spot ETF net flows 5d)] -2.65·[(Elliott leg extension - Halving cycle cos)] -10.51·[Moon phase sin (placebo)] -5.58·[Trend 30d (vol-scaled)] (every 1d) | 2.35 | 2% | +0.0% | 0.00 |
| 2 | -4.69·[max(Weekday cos, Return 3d)] -3.37·[Coin Wikipedia attention when News tone shift (24h vs 7d) > 0] -7.03·[Return 1d] +0.81·[(Wikipedia attention 7d change - Wikipedia attention 7d change)] (every 1d) | 2.11 | 3% | +0.0% | 0.00 |
| 3 | -2.45·[min(Halving cycle cos, Volatility regime)] -0.87·[max(MACD hist, Coin news tone 7d)] -9.54·[(Ichimoku cloud distance - RSI)] -3.80·[Trade size surprise] (every 1d) | 2.05 | 2% | +0.0% | 0.00 |
| 4 | -5.32·[(Kurtosis 7d - Hour sin)] -6.69·[(Buying pressure 1h - Spot ETF net flows 5d)] -7.52·[Return 1d] -0.27·[(Buying pressure 24h - Buying pressure 4h)] (every 1d) | 2.08 | 6% | +0.0% | 0.00 |
| 5 | +6.56·[min(Market dispersion, BTC 1h move)] +3.05·[(Coinbase premium shift - News tone shift (24h vs 7d))] -1.81·[max(Same-hour seasonality 60d, Volatility of volatility)] -1.67·[Daily pivot distance] (every 1d) | 2.04 | 2% | +0.0% | 0.00 |
| 6 | -8.65·[Permutation entropy 2d when S&P 500 20d return > 0] -8.95·[(Same-hour seasonality 60d - Regression slope 14d)] +1.12·[min(Distance from 7d mean, Weekday sin)] +0.30·[min(BTC on-chain transactions 7d change, US dollar 5d change)] (every 1d) | 1.55 | 2% | +0.0% | 0.00 |
| 7 | -0.27·[min(Regression slope 3d, Regression projection 3d->1d)] +0.28·[min(Buying pressure vs market 24h, News: Lawsuits & fraud)] +7.23·[(Donchian position - Wikipedia attention 7d change)] -1.69·[Implied minus realised vol × Coinbase premium shift] (every 1d) | 1.84 | 4% | +0.0% | 0.00 |
| 8 | -10.01·[Ichimoku cloud distance] -4.18·[min(Hacker News crypto attention, Coin Wikipedia attention)] -6.09·[(Stablecoin supply 7d change - VIX level)] +2.48·[(BTC on-chain transactions 7d change - News: Regulation)] (every 1d) | 1.77 | 2% | +0.0% | 0.00 |
| 9 | -4.24·[min(News: Adoption & partnerships, Regression slope 3d)] -8.33·[(DeFi TVL 7d change - BTC buying pressure 4h)] -5.53·[min(Funding carry vs market, Nasdaq 5d return)] -2.79·[(XS rank 1d return - Trend 30d (vol-scaled))] (every 1d) | 1.87 | 2% | +0.0% | 0.00 |
| 10 | +5.09·[Buying pressure 1h × Elliott leg extension] +5.78·[News tone 24h when Funding rate > 0] -4.96·[max(Same-hour seasonality 60d, Halving cycle cos)] (every 1d) | 2.79 | 4% | +0.0% | 0.00 |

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
| Implied minus realised vol | high | 34 | -0.09% | 0.90x |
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

486 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 370 |
| val drawdown | big losses in practice | 68 |
| exposure | barely trading | 369 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 360 |
| months won | one lucky month carrying the rest | 486 |
| up and down markets | only winning in one market direction | 400 |
| deflated Sharpe | best-of-many-tries luck | 486 |
| enough trades | too few bets to judge | 369 |
| t-stat | returns not clearly above zero | 465 |
| both coin groups | edge on only a few coins | 396 |
| early and late | edge in only one stretch of time | 416 |
| reality check | luck from trying thousands of genomes (White's reality check) | 486 |
| beats null | scores luck alone reaches on scrambled history | 443 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 11.91 | 0.00 | 3.27 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 67 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1.21); Long/short account ratio + Stablecoin supply 7d change (+0.36); Long/short account ratio + News: Adoption & partnerships (+0.25); Long/short account ratio + S&P 500 5d return (+0.07); Funding carry vs market + Long/short account ratio (+0.07); Coin news tone 7d + Long/short account ratio (+0.04).

Did not work: Elliott phase cos + Hour sin (-161.71); Distance from 7d mean + Volatility of volatility (-112.74); Moon phase cos (placebo) + Regression slope 3d (-109.33); Elliott leg vs prior same-dir + US dollar 5d change (-101.62); ADX trend strength + Regression projection 14d->3d (-100.11); Implied minus realised vol + Open interest 1d change (-97.51).

**Placebo check:** moon-phase inputs rank 1 and 22 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 420 | 4.00 | -3.00 |
| 1 | 460 | 34.20 | -10.46 |
| 2 | 420 | -0.48 | -3.00 |
| 3 | 1410 | 8.39 | -2.86 |
| 4 | 510 | 1.93 | -3.00 |
| 5 | 1570 | 9.35 | -4.15 |
| 6 | 800 | 2.39 | -3.00 |
| 7 | 2850 | 1.28 | -1.33 |
| 8 | 810 | -2.90 | -3.00 |
| 9 | 990 | 6.25 | -3.00 |
