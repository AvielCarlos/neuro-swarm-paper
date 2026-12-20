# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -4.29.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -1.5% | -5.26 | 2.0% |
| Buy & hold, all 6 equal weight | +6.6% | 2.96 | 14.6% |
| Buy & hold, BTC | +5.4% | 2.32 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | style | 4.92 | 4.38 | 5.46 | 0.68 | 1.0% | -0.7% | -2.88 | 1.2% | 94% | -0.04 | 19% |
| 2 | past best | style | 5.75 | 5.49 | 6.01 | 0.78 | 1.3% | -1.8% | -6.08 | 2.4% | 78% | -0.07 | 21% |
| 3 | past best | style | 6.11 | 6.12 | 6.11 | 0.84 | 1.8% | -1.7% | -5.08 | 2.4% | 75% | -0.08 | 27% |
| 4 | past best | style | 6.04 | 6.08 | 6.00 | 0.83 | 0.9% | -1.7% | -5.60 | 2.6% | 81% | -0.07 | 23% |
| 5 | past best | style | 6.11 | 6.15 | 6.08 | 0.84 | 1.3% | -1.4% | -4.88 | 2.0% | 75% | -0.06 | 22% |
| 6 | past best | style | 6.09 | 5.60 | 6.59 | 0.79 | 1.8% | -1.6% | -3.78 | 3.2% | 75% | -0.11 | 32% |
| 7 | past best | style | 5.95 | 5.75 | 6.14 | 0.81 | 1.6% | -1.3% | -3.80 | 2.4% | 75% | -0.10 | 24% |
| 8 | past best | formula | 7.35 | 6.58 | 8.12 | 0.90 | 1.9% | +0.4% | 0.59 | 5.4% | 69% | -0.03 | 35% |
| 9 | past best | style | 5.63 | 5.87 | 5.40 | 0.82 | 1.4% | -2.2% | -5.97 | 2.9% | 78% | -0.09 | 24% |
| 10 | past best | style | 4.75 | 4.87 | 4.64 | 0.73 | 1.8% | -1.6% | -4.71 | 2.6% | 75% | -0.09 | 27% |
| 11 | past best | style | 5.45 | 5.06 | 5.85 | 0.75 | 1.3% | -1.8% | -5.18 | 2.5% | 75% | -0.10 | 25% |
| 12 | past best | style | 5.62 | 4.92 | 6.32 | 0.73 | 1.6% | -1.5% | -4.70 | 2.5% | 75% | -0.07 | 26% |
| 13 | past best | style | 5.85 | 5.94 | 5.77 | 0.82 | 1.4% | -1.5% | -5.00 | 2.1% | 75% | -0.08 | 23% |
| 14 | past best | style | 5.82 | 5.84 | 5.81 | 0.81 | 1.3% | -1.5% | -4.94 | 2.3% | 75% | -0.08 | 22% |
| 15 | past best | style | 6.01 | 6.36 | 5.66 | 0.85 | 1.7% | -1.9% | -4.92 | 2.7% | 75% | -0.10 | 25% |

