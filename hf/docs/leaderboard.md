# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.56.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -2.2% | -7.36 | 2.7% |
| Buy & hold, all 6 equal weight | +10.9% | 4.47 | 14.6% |
| Buy & hold, BTC | +8.1% | 3.19 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 7.19 | 6.98 | 7.40 | 0.55 | 0.1% | +0.0% | 5.80 | 0.0% | 25% | 0.00 | 0% |
| 2 | past best | style | 5.42 | 5.27 | 5.57 | 0.86 | 1.5% | -2.4% | -6.94 | 3.1% | 62% | -0.09 | 23% |
| 3 | past best | style | 5.32 | 5.12 | 5.53 | 0.85 | 1.6% | -3.5% | -8.12 | 4.2% | 66% | -0.11 | 31% |
| 4 | past best | style | 5.28 | 5.29 | 5.28 | 0.86 | 1.3% | -2.7% | -7.82 | 3.2% | 62% | -0.09 | 23% |
| 5 | past best | style | 4.95 | 5.03 | 4.86 | 0.85 | 1.3% | -2.3% | -5.75 | 2.9% | 69% | -0.12 | 23% |
| 6 | past best | style | 5.66 | 5.44 | 5.88 | 0.87 | 1.5% | -2.0% | -4.42 | 3.1% | 59% | -0.14 | 28% |
| 7 | past best | style | 5.36 | 5.04 | 5.68 | 0.85 | 1.4% | -4.0% | -10.97 | 4.6% | 62% | -0.11 | 24% |
| 8 | HF 15m 13 (style) | style | 6.03 | 5.57 | 6.50 | 0.88 | 1.3% | -2.9% | -8.64 | 3.4% | 62% | -0.08 | 22% |
| 9 | past best | style | 4.97 | 4.88 | 5.06 | 0.83 | 1.4% | -3.6% | -9.56 | 4.2% | 59% | -0.10 | 27% |
| 10 | past best | style | 5.39 | 5.19 | 5.59 | 0.86 | 1.5% | -3.9% | -10.37 | 4.6% | 66% | -0.10 | 22% |
| 11 | past best | style | 5.93 | 5.42 | 6.43 | 0.87 | 1.2% | -2.2% | -5.89 | 2.7% | 62% | -0.12 | 21% |
| 12 | past best | style | 5.59 | 5.45 | 5.72 | 0.87 | 1.4% | -3.5% | -9.38 | 4.1% | 66% | -0.09 | 25% |
| 13 | past best | style | 4.79 | 5.06 | 4.53 | 0.85 | 1.2% | -1.7% | -5.80 | 2.1% | 66% | -0.07 | 20% |
| 14 | HF 15m 13 (style) | style | 5.61 | 5.63 | 5.59 | 0.88 | 1.2% | -2.7% | -6.64 | 3.3% | 62% | -0.13 | 26% |
| 15 | past best | style | 5.38 | 5.32 | 5.44 | 0.87 | 1.2% | -2.0% | -5.90 | 2.5% | 62% | -0.09 | 25% |

