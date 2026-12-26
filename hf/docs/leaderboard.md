# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-02 to 2026-12-12 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-12 to 2026-12-26** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.77.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 2.47 | 0.0% |
| Buy & hold, all 6 equal weight | +4.7% | 2.28 | 10.6% |
| Buy & hold, BTC | +2.9% | 1.51 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m 3 (formula) | formula | 2.90 | 3.20 | 2.59 | 0.23 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 5m 3 (formula) | formula | 2.14 | 2.81 | 1.47 | 0.16 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m 3 (formula) | formula | 2.24 | 1.23 | 3.25 | 0.03 | 0.0% | +0.0% | 2.47 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 5m 3 (formula) | formula | 2.63 | 3.93 | 1.34 | 0.36 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | past best | formula | 1.56 | 1.27 | 1.86 | 0.03 | 0.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 6 | HF 5m 3 (formula) | formula | 1.46 | 1.68 | 1.23 | 0.05 | 0.3% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 7 | past best | formula | 1.56 | 1.73 | 1.39 | 0.05 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 5m 3 (formula) | formula | 1.79 | 1.56 | 2.01 | 0.04 | 0.4% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 1.30 | 1.23 | 1.38 | 0.04 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m 3 (formula) | formula | 1.45 | 1.63 | 1.27 | 0.05 | 0.7% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m 3 (formula) | formula | 2.13 | 2.19 | 2.07 | 0.08 | 0.2% | +0.0% | 1.49 | 0.2% | 2% | -0.00 | 0% |
| 12 | HF 5m 3 (formula) | formula | 1.42 | 1.20 | 1.63 | 0.03 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 5m 3 (formula) | formula | 1.83 | 1.91 | 1.76 | 0.07 | 0.4% | +0.5% | 8.22 | 0.1% | 3% | 0.01 | 1% |
| 14 | HF 5m 3 (formula) | formula | 1.63 | 0.85 | 2.41 | 0.02 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 5m 3 (formula) | formula | 2.17 | 0.00 | 4.34 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 4% | 0.00 | 0% |

