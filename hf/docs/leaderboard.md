# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -2.76.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.6% | 3.32 | 14.3% |
| Buy & hold, all 6 equal weight | +1.8% | 1.05 | 14.6% |
| Buy & hold, BTC | +0.0% | 0.34 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 12.36 | 12.32 | 12.40 | 0.00 | 11.7% | -7.7% | -2.60 | 20.1% | 81% | 0.24 | 109% |
| 2 | HF 15m 12 (chop) | neural | 10.75 | 8.34 | 13.16 | 0.00 | 8.8% | +3.1% | 1.37 | 10.0% | 91% | 0.39 | 165% |
| 3 | HF 15m 12 (chop) | neural | 10.85 | 9.20 | 12.50 | 0.00 | 9.7% | +22.0% | 6.35 | 9.8% | 84% | 0.27 | 175% |
| 4 | HF 15m 12 (chop) | neural | 10.62 | 8.19 | 13.04 | 0.00 | 9.3% | +5.5% | 2.05 | 19.9% | 81% | 0.51 | 170% |
| 5 | past best | neural | 12.61 | 11.24 | 13.97 | 0.00 | 13.8% | +10.5% | 3.10 | 17.7% | 84% | 0.16 | 200% |
| 6 | HF 15m 12 (chop) | neural | 11.40 | 9.31 | 13.50 | 0.00 | 9.6% | +3.9% | 1.57 | 18.3% | 81% | 0.36 | 172% |
| 7 | HF 15m 12 (chop) | neural | 10.86 | 7.89 | 13.84 | 0.00 | 9.3% | +11.6% | 3.72 | 16.3% | 75% | 0.29 | 171% |
| 8 | HF 15m 12 (chop) | neural | 11.15 | 8.85 | 13.45 | 0.00 | 10.5% | +10.9% | 3.44 | 11.1% | 81% | 0.38 | 178% |
| 9 | HF 15m 12 (chop) | neural | 12.07 | 10.31 | 13.84 | 0.00 | 9.7% | +18.9% | 5.62 | 12.5% | 84% | 0.38 | 174% |
| 10 | HF 15m 12 (chop) | neural | 11.52 | 9.52 | 13.52 | 0.00 | 11.4% | +21.8% | 6.00 | 12.3% | 88% | 0.50 | 181% |
| 11 | HF 15m 12 (chop) | neural | 10.03 | 8.58 | 11.48 | 0.00 | 9.3% | +19.4% | 5.74 | 12.4% | 81% | 0.30 | 169% |
| 12 | past best | neural | 12.29 | 11.00 | 13.59 | 0.00 | 13.9% | +34.7% | 7.91 | 10.8% | 88% | 0.42 | 200% |
| 13 | past best | neural | 11.62 | 10.09 | 13.15 | 0.00 | 9.5% | +10.8% | 3.51 | 15.1% | 84% | 0.19 | 170% |
| 14 | past best | neural | 12.46 | 12.14 | 12.79 | 0.00 | 14.0% | -9.6% | -3.01 | 20.4% | 84% | 0.33 | 119% |
| 15 | past best | neural | 11.40 | 10.88 | 11.92 | 0.00 | 12.1% | +23.3% | 6.01 | 17.6% | 81% | 0.56 | 188% |

