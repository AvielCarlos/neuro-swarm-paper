# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-11-30 to 2026-12-10 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-10 to 2026-12-24** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.10.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +0.0% | 2.66 | 0.0% |
| Buy & hold, all 6 equal weight | +2.7% | 1.47 | 11.3% |
| Buy & hold, BTC | +0.2% | 0.40 | 12.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.04 | 1.57 | 2.51 | 0.06 | 0.0% | +0.0% | 2.66 | 0.0% | 2% | 0.00 | 0% |
| 2 | past best | formula | 1.59 | 1.83 | 1.35 | 0.05 | 0.7% | +0.0% | 0.00 | 0.0% | 3% | 0.00 | 0% |
| 3 | past best | formula | 0.72 | 0.90 | 0.55 | 0.02 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 4 | past best | formula | 1.50 | 3.00 | 0.00 | 0.19 | 0.1% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 5 | past best | formula | 1.05 | 0.00 | 2.11 | 0.00 | 0.3% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 6 | past best | formula | 0.79 | 0.00 | 1.59 | 0.00 | 0.2% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 7 | past best | style | 0.52 | 0.94 | 0.09 | 0.03 | 0.1% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 8 | past best | formula | 0.27 | 0.00 | 0.55 | 0.00 | 0.5% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 9 | past best | formula | 1.81 | 3.85 | -0.23 | 0.36 | 1.2% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 10 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 15m 12 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 300 hall-of-fame genomes: median test Sharpe 0.00, 16% positive. Correlation between validation score and test Sharpe: -0.29 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Hour sin | 0.00 |
| BTC on-chain transactions 7d change | 0.00 |
| Return 4h | 0.00 |
| Regression projection 3d->1d | 0.00 |
| Coinbase premium vs market | 0.00 |
| Bollinger %B | 0.00 |
| Same-hour seasonality 60d | 0.00 |
| Spot ETF net flows 5d | 0.00 |
| Binance volume surprise | 0.00 |
| Skewness 7d | 0.00 |
| Funding 7d avg | 0.00 |
| BTC hash rate 14d change | 0.00 |
| Elliott leg extension | 0.00 |
| Donchian position | 0.00 |
| Daily pivot distance | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +0.0% return, Sharpe 2.66, max drawdown 0.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.62·[10y yield 5d change] +10.76·[BTC implied vol (DVOL) when Moon phase cos (placebo) > 0] -0.54·[News: Hacks & exploits] -1.63·[Halving cycle sin when Regression slope 14d > 0] (every bar) | 2.04 | 2% | +0.0% | 2.66 |
| 2 | -2.31·[News: Adoption & partnerships × Relative strength 7d] +3.72·[max(Hacker News crypto attention, Permutation entropy 2d)] -1.34·[min(Kaufman efficiency, Stablecoin supply 7d change)] +2.54·[max(Ichimoku cloud distance, S&P 500 5d return)] (every 1d) | 1.59 | 3% | +0.0% | 0.00 |
| 3 | -0.95·[(Halving cycle sin - Volatility of volatility)] +5.35·[Headline volume 24h when Halving cycle sin > 0] -1.93·[(Binance volume surprise - Funding carry vs market)] +3.76·[News tone 24h] (every 1d) | 0.72 | 2% | +0.0% | 0.00 |
| 4 | +0.94·[Wikipedia crypto attention × MACD hist] +0.97·[(Bollinger %B - Hacker News crypto attention)] +4.59·[Autocorrelation 3d × Funding rate] +3.22·[News tone 24h when Distance from 7d mean > 0] (every 1d) | 1.50 | 1% | +0.0% | 0.00 |
| 5 | -1.67·[(Volatility regime - MACD hist)] -0.71·[Return 12h × Halving cycle sin] +1.95·[max(Ichimoku cloud distance, Margin longs vs shorts 7d change)] +4.05·[min(Fear & Greed level, Skewness 7d)] (every 1d) | 1.05 | 1% | +0.0% | 0.00 |
| 6 | -1.47·[(Up vs down volatility 24h - Ichimoku tenkan-kijun)] -2.85·[News: Regulation when MACD hist > 0] -4.93·[min(Market dispersion, XS rank 30d return)] +0.91·[(MACD hist - Moon phase sin (placebo))] (every 1d) | 0.79 | 1% | +0.0% | 0.00 |
| 7 | -2.90·[min(Coin news tone 7d, Relative strength 7d)] +3.44·[News: ETF & institutional] -4.92·[VIX 5d change] +2.48·[Relative strength 7d when Hacker News crypto attention > 0] (every 1d) | 0.27 | 1% | +0.0% | 0.00 |
| 8 | +7.00·[Cascade shock (decaying)] -1.17·[(Funding carry vs market - BTC 1h move)] +1.70·[min(RSI, VIX 5d change)] +5.16·[(Open interest 1d change - News: ETF & institutional)] (every 1d) | 1.81 | 2% | +0.0% | 0.00 |
| 9 | -0.33·[max(Relative strength 1d, Permutation entropy 2d)] +0.49·[max(Regression slope 14d, XS rank 1d return)] -1.68·[min(Open interest 1d change, Hour cos)] +18.22·[min(Hour cos, Elliott leg extension)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +6.80·[Donchian position × Volatility of volatility] -3.96·[Daily pivot distance] -1.27·[max(Relative strength 7d, DeFi TVL 7d change)] +5.44·[Hour sin] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +3.52·Funding carry -2.81·Trend-following +2.49·Cascade fade +1.20·Pairs / relative value +1.00·Breakout (every bar) | Past best | 0.52 | 2% | +0.0% | 0.00 |
| 2 | +6.91·Trend-following -3.64·Moving-average trend -2.87·Grid +1.42·DCA (buy the dip) -1.34·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +6.91·Trend-following -4.25·Moving-average trend -2.84·Grid +1.61·DCA (buy the dip) -1.23·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +21.04·Trend-following -11.73·Moving-average trend +4.72·Grid +4.59·Mean reversion +2.47·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +22.81·Trend-following -11.90·Moving-average trend +8.50·Grid +5.57·Funding carry +3.35·Mean reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +23.80·Trend-following -12.30·Moving-average trend +7.60·Grid +6.43·Funding carry +4.98·Momentum rotation (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +23.05·Trend-following -10.96·Moving-average trend +8.41·Grid +6.43·Funding carry +3.86·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +23.05·Trend-following -11.12·Moving-average trend +6.78·Grid +6.43·Funding carry +4.46·Pairs / relative value (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +42.63·Trend-following -13.04·Moving-average trend +7.28·Funding carry +5.45·Cascade fade +2.62·RSI reversion (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +39.86·Trend-following -13.17·Moving-average trend -9.53·Breakout +8.91·Mean reversion +7.16·Funding carry (every bar) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 15m (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 15m formulas (all 15m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula +0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 31 | +0.20% | 1.11x |
| Long/short account ratio | low | 19 | +0.12% | 1.21x |
| News tone shift (24h vs 7d) | high | 16 | +0.10% | 0.90x |
| News: Lawsuits & fraud | low | 25 | +0.09% | 0.97x |
| Implied minus realised vol | high | 33 | -0.09% | 0.90x |
| Implied minus realised vol | low | 259 | -0.08% | 2.01x |
| Long/short account ratio | high | 26 | -0.06% | 0.88x |
| News: Hacks & exploits | high | 64 | +0.06% | 1.21x |
| News: Fed & macro | low | 23 | -0.06% | 0.90x |
| News: ETF & institutional | low | 43 | -0.06% | 1.03x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 0.99x |
| Headline volume 24h | low | 75 | +0.04% | 0.77x |
| News: Regulation | low | 61 | +0.04% | 0.98x |
| News: Fed & macro | high | 71 | +0.04% | 1.21x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

500 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 311 |
| val drawdown | big losses in practice | 66 |
| exposure | barely trading | 302 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 290 |
| months won | one lucky month carrying the rest | 497 |
| up and down markets | only winning in one market direction | 330 |
| deflated Sharpe | best-of-many-tries luck | 500 |
| enough trades | too few bets to judge | 300 |
| t-stat | returns not clearly above zero | 494 |
| both coin groups | edge on only a few coins | 342 |
| early and late | edge in only one stretch of time | 391 |
| reality check | luck from trying thousands of genomes (White's reality check) | 500 |
| beats null | scores luck alone reaches on scrambled history | 491 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 15m formulas reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 8.76 | 0.00 | 3.06 |
| style | 0.00 | 0.00 | 0.97 |

## What works with what (ledger after 46 batch(es), older votes fade)

Worked best together: Fear & Greed level + Long/short account ratio (+36.73); Long/short account ratio + Stablecoin supply 7d change (+10.86); Fear & Greed 7d change + Long/short account ratio (+8.37); Long/short account ratio + News: Adoption & partnerships (+7.58); BTC implied vol (DVOL) + Stablecoin supply 7d change (+5.18); Long/short account ratio + News: Hacks & exploits (+3.65).

Did not work: Hour sin + Ichimoku tenkan-kijun (-199.73); Donchian position + MACD hist (-195.13); Halving cycle sin + Ichimoku tenkan-kijun (-128.17); Ichimoku cloud distance + Volatility regime (-119.72); Donchian position + Regression projection 14d->3d (-118.89); Donchian position + Ichimoku cloud distance (-118.74).

**Placebo check:** moon-phase inputs rank 63 and 82 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Weekday cos, News: Adoption & partnerships, Volatility of volatility, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 10 | 630 | 27.32 | -14.00 |
| 11 | 680 | 31.78 | -11.90 |
| 12 | 590 | -2.89 | -3.00 |
| 13 | 1380 | 11.34 | -4.49 |
| 14 | 940 | -2.90 | -3.00 |
| 15 | 1830 | 7.42 | -3.00 |
| 16 | 530 | -2.90 | -3.00 |
| 17 | 1820 | 11.44 | -5.72 |
| 18 | 530 | -2.90 | -3.00 |
| 19 | 530 | 10.39 | -3.00 |
