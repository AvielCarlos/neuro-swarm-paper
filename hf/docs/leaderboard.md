# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-29 to 2026-12-07 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-07 to 2026-12-21** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -1.70.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.5% | 2.56 | 5.5% |
| Buy & hold, all 6 equal weight | -1.8% | -0.49 | 14.6% |
| Buy & hold, BTC | -5.9% | -2.20 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 12.99 | 13.48 | 12.51 | 0.76 | 10.2% | +14.9% | 4.52 | 12.5% | 81% | 0.11 | 182% |
| 2 | past best | neural | 13.36 | 13.79 | 12.92 | 0.79 | 10.3% | +6.7% | 2.32 | 15.4% | 78% | -0.02 | 179% |
| 3 | past best | neural | 12.31 | 12.03 | 12.58 | 0.61 | 15.3% | +25.9% | 6.72 | 15.8% | 88% | 0.22 | 198% |
| 4 | past best | neural | 12.57 | 12.29 | 12.86 | 0.64 | 10.6% | +9.0% | 3.11 | 15.0% | 84% | 0.02 | 169% |
| 5 | past best | neural | 11.74 | 11.69 | 11.78 | 0.57 | 14.6% | +37.3% | 8.80 | 15.4% | 81% | 0.34 | 199% |
| 6 | past best | neural | 12.74 | 13.11 | 12.37 | 0.72 | 14.2% | +19.5% | 5.19 | 14.5% | 94% | 0.29 | 200% |
| 7 | past best | neural | 12.23 | 12.08 | 12.38 | 0.61 | 15.3% | +11.1% | 3.22 | 14.7% | 91% | 0.20 | 199% |
| 8 | past best | neural | 11.86 | 12.18 | 11.54 | 0.62 | 12.4% | +12.8% | 3.90 | 12.4% | 84% | 0.31 | 189% |
| 9 | past best | neural | 12.22 | 12.52 | 11.91 | 0.66 | 12.2% | +5.2% | 1.92 | 16.2% | 81% | 0.17 | 184% |
| 10 | past best | neural | 11.81 | 11.57 | 12.05 | 0.55 | 15.4% | +18.7% | 5.02 | 14.1% | 91% | 0.21 | 200% |
| 11 | past best | neural | 11.78 | 11.52 | 12.04 | 0.55 | 15.0% | +20.1% | 5.29 | 16.1% | 88% | 0.27 | 199% |
| 12 | past best | neural | 12.34 | 12.53 | 12.15 | 0.66 | 15.9% | +8.6% | 2.68 | 17.7% | 81% | 0.06 | 200% |
| 13 | past best | neural | 12.13 | 12.32 | 11.94 | 0.64 | 14.8% | -14.1% | -5.01 | 20.3% | 88% | 0.36 | 103% |
| 14 | past best | neural | 13.05 | 13.55 | 12.55 | 0.77 | 9.8% | +5.5% | 2.04 | 17.1% | 78% | 0.32 | 179% |
| 15 | past best | neural | 12.05 | 12.37 | 11.73 | 0.65 | 14.2% | +27.0% | 6.69 | 11.9% | 88% | 0.08 | 199% |