Across all 300 hall-of-fame genomes: median test Sharpe 1.59, 75% positive. Correlation between validation score and test Sharpe: 0.91 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| MACD hist | 1.00 |
| Elliott leg extension | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| Funding 7d avg | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Open interest 1d change | 1.00 |
| Spot ETF net flows 5d | 1.00 |
| Coin Wikipedia attention | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +3.2% return, Sharpe 2.95, max drawdown 5.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 11.71 | 75% | +0.7% | 0.84 |
| 2 | +0.22·[VIX 5d change when Long/short account ratio > 0] -0.81·[Volatility of volatility when Long/short account ratio > 0] +1.75·[(Fear & Greed level - Long/short account ratio)] +1.04·[max(Fear & Greed level, Weekday sin)] | 9.19 | 69% | +2.6% | 2.09 |
| 3 | -0.18·[max(Weekday cos, Wikipedia crypto attention)] +1.26·[Fear & Greed level when Nasdaq 5d return > 0] +0.64·[Fear & Greed 7d change] +1.83·[(Fear & Greed level - Long/short account ratio)] | 9.28 | 62% | +1.4% | 1.08 |
| 4 | +0.91·[(XS rank 30d return - BTC on-chain transactions 7d change)] -16.99·[(Long/short account ratio - DeFi TVL 7d change)] +0.57·[max(News: Fed & macro, Long/short account ratio)] | 9.41 | 78% | +8.3% | 9.33 |
| 5 | +3.22·[min(S&P 500 20d return, 10y yield 5d change)] -2.34·[Regression slope 3d] -20.28·[(Long/short account ratio - Fear & Greed level)] +0.12·[min(Regression projection 14d->3d, Ichimoku tenkan-kijun)] | 8.83 | 72% | +2.7% | 2.16 |
| 6 | +2.30·[(VIX level - Hour cos)] +0.45·[News: Adoption & partnerships × Relative strength 1d] -10.06·[(Long/short account ratio - DeFi TVL 7d change)] +3.09·[VIX 5d change when Stablecoin supply 7d change > 0] | 8.91 | 84% | +9.2% | 8.09 |
| 7 | +3.06·[Coin news mentions 7d] +1.05·[BTC on-chain transactions 7d change × Halving cycle cos] -0.86·[Open interest 1d change when News tone shift (24h vs 7d) > 0] +12.97·[(News tone shift (24h vs 7d) - BTC on-chain transactions 7d change)] | 9.17 | 66% | +0.1% | 0.43 |
| 8 | -0.19·[Funding carry vs market when Moon phase sin (placebo) > 0] -2.85·[(Long/short account ratio - Fear & Greed 7d change)] -0.16·[News: Hacks & exploits] -0.24·[max(Implied minus realised vol, News: Fed & macro)] | 8.77 | 75% | +4.9% | 6.10 |
| 9 | -0.82·[Return 3d] +0.46·[min(Autocorrelation 3d, Nasdaq 5d return)] -21.71·[(Long/short account ratio - Fear & Greed 7d change)] +1.34·[Autocorrelation 3d] | 8.86 | 78% | +3.7% | 3.13 |
| 10 | +5.06·[Stablecoin supply 7d change] +0.40·[Open interest 1d change when Weekday sin > 0] -19.11·[Long/short account ratio] +0.89·[DeFi TVL 7d change × Wikipedia attention 7d change] | 8.90 | 81% | +2.7% | 2.58 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +16.22·DCA (buy the dip) +10.45·Cascade fade +8.18·Funding carry +7.21·BTC lead-lag -6.31·RSI reversion | Past best | 0.40 | 3% | +0.0% | 0.00 |
| 2 | +5.85·Funding carry +3.62·Trend-following +3.01·Grid -2.29·Moving-average trend +1.60·Momentum rotation | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +5.81·Funding carry +2.70·Trend-following +1.38·Momentum rotation +1.25·DCA (buy the dip) -0.95·Moving-average trend | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +5.15·Funding carry +3.48·Trend-following -2.69·Moving-average trend +1.96·DCA (buy the dip) +1.40·Grid | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +12.13·Funding carry +5.50·Trend-following +3.00·Grid -2.63·Cascade fade +2.35·DCA (buy the dip) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +10.88·Funding carry +5.72·Trend-following -2.53·Moving-average trend +2.41·Momentum rotation +2.29·DCA (buy the dip) | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +12.42·Funding carry +4.67·Trend-following +4.05·DCA (buy the dip) +1.61·Momentum rotation -1.20·Cascade fade | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +13.59·Funding carry +5.26·Trend-following +4.35·DCA (buy the dip) -2.75·Cascade fade -2.43·Moving-average trend | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +12.42·Funding carry +5.05·Trend-following +4.05·DCA (buy the dip) +1.61·Momentum rotation +1.23·Grid | HF 15m | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +13.11·Funding carry +6.26·Trend-following +4.07·DCA (buy the dip) -2.81·Cascade fade -2.60·Moving-average trend | HF 15m | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +10.2% | +2.4% | +11.2% | +4.8% |
| HF 15m formulas (all 15m) | +11.7% | +11.7% | +14.6% | +9.4% |

Species teams on the test window: neural +9.6%; formula +3.2%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.14x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.90x |
| Long/short account ratio | low | 12 | +0.17% | 1.36x |
| News: Regulation | high | 17 | -0.14% | 1.01x |
| Long/short account ratio | high | 17 | -0.13% | 1.05x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.18x |
| Implied minus realised vol | low | 83 | -0.11% | 2.04x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.92x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.60x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |
| News: ETF & institutional | low | 15 | +0.03% | 1.18x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 120 |
| val drawdown | big losses in practice | 37 |
| exposure | barely trading | 160 |
| months won | one lucky month carrying the rest | 199 |
| up and down markets | only winning in one market direction | 131 |
| deflated Sharpe | best-of-many-tries luck | 499 |
| enough trades | too few bets to judge | 150 |
| t-stat | returns not clearly above zero | 206 |
| both coin groups | edge on only a few coins | 155 |
| early and late | edge in only one stretch of time | 191 |
| reality check | luck from trying thousands of genomes (White's reality check) | 267 |
| beats null | scores luck alone reaches on scrambled history | 98 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.41 (Sharpe 3.59). **The bar for real genomes: val score above -3.41.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 7.33 | 10.77 |
| formula | - | 12.90 | 10.03 |
| style | - | 0.00 | 0.83 |

## What works with what (ledger after 24 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+1542.40); Fear & Greed 7d change + Long/short account ratio (+877.49); Long/short account ratio + Stablecoin supply 7d change (+439.23); DeFi TVL 7d change + Long/short account ratio (+326.66); Long/short account ratio + S&P 500 5d return (+213.08); Elliott leg vs prior same-dir + Long/short account ratio (+204.07).

Did not work: Fear & Greed 7d change + Funding rate (-103.90); Hour cos + Return 1d (-66.54); Distance from 1d mean + Hour sin (-56.27); Elliott phase sin + Return 1d (-54.24); Return 4h + Return 7d (-54.07); MACD hist + Return 1d (-53.77).

**Placebo check:** moon-phase inputs rank 51 and 75 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Return 12h, Coin news mentions 7d, Regression slope 3d, Relative strength 1d, News: Fed & macro.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 5540 | 62.10 | -2.38 |
| 11 | 7470 | 100.14 | -26.47 |
| 12 | 2540 | 18.37 | 5.28 |
| 13 | 4780 | 17.18 | -3.00 |
| 14 | 4400 | 29.39 | 3.76 |
| 15 | 12370 | 9.07 | 1.64 |
| 16 | 4060 | 37.16 | 3.12 |
| 17 | 12560 | 5.91 | 1.10 |
| 18 | 4080 | 28.56 | -4.67 |
| 19 | 5640 | 31.32 | 3.91 |
