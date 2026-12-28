# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.10.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | -0.65 | 0.7% |
| Buy & hold, all 6 equal weight | +2.2% | 1.25 | 10.0% |
| Buy & hold, BTC | +2.1% | 1.17 | 10.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m styles 7 (formula) | formula | 2.96 | 3.24 | 2.68 | 0.24 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 5m styles 7 (formula) | formula | 4.06 | 4.29 | 3.83 | 0.46 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | past best | formula | 2.72 | 3.42 | 2.01 | 0.27 | 2.2% | -0.3% | -0.66 | 3.2% | 4% | -0.07 | 24% |
| 4 | HF 5m styles 7 (formula) | formula | 2.69 | 2.50 | 2.88 | 0.12 | 0.6% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 5 | HF 5m 3 (formula) | formula | 2.54 | 3.27 | 1.80 | 0.23 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 5m 3 (formula) | formula | 3.17 | 1.12 | 5.23 | 0.03 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 5m styles 7 (formula) | formula | 2.91 | 2.21 | 3.62 | 0.10 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 5m styles 7 (formula) | formula | 3.07 | 1.65 | 4.48 | 0.05 | 0.2% | +0.0% | 0.00 | 0.0% | 6% | 0.00 | 0% |
| 9 | HF 5m styles 7 (formula) | formula | 1.23 | 1.28 | 1.18 | 0.03 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 5m styles 7 (formula) | formula | 1.68 | 0.68 | 2.67 | 0.01 | 0.2% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 11 | HF 5m styles 7 (formula) | formula | 1.95 | 3.16 | 0.74 | 0.20 | 0.1% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 12 | HF 5m styles 7 (formula) | formula | 1.66 | 2.69 | 0.62 | 0.15 | 0.2% | +0.0% | 0.00 | 0.0% | 5% | 0.00 | 0% |
| 13 | HF 5m styles 7 (formula) | formula | 1.99 | 0.00 | 3.97 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 14 | HF 5m styles 7 (formula) | formula | 1.74 | 0.87 | 2.61 | 0.02 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 5m styles 7 (formula) | formula | 1.79 | 0.00 | 3.58 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |

Across all 279 hall-of-fame genomes: median test Sharpe 0.00, 13% positive. Correlation between validation score and test Sharpe: 0.07 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Nasdaq 5d return | 0.00 |
| News: Hacks & exploits | 0.00 |
| Permutation entropy 2d | 0.00 |
| Same-hour seasonality 60d | 0.00 |
| Coinbase premium vs market | 0.00 |
| Hacker News crypto attention | 0.00 |
| Variance ratio (Hurst proxy) | 0.00 |
| Quarter-hour buying pressure 4h | 0.00 |
| Ichimoku cloud distance | 0.00 |
| VIX 5d change | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Funding rate | 0.00 |
| VIX level | 0.00 |
| Regression slope 14d | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.1% return, Sharpe -0.65, max drawdown 0.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -2.98·[MACD hist] +4.55·[News: Fed & macro when Open interest 1d change > 0] -6.96·[Fear & Greed level × News tone shift (24h vs 7d)] +0.61·[S&P 500 5d return when Correlation to BTC 7d > 0] (every 1d) | 2.96 | 2% | +0.0% | 0.00 |
| 2 | -2.03·[min(News: Lawsuits & fraud, Fear & Greed 7d change)] -1.15·[Nasdaq 5d return] -2.56·[Permutation entropy 2d × Trend 30d (vol-scaled)] +1.97·[max(Long/short account ratio, BTC on-chain transactions 7d change)] (every 1d) | 4.06 | 2% | +0.0% | 0.00 |
| 3 | +5.18·[Coin Wikipedia attention × Distance from 7d mean] +1.31·[Volatility regime] -0.70·[(Halving cycle cos - Cascade shock (decaying))] +0.27·[min(Coin news tone 7d, Kurtosis 7d)] (every 1d) | 2.72 | 4% | -0.3% | -0.66 |
| 4 | -0.70·[(Volatility of volatility - Wikipedia crypto attention)] -1.66·[(News tone shift (24h vs 7d) - Regression slope 3d)] -1.17·[BTC hash rate 14d change × Lag gap vs BTC 4h] -1.52·[Implied minus realised vol × Cascade shock (decaying)] (every 1d) | 2.69 | 3% | +0.0% | 0.00 |
| 5 | +3.40·[(News: ETF & institutional - Wikipedia crypto attention)] +1.47·[min(Return 7d, DI+ minus DI-)] -0.89·[(Headline volume 24h - Fear & Greed level)] +3.72·[Return 1d × Autocorrelation 3d] (every 1d) | 2.54 | 2% | +0.0% | 0.00 |
| 6 | +7.40·[US dollar 5d change] +5.56·[Stablecoin supply 7d change × Wikipedia attention 7d change] +6.45·[Trend 30d (vol-scaled)] +7.48·[(S&P 500 20d return - OBV trend)] (every 1d) | 3.17 | 2% | +0.0% | 0.00 |
| 7 | -3.45·[(Funding rate - Lag gap vs BTC 4h)] -3.02·[min(Wikipedia attention 7d change, Donchian position)] -0.98·[(Halving cycle cos - Hour cos)] +1.22·[max(Coin Wikipedia attention, Quarter-hour buying pressure 4h)] (every 1d) | 2.91 | 2% | +0.0% | 0.00 |
| 8 | +2.44·[max(Halving cycle cos, Permutation entropy 2d)] -1.02·[Same-hour seasonality 60d] -0.48·[(Correlation to BTC 7d - XS rank 30d return)] -3.60·[BTC on-chain transactions 7d change × News: Hacks & exploits] (every 1d) | 3.07 | 6% | +0.0% | 0.00 |
| 9 | +4.92·[US dollar 5d change × US dollar 5d change] -3.11·[Wikipedia crypto attention when Return 1h > 0] -0.06·[Weekday sin when Ichimoku cloud distance > 0] -0.12·[min(Quarter-hour buying pressure 4h, ADX trend strength)] (every 1d) | 1.23 | 2% | +0.0% | 0.00 |
| 10 | -2.19·[News: Lawsuits & fraud] -2.08·[Quarter-hour buying pressure 4h × Regression slope 3d] -1.01·[Halving cycle cos when Funding rate > 0] +0.88·[Implied minus realised vol × Margin longs vs shorts 7d change] (every 1d) | 1.68 | 5% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +17.94·Moving-average trend -11.41·Mean reversion +6.53·DCA (buy the dip) -5.26·BTC lead-lag +2.73·Breakout (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +15.64·Moving-average trend +12.51·Pairs / relative value -11.46·Mean reversion +7.35·RSI reversion -4.94·Cascade fade (every 1h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +15.64·Moving-average trend +12.51·Pairs / relative value -11.04·Mean reversion +7.35·RSI reversion +6.52·DCA (buy the dip) (every 1h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +16.86·Pairs / relative value +13.00·Moving-average trend -10.60·Mean reversion -8.79·BTC lead-lag +7.81·RSI reversion (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +16.89·Moving-average trend +15.39·Pairs / relative value -11.01·Mean reversion -8.57·BTC lead-lag +8.35·RSI reversion (every 4h) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +10.19·Breakout -4.37·Cascade fade +3.94·Moving-average trend -2.83·Short-term reversal +2.08·Pairs / relative value (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +7.88·Moving-average trend +7.26·Breakout +4.72·Pairs / relative value -3.66·Funding carry -2.79·Grid (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +18.84·Breakout -8.90·Momentum rotation +6.41·Moving-average trend +5.59·Mean reversion -4.69·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +13.38·Breakout +8.90·Mean reversion +5.80·Moving-average trend +4.51·BTC lead-lag -2.43·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +17.05·Breakout -10.70·Grid +9.06·Mean reversion +7.70·Moving-average trend -4.50·DCA (buy the dip) (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula -0.1%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
| Long/short account ratio | low | 19 | +0.12% | 1.23x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.89x |
| Implied minus realised vol | low | 256 | -0.08% | 2.02x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: Hacks & exploits | high | 68 | +0.06% | 1.22x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.05x |
| Headline volume 24h | high | 85 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

479 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 394 |
| val drawdown | big losses in practice | 35 |
| exposure | barely trading | 365 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 337 |
| months won | one lucky month carrying the rest | 479 |
| up and down markets | only winning in one market direction | 400 |
| deflated Sharpe | best-of-many-tries luck | 479 |
| enough trades | too few bets to judge | 364 |
| t-stat | returns not clearly above zero | 477 |
| both coin groups | edge on only a few coins | 436 |
| early and late | edge in only one stretch of time | 461 |
| reality check | luck from trying thousands of genomes (White's reality check) | 479 |
| beats null | scores luck alone reaches on scrambled history | 440 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 2.72 | 0.00 | 4.34 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 93 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Coin news mentions 7d + Long/short account ratio (+0.00); News: Regulation + S&P 500 5d return (+0.00); DeFi TVL 7d change + Trend 30d (vol-scaled) (+0.00); Weekday sin + XS rank 30d return (+0.00); News: ETF & institutional + Stablecoin supply 7d change (+0.00).

Did not work: Fear & Greed level + Long/short account ratio (-177.73); Moon phase sin (placebo) + News tone shift (24h vs 7d) (-163.88); Ichimoku cloud distance + Ichimoku tenkan-kijun (-160.50); Bollinger %B + US dollar 5d change (-142.59); Ichimoku cloud distance + Weekday cos (-125.14); Bollinger %B + Return 1d (-124.70).

**Placebo check:** moon-phase inputs rank 17 and 33 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 790 | 35.76 | -11.85 |
| 1 | 850 | 35.24 | -11.41 |
| 2 | 840 | -0.44 | -3.00 |
| 3 | 2830 | 0.91 | -1.56 |
| 4 | 1470 | -2.90 | -3.00 |
| 5 | 1580 | 2.43 | -3.00 |
| 6 | 810 | -2.52 | -3.00 |
| 7 | 2680 | 3.58 | -1.16 |
| 8 | 800 | 4.77 | -3.00 |
| 9 | 1000 | -2.90 | -3.00 |