Across all 281 hall-of-fame genomes: median test Sharpe 0.00, 20% positive. Correlation between validation score and test Sharpe: -0.33 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Moon phase sin (placebo) | 0.00 |
| Nasdaq 5d return | 0.00 |
| Permutation entropy 2d | 0.00 |
| News: Hacks & exploits | 0.00 |
| Hour cos | 0.00 |
| Skewness 7d | 0.00 |
| Moon phase cos (placebo) | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Open interest 1d change | 0.00 |
| Buying pressure 4h | 0.00 |
| Return 1d | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Coinbase premium shift | 0.00 |
| Lag gap vs BTC 4h | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 2.47, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +4.37·[max(Correlation to BTC 7d, Distance from 1d mean)] +5.45·[BTC hash rate 14d change × Hacker News crypto attention] +2.02·[(Halving cycle cos - Nasdaq 5d return)] +6.80·[Elliott phase cos × BTC hash rate 14d change] (every 1d) | 2.90 | 2% | +0.0% | 0.00 |
| 2 | +0.14·[Fibonacci level gap] -2.10·[min(BTC hash rate 14d change, Regression slope 14d)] +0.48·[max(Hour cos, Bollinger %B)] +3.32·[Return 4h] (every 1d) | 2.14 | 2% | +0.0% | 0.00 |
| 3 | +2.60·[News: Regulation] +0.44·[VIX 5d change when Funding carry vs market > 0] -0.66·[VIX 5d change × Regression slope 3d] -1.60·[(Fear & Greed level - Fear & Greed level)] (every 0.5h) | 2.24 | 2% | +0.0% | 2.47 |
| 4 | +1.14·[(Up vs down volatility 24h - Moon phase cos (placebo))] -1.12·[BTC 1h move × Trend 30d (vol-scaled)] +0.28·[(Autocorrelation 3d - Return 1d)] +0.49·[max(News: Adoption & partnerships, Autocorrelation 3d)] (every 1d) | 2.63 | 2% | +0.0% | 0.00 |
| 5 | +0.77·[Permutation entropy 2d] +1.45·[max(Autocorrelation 3d, DI+ minus DI-)] -1.20·[max(Wikipedia crypto attention, News: Adoption & partnerships)] +0.58·[Elliott leg extension] (every 1d) | 1.56 | 3% | +0.0% | 0.00 |
| 6 | +2.68·[Hacker News crypto attention] +4.83·[Elliott leg extension × Quarter-hour buying pressure 4h] +1.58·[Wikipedia attention 7d change × Halving cycle sin] +0.59·[min(Cascade shock (decaying), ADX trend strength)] (every 1d) | 1.46 | 3% | +0.0% | 0.00 |
| 7 | +3.56·[(Long/short account ratio - News: Regulation)] +1.32·[Market dispersion × Buying pressure vs market 24h] +1.66·[Fibonacci level gap] +1.30·[Stablecoin supply 7d change when Cascade shock (decaying) > 0] (every 1d) | 1.56 | 2% | +0.0% | 0.00 |
| 8 | +4.60·[max(Trade size surprise, Fibonacci level gap)] +2.30·[Buying pressure 4h] +2.25·[Fear & Greed level when Volatility regime > 0] +4.65·[max(Distance from 7d mean, Hour cos)] (every 1d) | 1.79 | 4% | +0.0% | 0.00 |
| 9 | +1.93·[min(Kurtosis 7d, VIX level)] -2.56·[max(Buying pressure 24h, Cascade shock (decaying))] +1.02·[Relative strength 1d when Wikipedia attention 7d change > 0] +3.45·[Moon phase sin (placebo) × Buying pressure vs market 24h] (every 1d) | 1.30 | 2% | +0.0% | 0.00 |
| 10 | +2.19·[Trend 30d (vol-scaled) when Buying pressure 24h > 0] +2.38·[Buying pressure 24h when Regression projection 3d->1d > 0] +0.35·[(Wikipedia crypto attention - Variance ratio (Hurst proxy))] +7.67·[max(Regression projection 3d->1d, 10y yield 5d change)] (every 1d) | 1.45 | 2% | +0.0% | 0.00 |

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
| Hacker News crypto attention | high | 31 | +0.20% | 1.12x |
| Long/short account ratio | low | 19 | +0.12% | 1.22x |
| News tone shift (24h vs 7d) | high | 16 | +0.09% | 0.91x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| Implied minus realised vol | low | 256 | -0.08% | 2.01x |
| Implied minus realised vol | high | 39 | -0.07% | 0.81x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 67 | +0.06% | 1.22x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Fed & macro | high | 72 | +0.04% | 1.21x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.90x |
| News: Regulation | low | 60 | +0.03% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

481 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 389 |
| val drawdown | big losses in practice | 50 |
| exposure | barely trading | 361 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 359 |
| months won | one lucky month carrying the rest | 465 |
| up and down markets | only winning in one market direction | 411 |
| deflated Sharpe | best-of-many-tries luck | 481 |
| enough trades | too few bets to judge | 361 |
| t-stat | returns not clearly above zero | 459 |
| both coin groups | edge on only a few coins | 421 |
| early and late | edge in only one stretch of time | 426 |
| reality check | luck from trying thousands of genomes (White's reality check) | 481 |
| beats null | scores luck alone reaches on scrambled history | 426 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 23.89 | 3.19 | 3.73 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 72 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+0.54); Long/short account ratio + Stablecoin supply 7d change (+0.16); Long/short account ratio + News: Adoption & partnerships (+0.11); Long/short account ratio + S&P 500 5d return (+0.03); Coin news mentions 7d + Long/short account ratio (+0.01); 10y yield 5d change + S&P 500 20d return (+0.01).

Did not work: Donchian position + Ichimoku cloud distance (-227.69); Donchian position + Return 3d (-183.03); Ichimoku tenkan-kijun + Regression slope 3d (-146.86); Return 1h + Return 3d (-125.10); Distance from 7d mean + Halving cycle cos (-121.36); DI+ minus DI- + Ichimoku cloud distance (-121.30).

**Placebo check:** moon-phase inputs rank 1 and 7 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 360 | 4.00 | -12.96 |
| 1 | 400 | 31.75 | -14.89 |
| 2 | 370 | -2.90 | -3.00 |
| 3 | 1760 | 3.13 | -1.53 |
| 4 | 420 | -2.81 | -3.00 |
| 5 | 1730 | 15.35 | -3.96 |
| 6 | 780 | -2.55 | -3.00 |
| 7 | 2850 | 4.59 | -2.17 |
| 8 | 770 | -2.90 | -3.00 |
| 9 | 930 | -2.90 | -3.00 |
