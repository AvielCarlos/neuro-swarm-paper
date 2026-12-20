# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-28 to 2026-12-06 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-06 to 2026-12-20** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -4.19.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.1% | -0.36 | 1.5% |
| Buy & hold, all 6 equal weight | +5.2% | 2.40 | 14.6% |
| Buy & hold, BTC | +4.4% | 1.95 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | style | 5.53 | 5.44 | 5.62 | 0.09 | 0.9% | -1.5% | -4.85 | 2.6% | 81% | -0.07 | 23% |
| 2 | past best | formula | 6.17 | 6.01 | 6.33 | 0.64 | 2.2% | +4.3% | 5.29 | 2.4% | 78% | -0.07 | 33% |
| 3 | past best | style | 6.26 | 6.32 | 6.19 | 0.14 | 1.8% | -1.3% | -3.74 | 2.3% | 75% | -0.08 | 27% |
| 4 | past best | style | 4.92 | 4.36 | 5.48 | 0.05 | 1.0% | -0.5% | -2.02 | 1.2% | 97% | -0.04 | 19% |
| 5 | past best | style | 6.00 | 6.33 | 5.67 | 0.14 | 1.6% | -1.6% | -4.19 | 2.6% | 75% | -0.09 | 25% |
| 6 | past best | style | 6.07 | 5.97 | 6.16 | 0.12 | 1.5% | -1.0% | -3.79 | 2.0% | 78% | -0.06 | 21% |
| 7 | past best | style | 5.45 | 5.14 | 5.76 | 0.07 | 1.3% | -1.7% | -5.43 | 2.5% | 88% | -0.08 | 21% |
| 8 | past best | style | 5.49 | 5.33 | 5.65 | 0.08 | 1.7% | -1.4% | -4.23 | 2.3% | 75% | -0.08 | 24% |
| 9 | past best | style | 6.00 | 6.03 | 5.97 | 0.12 | 1.3% | -1.0% | -3.24 | 2.0% | 78% | -0.07 | 22% |
| 10 | past best | style | 5.92 | 5.97 | 5.88 | 0.12 | 1.4% | -1.1% | -3.23 | 2.0% | 75% | -0.11 | 21% |
| 11 | past best | style | 5.67 | 5.01 | 6.33 | 0.07 | 1.8% | -1.1% | -2.46 | 3.1% | 75% | -0.14 | 29% |
| 12 | past best | formula | 5.84 | 5.43 | 6.25 | 0.57 | 2.8% | +5.3% | 4.47 | 4.8% | 75% | 0.10 | 49% |
| 13 | past best | style | 5.74 | 5.88 | 5.60 | 0.11 | 1.4% | -1.9% | -6.03 | 2.8% | 72% | -0.07 | 23% |
| 14 | HF 5m 3 (formula) | formula | 5.83 | 5.66 | 5.99 | 0.60 | 2.6% | +3.3% | 4.14 | 3.2% | 72% | 0.14 | 30% |
| 15 | past best | style | 4.95 | 5.13 | 4.77 | 0.07 | 1.6% | -2.9% | -7.52 | 3.8% | 72% | -0.11 | 24% |