Across all 300 hall-of-fame genomes: median test Sharpe -1.87, 16% positive. Correlation between validation score and test Sharpe: 0.91 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| Kurtosis 7d | 1.00 |
| Fear & Greed level | 1.00 |
| Coin Wikipedia attention | 1.00 |
| S&P 500 20d return | 1.00 |
| Skewness 7d | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| News tone 24h | 1.00 |
| Regression projection 14d->3d | 1.00 |
| Long/short account ratio | 1.00 |
| Funding 7d avg | 1.00 |
| Open interest 1d change | 1.00 |
| Donchian position | 1.00 |
| Hacker News crypto attention | 1.00 |
| Spot ETF net flows 5d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.6% return, Sharpe 4.55, max drawdown 4.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.73·[RSI × Correlation to BTC 7d] +0.22·[Hacker News crypto attention × Options skew 25d] +29.42·[Moon phase cos (placebo) × News tone shift (24h vs 7d)] +0.33·[min(Regression projection 3d->1d, News: Lawsuits & fraud)] | 7.35 | 69% | +0.4% | 0.59 |
| 2 | +1.10·[DeFi TVL 7d change] +13.51·[(Wikipedia crypto attention - Long/short account ratio)] -0.56·[min(Regression projection 14d->3d, Funding 7d avg)] -1.00·[max(VIX level, Open interest 1d change)] | 5.25 | 72% | +6.0% | 5.04 |
| 3 | +4.88·[(Wikipedia crypto attention - Long/short account ratio)] +0.32·[max(Stablecoin supply 7d change, Funding rate)] -0.38·[max(Nasdaq 5d return, DeFi TVL 7d change)] | 5.03 | 72% | +3.9% | 4.58 |
| 4 | +6.88·[(Wikipedia crypto attention - Long/short account ratio)] +0.22·[VIX 5d change when Weekday sin > 0] -1.09·[BTC hash rate 14d change when Cascade shock (decaying) > 0] -0.36·[Elliott phase sin × Return 4h] | 4.99 | 72% | +4.7% | 4.44 |
| 5 | +0.12·[max(US dollar 5d change, Bollinger %B)] +2.01·[(Wikipedia crypto attention - Long/short account ratio)] -1.19·[max(Moon phase sin (placebo), Coin news tone 7d)] -0.63·[News: ETF & institutional] | 5.37 | 78% | +8.2% | 4.91 |
| 6 | -6.27·[(Elliott leg vs prior same-dir - VIX 5d change)] -0.46·[min(Wikipedia attention 7d change, Donchian position)] +1.95·[Weekday cos when Daily pivot distance > 0] +0.46·[max(Autocorrelation 3d, Nasdaq 5d return)] | 6.61 | 9% | +0.0% | 0.00 |
| 7 | -0.29·[S&P 500 5d return × Regression slope 14d] +1.94·[Weekday sin × Stablecoin supply 7d change] -0.16·[max(News: Hacks & exploits, S&P 500 5d return)] -10.49·[(Long/short account ratio - Wikipedia crypto attention)] | 6.13 | 72% | +6.7% | 4.40 |
| 8 | +1.70·[(Wikipedia crypto attention - Long/short account ratio)] -0.38·[max(Weekday cos, News: ETF & institutional)] | 4.87 | 78% | +4.3% | 4.55 |
| 9 | +3.41·[(Wikipedia crypto attention - Long/short account ratio)] -0.26·[min(DeFi TVL 7d change, DeFi TVL 7d change)] -0.48·[(XS rank 30d return - News tone 24h)] +0.47·[Relative strength 7d × Ichimoku cloud distance] | 5.08 | 69% | +7.4% | 5.25 |
| 10 | +49.16·[Long/short account ratio × Halving cycle sin] -0.39·[Regression slope 14d when Funding 7d avg > 0] +0.75·[max(News: Hacks & exploits, Options skew 25d)] +0.46·[min(Skewness 7d, Weekday sin)] | 4.65 | 72% | +4.1% | 4.61 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.5% return, Sharpe -5.26, max drawdown 2.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +8.64·Funding carry +2.18·Cascade fade -2.05·Moving-average trend +1.43·Pairs / relative value +1.35·Mean reversion | Past best | 4.92 | 94% | -0.7% | -2.88 |
| 2 | +9.63·Funding carry +2.33·Pairs / relative value -2.25·Moving-average trend +1.68·Cascade fade -1.25·BTC lead-lag | Past best | 5.75 | 78% | -1.8% | -6.08 |
| 3 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 6.11 | 75% | -1.7% | -5.08 |
| 4 | +16.07·Funding carry -4.02·Moving-average trend +2.63·Cascade fade -2.62·Momentum rotation -2.54·Trend-following | Past best | 6.04 | 81% | -1.7% | -5.60 |
| 5 | +6.07·Funding carry -1.30·Moving-average trend +1.08·Cascade fade +1.01·Breakout +0.76·DCA (buy the dip) | Past best | 6.11 | 75% | -1.4% | -4.88 |
| 6 | +9.36·Funding carry +2.05·Cascade fade -1.89·Moving-average trend -0.96·Grid -0.62·DCA (buy the dip) | Past best | 6.09 | 75% | -1.6% | -3.78 |
| 7 | +8.85·Funding carry +1.82·Cascade fade -1.59·DCA (buy the dip) -1.43·Moving-average trend -1.16·Trend-following | Past best | 5.95 | 75% | -1.3% | -3.80 |
| 8 | +9.80·Funding carry +2.11·Cascade fade +1.47·Mean reversion -1.45·Moving-average trend +1.28·Pairs / relative value | Past best | 5.63 | 78% | -2.2% | -5.97 |
| 9 | +9.07·Funding carry -2.16·Moving-average trend +1.90·Mean reversion -1.25·Trend-following -1.24·BTC lead-lag | Past best | 4.75 | 75% | -1.6% | -4.71 |
| 10 | +19.91·Funding carry -5.76·Moving-average trend +3.83·Cascade fade -2.93·Pairs / relative value -2.64·Mean reversion | Past best | 5.45 | 75% | -1.8% | -5.18 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | -1.8% | -1.9% | -2.0% | -1.9% |
| HF 15m formulas (all 15m) | -1.9% | -2.5% | -2.4% | -2.3% |

