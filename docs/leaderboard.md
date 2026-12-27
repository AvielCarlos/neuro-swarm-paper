# Overnight research leaderboard

History 2020-01-08 to 2026-10-28 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-28 to 2026-12-27** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.33.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -2.0% | -0.48 | 10.5% |
| Buy & hold, all 50 equal weight | -38.9% | -3.78 | 47.7% |
| Buy & hold, BTC | -37.9% | -3.91 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.43 | 2.83 | 2.02 | 0.78 | 14.0% | -0.9% | -0.13 | 9.8% | 81% | 0.15 | 48% |
| 2 | No mirror 4h 76 (chop) | neural | 2.69 | 2.84 | 2.53 | 0.79 | 12.8% | -4.7% | -1.18 | 10.2% | 78% | 0.19 | 49% |
| 3 | Core 1h 2 (chop) | neural | 2.43 | 2.74 | 2.13 | 0.74 | 13.0% | -9.5% | -2.02 | 17.7% | 81% | 0.23 | 48% |
| 4 | past best | neural | 2.13 | 2.50 | 1.75 | 0.61 | 11.8% | -1.9% | -0.54 | 9.5% | 76% | 0.11 | 42% |
| 5 | No mirror 4h 76 (chop) | neural | 2.72 | 2.79 | 2.64 | 0.76 | 13.6% | -4.3% | -1.01 | 11.0% | 81% | 0.15 | 49% |
| 6 | past best | neural | 1.85 | 1.90 | 1.79 | 0.27 | 10.6% | +7.5% | 2.02 | 5.4% | 76% | -0.18 | 44% |
| 7 | 4h swing twin 29 (crossbred) | neural | 2.16 | 2.22 | 2.10 | 0.45 | 10.8% | +8.3% | 2.98 | 3.4% | 78% | -0.04 | 35% |
| 8 | past best | neural | 1.93 | 2.01 | 1.85 | 0.33 | 13.4% | -10.7% | -2.84 | 18.3% | 67% | 0.18 | 46% |
| 9 | past best | neural | 2.24 | 2.83 | 1.65 | 0.78 | 14.8% | +5.1% | 1.46 | 7.3% | 81% | -0.00 | 49% |
| 10 | past best | neural | 1.94 | 2.03 | 1.84 | 0.34 | 12.9% | -7.6% | -1.94 | 14.5% | 72% | 0.15 | 47% |
| 11 | past best | neural | 2.45 | 2.55 | 2.35 | 0.64 | 13.7% | +2.0% | 0.67 | 6.6% | 83% | 0.08 | 49% |
| 12 | past best | neural | 1.77 | 1.76 | 1.78 | 0.21 | 12.4% | +9.9% | 2.99 | 4.8% | 72% | 0.02 | 43% |
| 13 | past best | neural | 2.40 | 2.87 | 1.93 | 0.80 | 14.6% | -6.6% | -1.65 | 12.9% | 83% | 0.19 | 47% |
| 14 | past best | neural | 1.93 | 1.84 | 2.03 | 0.24 | 12.3% | +6.1% | 1.73 | 5.1% | 76% | -0.07 | 48% |
| 15 | Core 1h twin 9 (crossbred) | neural | 1.92 | 2.11 | 1.72 | 0.38 | 10.2% | -0.4% | -0.02 | 8.7% | 72% | 0.06 | 46% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.25, 53% positive. Correlation between validation score and test Sharpe: -0.21 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Long/short account ratio | 1.00 |
| S&P 500 5d return | 1.00 |
| Regression slope 3d | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding rate | 1.00 |
| Volatility regime | 1.00 |
| XS rank 1d return | 1.00 |
| Distance from 7d mean | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +1.8% return, Sharpe 0.78, max drawdown 5.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +1.42·[Coinbase premium shift] +1.06·[(BTC on-chain transactions 7d change - News: Fed & macro)] +1.91·[(Fear & Greed level - XS rank 30d return)] -2.91·[(Ichimoku tenkan-kijun - Stablecoin supply 7d change)] (every 7d) | 1.29 | 67% | +5.0% | 1.77 |
| 2 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.24 | 57% | +15.4% | 5.16 |
| 3 | +4.29·[(Stablecoin supply 7d change - BTC 1h move)] +6.62·[RSI when Permutation entropy 2d > 0] +0.91·[Return 7d when VIX 5d change > 0] +0.11·[DI+ minus DI- × BTC buying pressure 4h] (every 7d) | 1.17 | 61% | +1.1% | 0.40 |
| 4 | +4.98·[max(News tone 24h, Stablecoin supply 7d change)] +2.09·[min(Binance volume surprise, Distance from 1d mean)] -0.33·[Weekday sin × Binance volume surprise] +5.08·[Fear & Greed 7d change] (every 7d) | 1.50 | 61% | -11.1% | -1.80 |
| 5 | +0.09·[(Ichimoku cloud distance - VIX 5d change)] -1.89·[max(Regression projection 3d->1d, BTC hash rate 14d change)] +3.33·[max(Fibonacci level gap, Stablecoin supply 7d change)] +1.84·[Spot ETF net flows 5d × BTC hash rate 14d change] (every 7d) | 1.02 | 57% | -4.4% | -1.06 |
| 6 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.42 | 70% | +3.0% | 0.85 |
| 7 | +6.81·[Fear & Greed level] +1.88·[(Buying pressure 4h - VIX 5d change)] -1.59·[(News tone 24h - News tone shift (24h vs 7d))] +0.58·[BTC hash rate 14d change × Same-hour seasonality 60d] (every 7d) | 1.26 | 67% | +12.8% | 4.03 |
| 8 | +0.84·[Daily pivot distance when BTC on-chain transactions 7d change > 0] +1.68·[Stablecoin supply 7d change] +4.03·[DeFi TVL 7d change] +0.79·[Market dispersion × Funding rate] (every 7d) | 0.83 | 65% | +18.5% | 5.71 |
| 9 | +2.36·[min(News tone 24h, RSI)] +1.71·[XS rank 30d return] +1.86·[Moon phase sin (placebo) when BTC on-chain transactions 7d change > 0] +5.64·[Fear & Greed level] (every 7d) | 1.16 | 65% | +10.8% | 3.73 |
| 10 | +1.26·[min(Return 12h, Return 12h)] +0.11·[Volatility regime × Donchian position] +1.52·[Stablecoin supply 7d change] +1.40·[(Cascade shock (decaying) - Permutation entropy 2d)] (every 7d) | 1.29 | 59% | +0.8% | 0.58 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +5.6% return, Sharpe 3.38, max drawdown 2.4%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +29.17·Funding carry +12.39·Grid -2.50·RSI reversion +2.25·Trend-following +2.07·Moving-average trend (every 7d) | Past best | 0.53 | 46% | -0.2% | -0.29 |
| 2 | +46.04·Funding carry -4.91·Hour-of-day seasonality -4.80·RSI reversion +3.51·Trend-following +3.07·Cascade fade (every 3d) | Core 1h triplet | 0.71 | 59% | +4.4% | 2.60 |
| 3 | +46.22·Funding carry -4.86·RSI reversion +3.33·Cascade fade -2.32·Breakout -1.07·DCA (buy the dip) (every 7d) | Core 1h triplet | 1.04 | 65% | -0.2% | -0.06 |
| 4 | +11.71·Grid +6.70·Trend-following -1.25·Mean reversion -1.10·DCA (buy the dip) -0.93·Hour-of-day seasonality (every 7d) | Past best | 0.44 | 48% | +15.4% | 4.14 |
| 5 | +4.55·Momentum rotation +2.65·Trend-following -2.39·Cascade fade +2.17·Mean reversion +2.11·Pairs / relative value (every 7d) | Past best | 0.46 | 43% | +8.8% | 4.38 |
| 6 | +5.00·Funding carry -3.81·Hour-of-day seasonality -1.48·Breakout +0.93·Momentum rotation -0.69·BTC lead-lag (every 3d) | Bot styles | 0.66 | 59% | +2.6% | 2.20 |
| 7 | +4.22·Funding carry +1.71·Momentum rotation -1.42·Hour-of-day seasonality +1.39·Trend-following -1.19·RSI reversion (every 7d) | Past best | 0.59 | 54% | +6.6% | 4.47 |
| 8 | +26.93·Funding carry +6.37·Moving-average trend -3.98·Hour-of-day seasonality -3.48·Pairs / relative value -2.74·Cascade fade (every 1d) | Past best | 0.39 | 56% | +2.9% | 1.59 |
| 9 | +48.60·Funding carry -5.87·RSI reversion +5.28·BTC lead-lag +4.26·Trend-following +1.94·Grid (every 7d) | Core 1h triplet | 0.82 | 52% | +1.8% | 1.36 |
| 10 | +46.76·Funding carry -5.07·RSI reversion -2.66·Hour-of-day seasonality +2.49·Cascade fade +2.40·Trend-following (every 3d) | Core 1h triplet | 0.70 | 56% | +4.2% | 2.55 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -4.5% | -4.0% | -6.0% | -4.1% |
| Core 1h twin (all 1h) | +0.2% | +0.2% | -4.1% | +0.8% |
| Core 1h triplet (all 1h) | +8.7% | +8.7% | +3.2% | +9.4% |
| Bot styles (all 1h) | +10.9% | +11.6% | +3.0% | +12.0% |
| 4h swing (all 4h) | -4.6% | -4.6% | -10.6% | -3.6% |
| 4h swing twin (all 4h) | +6.2% | +6.2% | +0.8% | +6.9% |
| Majors 1h (majors 1h) | -2.3% | -2.3% | -4.3% | -2.3% |
| Majors 4h (majors 4h) | +3.7% | +3.7% | +1.4% | +3.8% |
| Alts 1h (alts 1h) | -5.8% | -4.8% | -9.7% | -5.3% |
| Alts 4h (alts 4h) | +4.0% | +4.0% | +4.9% | +3.8% |
| Recent year 1h (all 1h recent) | -6.3% | -5.7% | -12.0% | -5.2% |
| Recent year 4h (all 4h recent) | +5.4% | +5.4% | +0.3% | +6.2% |
| Recent majors (majors 1h recent) | -6.5% | -4.6% | -6.5% | -6.2% |
| Recent alts (alts 1h recent) | +3.1% | +4.1% | -1.9% | +3.9% |
| No mirror 1h (all 1h) | -6.8% | -6.6% | -7.7% | -6.9% |
| No mirror 4h (all 4h) | -3.3% | -3.3% | -1.7% | -3.6% |