Across all 299 hall-of-fame genomes: median test Sharpe -1.84, 14% positive. Correlation between validation score and test Sharpe: 0.31 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Fear & Greed level | 1.00 |
| Funding 7d avg | 1.00 |
| Funding carry vs market | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Regression projection 3d->1d | 1.00 |
| News tone 24h | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC hash rate 14d change | 1.00 |
| Distance from 7d mean | 1.00 |
| BTC 1d move | 1.00 |
| Hour cos | 1.00 |
| Donchian position | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.6% return, Sharpe 4.89, max drawdown 3.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.74·[Weekday sin] +29.01·[(Open interest 1d change - Long/short account ratio)] -3.08·[min(News: Adoption & partnerships, Nasdaq 5d return)] -0.90·[(Fear & Greed level - DeFi TVL 7d change)] | 6.17 | 78% | +4.3% | 5.29 |
| 2 | +1.10·[DeFi TVL 7d change] +13.51·[(Wikipedia crypto attention - Long/short account ratio)] -0.56·[min(Regression projection 14d->3d, Funding 7d avg)] -1.00·[max(VIX level, Open interest 1d change)] | 5.84 | 75% | +5.3% | 4.47 |
| 3 | +4.88·[(Wikipedia crypto attention - Long/short account ratio)] +0.32·[max(Stablecoin supply 7d change, Funding rate)] -0.38·[max(Nasdaq 5d return, DeFi TVL 7d change)] | 5.83 | 72% | +3.3% | 4.14 |
| 4 | +4.44·[(Wikipedia crypto attention - Long/short account ratio)] +0.96·[max(Correlation to BTC 7d, Elliott phase sin)] -0.27·[News tone 24h × BTC on-chain transactions 7d change] +1.11·[Regression slope 3d when Hour sin > 0] | 5.79 | 69% | +3.0% | 4.24 |
| 5 | +1.67·[Funding carry vs market × RSI] +1.04·[Fear & Greed level] +34.43·[(Options skew 25d - Long/short account ratio)] +1.28·[VIX level × Funding rate] | 5.23 | 69% | +7.0% | 4.68 |
| 6 | +0.12·[max(US dollar 5d change, Bollinger %B)] +2.01·[(Wikipedia crypto attention - Long/short account ratio)] -1.19·[max(Moon phase sin (placebo), Coin news tone 7d)] -0.63·[News: ETF & institutional] | 5.80 | 75% | +7.0% | 4.17 |
| 7 | -4.33·[Long/short account ratio] -0.50·[Correlation to BTC 7d × Halving cycle sin] +0.34·[min(Halving cycle sin, Nasdaq 5d return)] | 4.85 | 69% | +11.6% | 4.18 |
| 8 | +6.88·[(Wikipedia crypto attention - Long/short account ratio)] +0.22·[VIX 5d change when Weekday sin > 0] -1.09·[BTC hash rate 14d change when Cascade shock (decaying) > 0] -0.36·[Elliott phase sin × Return 4h] | 5.40 | 72% | +4.1% | 3.88 |
| 9 | -5.56·[(Elliott leg extension - VIX 5d change)] -1.54·[Correlation to BTC 7d] -1.36·[S&P 500 5d return] -0.14·[Lag gap vs BTC 4h when Trend 30d (vol-scaled) > 0] | 6.21 | 6% | +0.0% | 0.00 |
| 10 | +2.25·[min(Funding 7d avg, BTC hash rate 14d change)] +1.54·[min(Weekday cos, Kurtosis 7d)] +7.40·[Long/short account ratio × Halving cycle cos] -1.33·[(Fibonacci level gap - BTC on-chain transactions 7d change)] | 4.62 | 69% | +4.0% | 6.39 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.2% return, Sharpe -4.01, max drawdown 2.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +16.07·Funding carry -4.02·Moving-average trend +2.63·Cascade fade -2.62·Momentum rotation -2.54·Trend-following | Past best | 5.53 | 81% | -1.5% | -4.85 |
| 2 | +11.40·Funding carry -1.32·Moving-average trend -1.29·RSI reversion -1.29·DCA (buy the dip) +1.22·Cascade fade | Past best | 6.26 | 75% | -1.3% | -3.74 |
| 3 | +8.64·Funding carry +2.18·Cascade fade -2.05·Moving-average trend +1.43·Pairs / relative value +1.35·Mean reversion | Past best | 4.92 | 97% | -0.5% | -2.02 |
| 4 | +20.82·Funding carry +5.60·Cascade fade -4.81·Moving-average trend -3.33·Mean reversion -2.07·Pairs / relative value | Past best | 6.00 | 75% | -1.6% | -4.19 |
| 5 | +11.62·Funding carry +2.80·Pairs / relative value +2.13·Mean reversion -1.96·Moving-average trend +1.63·Cascade fade | Past best | 6.07 | 78% | -1.0% | -3.79 |
| 6 | +9.63·Funding carry +2.33·Pairs / relative value -2.25·Moving-average trend +1.68·Cascade fade -1.25·BTC lead-lag | Past best | 5.45 | 88% | -1.7% | -5.43 |
| 7 | +8.50·Funding carry -1.74·Moving-average trend -1.06·BTC lead-lag +0.91·DCA (buy the dip) +0.78·Cascade fade | Past best | 5.49 | 75% | -1.4% | -4.23 |
| 8 | +6.07·Funding carry -1.30·Moving-average trend +1.08·Cascade fade +1.01·Breakout +0.76·DCA (buy the dip) | Past best | 6.00 | 78% | -1.0% | -3.24 |
| 9 | +10.10·Funding carry -1.91·DCA (buy the dip) -1.87·Moving-average trend -1.21·BTC lead-lag +1.15·Momentum rotation | Past best | 5.92 | 75% | -1.1% | -3.23 |
| 10 | +9.36·Funding carry +2.05·Cascade fade -1.89·Moving-average trend -0.96·Grid -0.62·DCA (buy the dip) | Past best | 5.67 | 75% | -1.1% | -2.46 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +3.5% | +3.5% | +4.0% | +3.8% |
| HF 5m styles (all 5m) | -5.7% | -7.7% | -10.6% | -9.5% |

