# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-28 to 2026-12-08 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-08 to 2026-12-22** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.07.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.4% | -4.32 | 0.6% |
| Buy & hold, all 6 equal weight | -1.1% | -0.18 | 14.6% |
| Buy & hold, BTC | -4.4% | -1.56 | 16.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.80 | 2.48 | 3.11 | 0.11 | 1.6% | -1.9% | -4.29 | 3.0% | 2% | -0.01 | 27% |
| 2 | past best | formula | 2.28 | 3.58 | 0.98 | 0.30 | 0.6% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 3 | HF 5m 3 (formula) | formula | 1.76 | 1.28 | 2.24 | 0.03 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | HF 5m 3 (formula) | formula | 1.38 | 1.31 | 1.44 | 0.03 | 0.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | HF 5m styles 5 (style) | style | 2.22 | 4.44 | 0.00 | 0.56 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | past best | style | 1.28 | 1.53 | 1.03 | 0.06 | 0.0% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 7 | HF 5m 3 (formula) | formula | 1.27 | 1.76 | 0.77 | 0.05 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | HF 5m 3 (formula) | formula | 1.89 | 3.77 | 0.00 | 0.34 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 9 | HF 5m 3 (formula) | formula | 1.72 | 0.00 | 3.43 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 10 | HF 5m 3 (formula) | formula | 0.89 | 0.91 | 0.88 | 0.02 | 0.1% | +0.0% | 2.37 | 0.0% | 2% | 0.00 | 0% |
| 11 | HF 5m 3 (formula) | formula | 1.29 | 0.12 | 2.46 | 0.01 | 0.5% | -0.0% | -0.08 | 1.0% | 2% | -0.06 | 11% |
| 12 | HF 5m styles 7 (formula) | formula | 1.33 | 0.00 | 2.67 | 0.00 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 13 | HF 5m 3 (formula) | formula | 1.01 | 0.00 | 2.03 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 14 | HF 5m 3 (formula) | formula | 1.01 | 2.01 | 0.00 | 0.06 | 0.0% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 15 | HF 5m 3 (formula) | formula | 1.25 | 0.00 | 2.49 | 0.00 | 0.0% | -0.3% | -6.02 | 0.5% | 1% | -0.01 | 2% |

