# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2026-08-27 to 2026-12-05 cut into 2-day blocks: every 3rd block is validation (16 blocks spread across bull, bear and sideways markets), the other 34 are training. **Test 2026-12-05 to 2026-12-19** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -3.07.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.3% | 4.25 | 3.0% |
| Buy & hold, all 6 equal weight | +6.8% | 2.68 | 14.6% |
| Buy & hold, BTC | +4.9% | 1.89 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | HF 5m styles 7 (formula) | formula | 7.16 | 6.83 | 7.49 | 0.84 | 3.3% | +4.9% | 4.13 | 4.9% | 66% | 0.16 | 43% |
| 2 | HF 5m 3 (formula) | formula | 5.58 | 5.49 | 5.68 | 0.71 | 4.7% | +7.0% | 4.81 | 5.8% | 56% | 0.15 | 56% |
| 3 | HF 5m styles 7 (formula) | formula | 4.12 | 4.08 | 4.15 | 0.55 | 3.0% | -3.2% | -4.59 | 4.6% | 62% | -0.18 | 37% |
| 4 | HF 5m styles 7 (formula) | formula | 3.94 | 3.60 | 4.28 | 0.49 | 2.5% | -3.5% | -6.00 | 4.1% | 62% | -0.16 | 33% |
| 5 | HF 5m 3 (formula) | formula | 5.98 | 5.73 | 6.22 | 0.73 | 7.6% | +16.0% | 6.13 | 7.0% | 59% | 0.21 | 97% |
| 6 | HF 5m styles 6 (all) | neural | 5.16 | 6.47 | 3.84 | 0.00 | 7.9% | -18.9% | -11.42 | 20.2% | 62% | -0.02 | 75% |
| 7 | HF 5m styles 7 (formula) | formula | 4.51 | 4.37 | 4.64 | 0.58 | 6.0% | -7.5% | -3.90 | 10.6% | 56% | -0.64 | 71% |
| 8 | HF 5m styles 7 (formula) | formula | 3.76 | 3.29 | 4.23 | 0.45 | 2.8% | -2.1% | -3.22 | 4.3% | 56% | -0.17 | 36% |
| 9 | HF 5m styles 6 (all) | neural | 3.98 | 3.98 | 3.98 | 0.00 | 6.3% | -9.4% | -4.43 | 11.9% | 59% | -0.54 | 87% |
| 10 | HF 5m 3 (formula) | formula | 4.64 | 4.58 | 4.70 | 0.61 | 3.6% | +3.4% | 3.65 | 5.4% | 59% | -0.28 | 32% |
| 11 | HF 5m styles 6 (all) | neural | 5.07 | 6.19 | 3.95 | 0.00 | 10.7% | -15.5% | -5.00 | 20.0% | 66% | -0.37 | 138% |
| 12 | HF 5m styles 7 (formula) | formula | 4.38 | 4.29 | 4.47 | 0.57 | 4.5% | -4.0% | -3.27 | 6.5% | 50% | -0.38 | 47% |
| 13 | HF 5m styles 7 (formula) | formula | 3.73 | 3.56 | 3.90 | 0.48 | 3.3% | -2.8% | -3.70 | 5.1% | 50% | -0.20 | 42% |
| 14 | HF 5m styles 7 (formula) | formula | 3.88 | 3.83 | 3.93 | 0.52 | 5.8% | -2.5% | -1.30 | 9.5% | 62% | -0.51 | 58% |
| 15 | HF 5m styles 7 (formula) | formula | 3.79 | 3.45 | 4.13 | 0.47 | 3.7% | -3.9% | -4.75 | 5.6% | 50% | -0.22 | 45% |

