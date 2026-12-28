# High-frequency lab leaderboard (5-minute bars, backtest only)

History 2025-12-04 to 2026-12-14 cut into 2-day blocks: every 3rd block is validation (62 blocks spread across bull, bear and sideways markets), the other 125 are training. **Test 2026-12-14 to 2026-12-28** (14 days) was never seen by any island. 6 markets: BTC, ETH, SOL, XRP, DOGE, LINK. Costs 0.07% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 1.88.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.0% | -0.31 | 0.1% |
| Buy & hold, all 6 equal weight | +3.5% | 1.81 | 7.8% |
| Buy & hold, BTC | +4.1% | 1.98 | 9.1% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 1.56 | 1.60 | 1.52 | 0.04 | 1.9% | -0.0% | -0.28 | 0.5% | 4% | -0.00 | 7% |
| 2 | past best | formula | 0.60 | 1.20 | 0.00 | 0.03 | 0.5% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 3 | past best | formula | 0.67 | 1.35 | 0.00 | 0.03 | 0.7% | +0.0% | 0.00 | 0.0% | 1% | 0.00 | 0% |
| 4 | past best | formula | 1.92 | 1.51 | 2.33 | 0.04 | 0.4% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 5 | past best | formula | 1.41 | 2.32 | 0.50 | 0.10 | 0.3% | +0.0% | 0.00 | 0.0% | 2% | 0.00 | 0% |
| 6 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 7 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 8 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 9 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 10 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 11 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 12 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 13 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 14 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |
| 15 | HF 5m 2 (chop) | neural | 0.00 | 0.00 | 0.00 | 0.00 | 0.0% | +0.0% | 0.00 | 0.0% | 0% | 0.00 | 0% |

