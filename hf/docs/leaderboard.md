# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.13.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.0% | 2.10 | 4.6% |
| Buy & hold, all 6 equal weight | -1.3% | -0.27 | 14.6% |
| Buy & hold, BTC | -3.0% | -0.90 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 12.69 | 12.68 | 12.70 | 0.97 | 2.3% | +2.0% | 2.10 | 4.6% | 75% | -0.40 | 42% |
| 2 | HF 15m formulas 16 (all) | neural | 10.05 | 9.24 | 10.86 | 0.15 | 11.6% | +18.1% | 7.28 | 11.8% | 69% | 0.11 | 197% |
| 3 | past best | formula | 6.37 | 5.56 | 7.19 | 0.39 | 1.9% | +0.8% | 2.17 | 1.6% | 25% | 0.09 | 9% |
| 4 | past best | formula | 6.78 | 5.72 | 7.84 | 0.41 | 0.8% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 5 | past best | formula | 6.37 | 5.59 | 7.15 | 0.39 | 1.3% | +0.0% | 0.00 | 0.0% | 12% | 0.00 | 0% |
| 6 | past best | formula | 6.31 | 5.96 | 6.65 | 0.43 | 0.1% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 7 | HF 15m formulas 17 (formula) | formula | 6.40 | 5.10 | 7.70 | 0.34 | 2.0% | +1.6% | 4.13 | 1.5% | 16% | 0.09 | 9% |
| 8 | past best | formula | 6.07 | 5.29 | 6.85 | 0.36 | 2.7% | +0.0% | 0.00 | 0.0% | 12% | 0.00 | 0% |
| 9 | past best | formula | 6.17 | 4.89 | 7.45 | 0.31 | 2.5% | +0.0% | 0.00 | 0.0% | 19% | 0.00 | 0% |
| 10 | past best | formula | 6.16 | 4.83 | 7.49 | 0.31 | 2.3% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 11 | HF 15m formulas 16 (all) | neural | 10.35 | 9.84 | 10.86 | 0.19 | 11.6% | +25.3% | 8.59 | 8.2% | 62% | -0.20 | 195% |
| 12 | HF 15m formulas 16 (all) | neural | 10.85 | 10.65 | 11.05 | 0.26 | 13.1% | +26.4% | 8.76 | 10.7% | 66% | -0.78 | 196% |
| 13 | past best | formula | 6.05 | 3.96 | 8.14 | 0.22 | 2.2% | +1.3% | 3.35 | 1.7% | 38% | 0.09 | 9% |
| 14 | past best | formula | 5.70 | 5.19 | 6.21 | 0.35 | 3.2% | +0.0% | 0.00 | 0.0% | 16% | 0.00 | 0% |
| 15 | past best | formula | 5.88 | 5.06 | 6.71 | 0.33 | 2.4% | +0.0% | 0.00 | 0.0% | 12% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe 4.23, 82% positive. Correlation between validation score and test Sharpe: 0.57 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Elliott leg extension | 0.90 |
| Regression projection 14d->3d | 0.90 |
| Regression slope 14d | 0.90 |
| Regression projection 3d->1d | 0.43 |
| DI+ minus DI- | 0.06 |
| Relative strength 1d | 0.02 |
| Return 3d | 0.01 |
| Distance from 1d mean | 0.01 |
| Return 1d | 0.00 |
| Hour sin | 0.00 |
| Hour cos | 0.00 |
| RSI | 0.00 |
| Volatility regime | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.0% return, Sharpe 2.10, max drawdown 4.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 12.69 | 75% | +2.0% | 2.10 |
| 2 | -10.38·[Return 1d when Elliott phase sin > 0] -6.77·[Fibonacci level gap] -6.84·[Hour sin] -10.79·[Distance from 7d mean] | 6.37 | 25% | +0.8% | 2.17 |
| 3 | +1.53·[min(Elliott phase cos, Relative strength 7d)] -8.26·[Return 1d] -1.40·[Volume surprise] -2.87·[min(Fibonacci level gap, Relative strength 7d)] | 6.78 | 16% | +0.0% | 0.00 |
| 4 | +0.49·[(DI+ minus DI- - Ichimoku tenkan-kijun)] -7.91·[Return 1d when Relative strength 7d > 0] -1.01·[(Relative strength 7d - Elliott phase cos)] -3.52·[OBV trend] | 6.37 | 12% | +0.0% | 0.00 |
| 5 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 6.31 | 16% | +0.0% | 0.00 |
| 6 | -1.44·[min(DI+ minus DI-, MACD hist)] -1.19·[max(Hour cos, Ichimoku tenkan-kijun)] -6.64·[Return 1d when Return 4h > 0] -5.29·[(ADX trend strength - Elliott phase cos)] | 6.40 | 16% | +1.6% | 4.13 |
| 7 | -4.35·[Relative strength 7d when Return 12h > 0] -13.66·[Return 1d] -4.26·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.27·[Return 1h when Return 1d > 0] | 6.07 | 12% | +0.0% | 0.00 |
| 8 | -1.78·[Volume surprise when Return 1h > 0] -0.65·[(ADX trend strength - Return 12h)] -6.90·[Return 1d] -4.82·[Distance from 7d mean] | 6.17 | 19% | +0.0% | 0.00 |
| 9 | +0.25·[min(BTC 1d move, Hour cos)] -9.74·[Return 1d when Daily pivot distance > 0] +0.31·[(Distance from 7d mean - BTC 1d move)] +1.96·[Elliott phase cos × Return 1d] | 6.16 | 16% | +0.0% | 0.00 |
| 10 | -7.95·[Hour sin when Donchian position > 0] -4.65·[min(OBV trend, RSI)] -10.51·[max(Return 1d, RSI)] -7.11·[Hour cos when Distance from 1d mean > 0] | 6.05 | 38% | +1.3% | 3.35 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.2% return, Sharpe -1.31, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 3.60 | 6% | -0.8% | -1.28 |
| 2 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout | HF 15m | 0.62 | 3% | +0.0% | 0.00 |
| 3 | +2.96·Cascade fade +2.52·Funding carry -2.12·Momentum rotation -1.56·Trend-following +1.43·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +3.20·Cascade fade +2.84·Funding carry -1.88·Momentum rotation -1.81·Trend-following +1.03·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +3.06·Cascade fade +2.78·Funding carry -1.79·Momentum rotation -1.40·Trend-following +0.88·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +2.85·Cascade fade +2.42·Funding carry -2.12·Momentum rotation -1.54·Trend-following +1.32·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +2.96·Cascade fade +2.52·Funding carry -2.25·Momentum rotation +1.64·Pairs / relative value -1.62·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +3.13·Cascade fade +2.10·Funding carry -1.57·Trend-following -1.49·Momentum rotation +1.43·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +2.96·Cascade fade +2.29·Funding carry -2.05·Momentum rotation +1.55·Pairs / relative value -1.33·Trend-following | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +2.96·Cascade fade +2.22·Funding carry -1.73·Momentum rotation -1.56·Trend-following +1.19·Pairs / relative value | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +9.1% | +13.2% | +16.7% | +8.0% |
| HF 15m formulas (all 15m) | +15.0% | +15.0% | +12.1% | +12.5% |

