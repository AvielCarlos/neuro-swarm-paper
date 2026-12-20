# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -4.55.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -1.0% | -3.38 | 2.4% |
| Buy & hold, all 6 equal weight | +7.0% | 3.09 | 14.6% |
| Buy & hold, BTC | +6.3% | 2.65 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | style | 6.57 | 6.42 | 6.72 | 0.47 | 0.9% | -1.8% | -5.77 | 2.6% | 88% | -0.07 | 22% |
| 2 | past best | style | 5.29 | 4.90 | 5.69 | 0.30 | 1.0% | -0.8% | -3.71 | 1.2% | 100% | -0.03 | 18% |
| 3 | past best | style | 6.48 | 6.54 | 6.41 | 0.49 | 1.4% | -1.0% | -4.14 | 1.5% | 78% | -0.06 | 20% |
| 4 | past best | formula | 6.69 | 6.27 | 7.10 | 0.89 | 2.0% | +0.3% | 0.49 | 5.4% | 69% | -0.03 | 35% |
| 5 | past best | style | 6.47 | 6.67 | 6.27 | 0.50 | 1.8% | -1.9% | -5.66 | 2.4% | 81% | -0.08 | 27% |
| 6 | past best | formula | 6.53 | 7.06 | 6.00 | 0.93 | 0.2% | +0.0% | 0.00 | 0.0% | 9% | 0.00 | 0% |
| 7 | past best | style | 6.28 | 6.59 | 5.98 | 0.49 | 1.7% | -2.1% | -5.36 | 2.7% | 78% | -0.10 | 25% |
| 8 | past best | style | 6.27 | 5.68 | 6.86 | 0.39 | 1.8% | -1.8% | -4.23 | 3.2% | 81% | -0.11 | 32% |
| 9 | past best | style | 5.88 | 5.68 | 6.08 | 0.39 | 1.6% | -1.6% | -4.96 | 2.2% | 75% | -0.08 | 24% |
| 10 | past best | style | 6.14 | 6.15 | 6.14 | 0.44 | 1.6% | -1.4% | -4.30 | 2.4% | 78% | -0.10 | 24% |
| 11 | past best | style | 5.29 | 5.33 | 5.25 | 0.35 | 1.6% | -3.3% | -8.94 | 3.8% | 81% | -0.11 | 24% |
| 12 | past best | style | 6.27 | 6.48 | 6.07 | 0.48 | 1.3% | -1.6% | -5.44 | 2.0% | 81% | -0.06 | 22% |
| 13 | past best | style | 5.92 | 5.33 | 6.51 | 0.35 | 1.6% | -1.7% | -5.32 | 2.5% | 75% | -0.07 | 26% |
| 14 | past best | style | 6.16 | 6.00 | 6.31 | 0.42 | 1.4% | -1.7% | -5.51 | 2.1% | 78% | -0.08 | 23% |
| 15 | past best | style | 5.65 | 5.93 | 5.37 | 0.41 | 1.4% | -2.3% | -6.39 | 2.9% | 84% | -0.09 | 24% |