Across all 240 hall-of-fame genomes: median test Sharpe -5.56, 1% positive. Correlation between validation score and test Sharpe: 0.69 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Skewness 7d | 1.00 |
| Stablecoin supply 7d change | 1.00 |
| Kurtosis 7d | 1.00 |
| Long/short account ratio | 1.00 |
| Hour cos | 1.00 |
| Open interest 1d change | 1.00 |
| Correlation to BTC 7d | 1.00 |
| S&P 500 20d return | 1.00 |
| DI+ minus DI- | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |
| Halving cycle sin | 1.00 |
| Coin Wikipedia attention | 1.00 |
| Halving cycle cos | 1.00 |
| Elliott leg vs prior same-dir | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.3% return, Sharpe 4.25, max drawdown 3.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +4.07·[(Coin news tone 7d - Wikipedia attention 7d change)] +17.20·[(Wikipedia crypto attention - Long/short account ratio)] -2.10·[Skewness 7d when News tone shift (24h vs 7d) > 0] -0.74·[Kurtosis 7d] | 7.16 | 66% | +4.9% | 4.13 |
| 2 | -2.13·[min(Elliott phase sin, Volatility regime)] -1.01·[BTC hash rate 14d change × Regression projection 14d->3d] +2.69·[Autocorrelation 3d when BTC on-chain transactions 7d change > 0] +10.27·[(Fear & Greed 7d change - Long/short account ratio)] | 5.58 | 56% | +7.0% | 4.81 |
| 3 | -0.97·[VIX level × Halving cycle sin] +31.26·[(Fear & Greed 7d change - Funding rate)] -0.16·[Ichimoku tenkan-kijun] +0.32·[min(Headline volume 24h, DeFi TVL 7d change)] | 4.12 | 62% | -3.2% | -4.59 |
| 4 | -0.22·[(Kurtosis 7d - Fear & Greed 7d change)] +32.13·[(Fear & Greed 7d change - Funding rate)] +0.15·[max(Ichimoku tenkan-kijun, Volume surprise)] -0.43·[min(10y yield 5d change, BTC implied vol (DVOL))] | 3.94 | 62% | -3.5% | -6.00 |
| 5 | +0.53·[max(News tone shift (24h vs 7d), Nasdaq 5d return)] -0.07·[(News tone 24h - News: Regulation)] -0.42·[max(Fear & Greed level, News: ETF & institutional)] +2.31·[(Fear & Greed 7d change - Long/short account ratio)] | 5.98 | 59% | +16.0% | 6.13 |
| 6 | +0.66·[max(Stablecoin supply 7d change, Halving cycle sin)] +13.35·[(Fear & Greed level - Long/short account ratio)] +1.64·[min(Ichimoku tenkan-kijun, Elliott leg vs prior same-dir)] +0.37·[Fear & Greed level × Long/short account ratio] | 4.51 | 56% | -7.5% | -3.90 |
| 7 | -1.00·[Wikipedia attention 7d change × Halving cycle sin] +32.09·[(Fear & Greed 7d change - Funding rate)] -0.30·[min(Elliott phase cos, Hour cos)] -0.27·[max(Headline volume 24h, Stablecoin supply 7d change)] | 3.76 | 56% | -2.1% | -3.22 |
| 8 | +0.56·[Moon phase sin (placebo) × Funding rate] +1.07·[max(Elliott leg extension, News: Fed & macro)] +0.75·[max(News: ETF & institutional, MACD hist)] +18.83·[News tone 24h] | 4.64 | 59% | +3.4% | 3.65 |
| 9 | +1.06·[Funding carry vs market × Elliott leg extension] +17.73·[(Fear & Greed level - Long/short account ratio)] -2.74·[Regression projection 14d->3d] +0.80·[News: Lawsuits & fraud × Return 4h] | 4.38 | 50% | -4.0% | -3.27 |
| 10 | -0.14·[Halving cycle cos × Autocorrelation 3d] +31.97·[(Fear & Greed 7d change - Funding rate)] +0.10·[Elliott phase cos when Donchian position > 0] +0.78·[max(BTC implied vol (DVOL), DeFi TVL 7d change)] | 3.73 | 50% | -2.8% | -3.70 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -1.4% return, Sharpe -5.65, max drawdown 2.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +6.44·Funding carry -1.96·Momentum rotation +0.95·DCA (buy the dip) +0.49·Hour-of-day seasonality +0.48·RSI reversion | HF 5m styles | 6.46 | 62% | -1.2% | -9.68 |
| 2 | +7.52·Funding carry +2.53·Trend-following +1.50·Moving-average trend +1.21·Pairs / relative value +0.88·Mean reversion | HF 5m styles | 4.55 | 66% | -1.3% | -3.13 |
| 3 | +7.20·Funding carry +1.53·Grid +1.21·Trend-following +0.58·Mean reversion +0.49·Moving-average trend | HF 5m styles | 3.95 | 66% | -1.8% | -4.41 |
| 4 | +6.59·Funding carry +2.16·Trend-following +1.52·Moving-average trend +0.87·Mean reversion -0.67·Pairs / relative value | HF 5m styles | 5.42 | 66% | -0.7% | -4.34 |
| 5 | +6.71·Funding carry +1.87·Trend-following +1.74·Grid +1.05·Cascade fade +1.04·Moving-average trend | HF 5m styles | 4.12 | 59% | -2.3% | -5.86 |
| 6 | +8.37·Funding carry +1.66·Trend-following +1.49·Grid +1.42·Cascade fade -1.22·Momentum rotation | HF 5m styles | 4.70 | 69% | -1.5% | -3.99 |
| 7 | +8.10·Funding carry +1.66·Trend-following +1.49·Grid -1.22·Momentum rotation +1.19·Cascade fade | HF 5m styles | 4.38 | 75% | -1.8% | -4.85 |
| 8 | +15.20·Funding carry +4.27·Trend-following +4.01·DCA (buy the dip) +2.77·Moving-average trend +1.71·Cascade fade | HF 5m styles | 4.56 | 62% | -1.3% | -3.73 |
| 9 | +7.55·Funding carry +1.04·Mean reversion +1.00·Grid +0.97·Trend-following +0.72·Pairs / relative value | HF 5m styles | 4.17 | 66% | -2.3% | -5.32 |
| 10 | +6.52·Funding carry +1.73·Cascade fade +0.92·Trend-following -0.69·Momentum rotation +0.63·Mean reversion | HF 5m styles | 3.20 | 53% | -2.4% | -4.91 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +8.8% | +9.5% | +9.6% | +8.3% |
| HF 5m styles (all 5m) | -0.6% | -0.9% | -0.4% | -0.9% |