Species teams on the test window: neural -6.3%; formula +4.6%; style -1.2%.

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
| Hacker News crypto attention | low | 10 | +0.04% | 0.81x |
| News: Fed & macro | low | 11 | -0.04% | 0.61x |
| Hacker News crypto attention | high | 10 | +0.04% | 0.92x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.97x |
| News: ETF & institutional | low | 15 | +0.03% | 1.19x |

## Luck filter (every check a genome must pass before it can go live)

499 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 80 |
| val drawdown | big losses in practice | 38 |
| exposure | barely trading | 123 |
| months won | one lucky month carrying the rest | 180 |
| up and down markets | only winning in one market direction | 81 |
| deflated Sharpe | best-of-many-tries luck | 487 |
| enough trades | too few bets to judge | 58 |
| t-stat | returns not clearly above zero | 392 |
| both coin groups | edge on only a few coins | 131 |
| early and late | edge in only one stretch of time | 134 |
| reality check | luck from trying thousands of genomes (White's reality check) | 497 |
| beats null | scores luck alone reaches on scrambled history | 122 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -2.93 (Sharpe 4.32). **The bar for real genomes: val score above -2.93.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 5.36 |
| formula | - | - | 5.70 |
| style | - | - | 6.20 |

## What works with what (ledger after 13 batch(es), older votes fade)

Worked best together: Long/short account ratio + Stablecoin supply 7d change (+1076.84); Long/short account ratio + Options skew 25d (+172.01); Funding carry vs market + Long/short account ratio (+141.91); Long/short account ratio + Open interest 1d change (+121.81); Halving cycle sin + Long/short account ratio (+67.64); Coin news tone 7d + Long/short account ratio (+65.24).

Did not work: Fear & Greed 7d change + Funding rate (-623.73); Stablecoin supply 7d change + US dollar 5d change (-243.62); 10y yield 5d change + News tone 24h (-200.97); Long/short account ratio + Wikipedia attention 7d change (-185.95); VIX level + Wikipedia attention 7d change (-145.43); DeFi TVL 7d change + Funding 7d avg (-143.79).

**Placebo check:** moon-phase inputs rank 47 and 54 of 93 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Nasdaq 5d return, Relative strength 1d, US dollar 5d change, Headline volume 24h, Coin news mentions 7d, Elliott phase cos.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 2060 | 72.51 | -4.97 |
| 1 | 2660 | 87.70 | -21.27 |
| 2 | 1290 | 24.50 | -0.48 |
| 3 | 4740 | 6.15 | 1.56 |
| 4 | 1260 | 34.25 | -0.14 |
| 5 | 4290 | 19.92 | -8.62 |
| 6 | 2400 | 33.88 | 0.11 |
| 7 | 7510 | 15.13 | -0.03 |
| 8 | 2830 | 27.61 | -3.15 |
| 9 | 2780 | 39.38 | 0.36 |