Across all 300 hall-of-fame genomes: median test Sharpe 6.22, 82% positive. Correlation between validation score and test Sharpe: 0.59 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| BTC 1d move | 1.00 |
| Hour cos | 1.00 |
| MACD hist | 1.00 |
| DI+ minus DI- | 1.00 |
| Elliott leg extension | 1.00 |
| Skewness 7d | 1.00 |
| Kurtosis 7d | 1.00 |
| Market dispersion | 1.00 |
| Fear & Greed level | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 20d return | 1.00 |
| Funding 7d avg | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| Hacker News crypto attention | 1.00 |
| BTC on-chain transactions 7d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.4% return, Sharpe -4.32, max drawdown 0.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.87·[max(Fear & Greed level, Weekday cos)] -0.36·[Open interest 1d change] -0.54·[Spot ETF net flows 5d × Elliott leg vs prior same-dir] -0.22·[Wikipedia attention 7d change] | 2.80 | 2% | -1.9% | -4.29 |
| 2 | -5.59·[max(Volatility regime, Ichimoku tenkan-kijun)] -1.85·[Return 1h] +1.94·[max(Relative strength 7d, Volatility regime)] -12.30·[(BTC 1d move - Regression slope 14d)] | 2.28 | 2% | +0.0% | 0.00 |
| 3 | -1.02·[(Return 12h - Return 7d)] +15.38·[BTC implied vol (DVOL)] -0.33·[Elliott leg extension] +0.95·[Volatility of volatility when News: Adoption & partnerships > 0] | 1.76 | 2% | +0.0% | 0.00 |
| 4 | +1.72·[max(DeFi TVL 7d change, Headline volume 24h)] +1.59·[max(BTC buying pressure 4h, Correlation to BTC 7d)] -1.42·[min(Hacker News crypto attention, News: Regulation)] -3.48·[Cascade shock (decaying)] | 1.38 | 2% | +0.0% | 0.00 |
| 5 | +3.00·[Coin news tone 7d when News: Lawsuits & fraud > 0] +1.41·[max(S&P 500 20d return, Fear & Greed level)] +0.40·[US dollar 5d change × Long/short account ratio] | 1.27 | 2% | +0.0% | 0.00 |
| 6 | -0.18·[BTC 1d move] +17.01·[(Spot ETF net flows 5d - Funding carry vs market)] +2.82·[min(Stablecoin supply 7d change, Coin Wikipedia attention)] -1.13·[max(Funding 7d avg, ADX trend strength)] | 1.89 | 1% | +0.0% | 0.00 |
| 7 | -1.03·[Regression projection 14d->3d × DI+ minus DI-] +3.68·[(Open interest 1d change - Coinbase premium shift)] +0.29·[max(Hour cos, Relative strength 1d)] -2.96·[max(Donchian position, Stablecoin supply 7d change)] | 1.72 | 1% | +0.0% | 0.00 |
| 8 | -0.62·[10y yield 5d change] +10.76·[BTC implied vol (DVOL) when Moon phase cos (placebo) > 0] -0.54·[News: Hacks & exploits] -1.63·[Halving cycle sin when Regression slope 14d > 0] | 0.89 | 2% | +0.0% | 2.37 |
| 9 | +0.69·[DeFi TVL 7d change × Volatility of volatility] -0.80·[S&P 500 20d return × Spot ETF net flows 5d] -0.99·[XS rank 30d return when Long/short account ratio > 0] +0.53·[Spot ETF net flows 5d when News: ETF & institutional > 0] | 1.29 | 2% | -0.0% | -0.08 |
| 10 | +1.89·[S&P 500 20d return × VIX level] +1.61·[Funding rate × News: Regulation] +0.98·[News: Adoption & partnerships × Halving cycle cos] -1.15·[Kurtosis 7d] | 1.33 | 1% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +8.91·DCA (buy the dip) +6.86·Short-term reversal +6.66·Pairs / relative value +5.84·BTC lead-lag +2.83·Mean reversion | HF 5m styles | 2.22 | 2% | +0.0% | 0.00 |
| 2 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout | Past best | 1.28 | 2% | +0.0% | 0.00 |
| 3 | +21.96·DCA (buy the dip) +11.97·Grid +10.68·Cascade fade -6.54·Breakout -5.73·Momentum rotation | HF 5m styles | 1.51 | 5% | +0.0% | 0.00 |
| 4 | +9.82·DCA (buy the dip) +8.29·Cascade fade -8.11·Momentum rotation +6.86·BTC lead-lag +5.90·Funding carry | HF 5m styles | 0.45 | 1% | +0.0% | 0.00 |
| 5 | +13.09·DCA (buy the dip) +9.40·Funding carry +7.07·Pairs / relative value -6.24·Momentum rotation +4.91·BTC lead-lag | HF 5m styles | 0.51 | 1% | +0.0% | 0.00 |
| 6 | +10.57·Funding carry +8.66·Trend-following -1.94·DCA (buy the dip) -1.76·Momentum rotation +1.67·Mean reversion | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +11.03·Funding carry +8.69·Trend-following -3.73·Momentum rotation -2.49·Pairs / relative value +2.10·DCA (buy the dip) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +11.83·Funding carry +6.71·Trend-following +3.65·Cascade fade -3.08·Pairs / relative value -2.33·DCA (buy the dip) | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +11.32·Funding carry +6.91·Trend-following +3.52·Short-term reversal -2.80·Momentum rotation -2.49·Pairs / relative value | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +10.90·Trend-following +9.50·Funding carry +4.52·Cascade fade -3.40·DCA (buy the dip) -1.57·Momentum rotation | HF 5m styles | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +19.7%; formula -0.4%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 31 | -0.20% | 0.79x |
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.21x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.91x |
| News: Lawsuits & fraud | low | 26 | +0.09% | 1.01x |
| Implied minus realised vol | low | 258 | -0.08% | 2.01x |
| News: Hacks & exploits | high | 63 | +0.07% | 1.20x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Adoption & partnerships | low | 46 | -0.06% | 0.94x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.77x |
| News: Regulation | low | 61 | +0.04% | 0.98x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 190 |
| val drawdown | big losses in practice | 300 |
| exposure | barely trading | 191 |
| months won | one lucky month carrying the rest | 494 |
| up and down markets | only winning in one market direction | 206 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 170 |
| t-stat | returns not clearly above zero | 433 |
| both coin groups | edge on only a few coins | 213 |
| early and late | edge in only one stretch of time | 482 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 140 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -10.64 (Sharpe -1.12). **The bar for real genomes: val score above -10.64.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | -19.45 | 26.99 | 4.17 |
| formula | 6.93 | 13.20 | 3.99 |
| style | 17.08 | 0.00 | 0.72 |

## What works with what (ledger after 40 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+132.25); Fear & Greed 7d change + Long/short account ratio (+56.43); Long/short account ratio + Stablecoin supply 7d change (+28.81); Long/short account ratio + News: Adoption & partnerships (+26.45); DeFi TVL 7d change + Long/short account ratio (+20.71); BTC implied vol (DVOL) + Stablecoin supply 7d change (+13.72).

Did not work: Hour sin + Ichimoku tenkan-kijun (-529.59); BTC 1d move + Return 1d (-122.34); Hour sin + Return 1d (-100.27); Spot ETF net flows 5d + VIX level (-99.32); Hour cos + Return 1d (-97.86); Funding carry vs market + Spot ETF net flows 5d (-93.32).

**Placebo check:** moon-phase inputs rank 66 and 72 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, Regression slope 3d, Coin news mentions 7d, Relative strength 1d, News: Fed & macro, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1560 | 56.81 | -10.42 |
| 1 | 2030 | 42.02 | -23.65 |
| 2 | 1480 | 0.74 | -9.11 |
| 3 | 5310 | 6.88 | -2.00 |
| 4 | 2360 | 35.21 | -9.94 |
| 5 | 2740 | 2.13 | -2.18 |
| 6 | 1390 | 31.99 | -9.42 |
| 7 | 4730 | 8.05 | -2.52 |
| 8 | 1310 | 5.65 | -11.30 |
| 9 | 1620 | 31.41 | -9.39 |