Across all 300 hall-of-fame genomes: median test Sharpe -5.83, 1% positive. Correlation between validation score and test Sharpe: 0.86 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 1.00 |
| Coin Wikipedia attention | 1.00 |
| S&P 500 20d return | 1.00 |
| BTC 1d move | 1.00 |
| Halving cycle sin | 1.00 |
| Regression slope 14d | 1.00 |
| Hour cos | 1.00 |
| Regression projection 14d->3d | 1.00 |
| Hacker News crypto attention | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Funding 7d avg | 1.00 |
| Distance from 7d mean | 1.00 |
| Long/short account ratio | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -6.6% return, Sharpe -5.11, max drawdown 7.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.13·[Elliott phase sin × Elliott leg vs prior same-dir] +1.08·[(News tone 24h - Ichimoku cloud distance)] -1.49·[Trend 30d (vol-scaled) × Weekday sin] +0.31·[Nasdaq 5d return] | 7.19 | 25% | +0.0% | 5.80 |
| 2 | -2.27·[Fibonacci level gap × News: Adoption & partnerships] +2.23·[max(Hour sin, News: Adoption & partnerships)] +0.61·[max(Distance from 1d mean, XS rank 30d return)] +0.51·[Trend 30d (vol-scaled)] | 5.28 | 6% | -0.1% | -4.70 |
| 3 | +0.29·[(Headline volume 24h - Ichimoku tenkan-kijun)] +50.08·[(DeFi TVL 7d change - US dollar 5d change)] +1.63·[Regression projection 14d->3d when News: Adoption & partnerships > 0] +1.08·[max(Autocorrelation 3d, VIX level)] | 5.57 | 69% | -14.7% | -5.04 |
| 4 | +0.22·[(Headline volume 24h - Hour cos)] +53.70·[(DeFi TVL 7d change - US dollar 5d change)] +0.15·[Elliott phase sin × News: Adoption & partnerships] +1.08·[max(Fear & Greed level, Weekday cos)] | 5.56 | 69% | -17.4% | -4.99 |
| 5 | +3.13·[Ichimoku cloud distance × Spot ETF net flows 5d] +1.82·[S&P 500 5d return when News: Lawsuits & fraud > 0] -1.39·[OBV trend when News tone 24h > 0] | 5.05 | 12% | -0.1% | -0.98 |
| 6 | +0.96·[(BTC 1d move - Regression projection 14d->3d)] +0.41·[Volatility regime when RSI > 0] +4.18·[Spot ETF net flows 5d when Elliott leg extension > 0] -0.64·[min(Return 3d, Moon phase sin (placebo))] | 4.80 | 6% | -1.2% | -12.84 |
| 7 | +0.29·[News tone 24h × Regression projection 14d->3d] +2.53·[Fibonacci level gap] -1.75·[max(S&P 500 20d return, News: Fed & macro)] -0.23·[Wikipedia attention 7d change × Hour sin] | 5.83 | 12% | +0.0% | 0.39 |
| 8 | -2.28·[Elliott phase cos × Hour cos] -1.39·[S&P 500 5d return × VIX level] -3.02·[Return 7d when News: Fed & macro > 0] -4.60·[(Ichimoku tenkan-kijun - Variance ratio (Hurst proxy))] | 5.21 | 9% | +0.2% | 5.32 |
| 9 | +10.48·[(Stablecoin supply 7d change - Long/short account ratio)] +1.80·[Fear & Greed 7d change when Funding 7d avg > 0] +0.47·[min(Return 1h, Cascade shock (decaying))] | 5.00 | 56% | +11.7% | 6.79 |
| 10 | -0.91·[(Trend 30d (vol-scaled) - Elliott phase cos)] +58.25·[(Stablecoin supply 7d change - Long/short account ratio)] +3.11·[max(Fibonacci level gap, Relative strength 7d)] +2.53·[Regression projection 3d->1d × Volatility of volatility] | 4.91 | 56% | +9.8% | 6.23 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.6% return, Sharpe -6.75, max drawdown 3.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +10.57·Funding carry -3.17·Moving-average trend +2.04·Cascade fade -1.32·RSI reversion -1.15·Momentum rotation | Past best | 5.42 | 62% | -2.4% | -6.94 |
| 2 | +10.98·Funding carry -3.50·Moving-average trend -2.26·DCA (buy the dip) -1.43·Momentum rotation -1.06·RSI reversion | Past best | 5.32 | 66% | -3.5% | -8.12 |
| 3 | +12.15·Funding carry -3.05·Moving-average trend +2.42·Cascade fade +1.83·Grid -1.57·BTC lead-lag | Past best | 5.28 | 62% | -2.7% | -7.82 |
| 4 | +11.72·Funding carry -2.95·Moving-average trend +2.71·Cascade fade -1.60·Trend-following -1.46·BTC lead-lag | Past best | 4.95 | 69% | -2.3% | -5.75 |
| 5 | +9.36·Funding carry +2.05·Cascade fade -1.89·Moving-average trend -0.96·Grid -0.62·DCA (buy the dip) | Past best | 5.66 | 59% | -2.0% | -4.42 |
| 6 | +9.84·Funding carry -2.46·Moving-average trend +1.90·Cascade fade -1.69·Momentum rotation -1.50·DCA (buy the dip) | Past best | 5.36 | 62% | -4.0% | -10.97 |
| 7 | +17.31·Funding carry -5.05·Moving-average trend +3.39·Cascade fade -3.09·Mean reversion -1.34·Pairs / relative value | HF 15m | 6.03 | 62% | -2.9% | -8.64 |
| 8 | +10.39·Funding carry -2.70·Moving-average trend -1.92·Momentum rotation -1.14·RSI reversion -1.11·DCA (buy the dip) | Past best | 4.97 | 59% | -3.6% | -9.56 |
| 9 | +8.96·Funding carry -2.55·Moving-average trend +1.57·Cascade fade -1.08·DCA (buy the dip) -1.06·Momentum rotation | Past best | 5.39 | 66% | -3.9% | -10.37 |
| 10 | +10.10·Funding carry -1.91·DCA (buy the dip) -1.87·Moving-average trend -1.21·BTC lead-lag +1.15·Momentum rotation | Past best | 5.93 | 62% | -2.2% | -5.89 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | -2.7% | -2.7% | -3.2% | -3.3% |
| HF 15m formulas (all 15m) | -0.4% | -0.3% | -0.1% | -0.1% |