Species teams on the test window: neural -2.0%; formula +1.8%; style +5.6%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 89 | +0.69% | 1.22x |
| Implied minus realised vol | low | 22 | -0.67% | 1.86x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 35 | -0.42% | 1.19x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Stablecoin supply 7d change | high | 33 | +0.31% | 0.66x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 45 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 6 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1342 |
| val drawdown | big losses in practice | 2304 |
| exposure | barely trading | 169 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 833 |
| months won | one lucky month carrying the rest | 1752 |
| up and down markets | only winning in one market direction | 868 |
| deflated Sharpe | best-of-many-tries luck | 3173 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2051 |
| both coin groups | edge on only a few coins | 852 |
| early and late | edge in only one stretch of time | 1250 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3077 |
| beats null | scores luck alone reaches on scrambled history | 2035 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.72 (Sharpe 0.71); Core 1h triplet reached val score -1.83 (Sharpe 0.02); 4h swing twin reached val score -2.02 (Sharpe 0.30); Majors 1h reached val score -2.02 (Sharpe 0.25). **The bar for real genomes: val score above -1.72.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.03 | 4.03 | 3.31 |
| formula | 4.89 | 1.25 | 0.24 |
| style | 3.09 | 1.89 | -0.43 |

## What works with what (ledger after 75 batch(es), older votes fade)