Species teams on the test window: neural -6.7%; formula +4.6%; style -1.5%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.14x |
| BTC implied vol (DVOL) | high | 31 | -0.20% | 1.91x |
| Long/short account ratio | low | 12 | +0.17% | 1.37x |
| News: Regulation | high | 17 | -0.14% | 1.02x |
| Implied minus realised vol | low | 82 | -0.14% | 2.05x |
| Long/short account ratio | high | 17 | -0.13% | 1.05x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.19x |
| News: Hacks & exploits | high | 17 | +0.09% | 1.31x |
| News: Regulation | low | 17 | +0.08% | 0.86x |
| Hacker News crypto attention | high | 10 | +0.06% | 0.93x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 41 |
| val drawdown | big losses in practice | 18 |
| exposure | barely trading | 52 |
| months won | one lucky month carrying the rest | 116 |
| up and down markets | only winning in one market direction | 43 |
| deflated Sharpe | best-of-many-tries luck | 478 |
| enough trades | too few bets to judge | 11 |
| t-stat | returns not clearly above zero | 466 |
| both coin groups | edge on only a few coins | 53 |
| early and late | edge in only one stretch of time | 55 |
| reality check | luck from trying thousands of genomes (White's reality check) | 499 |
| beats null | scores luck alone reaches on scrambled history | 84 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -5.76 (Sharpe -0.24). **The bar for real genomes: val score above -5.76.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 4.07 |
| formula | - | - | 6.15 |
| style | - | - | 6.09 |

## What works with what (ledger after 14 batch(es), older votes fade)

Worked best together: Long/short account ratio + Stablecoin supply 7d change (+815.66); Long/short account ratio + Options skew 25d (+170.57); Funding carry vs market + Long/short account ratio (+144.32); Long/short account ratio + Open interest 1d change (+121.59); Halving cycle sin + Long/short account ratio (+103.80); Moon phase cos (placebo) + News tone shift (24h vs 7d) (+90.72).

Did not work: Fear & Greed 7d change + Funding rate (-530.17); Stablecoin supply 7d change + US dollar 5d change (-208.08); 10y yield 5d change + News tone 24h (-170.83); Long/short account ratio + Wikipedia attention 7d change (-158.29); Funding 7d avg + Long/short account ratio (-131.00); VIX level + Wikipedia attention 7d change (-123.62).

**Placebo check:** moon-phase inputs rank 56 and 64 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Hour sin, Coin news mentions 7d, Autocorrelation 3d, Nasdaq 5d return, Headline volume 24h, US dollar 5d change.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 4400 | 43.77 | -6.44 |
| 11 | 6700 | 123.35 | -31.29 |
| 12 | 2180 | 18.41 | -0.32 |
| 13 | 4140 | 16.13 | 2.44 |
| 14 | 3270 | 31.75 | -1.82 |
| 15 | 9160 | 23.24 | 0.68 |
| 16 | 2770 | 20.30 | -2.32 |
| 17 | 8650 | 16.79 | 1.44 |
| 18 | 5890 | 34.93 | -6.25 |
| 19 | 3540 | 31.04 | -2.71 |