Across all 288 hall-of-fame genomes: median test Sharpe 0.00, 9% positive. Correlation between validation score and test Sharpe: 0.17 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Quarter-hour buying pressure 4h | 0.00 |
| Permutation entropy 2d | 0.00 |
| News: Hacks & exploits | 0.00 |
| Nasdaq 5d return | 0.00 |
| Coinbase premium shift | 0.00 |
| Return 4h | 0.00 |
| Margin longs vs shorts 7d change | 0.00 |
| Return 1d | 0.00 |
| Kurtosis 7d | 0.00 |
| Market dispersion | 0.00 |
| Hour cos | 0.00 |
| Correlation to BTC 7d | 0.00 |
| Regression projection 14d->3d | 0.00 |
| Buying pressure vs market 24h | 0.00 |
| Ichimoku cloud distance | 0.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: -0.0% return, Sharpe -0.31, max drawdown 0.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.58·[Wikipedia crypto attention × Hour cos] +3.84·[Nasdaq 5d return] -9.13·[(Distance from 7d mean - Elliott leg vs prior same-dir)] +1.02·[(Fear & Greed 7d change - Weekday sin)] (every 1d) | 1.56 | 4% | -0.0% | -0.28 |
| 2 | -7.58·[Wikipedia attention 7d change] +2.59·[min(Headline volume 24h, Correlation to BTC 7d)] +2.51·[min(VIX 5d change, Quarter-hour buying pressure 4h)] -1.28·[min(Wikipedia attention 7d change, Bollinger %B)] (every 1d) | 0.60 | 1% | +0.0% | 0.00 |
| 3 | -1.75·[min(Same-hour seasonality 60d, Halving cycle cos)] +0.16·[min(Headline volume 24h, News: Lawsuits & fraud)] +2.95·[(Bollinger %B - Buying pressure vs market 24h)] -2.24·[min(Regression slope 14d, S&P 500 5d return)] (every 1d) | 0.67 | 1% | +0.0% | 0.00 |
| 4 | -1.75·[min(News: Regulation, Buying pressure 4h)] +0.72·[Return 1d when Regression slope 3d > 0] -5.96·[min(Coin Wikipedia attention, Coinbase premium shift)] +3.76·[VIX 5d change] (every 1d) | 1.92 | 2% | +0.0% | 0.00 |
| 5 | -3.27·[Buying pressure 24h] +2.96·[Long/short account ratio when Volatility of volatility > 0] -0.98·[(Hour cos - Moon phase cos (placebo))] +2.42·[S&P 500 20d return × S&P 500 5d return] (every 1d) | 1.41 | 2% | +0.0% | 0.00 |
| 6 | -0.49·[(DeFi TVL 7d change - BTC on-chain transactions 7d change)] +0.82·[max(Relative strength 1d, BTC 1h move)] -8.61·[Regression projection 14d->3d when Volatility of volatility > 0] -8.99·[max(News tone shift (24h vs 7d), Regression projection 3d->1d)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +4.02·[max(Hour cos, Weekday cos)] +1.58·[max(Coinbase premium vs market, Buying pressure 1h)] +1.74·[min(Ichimoku tenkan-kijun, Skewness 7d)] +2.81·[Weekday cos] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 8 | -0.65·[(Buying pressure 4h - MACD hist)] +0.09·[min(RSI, Distance from 7d mean)] +0.28·[(Return 7d - Relative strength 1d)] +6.35·[(DI+ minus DI- - Funding 7d avg)] (every 1d) | 0.00 | 0% | +0.0% | 0.00 |
| 9 | -3.28·[DeFi TVL 7d change] -0.55·[min(Donchian position, Distance from 7d mean)] +1.39·[min(Hour sin, Coinbase premium vs market)] +2.98·[Distance from 7d mean when Wikipedia crypto attention > 0] (every 1d) | 2.18 | 5% | +0.0% | 0.00 |
| 10 | -3.82·[(BTC buying pressure 4h - Implied minus realised vol)] +1.73·[Margin longs vs shorts 7d change] +8.02·[min(Return 1d, Buying pressure 4h)] -1.21·[Volume surprise when Cascade shock (decaying) > 0] (every 1d) | 1.39 | 2% | +0.0% | 0.00 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.0% return, Sharpe 0.00, max drawdown 0.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +17.94·Moving-average trend -11.41·Mean reversion +6.53·DCA (buy the dip) -5.26·BTC lead-lag +2.73·Breakout (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 2 | +15.64·Moving-average trend +12.51·Pairs / relative value -11.46·Mean reversion +7.35·RSI reversion -4.94·Cascade fade (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 3 | +15.64·Moving-average trend +12.51·Pairs / relative value -11.04·Mean reversion +7.35·RSI reversion +6.52·DCA (buy the dip) (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 4 | +16.86·Pairs / relative value +13.00·Moving-average trend -10.60·Mean reversion -8.79·BTC lead-lag +7.81·RSI reversion (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 5 | +16.89·Moving-average trend +15.39·Pairs / relative value -11.01·Mean reversion -8.57·BTC lead-lag +8.35·RSI reversion (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 6 | +10.19·Breakout -4.37·Cascade fade +3.94·Moving-average trend -2.83·Short-term reversal +2.08·Pairs / relative value (every 1h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 7 | +7.88·Moving-average trend +7.26·Breakout +4.72·Pairs / relative value -3.66·Funding carry -2.79·Grid (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 8 | +18.84·Breakout -8.90·Momentum rotation +6.41·Moving-average trend +5.59·Mean reversion -4.69·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 9 | +13.38·Breakout +8.90·Mean reversion +5.80·Moving-average trend +4.51·BTC lead-lag -2.43·Cascade fade (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |
| 10 | +17.05·Breakout -10.70·Grid +9.06·Mean reversion +7.70·Moving-average trend -4.50·DCA (buy the dip) (every 4h) | Past best | 0.00 | 0% | +0.0% | 0.00 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | 5m | 15m | 30m | 1h |
|---|---:|---:|---:|---:|
| HF 5m (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |
| HF 5m styles (all 5m) | +0.0% | +0.0% | +0.0% | +0.0% |

Species teams on the test window: neural +0.0%; formula -0.0%; style +0.0%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Hacker News crypto attention | high | 30 | +0.20% | 1.14x |
| Long/short account ratio | low | 19 | +0.12% | 1.23x |
| News: Lawsuits & fraud | low | 24 | +0.08% | 0.99x |
| Implied minus realised vol | low | 255 | -0.08% | 2.01x |
| News tone shift (24h vs 7d) | high | 15 | +0.08% | 0.90x |
| Long/short account ratio | high | 26 | -0.06% | 0.89x |
| News: Fed & macro | low | 23 | -0.06% | 0.91x |
| News: ETF & institutional | low | 43 | -0.06% | 1.04x |
| News: Hacks & exploits | high | 68 | +0.05% | 1.21x |
| BTC on-chain transactions 7d change | high | 12 | +0.05% | 1.00x |
| Headline volume 24h | low | 74 | +0.04% | 0.78x |
| News: Adoption & partnerships | low | 44 | -0.04% | 0.91x |
| Hacker News crypto attention | low | 44 | -0.03% | 1.04x |
| News: Regulation | low | 60 | +0.03% | 0.99x |
| Headline volume 24h | high | 86 | -0.03% | 1.31x |

## Luck filter (every check a genome must pass before it can go live)

488 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 437 |
| val drawdown | big losses in practice | 78 |
| exposure | barely trading | 278 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 356 |
| months won | one lucky month carrying the rest | 487 |
| up and down markets | only winning in one market direction | 447 |
| deflated Sharpe | best-of-many-tries luck | 488 |
| enough trades | too few bets to judge | 276 |
| t-stat | returns not clearly above zero | 488 |
| both coin groups | edge on only a few coins | 431 |
| early and late | edge in only one stretch of time | 446 |
| reality check | luck from trying thousands of genomes (White's reality check) | 488 |
| beats null | scores luck alone reaches on scrambled history | 483 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): HF 5m styles reached val score -3.00 (Sharpe 0.00). **The bar for real genomes: val score above -3.00.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.00 | 0.00 | 0.00 |
| formula | 0.00 | 10.46 | 2.95 |
| style | 0.00 | 0.00 | 0.00 |

## What works with what (ledger after 101 batch(es), older votes fade)

Worked best together: Long/short account ratio + News: Adoption & partnerships (+0.00); Weekday sin + XS rank 30d return (+0.00); Moon phase sin (placebo) + Spot ETF net flows 5d (+0.00); Distance from 1d mean + Fear & Greed level (+0.00); BTC implied vol (DVOL) + Coin news mentions 7d (+0.00); News: Fed & macro + News: Lawsuits & fraud (+0.00).

Did not work: Ichimoku tenkan-kijun + Margin longs vs shorts 7d change (-168.58); Ichimoku tenkan-kijun + OBV trend (-127.39); BTC 1h move + Lag gap vs BTC 4h (-123.60); DI+ minus DI- + Donchian position (-122.17); Fibonacci level gap + Return 3d (-114.24); Elliott phase sin + Margin longs vs shorts 7d change (-108.64).

**Placebo check:** moon-phase inputs rank 30 and 52 of 106 (attention 0.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression slope 3d, Volatility of volatility, News: Adoption & partnerships, Coin news mentions 7d, Relative strength 1d, Return 12h.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 440 | 36.70 | -13.85 |
| 1 | 400 | 38.27 | -13.31 |
| 2 | 360 | 1.05 | -3.00 |
| 3 | 1750 | 13.32 | -7.94 |
| 4 | 430 | -2.90 | -3.00 |
| 5 | 700 | 15.88 | -10.44 |
| 6 | 440 | -2.90 | -3.00 |
| 7 | 2140 | 6.90 | -8.25 |
| 8 | 440 | -2.90 | -3.00 |
| 9 | 420 | 2.92 | -3.00 |
