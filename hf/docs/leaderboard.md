# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.89.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | -4.83 | 0.1% |
| Buy & hold, all 6 equal weight | +7.8% | 3.59 | 7.4% |
| Buy & hold, BTC | +7.3% | 3.30 | 7.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.81 | 2.49 | 3.12 | 0.12 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 2 | HF 15m formulas 17 (formula) | formula | 3.32 | 1.56 | 5.07 | 0.05 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 15m formulas 17 (formula) | formula | 1.43 | 2.86 | 0.00 | 0.17 | 1.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 15m formulas 17 (formula) | formula | 1.90 | 3.62 | 0.17 | 0.30 | 0.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 15m formulas 17 (formula) | formula | 1.88 | 3.66 | 0.09 | 0.30 | 0.4% | -0.3% | -4.82 | 0.5% | 3% | -0.01 | 2% |
| 6 | HF 15m formulas 17 (formula) | formula | 1.86 | 0.00 | 3.73 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 7 | HF 15m formulas 17 (formula) | formula | 1.85 | 0.00 | 3.70 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 8 | HF 15m formulas 17 (formula) | formula | 1.81 | 3.62 | 0.00 | 0.31 | 0.1% | +0.1% | 2.30 | 0.3% | 1% | 0.01 | 3% |
| 9 | HF 15m formulas 17 (formula) | formula | 1.30 | 2.60 | 0.00 | 0.14 | 0.8% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 10 | HF 15m formulas 17 (formula) | formula | 1.21 | 1.25 | 1.16 | 0.03 | 0.3% | -0.3% | -5.63 | 0.5% | 2% | -0.00 | 1% |
| 11 | HF 15m formulas 17 (formula) | formula | 0.98 | 0.33 | 1.62 | 0.01 | 1.4% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 12 | HF 15m formulas 17 (formula) | formula | 1.59 | 3.18 | 0.00 | 0.22 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 13 | HF 15m formulas 17 (formula) | formula | 1.60 | 1.59 | 1.60 | 0.05 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 14 | HF 15m formulas 17 (formula) | formula | 1.25 | 1.18 | 1.31 | 0.03 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 15 | HF 15m formulas 17 (formula) | formula | 1.70 | 3.41 | 0.00 | 0.25 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |

Across all 288 hall-of-fame genomes: median test Sharpe 0.00, 4% positive. Correlation between validation score and test Sharpe: 0.70 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Quarter-hour buying pressure 4h | 0.00 |
| News: Hacks & exploits | 0.00 |
| Permutation entropy 2d | 0.00 |
| Market dispersion | 0.00 |
| Kurtosis 7d | 0.00 |
| Funding carry vs market | 0.00 |
| Nasdaq 5d return | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Hour cos | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Buying pressure 4h | 0.00 |
| Return 1d | 0.00 |
| Halving cycle sin | 0.00 |
| Ichimoku cloud distance | 0.00 |
| Hacker News crypto attention | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.1% return, Sharpe -4.83, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.63·[Elliott leg vs prior same-dir] -4.00·[min(Halving cycle cos, Hacker News crypto attention)] +2.25·[min(Up vs down volatility 24h, Regression slope 3d)] +1.36·[min(DeFi TVL 7d change, ADX trend strength)] (every 1d) | 2.81 | 2% | +0.0% | 0.00 |
| 2 | -0.93·[min(BTC 1d move, BTC implied vol (DVOL))] +5.62·[(Distance from 7d mean - BTC 1d move)] -2.42·[Funding carry vs market × Return 1h] +2.43·[Halving cycle cos × Cascade shock (decaying)] (every 1d) | 3.32 | 2% | +0.0% | 0.00 |
| 3 | +3.61·[OBV trend × News: Fed & macro] +2.10·[(MACD hist - Lag gap vs BTC 4h)] -4.22·[Skewness 7d when Skewness 7d > 0] +1.25·[min(Relative strength 7d, Kaufman efficiency)] (every 1d) | 1.43 | 2% | +0.0% | 0.00 |
| 4 | +0.86·[Nasdaq 5d return × Funding 7d avg] +3.63·[(DI+ minus DI- - News tone shift (24h vs 7d))] -0.71·[min(Buying pressure 24h, Regression slope 14d)] +0.70·[Return 4h] (every 1d) | 1.90 | 2% | +0.0% | 0.00 |
| 5 | +1.49·[RSI × Daily pivot distance] +4.74·[BTC on-chain transactions 7d change when 10y yield 5d change > 0] +3.30·[Funding rate when Implied minus realised vol > 0] +1.15·[min(Correlation to BTC 7d, News tone 24h)] (every 1d) | 1.88 | 3% | -0.3% | -4.82 |
| 6 | +1.47·[min(Market dispersion, US dollar 5d change)] +0.06·[(Kurtosis 7d - S&P 500 20d return)] -2.84·[S&P 500 5d return × Skewness 7d] +1.51·[max(Long/short account ratio, XS rank 1d return)] (every 1d) | 1.86 | 1% | +0.0% | 0.00 |
| 7 | -2.04·[Bollinger %B when Bollinger %B > 0] -0.06·[OBV trend] +3.22·[Bollinger %B] -1.56·[min(Moon phase cos (placebo), Headline volume 24h)] (every 1d) | 1.85 | 1% | +0.0% | 0.00 |
| 8 | -1.08·[News: Regulation] -1.71·[(Options skew 25d - US dollar 5d change)] +0.71·[US dollar 5d change] +1.55·[Quarter-hour buying pressure 4h when S&P 500 20d return > 0] (every 1d) | 1.81 | 1% | +0.1% | 2.30 |
| 9 | +1.77·[max(Distance from 7d mean, Coinbase premium shift)] +4.91·[max(Return 4h, ADX trend strength)] +0.70·[max(BTC hash rate 14d change, Return 1d)] +1.40·[(Donchian position - RSI)] (every 1d) | 1.30 | 3% | +0.0% | 0.00 |
| 10 | +0.49·[max(Same-hour seasonality 60d, Lag gap vs BTC 4h)] -2.04·[min(Binance volume surprise, Weekday cos)] -2.41·[(Regression slope 14d - Kurtosis 7d)] (every 1d) | 1.21 | 2% | -0.3% | -5.63 |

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

