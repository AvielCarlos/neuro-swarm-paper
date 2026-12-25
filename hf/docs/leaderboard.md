# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-01 to 2026-12-11 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-11 to 2026-12-25** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.21.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.0% | -1.43 | 0.1% |
| Buy & hold, all 6 equal weight | +8.3% | 3.77 | 10.6% |
| Buy & hold, BTC | +6.3% | 2.85 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 15m formulas 17 (formula) | formula | 3.08 | 2.62 | 3.54 | 0.14 | 0.3% | -0.2% | -3.63 | 0.3% | 6% | -0.01 | 2% |
| 2 | HF 15m formulas 17 (formula) | formula | 2.93 | 1.58 | 4.29 | 0.06 | 1.5% | +0.4% | 3.11 | 0.9% | 3% | 0.04 | 5% |
| 3 | HF 15m formulas 17 (formula) | formula | 2.15 | 1.85 | 2.45 | 0.07 | 0.1% | -0.4% | -5.47 | 0.8% | 2% | -0.02 | 3% |
| 4 | past best | formula | 1.42 | 1.67 | 1.17 | 0.05 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 15m formulas 17 (formula) | formula | 1.63 | 2.54 | 0.73 | 0.12 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | past best | formula | 2.09 | 0.79 | 3.38 | 0.02 | 0.3% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 7 | HF 15m formulas 17 (formula) | formula | 2.13 | 0.61 | 3.66 | 0.01 | 0.2% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 8 | HF 15m formulas 17 (formula) | formula | 1.55 | 2.81 | 0.30 | 0.11 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 9 | HF 15m formulas 17 (formula) | formula | 1.89 | 3.79 | 0.00 | 0.31 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 10 | HF 15m formulas 17 (formula) | formula | 1.41 | 2.82 | 0.00 | 0.17 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 11 | HF 15m formulas 15 (formula) | formula | 1.03 | 1.43 | 0.62 | 0.04 | 0.4% | +0.2% | 3.19 | 0.3% | 2% | 0.01 | 3% |
| 12 | HF 15m formulas 17 (formula) | formula | 0.84 | 0.00 | 1.68 | 0.00 | 0.5% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 13 | HF 15m formulas 15 (formula) | formula | 0.69 | 1.38 | 0.00 | 0.05 | 2.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 14 | past best | formula | 0.53 | 1.06 | 0.00 | 0.02 | 0.2% | -0.4% | -5.63 | 0.5% | 1% | 0.00 | 2% |
| 15 | past best | formula | 1.07 | 2.14 | 0.00 | 0.09 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |

Across all 279 hall-of-fame genomes: median test Sharpe 0.00, 13% positive. Correlation between validation score and test Sharpe: 0.61 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Return 7d | 0.00 |
| Return 1d | 0.00 |
| Donchian position | 0.00 |
| Funding rate | 0.00 |
| Open interest 1d change | 0.00 |
| S&P 500 5d return | 0.00 |
| Return 4h | 0.00 |
| News tone 24h | 0.00 |
| Halving cycle sin | 0.00 |
| Bollinger %B | 0.00 |
| Nasdaq 5d return | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Hour cos | 0.00 |
| Buying pressure 4h | 0.00 |
| BTC buying pressure 4h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.0% return, Sharpe -1.43, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -8.17·[(Headline volume 24h - Wikipedia crypto attention)] -3.16·[max(Implied minus realised vol, Options skew 25d)] -6.12·[min(Regression projection 3d->1d, Skewness 7d)] -0.23·[min(Halving cycle sin, Headline volume 24h)] (every 1d) | 3.08 | 6% | -0.2% | -3.63 |
| 2 | -10.08·[min(Open interest 1d change, Buying pressure 1h)] +0.58·[Up vs down volatility 24h when BTC 1h move > 0] -2.37·[Moon phase sin (placebo) when BTC 1d move > 0] -1.64·[Distance from 1d mean] (every 1d) | 2.93 | 3% | +0.4% | 3.11 |
| 3 | +3.56·[US dollar 5d change] -2.97·[max(News: Adoption & partnerships, Distance from 7d mean)] +3.47·[min(Funding carry vs market, Return 1d)] -0.83·[max(XS rank 30d return, BTC 1d move)] (every 0.5h) | 2.15 | 2% | -0.4% | -5.47 |
| 4 | -5.41·[Volatility regime when Fear & Greed 7d change > 0] -6.33·[Margin longs vs shorts 7d change] +3.73·[min(Cascade shock (decaying), Up vs down volatility 24h)] -3.36·[(News: Fed & macro - Elliott phase cos)] (every 1d) | 1.42 | 2% | +0.0% | 0.00 |
| 5 | -5.28·[max(Cascade shock (decaying), Nasdaq 5d return)] -2.92·[Wikipedia attention 7d change when RSI > 0] +2.97·[Return 1d] -2.18·[min(Cascade shock (decaying), Kaufman efficiency)] (every 1d) | 1.63 | 2% | +0.0% | 0.00 |
| 6 | -1.84·[Trend 30d (vol-scaled)] +0.09·[(News tone 24h - Kurtosis 7d)] +5.44·[BTC on-chain transactions 7d change when News tone shift (24h vs 7d) > 0] -1.97·[US dollar 5d change] (every bar) | 2.09 | 6% | +0.0% | 0.00 |
| 7 | -3.64·[News tone 24h] +1.78·[Buying pressure 1h] +3.24·[Return 1d when Regression projection 3d->1d > 0] -0.71·[BTC 1h move when Kaufman efficiency > 0] (every 1d) | 2.13 | 3% | +0.0% | 0.00 |
| 8 | +3.12·[Skewness 7d × Hour sin] +2.20·[RSI] -0.78·[(Ichimoku cloud distance - OBV trend)] +0.61·[10y yield 5d change when Quarter-hour buying pressure 4h > 0] (every 0.25h) | 1.55 | 2% | +0.0% | 0.00 |
| 9 | -1.01·[Fear & Greed 7d change when Regression projection 3d->1d > 0] -4.89·[min(DeFi TVL 7d change, News: Hacks & exploits)] +2.87·[max(Spot ETF net flows 5d, US dollar 5d change)] -4.31·[min(Volatility of volatility, S&P 500 20d return)] (every 4h) | 1.89 | 1% | +0.0% | 0.00 |
| 10 | -10.07·[News: Lawsuits & fraud] -1.56·[Lag gap vs BTC 4h × Halving cycle sin] -3.23·[Funding 7d avg when Return 4h > 0] -1.26·[max(DI+ minus DI-, S&P 500 20d return)] (every 1d) | 1.41 | 1% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +7.88·Moving-average trend +7.26·Breakout +4.72·Pairs / relative value -3.66·Funding carry -2.79·Grid (every 4h) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +18.84·Breakout -8.90·Momentum rotation +6.41·Moving-average trend +5.59·Mean reversion -4.69·Cascade fade (every 4h) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +13.38·Breakout +8.90·Mean reversion +5.80·Moving-average trend +4.51·BTC lead-lag -2.43·Cascade fade (every 4h) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +17.05·Breakout -10.70·Grid +9.06·Mean reversion +7.70·Moving-average trend -4.50·DCA (buy the dip) (every 4h) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +13.79·Breakout +6.01·Moving-average trend -5.18·Grid +5.02·BTC lead-lag +4.64·Mean reversion (every 1h) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +13.41·Breakout -10.87·Grid +7.78·Moving-average trend +5.49·Mean reversion +3.97·BTC lead-lag (every 1d) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +13.43·Breakout +7.33·Moving-average trend +6.05·Mean reversion -5.12·Grid +3.61·BTC lead-lag (every 4h) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +13.34·Breakout +7.89·Moving-average trend +5.92·Mean reversion -5.07·Cascade fade -3.82·DCA (buy the dip) (every 4h) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +11.77·Breakout -6.69·Grid +6.04·Moving-average trend +5.52·Mean reversion +4.01·BTC lead-lag (every 4h) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +13.41·Breakout +8.42·Mean reversion +5.76·Moving-average trend +4.21·BTC lead-lag -3.92·Cascade fade (every 1d) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 15m formulas (all 15m) | -0.1% | -0.1% | -0.1% | -0.0% |

Species teams on the test window: neural +0.0%; formula -0.0%; style +0.0%.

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

479 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 450 |
| val drawdown | big losses in practice | 52 |
| exposure | barely trading | 381 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 412 |
| months won | one lucky month carrying the rest | 479 |
| up and down markets | only winning in one market direction | 456 |
| deflated Sharpe | best-of-many-tries luck | 479 |
| enough trades | too few bets to judge | 375 |
| t-stat | returns not clearly above zero | 479 |
| both coin groups | edge on only a few coins | 465 |
| early and late | edge in only one stretch of time | 468 |
| reality check | luck from trying thousands of genomes (White's reality check) | 479 |
| beats null | scores luck alone reaches on scrambled history | 459 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 6.19 | 0.00 | 4.29 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 62 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+2.73); Long/short account ratio + Stablecoin supply 7d change (+0.81); Long/short account ratio + News: Adoption & partnerships (+0.56); BTC implied vol (DVOL) + Stablecoin supply 7d change (+0.38); Long/short account ratio + S&P 500 5d return (+0.16); Funding carry vs market + Long/short account ratio (+0.15).

Did not work: Elliott leg vs prior same-dir + Same-hour seasonality 60d (-179.83); BTC 1h move + News: Hacks & exploits (-113.89); ADX trend strength + DeFi TVL 7d change (-105.53); 10y yield 5d change + Same-hour seasonality 60d (-94.35); Last 15 min push + XS rank 30d return (-91.46); Buying pressure 1h + Daily pivot distance (-90.04).

**Placebo check:** moon-phase inputs rank 16 and 22 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 430 | 33.71 | -12.30 |
| 11 | 450 | 37.18 | -15.47 |
| 12 | 420 | -2.90 | -3.00 |
| 13 | 790 | 15.78 | -3.00 |
| 14 | 510 | -2.90 | -3.00 |
| 15 | 2050 | 5.79 | -2.62 |
| 16 | 440 | -2.90 | -3.00 |
| 17 | 2050 | 5.25 | -1.34 |
| 18 | 440 | -2.90 | -3.00 |
| 19 | 420 | -2.90 | -3.00 |