Across all 300 hall-of-fame genomes: median test Sharpe 5.00, 86% positive. Correlation between validation score and test Sharpe: 0.43 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| BTC 1d move | 1.00 |
| MACD hist | 1.00 |
| Donchian position | 1.00 |
| Elliott leg extension | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Funding 7d avg | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.5% return, Sharpe 2.56, max drawdown 5.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.48·[(Autocorrelation 3d - Long/short account ratio)] -2.45·[Long/short account ratio when News: Adoption & partnerships > 0] +1.42·[Stablecoin supply 7d change] +3.85·[Fear & Greed level] | 11.04 | 78% | +2.5% | 2.56 |
| 2 | -0.97·[Long/short account ratio] +0.48·[max(Halving cycle sin, Stablecoin supply 7d change)] +1.92·[News tone 24h] -0.37·[Wikipedia attention 7d change when News: Fed & macro > 0] | 9.14 | 69% | +10.4% | 8.01 |
| 3 | -1.94·[(Long/short account ratio - Options skew 25d)] +0.11·[Wikipedia attention 7d change] +1.14·[(News tone 24h - BTC on-chain transactions 7d change)] +0.11·[VIX level × Spot ETF net flows 5d] | 7.97 | 78% | +1.7% | 1.83 |
| 4 | -1.25·[Long/short account ratio] +0.05·[Funding 7d avg × News tone 24h] +1.65·[News tone 24h] -0.37·[Nasdaq 5d return × News: Fed & macro] | 8.66 | 66% | +11.6% | 5.79 |
| 5 | +1.94·[Elliott leg vs prior same-dir × Return 7d] +1.60·[Distance from 7d mean when RSI > 0] -0.65·[Relative strength 7d when Hour cos > 0] -0.36·[min(Volatility regime, Relative strength 1d)] | 5.09 | 9% | +0.0% | 0.00 |
| 6 | -13.84·[(BTC 1d move - Regression slope 14d)] +0.12·[(Distance from 7d mean - Return 4h)] -3.53·[Donchian position] -2.71·[(Return 1h - Relative strength 7d)] | 4.44 | 9% | +0.0% | 0.00 |
| 7 | +0.19·[max(MACD hist, RSI)] -2.13·[min(Regression projection 3d->1d, MACD hist)] -1.31·[MACD hist × Distance from 1d mean] -10.94·[Ichimoku tenkan-kijun when Hour sin > 0] | 4.33 | 19% | -1.2% | -5.64 |
| 8 | -5.59·[max(Volatility regime, Ichimoku tenkan-kijun)] -1.85·[Return 1h] +1.94·[max(Relative strength 7d, Volatility regime)] -12.30·[(BTC 1d move - Regression slope 14d)] | 4.25 | 9% | +0.0% | 0.00 |
| 9 | +1.41·[Donchian position × BTC 1d move] -0.20·[Return 7d × Volatility of volatility] -0.61·[min(MACD hist, Return 3d)] +1.92·[min(Regression slope 3d, Regression projection 3d->1d)] | 6.07 | 12% | +0.1% | 1.21 |
| 10 | -5.85·[(Return 1d - Relative strength 7d)] -2.24·[max(Regression slope 14d, Volume surprise)] -6.56·[Regression slope 3d] -5.79·[MACD hist] | 4.29 | 12% | -0.1% | -1.33 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -0.2% return, Sharpe -1.38, max drawdown 0.8%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.53·DCA (buy the dip) -2.95·Moving-average trend -2.20·Short-term reversal +2.15·BTC lead-lag +2.08·Mean reversion | Past best | 2.02 | 6% | -0.8% | -1.35 |
| 2 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout | Past best | 1.63 | 3% | +0.0% | 0.00 |
| 3 | +3.42·Trend-following +2.83·Cascade fade -1.52·DCA (buy the dip) -1.44·Funding carry +1.30·Pairs / relative value | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +5.33·Trend-following -5.30·Funding carry -2.03·Moving-average trend +1.63·DCA (buy the dip) +1.60·Cascade fade | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +5.78·Trend-following -5.52·Funding carry +2.48·Cascade fade -2.22·Moving-average trend -1.99·Pairs / relative value | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 6 | -5.17·Funding carry +5.01·Trend-following +2.35·DCA (buy the dip) -2.14·Moving-average trend -1.87·Momentum rotation | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 7 | -6.05·Funding carry +5.88·Trend-following +2.42·Cascade fade -2.36·Pairs / relative value +2.22·Mean reversion | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +9.53·Moving-average trend +4.15·Mean reversion +3.60·RSI reversion +2.75·Breakout -1.90·Funding carry | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +5.62·Moving-average trend +3.46·Mean reversion +2.72·RSI reversion -2.57·Funding carry -2.42·Trend-following | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +5.37·Moving-average trend +4.41·RSI reversion -4.37·Trend-following +3.41·Breakout +3.23·Mean reversion | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +18.3% | +16.2% | +16.7% | +15.8% |
| HF 5m styles (all 5m) | +12.5% | +11.2% | +13.5% | +17.4% |

Species teams on the test window: neural +19.1%; formula +2.5%; style -0.2%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 23 | +0.20% | 1.15x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.89x |
| Long/short account ratio | low | 12 | +0.17% | 1.36x |
| News: Regulation | high | 18 | -0.16% | 1.04x |
| Long/short account ratio | high | 17 | -0.13% | 1.04x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.18x |
| Implied minus realised vol | low | 84 | -0.12% | 2.02x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.30x |
| News: Regulation | low | 17 | +0.08% | 0.85x |
| News: ETF & institutional | high | 24 | -0.05% | 0.87x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.91x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.60x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.96x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 1 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 125 |
| val drawdown | big losses in practice | 148 |
| exposure | barely trading | 185 |
| months won | one lucky month carrying the rest | 228 |
| up and down markets | only winning in one market direction | 150 |
| deflated Sharpe | best-of-many-tries luck | 498 |
| enough trades | too few bets to judge | 149 |
| t-stat | returns not clearly above zero | 230 |
| both coin groups | edge on only a few coins | 177 |
| early and late | edge in only one stretch of time | 203 |
| reality check | luck from trying thousands of genomes (White's reality check) | 237 |
| beats null | scores luck alone reaches on scrambled history | 213 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -2.17 (Sharpe 5.12). **The bar for real genomes: val score above -2.17.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 28.48 | - | 12.46 |
| formula | 19.32 | - | 10.29 |
| style | 9.30 | - | 0.00 |

## What works with what (ledger after 39 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+172.69); Fear & Greed 7d change + Long/short account ratio (+66.39); Long/short account ratio + News: Adoption & partnerships (+39.78); Long/short account ratio + Stablecoin supply 7d change (+33.89); DeFi TVL 7d change + Long/short account ratio (+24.36); BTC implied vol (DVOL) + Stablecoin supply 7d change (+21.15).

Did not work: Hour sin + Ichimoku tenkan-kijun (-523.76); BTC 1d move + Return 1d (-111.72); Hour sin + Return 1d (-104.86); Hour cos + Return 1d (-98.50); Hour cos + Return 3d (-93.27); Hour sin + Ichimoku cloud distance (-87.59).

**Placebo check:** moon-phase inputs rank 55 and 76 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Options skew 25d, Coin news mentions 7d, Relative strength 1d, News: Fed & macro, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 5780 | 82.43 | -7.89 |
| 1 | 5810 | 60.55 | -15.97 |
| 2 | 2790 | 17.82 | 5.70 |
| 3 | 7420 | 7.21 | -0.29 |
| 4 | 4650 | 31.96 | 3.52 |
| 5 | 1980 | 12.28 | -3.00 |
| 6 | 1500 | 23.26 | 4.12 |
| 7 | 5750 | 8.74 | 1.29 |
| 8 | 1520 | 12.00 | -3.99 |
| 9 | 1330 | 29.10 | 3.54 |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 147 genomes, 9.16 luck checks failed on average, 22 beat the null, 0 passed all, best val score -0.29; all signals: 213 genomes, 1.92 luck checks failed on average, 171 beat the null, 0 passed all, best val score 5.7.