Species teams on the test window: neural +19.4%; formula +2.0%; style -0.2%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 23 | +0.21% | 1.14x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.89x |
| Long/short account ratio | low | 12 | +0.17% | 1.36x |
| News: Regulation | high | 18 | -0.16% | 1.04x |
| Long/short account ratio | high | 17 | -0.13% | 1.04x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.18x |
| Implied minus realised vol | low | 83 | -0.11% | 2.03x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.85x |
| News: ETF & institutional | high | 23 | -0.05% | 0.85x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.60x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 1 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 123 |
| val drawdown | big losses in practice | 207 |
| exposure | barely trading | 199 |
| months won | one lucky month carrying the rest | 246 |
| up and down markets | only winning in one market direction | 129 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 152 |
| t-stat | returns not clearly above zero | 246 |
| both coin groups | edge on only a few coins | 184 |
| early and late | edge in only one stretch of time | 197 |
| reality check | luck from trying thousands of genomes (White's reality check) | 439 |
| beats null | scores luck alone reaches on scrambled history | 461 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -0.14 (Sharpe 5.32). **The bar for real genomes: val score above -0.14.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 22.74 | 19.60 | 7.26 |
| formula | 12.58 | 30.82 | 10.15 |
| style | 12.57 | 0.00 | 0.00 |

## What works with what (ledger after 34 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+303.85); Fear & Greed 7d change + Long/short account ratio (+149.62); Long/short account ratio + Stablecoin supply 7d change (+76.38); DeFi TVL 7d change + Long/short account ratio (+54.90); Long/short account ratio + S&P 500 5d return (+37.24); Elliott leg vs prior same-dir + Long/short account ratio (+36.84).

Did not work: Hour sin + Return 1d (-153.81); Donchian position + Hour sin (-149.62); Return 1d + Return 3d (-142.90); Hour cos + Return 3d (-104.11); Hour sin + Ichimoku cloud distance (-99.50); MACD hist + Return 1d (-97.47).

**Placebo check:** moon-phase inputs rank 40 and 81 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Bollinger %B, OBV trend, Elliott phase cos, Return 1h, Volume surprise, Ichimoku tenkan-kijun.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 4720 | 75.32 | -12.46 |
| 11 | 5330 | 72.09 | -13.71 |
| 12 | 2460 | 17.70 | -0.51 |
| 13 | 3720 | 28.23 | -3.00 |
| 14 | 3700 | 28.63 | -2.06 |
| 15 | 6100 | 5.95 | 0.61 |
| 16 | 1320 | 22.03 | 1.81 |
| 17 | 6030 | 7.58 | 1.56 |
| 18 | 1430 | 34.52 | -0.07 |
| 19 | 1240 | 12.21 | -1.38 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 201 genomes, 7.8 luck checks failed on average, 14 beat the null, 0 passed all, best val score 1.55; all signals: 159 genomes, 3.85 luck checks failed on average, 0 beat the null, 0 passed all, best val score -0.59.