Across all 300 hall-of-fame genomes: median test Sharpe -1.63, 17% positive. Correlation between validation score and test Sharpe: 0.93 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| Regression projection 3d->1d | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Fear & Greed level | 1.00 |
| Funding carry vs market | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Regression slope 14d | 1.00 |
| Hacker News crypto attention | 1.00 |
| Distance from 7d mean | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| Regression projection 14d->3d | 1.00 |
| BTC hash rate 14d change | 1.00 |
| S&P 500 20d return | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +1.3% return, Sharpe 2.18, max drawdown 2.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.73·[RSI × Correlation to BTC 7d] +0.22·[Hacker News crypto attention × Options skew 25d] +29.42·[Moon phase cos (placebo) × News tone shift (24h vs 7d)] +0.33·[min(Regression projection 3d->1d, News: Lawsuits & fraud)] | 6.69 | 69% | +0.3% | 0.49 |
| 2 | -6.27·[(Elliott leg vs prior same-dir - VIX 5d change)] -0.46·[min(Wikipedia attention 7d change, Donchian position)] +1.95·[Weekday cos when Daily pivot distance > 0] +0.46·[max(Autocorrelation 3d, Nasdaq 5d return)] | 6.53 | 9% | +0.0% | 0.00 |
| 3 | +0.12·[max(US dollar 5d change, Bollinger %B)] +2.01·[(Wikipedia crypto attention - Long/short account ratio)] -1.19·[max(Moon phase sin (placebo), Coin news tone 7d)] -0.63·[News: ETF & institutional] | 5.39 | 72% | +8.6% | 5.11 |
| 4 | +0.28·[VIX 5d change] +5.90·[Halving cycle sin when Funding 7d avg > 0] -0.49·[min(Skewness 7d, ADX trend strength)] +0.30·[VIX 5d change] | 5.41 | 69% | -6.3% | -5.50 |
| 5 | +4.88·[(Wikipedia crypto attention - Long/short account ratio)] +0.32·[max(Stablecoin supply 7d change, Funding rate)] -0.38·[max(Nasdaq 5d return, DeFi TVL 7d change)] | 5.15 | 69% | +4.0% | 4.67 |
| 6 | -1.76·[max(Volatility regime, OBV trend)] +0.17·[max(Bollinger %B, ADX trend strength)] +28.05·[(DeFi TVL 7d change - Long/short account ratio)] +0.36·[Return 7d when News tone 24h > 0] | 4.33 | 69% | +14.1% | 12.11 |
| 7 | +0.22·[Elliott leg extension when Volume surprise > 0] +19.79·[(Fear & Greed 7d change - Long/short account ratio)] -0.13·[10y yield 5d change when BTC on-chain transactions 7d change > 0] -0.64·[Weekday cos × XS rank 1d return] | 4.36 | 69% | +6.9% | 4.58 |
| 8 | +1.10·[DeFi TVL 7d change] +13.51·[(Wikipedia crypto attention - Long/short account ratio)] -0.56·[min(Regression projection 14d->3d, Funding 7d avg)] -1.00·[max(VIX level, Open interest 1d change)] | 5.23 | 75% | +6.1% | 5.12 |
| 9 | +4.44·[(Wikipedia crypto attention - Long/short account ratio)] +0.96·[max(Correlation to BTC 7d, Elliott phase sin)] -0.27·[News tone 24h × BTC on-chain transactions 7d change] +1.11·[Regression slope 3d when Hour sin > 0] | 5.29 | 69% | +3.8% | 4.42 |
| 10 | -5.56·[(Elliott leg extension - VIX 5d change)] -1.54·[Correlation to BTC 7d] -1.36·[S&P 500 5d return] -0.14·[Lag gap vs BTC 4h when Trend 30d (vol-scaled) > 0] | 5.36 | 6% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.5% return, Sharpe -5.42, max drawdown 1.9%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +16.07·Funding carry -4.02·Moving-average trend +2.63·Cascade fade -2.62·Momentum rotation -2.54·Trend-following | Past best | 6.57 | 88% | -1.8% | -5.77 |
| 2 | +8.64·Funding carry +2.18·Cascade fade -2.05·Moving-average trend +1.43·Pairs / relative value +1.35·Mean reversion | Past best | 5.29 | 100% | -0.8% | -3.71 |
| 3 | +7.50·Funding carry -1.97·Pairs / relative value +1.31·DCA (buy the dip) -1.05·Momentum rotation +0.77·Mean reversion | Past best | 6.48 | 78% | -1.0% | -4.14 |
| 4 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 6.47 | 81% | -1.9% | -5.66 |
| 5 | +20.82·Funding carry +5.60·Cascade fade -4.81·Moving-average trend -3.33·Mean reversion -2.07·Pairs / relative value | Past best | 6.28 | 78% | -2.1% | -5.36 |
| 6 | +9.36·Funding carry +2.05·Cascade fade -1.89·Moving-average trend -0.96·Grid -0.62·DCA (buy the dip) | Past best | 6.27 | 81% | -1.8% | -4.23 |
| 7 | +8.50·Funding carry -1.74·Moving-average trend -1.06·BTC lead-lag +0.91·DCA (buy the dip) +0.78·Cascade fade | Past best | 5.88 | 75% | -1.6% | -4.96 |
| 8 | +8.85·Funding carry +1.82·Cascade fade -1.59·DCA (buy the dip) -1.43·Moving-average trend -1.16·Trend-following | Past best | 6.14 | 78% | -1.4% | -4.30 |
| 9 | +8.96·Funding carry -2.55·Moving-average trend +1.57·Cascade fade -1.08·DCA (buy the dip) -1.06·Momentum rotation | Past best | 5.29 | 81% | -3.3% | -8.94 |
| 10 | +6.07·Funding carry -1.30·Moving-average trend +1.08·Cascade fade +1.01·Breakout +0.76·DCA (buy the dip) | Past best | 6.27 | 81% | -1.6% | -5.44 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +5.2% | +5.3% | +5.3% | +3.5% |
| HF 5m styles (all 5m) | +9.1% | +9.6% | +10.3% | +7.9% |