Species teams on the test window: neural -17.6%; formula +4.3%; style -1.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 21 | +0.22% | 1.16x |
| BTC implied vol (DVOL) | high | 31 | -0.18% | 1.84x |
| Long/short account ratio | low | 12 | +0.17% | 1.39x |
| News: Regulation | high | 17 | -0.14% | 1.03x |
| Long/short account ratio | high | 17 | -0.13% | 1.07x |
| News: Adoption & partnerships | high | 21 | -0.13% | 1.21x |
| News: Hacks & exploits | high | 16 | +0.13% | 1.14x |
| Implied minus realised vol | low | 79 | -0.11% | 1.96x |
| News: Regulation | low | 17 | +0.08% | 0.87x |
| BTC implied vol (DVOL) | low | 8 | +0.05% | 0.69x |
| Hacker News crypto attention | low | 10 | +0.04% | 0.83x |
| News: Fed & macro | low | 11 | -0.04% | 0.62x |
| News: Lawsuits & fraud | high | 19 | -0.04% | 0.98x |
| News: ETF & institutional | low | 15 | +0.03% | 1.21x |
| News: Hacks & exploits | low | 16 | +0.03% | 0.86x |

## Luck filter (every check a genome must pass before it can go live)

360 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 183 |
| val drawdown | big losses in practice | 17 |
| exposure | barely trading | 134 |
| months won | one lucky month carrying the rest | 304 |
| up and down markets | only winning in one market direction | 187 |
| deflated Sharpe | best-of-many-tries luck | 359 |
| enough trades | too few bets to judge | 108 |
| t-stat | returns not clearly above zero | 358 |
| both coin groups | edge on only a few coins | 191 |
| early and late | edge in only one stretch of time | 213 |
| reality check | luck from trying thousands of genomes (White's reality check) | 360 |
| beats null | scores luck alone reaches on scrambled history | 114 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -4.08 (Sharpe 4.96). **The bar for real genomes: val score above -4.08.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | - | - | 5.56 |
| formula | - | - | 7.01 |
| style | - | - | 4.66 |

## What works with what (ledger after 1 batch(es), older votes fade)

Worked best together: Long/short account ratio + Wikipedia crypto attention (+17.47); Coin news tone 7d + Wikipedia attention 7d change (+4.13); News tone shift (24h vs 7d) + Skewness 7d (+2.13); Kurtosis 7d + Return 4h (+0.76); Correlation to BTC 7d + Volume surprise (-0.00); Fear & Greed level + S&P 500 20d return (-0.01).

Did not work: Fear & Greed 7d change + Funding rate (-844.97); Halving cycle cos + News tone 24h (-203.21); Funding 7d avg + Halving cycle cos (-152.21); Fear & Greed 7d change + Funding 7d avg (-120.77); News tone 24h + Stablecoin supply 7d change (-116.33); News tone 24h + Wikipedia crypto attention (-115.29).

**Placebo check:** moon-phase inputs rank 30 and 62 of 93 (attention 0.73 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Daily pivot distance, Volatility regime, Coin news tone 7d, Regression slope 3d, Return 1d, Ichimoku tenkan-kijun.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 4580 | 64.00 | -21.38 |
| 1 | 4590 | 76.30 | -23.94 |
| 2 | 2970 | -2.90 | -3.00 |
| 3 | 7070 | 15.88 | -0.68 |
| 4 | 4730 | -2.90 | -3.00 |
| 5 | 1880 | 11.04 | -1.74 |
| 6 | 1440 | 6.23 | -1.32 |
| 7 | 6150 | 31.42 | 1.02 |
| 8 | 1520 | 21.69 | -4.52 |
| 9 | 1270 | 32.42 | -2.46 |