Species teams on the test window: neural -14.0%; formula -6.6%; style -2.6%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.15x |
| BTC implied vol (DVOL) | high | 31 | -0.19% | 1.91x |
| Long/short account ratio | low | 12 | +0.17% | 1.37x |
| News: Regulation | high | 17 | -0.14% | 1.02x |
| Long/short account ratio | high | 17 | -0.13% | 1.06x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.19x |
| Implied minus realised vol | low | 82 | -0.13% | 2.05x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.31x |
| News: Regulation | low | 17 | +0.08% | 0.86x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.68x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.82x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |
| Headline volume 24h | low | 17 | -0.03% | 0.85x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 52 |
| val drawdown | big losses in practice | 39 |
| exposure | barely trading | 110 |
| months won | one lucky month carrying the rest | 376 |
| up and down markets | only winning in one market direction | 70 |
| deflated Sharpe | best-of-many-tries luck | 450 |
| enough trades | too few bets to judge | 69 |
| t-stat | returns not clearly above zero | 447 |
| both coin groups | edge on only a few coins | 110 |
| early and late | edge in only one stretch of time | 105 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 97 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -6.76 (Sharpe -0.09). **The bar for real genomes: val score above -6.76.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | 35.15 | 3.49 |
| formula | - | -2.68 | 6.31 |
| style | - | 32.37 | 3.34 |

## What works with what (ledger after 8 batch(es), older votes fade)

Worked best together: 10y yield 5d change + Wikipedia crypto attention (+7.83); News: Adoption & partnerships + Regression projection 14d->3d (+3.85); Fear & Greed level + Weekday cos (+2.38); Trend 30d (vol-scaled) + Weekday sin (+2.36); Ichimoku cloud distance + News tone 24h (+1.60); Fibonacci level gap + News: Adoption & partnerships (+0.80).

Did not work: Fear & Greed 7d change + Funding rate (-1281.53); 10y yield 5d change + News tone 24h (-452.94); Long/short account ratio + S&P 500 20d return (-443.16); Long/short account ratio + Wikipedia attention 7d change (-419.10); DeFi TVL 7d change + US dollar 5d change (-411.73); Fear & Greed 7d change + Long/short account ratio (-358.62).

**Placebo check:** moon-phase inputs rank 65 and 76 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Autocorrelation 3d, MACD hist, Weekday sin, Relative strength 7d, Coin news tone 7d, Nasdaq 5d return.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 2770 | 58.12 | -6.76 |
| 11 | 3790 | 104.22 | -30.72 |
| 12 | 1340 | 21.53 | -0.14 |
| 13 | 1840 | 24.71 | 1.69 |
| 14 | 1460 | 34.01 | -2.41 |
| 15 | 9150 | 10.83 | 0.84 |
| 16 | 3990 | 23.76 | -2.34 |
| 17 | 10880 | 13.25 | 2.12 |
| 18 | 3820 | 32.37 | -8.49 |
| 19 | 5620 | 23.09 | -2.79 |