Species teams on the test window: neural +0.0%; formula -0.1%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
| Long/short account ratio | low | 19 | +0.12% | 1.23x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| Implied minus realised vol | low | 255 | -0.08% | 2.01x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.89x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| News: Hacks & exploits | high | 70 | +0.05% | 1.21x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Headline volume 24h | high | 87 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

488 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 379 |
| val drawdown | big losses in practice | 98 |
| exposure | barely trading | 287 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 292 |
| months won | one lucky month carrying the rest | 471 |
| up and down markets | only winning in one market direction | 395 |
| deflated Sharpe | best-of-many-tries luck | 488 |
| enough trades | too few bets to judge | 285 |
| t-stat | returns not clearly above zero | 461 |
| both coin groups | edge on only a few coins | 416 |
| early and late | edge in only one stretch of time | 425 |
| reality check | luck from trying thousands of genomes (White's reality check) | 488 |
| beats null | scores luck alone reaches on scrambled history | 450 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 16.63 | 0.00 | 3.96 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 104 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Weekday sin + XS rank 30d return (+0.00); BTC implied vol (DVOL) + Coin news mentions 7d (+0.00); News: Fed & macro + News: Lawsuits & fraud (+0.00); S&P 500 5d return + Spot ETF net flows 5d (+0.00); Correlation to BTC 7d + Halving cycle sin (+0.00).

Did not work: Same-hour seasonality 60d + Stablecoin supply 7d change (-149.39); Stablecoin supply 7d change + XS rank 1d return (-147.84); Regression slope 3d + Return 12h (-131.71); Return 12h + Skewness 7d (-130.77); Fibonacci level gap + Up vs down volatility 24h (-113.58); Funding rate + Wikipedia attention 7d change (-113.19).

**Placebo check:** moon-phase inputs rank 17 and 62 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 810 | 46.79 | -15.16 |
| 11 | 830 | 69.68 | -14.66 |
| 12 | 600 | -2.90 | -3.00 |
| 13 | 1350 | 19.76 | -7.84 |
| 14 | 920 | 6.30 | -3.00 |
| 15 | 2970 | 8.26 | -5.58 |
| 16 | 830 | 12.40 | -3.00 |
| 17 | 3010 | 1.49 | -1.74 |
| 18 | 810 | -0.88 | -3.00 |
| 19 | 1040 | 23.90 | -10.90 |