Species teams on the test window: neural -7.4%; formula +1.3%; style -1.5%.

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
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.67x |
| Hacker News crypto attention | high | 10 | +0.05% | 0.93x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 79 |
| val drawdown | big losses in practice | 0 |
| exposure | barely trading | 74 |
| months won | one lucky month carrying the rest | 125 |
| up and down markets | only winning in one market direction | 80 |
| deflated Sharpe | best-of-many-tries luck | 486 |
| enough trades | too few bets to judge | 43 |
| t-stat | returns not clearly above zero | 470 |
| both coin groups | edge on only a few coins | 83 |
| early and late | edge in only one stretch of time | 92 |
| reality check | luck from trying thousands of genomes (White's reality check) | 498 |
| beats null | scores luck alone reaches on scrambled history | 265 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -1.81 (Sharpe 4.06). **The bar for real genomes: val score above -1.81.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 4.09 |
| formula | - | - | 8.01 |
| style | - | - | 6.77 |

## What works with what (ledger after 15 batch(es), older votes fade)

Worked best together: Long/short account ratio + Stablecoin supply 7d change (+652.37); Long/short account ratio + Options skew 25d (+146.87); Moon phase cos (placebo) + News tone shift (24h vs 7d) (+114.47); Long/short account ratio + Open interest 1d change (+99.96); Halving cycle sin + Long/short account ratio (+78.53); Funding carry vs market + Long/short account ratio (+65.90).

Did not work: Fear & Greed 7d change + Funding rate (-450.65); Fear & Greed level + Long/short account ratio (-209.05); Stablecoin supply 7d change + US dollar 5d change (-176.87); Long/short account ratio + S&P 500 20d return (-162.54); 10y yield 5d change + News tone 24h (-145.20); Long/short account ratio + VIX 5d change (-137.36).

**Placebo check:** moon-phase inputs rank 45 and 50 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Autocorrelation 3d, Coin news mentions 7d, Elliott phase cos, Headline volume 24h, US dollar 5d change, Nasdaq 5d return.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 5590 | 84.09 | -14.52 |
| 1 | 7170 | 141.78 | -41.76 |
| 2 | 2960 | 34.33 | -0.43 |
| 3 | 8040 | 17.26 | 0.27 |
| 4 | 4910 | 33.48 | -3.51 |
| 5 | 4850 | 17.38 | -2.42 |
| 6 | 2630 | 46.95 | -3.48 |
| 7 | 8710 | 17.87 | -0.27 |
| 8 | 3540 | 30.13 | -2.87 |
| 9 | 3300 | 35.07 | -3.27 |