Worked best together: Permutation entropy 2d + Trade size surprise (-0.00); Autocorrelation 3d + Trade size surprise (-0.01); Coin news tone 7d + News: ETF & institutional (-0.01); Hour sin + Last 15 min push (-0.01); Kaufman efficiency + Quarter-hour buying pressure 4h (-0.01); Kurtosis 7d + Margin longs vs shorts 7d change (-0.02).

Did not work: Regression projection 3d->1d + Return 1h (-599.10); DeFi TVL 7d change + Fear & Greed level (-362.29); Funding carry vs market + Volatility of volatility (-357.03); Fear & Greed 7d change + Fear & Greed level (-312.17); Regression slope 3d + Return 4h (-228.22); Regression slope 14d + Return 4h (-185.41).

**Placebo check:** moon-phase inputs rank 17 and 84 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: BTC 1d move, Variance ratio (Hurst proxy), News: Fed & macro, News: ETF & institutional, Relative strength 7d, Kurtosis 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 7.93 | -0.86 |
| 1 | 130 | 6.41 | -2.85 |
| 2 | 120 | 8.70 | 0.15 |
| 3 | 130 | 3.10 | -1.70 |
| 4 | 90 | 6.55 | -0.17 |
| 5 | 790 | 2.14 | -1.11 |
| 6 | 600 | 3.51 | -1.80 |
| 7 | 380 | 4.10 | -1.67 |
| 8 | 370 | 6.13 | -0.09 |
| 9 | 270 | 7.72 | -0.01 |
| 10 | 610 | 3.21 | -1.35 |
| 11 | 810 | 2.05 | -1.26 |
| 12 | 370 | 9.24 | -0.89 |
| 13 | 390 | 2.16 | -1.83 |
| 14 | 270 | 4.69 | -0.43 |
| 15 | 600 | 3.80 | -1.57 |
| 16 | 600 | -1.37 | -1.67 |
| 17 | 600 | 3.85 | -1.71 |
| 18 | 950 | 3.27 | -1.39 |
| 19 | 190 | 5.08 | -0.14 |
| 20 | 190 | 9.50 | -0.69 |
| 21 | 250 | 7.34 | -2.72 |
| 22 | 200 | 7.84 | -0.04 |
| 23 | 330 | 2.55 | -1.67 |
| 24 | 170 | 5.91 | -0.03 |
| 25 | 620 | 3.70 | -1.67 |
| 26 | 150 | 2.97 | -2.08 |
| 27 | 140 | 6.54 | -1.65 |
| 28 | 140 | 3.68 | -2.02 |
| 29 | 90 | 6.74 | 0.08 |
| 30 | 670 | 11.38 | -0.69 |
| 31 | 700 | 7.70 | -2.97 |
| 32 | 700 | 6.56 | -2.13 |
| 33 | 1540 | 3.63 | -0.77 |
| 34 | 960 | 6.51 | -0.61 |
| 35 | 2140 | 2.92 | -0.93 |
| 36 | 730 | 2.03 | -0.99 |
| 37 | 470 | 4.51 | -1.60 |
| 38 | 470 | 9.48 | -1.10 |
| 39 | 400 | 6.58 | -1.22 |
| 40 | 140 | 7.25 | -1.20 |
| 41 | 140 | 6.41 | -2.31 |
| 42 | 140 | 8.64 | -0.09 |
| 43 | 150 | 3.09 | -1.96 |
| 44 | 100 | 9.18 | -0.26 |
| 45 | 760 | 3.35 | -1.63 |
| 46 | 390 | 1.64 | -1.46 |
| 47 | 340 | 1.17 | -1.23 |
| 48 | 240 | 8.70 | -0.60 |
| 49 | 200 | 5.33 | -0.15 |
| 50 | 170 | 16.43 | -1.13 |
| 51 | 170 | 13.02 | -3.34 |
| 52 | 120 | 11.08 | -0.43 |
| 53 | 130 | 5.68 | -3.83 |
| 54 | 90 | 7.23 | -0.37 |
| 55 | 590 | 5.56 | -1.71 |
| 56 | 150 | 5.44 | -3.30 |
| 57 | 140 | 5.72 | -2.13 |
| 58 | 140 | 8.49 | -1.98 |
| 59 | 80 | 8.39 | -0.41 |
| 60 | 2370 | 6.99 | -2.59 |
| 61 | 2800 | 5.34 | -1.72 |
| 62 | 920 | 11.75 | -0.83 |
| 63 | 1220 | 14.28 | -3.70 |
| 64 | 1060 | 11.57 | -0.63 |
| 65 | 470 | 6.10 | -3.40 |
| 66 | 690 | 2.43 | -1.23 |
| 67 | 290 | 7.49 | -1.32 |
| 68 | 380 | 17.77 | -0.57 |
| 69 | 210 | 9.41 | -0.56 |
| 70 | 140 | 6.48 | -0.91 |
| 71 | 140 | 6.38 | -2.82 |
| 72 | 150 | 1.58 | -1.99 |
| 73 | 620 | 1.48 | -1.41 |
| 74 | 90 | 5.40 | -0.40 |
| 75 | 270 | 2.97 | -1.79 |
| 76 | 260 | 5.82 | 0.15 |
| 77 | 400 | 3.55 | -1.70 |
| 78 | 650 | 3.38 | -1.32 |
| 79 | 190 | 7.77 | -0.10 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.4). **0 of 106 signals passed** clearly; 20 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Trend 30d (vol-scaled) | buy high, sell low | 1.3 | 1.3 | +71% |
| Halving cycle cos | buy high, sell low | 0.8 | 1.6 | +101% |
| Market dispersion | buy high, sell low | 1.9 | 0.4 | +24% |
| Implied minus realised vol | sell high, buy low | 1.8 | 0.5 | +13% |
| Hour sin | sell high, buy low | 1.8 | 0.4 | +23% |
| Hour cos | sell high, buy low | 1.8 | 0.4 | +23% |
| Regression slope 14d | buy high, sell low | 0.7 | 1.5 | +83% |
| Return 7d | buy high, sell low | 0.2 | 1.7 | +93% |
| Fear & Greed level | buy high, sell low | 0.1 | 1.6 | +97% |
| VIX level | buy high, sell low | 0.1 | 1.5 | +66% |
| Weekday cos | sell high, buy low | 0.9 | 0.7 | +42% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 1.4 | +77% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.5 | +28% |
| Elliott leg vs prior same-dir | buy high, sell low | 0.1 | 1.1 | +44% |
| BTC implied vol (DVOL) | sell high, buy low | 1.2 | 0.0 | +0% |
| Wikipedia crypto attention | buy high, sell low | 0.4 | 0.8 | +51% |
| BTC 1d move | sell high, buy low | 0.8 | 0.2 | +15% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 0.7 | 0.2 | +5% |
| Elliott phase cos | buy high, sell low | 0.3 | 0.5 | +13% |
| Long/short account ratio | buy high, sell low | 0.2 | 0.4 | +4% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.1 luck checks failed on average, 278 beat the null, 5 passed all, their 40 best by practice score made a median -5.7% on the test (15% positive), best val score 0.15; without: 1200 genomes, 7.24 luck checks failed on average, 206 beat the null, 0 passed all, their 40 best by practice score made a median +1.1% on the test (55% positive), best val score -0.09.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -4.9% median on the test, 163 beat the null; without the data -1.2% median on the test, 180 beat the null.
