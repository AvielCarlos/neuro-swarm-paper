# Overnight research leaderboard

History 2020-01-09 to 2026-10-29 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-29 to 2026-12-28** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.22.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -2.8% | -0.75 | 9.7% |
| Buy & hold, all 50 equal weight | -41.7% | -4.20 | 47.5% |
| Buy & hold, BTC | -39.6% | -4.15 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.89 | 3.32 | 2.46 | 0.94 | 11.0% | -7.7% | -1.92 | 17.4% | 81% | 0.18 | 49% |
| 2 | Core 1h triplet 14 (crossbred) | neural | 2.33 | 2.83 | 1.82 | 0.79 | 11.0% | +9.5% | 2.39 | 7.6% | 78% | 0.05 | 47% |
| 3 | past best | neural | 2.85 | 3.12 | 2.58 | 0.89 | 12.0% | -2.5% | -0.63 | 7.9% | 81% | 0.14 | 47% |
| 4 | past best | neural | 2.44 | 2.75 | 2.13 | 0.75 | 9.7% | -5.3% | -1.86 | 9.9% | 80% | 0.13 | 37% |
| 5 | Bot styles 19 (crossbred) | neural | 2.39 | 2.74 | 2.03 | 0.75 | 10.1% | +1.0% | 0.38 | 6.7% | 69% | 0.03 | 46% |
| 6 | past best | neural | 2.66 | 2.99 | 2.33 | 0.85 | 12.4% | -0.4% | 0.00 | 9.4% | 74% | 0.13 | 48% |
| 7 | past best | neural | 2.29 | 2.33 | 2.25 | 0.52 | 12.5% | -4.9% | -1.09 | 13.9% | 78% | 0.17 | 48% |
| 8 | past best | neural | 2.87 | 3.51 | 2.24 | 0.97 | 11.3% | -4.3% | -1.12 | 9.2% | 89% | 0.12 | 48% |
| 9 | Alts 1h 44 (crossbred) | neural | 2.46 | 2.79 | 2.13 | 0.77 | 15.8% | +5.4% | 1.57 | 6.7% | 81% | 0.12 | 49% |
| 10 | past best | neural | 2.33 | 2.37 | 2.30 | 0.55 | 12.7% | -12.5% | -3.33 | 18.7% | 83% | 0.24 | 48% |
| 11 | past best | neural | 2.56 | 2.88 | 2.25 | 0.81 | 15.2% | -3.9% | -0.84 | 12.7% | 80% | 0.12 | 49% |
| 12 | No mirror 4h 76 (chop) | neural | 2.49 | 2.98 | 2.00 | 0.85 | 12.4% | -0.3% | 0.03 | 9.7% | 89% | 0.12 | 48% |
| 13 | Core 1h twin 9 (crossbred) | neural | 2.21 | 2.35 | 2.07 | 0.53 | 10.8% | +4.7% | 1.45 | 5.7% | 81% | 0.08 | 46% |
| 14 | Recent majors 64 (crossbred) | neural | 2.68 | 3.14 | 2.21 | 0.90 | 13.2% | +1.2% | 0.43 | 11.2% | 81% | 0.16 | 48% |
| 15 | past best | neural | 2.09 | 2.41 | 1.78 | 0.57 | 13.1% | +6.7% | 1.99 | 5.2% | 83% | -0.05 | 49% |

Across all 1780 hall-of-fame genomes: median test Sharpe 0.17, 52% positive. Correlation between validation score and test Sharpe: -0.31 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Distance from 7d mean | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding carry vs market | 1.00 |
| Volatility regime | 1.00 |
| Wikipedia crypto attention | 1.00 |
| XS rank 1d return | 1.00 |
| Funding rate | 1.00 |
| VIX level | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +20.4% return, Sharpe 5.04, max drawdown 4.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -0.47·[min(Distance from 7d mean, Return 3d)] +1.33·[News tone 24h × Weekday sin] +2.65·[Fear & Greed level] +0.15·[(Return 3d - Elliott phase sin)] (every 7d) | 1.48 | 70% | +24.3% | 4.63 |
| 2 | +1.68·[max(Skewness 7d, Trade size surprise)] -1.23·[Funding 7d avg] +3.23·[Fear & Greed level] +0.63·[(Lag gap vs BTC 4h - Elliott leg extension)] (every 7d) | 1.21 | 63% | +29.4% | 4.74 |
| 3 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 0.93 | 57% | +16.8% | 4.76 |
| 4 | +6.81·[Fear & Greed level] +1.88·[(Buying pressure 4h - VIX 5d change)] -1.59·[(News tone 24h - News tone shift (24h vs 7d))] +0.58·[BTC hash rate 14d change × Same-hour seasonality 60d] (every 7d) | 1.36 | 63% | +12.9% | 4.28 |
| 5 | +0.53·[Halving cycle sin] +0.16·[(Relative strength 1d - XS rank 1d return)] +1.61·[Fear & Greed level] +2.53·[Headline volume 24h × Buying pressure 4h] (every 7d) | 1.38 | 67% | +18.5% | 5.05 |
| 6 | -0.06·[min(Return 1d, BTC 1d move)] +1.08·[Fear & Greed level] +0.23·[max(Regression projection 14d->3d, Stablecoin supply 7d change)] -1.61·[VIX level] (every 7d) | 1.55 | 70% | +17.2% | 4.85 |
| 7 | +0.72·[(Halving cycle cos - Funding rate)] -1.00·[min(Volume surprise, Return 1h)] +3.55·[Fear & Greed level] -0.90·[(BTC on-chain transactions 7d change - Return 7d)] (every 7d) | 1.34 | 69% | +19.6% | 4.84 |
| 8 | +1.95·[S&P 500 20d return] +4.86·[Fear & Greed level] -18.87·[Return 7d when Volatility of volatility > 0] -0.34·[min(Autocorrelation 3d, Return 1h)] (every 7d) | 1.10 | 56% | +1.2% | 0.42 |
| 9 | +2.36·[min(News tone 24h, RSI)] +1.71·[XS rank 30d return] +1.86·[Moon phase sin (placebo) when BTC on-chain transactions 7d change > 0] +5.64·[Fear & Greed level] (every 7d) | 1.22 | 67% | +14.3% | 4.62 |
| 10 | +2.22·[News tone 24h] -0.91·[Options skew 25d × Daily pivot distance] +1.88·[(Buying pressure vs market 24h - Relative strength 7d)] (every 7d) | 1.13 | 59% | +21.4% | 3.94 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +14.9% return, Sharpe 5.00, max drawdown 3.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +6.50·Trend-following +3.18·Mean reversion +1.96·Grid -1.18·Pairs / relative value -1.07·RSI reversion (every 7d) | Past best | 1.01 | 48% | +17.3% | 4.90 |
| 2 | +4.66·Trend-following +2.87·Pairs / relative value +2.26·Momentum rotation -1.98·Grid -1.60·Moving-average trend (every 7d) | Past best | 0.99 | 52% | +14.2% | 5.10 |
| 3 | +4.04·Trend-following -2.23·Short-term reversal -2.21·Cascade fade +1.47·RSI reversion +0.90·Mean reversion (every 7d) | Core 1h twin | 1.05 | 57% | +13.3% | 4.90 |
| 4 | +5.83·Trend-following +3.24·RSI reversion -2.38·DCA (buy the dip) +2.12·Breakout -1.50·Grid (every 7d) | Core 1h twin | 0.99 | 54% | +13.6% | 5.21 |
| 5 | +5.51·Trend-following +2.86·RSI reversion +1.82·Cascade fade -1.65·Grid +1.23·Hour-of-day seasonality (every 7d) | Core 1h twin | 0.92 | 50% | +15.9% | 4.80 |
| 6 | +6.83·Trend-following +3.33·Mean reversion +3.31·Short-term reversal +1.59·Pairs / relative value -1.02·DCA (buy the dip) (every 7d) | Past best | 0.87 | 56% | +25.0% | 4.90 |
| 7 | +11.14·Momentum rotation +4.95·Cascade fade +4.85·Trend-following -0.95·RSI reversion -0.66·Mean reversion (every 7d) | Bot styles | 0.42 | 50% | +3.5% | 3.00 |
| 8 | +4.02·Trend-following +1.69·Moving-average trend +1.48·RSI reversion +1.26·Mean reversion -0.39·Breakout (every 7d) | Core 1h twin | 1.06 | 52% | +29.6% | 4.88 |
| 9 | +3.05·Trend-following +1.93·RSI reversion +1.60·Short-term reversal +1.16·Hour-of-day seasonality -1.02·DCA (buy the dip) (every 7d) | Core 1h twin | 0.87 | 57% | +32.6% | 4.72 |
| 10 | +2.88·Trend-following -1.86·Grid +1.82·RSI reversion +1.63·Moving-average trend +1.26·BTC lead-lag (every 7d) | Past best | 0.75 | 52% | +12.3% | 4.12 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -5.3% | -5.3% | -7.4% | -4.7% |
| Core 1h twin (all 1h) | +4.5% | +4.5% | -1.6% | +5.3% |
| Core 1h triplet (all 1h) | +3.2% | +3.2% | -4.3% | +4.0% |
| Bot styles (all 1h) | +1.4% | +1.0% | -5.5% | +2.3% |
| 4h swing twin (all 4h) | -7.5% | -7.5% | -8.4% | -7.2% |
| Majors 1h (majors 1h) | +0.5% | +0.5% | -7.6% | +1.3% |
| Majors 4h (majors 4h) | -3.8% | -3.8% | -9.2% | -2.9% |
| Alts 1h (alts 1h) | +4.3% | +4.2% | -3.4% | +5.2% |
| Alts 4h (alts 4h) | +5.3% | +5.3% | +0.5% | +5.8% |
| Recent year 1h (all 1h recent) | +1.4% | +1.4% | -2.3% | +1.9% |
| Recent year 4h (all 4h recent) | -6.6% | -6.6% | -10.4% | -6.3% |
| Recent majors (majors 1h recent) | +1.8% | +1.9% | -7.5% | +2.3% |
| Recent alts (alts 1h recent) | -3.5% | -3.5% | -10.3% | -2.6% |
| No mirror 1h (all 1h) | +2.1% | +2.9% | +1.3% | +2.1% |
| No mirror 4h (all 4h) | -3.6% | -3.6% | -13.4% | -2.8% |

Species teams on the test window: neural -2.8%; formula +20.4%; style +14.9%.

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
| Stablecoin supply 7d change | high | 33 | +0.31% | 0.66x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 45 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

2980 genomes scored this batch. 96 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1134 |
| val drawdown | big losses in practice | 1784 |
| exposure | barely trading | 161 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 583 |
| months won | one lucky month carrying the rest | 1668 |
| up and down markets | only winning in one market direction | 726 |
| deflated Sharpe | best-of-many-tries luck | 2850 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1739 |
| both coin groups | edge on only a few coins | 738 |
| early and late | edge in only one stretch of time | 1096 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2351 |
| beats null | scores luck alone reaches on scrambled history | 1643 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.43 (Sharpe -0.23); Core 1h triplet reached val score -1.60 (Sharpe 0.65); 4h swing twin reached val score -1.71 (Sharpe 0.50); Majors 1h reached val score -2.38 (Sharpe 0.30). **The bar for real genomes: val score above -1.60.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.50 | 3.55 | 3.77 |
| formula | 3.28 | 1.46 | 0.47 |
| style | 3.58 | 0.88 | -0.40 |

## What works with what (ledger after 81 batch(es), older votes fade)

Worked best together: Autocorrelation 3d + Trade size surprise (-0.00); Coin news tone 7d + News: ETF & institutional (-0.00); Kurtosis 7d + Margin longs vs shorts 7d change (-0.01); Coinbase premium shift + Fear & Greed 7d change (-0.01); Binance volume surprise + Elliott phase cos (-0.01); News: Lawsuits & fraud + Trade size surprise (-0.01).

Did not work: DeFi TVL 7d change + Fear & Greed level (-255.21); BTC 1d move + Trend 30d (vol-scaled) (-250.28); Return 1d + Return 1h (-244.38); Regression projection 3d->1d + Return 1h (-233.04); Return 1h + Volatility regime (-202.45); Relative strength 7d + Return 1h (-196.15).

**Placebo check:** moon-phase inputs rank 6 and 85 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Variance ratio (Hurst proxy), News: ETF & institutional, Fibonacci level gap, BTC 1d move, Relative strength 7d, Spot ETF net flows 5d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 150 | 8.49 | 0.22 |
| 1 | 250 | 4.96 | -2.57 |
| 2 | 180 | 6.29 | 0.33 |
| 3 | 320 | 1.49 | -1.47 |
| 4 | 160 | 3.89 | 0.25 |
| 5 | 800 | 5.07 | -1.60 |
| 6 | 610 | 2.04 | -1.04 |
| 7 | 380 | 1.86 | -1.42 |
| 8 | 370 | 4.32 | 0.17 |
| 9 | 270 | 6.72 | 0.52 |
| 10 | 410 | 3.80 | -1.45 |
| 11 | 630 | 3.40 | -1.41 |
| 12 | 260 | 6.70 | -0.10 |
| 13 | 270 | 5.27 | -1.60 |
| 14 | 190 | 7.28 | 0.76 |
| 15 | 530 | 4.23 | -1.31 |
| 16 | 540 | 2.03 | -1.19 |
| 17 | 530 | 2.78 | -1.15 |
| 18 | 810 | 1.48 | -1.60 |
| 19 | 170 | 4.42 | 0.65 |
| 25 | 480 | 3.32 | -1.19 |
| 26 | 280 | 2.64 | -1.20 |
| 27 | 210 | 3.13 | -1.61 |
| 28 | 160 | 2.71 | -1.71 |
| 29 | 110 | 3.87 | -0.22 |
| 30 | 660 | 8.33 | -0.55 |
| 31 | 780 | 7.46 | -2.12 |
| 32 | 750 | 7.31 | -1.83 |
| 33 | 1610 | 3.62 | -0.26 |
| 34 | 920 | 5.50 | 0.36 |
| 35 | 2410 | 3.55 | -0.85 |
| 36 | 1810 | 3.67 | -0.48 |
| 37 | 860 | 6.56 | -1.14 |
| 38 | 850 | 8.95 | -1.04 |
| 39 | 990 | 7.13 | 0.02 |
| 40 | 160 | 5.29 | -0.61 |
| 41 | 270 | 9.99 | -3.11 |
| 42 | 190 | 4.96 | 0.04 |
| 43 | 320 | 3.11 | -1.11 |
| 44 | 170 | 6.52 | 0.38 |
| 45 | 830 | 1.33 | -1.32 |
| 46 | 650 | -0.76 | -1.41 |
| 47 | 390 | 2.90 | -1.78 |
| 48 | 390 | 9.36 | 0.38 |
| 49 | 290 | 6.61 | 0.63 |
| 50 | 160 | 11.97 | -0.59 |
| 51 | 160 | 11.21 | -4.09 |
| 52 | 120 | 9.87 | 0.43 |
| 53 | 130 | 8.04 | -3.03 |
| 54 | 90 | 8.86 | 0.40 |
| 55 | 620 | 2.19 | -1.39 |
| 56 | 410 | 5.72 | -2.18 |
| 57 | 270 | 5.13 | -2.31 |
| 58 | 270 | 10.31 | -2.86 |
| 59 | 200 | 9.24 | 0.12 |
| 60 | 740 | 6.91 | -1.61 |
| 61 | 2170 | 3.19 | -2.01 |
| 62 | 460 | 10.12 | -0.25 |
| 63 | 620 | 12.08 | -3.62 |
| 64 | 390 | 6.85 | -0.08 |
| 65 | 380 | 3.09 | -1.76 |
| 66 | 710 | 3.09 | -1.29 |
| 67 | 330 | 7.91 | -2.38 |
| 68 | 280 | 12.11 | -0.48 |
| 69 | 170 | 8.46 | 0.51 |
| 70 | 140 | 7.23 | -0.17 |
| 71 | 140 | 4.98 | -2.42 |
| 72 | 150 | 2.23 | -1.55 |
| 73 | 610 | 2.13 | -1.55 |
| 74 | 90 | 4.91 | 0.42 |
| 75 | 380 | 4.57 | -2.37 |
| 76 | 380 | 5.79 | 0.55 |
| 77 | 610 | 1.17 | -1.44 |
| 78 | 810 | 2.23 | -1.49 |
| 79 | 280 | 4.93 | 0.50 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.89). **0 of 106 signals passed** clearly; 9 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour cos | sell high, buy low | 1.9 | 0.3 | +24% |
| Regression slope 14d | buy high, sell low | 0.7 | 1.5 | +83% |
| Return 7d | buy high, sell low | 0.4 | 1.7 | +99% |
| VIX level | buy high, sell low | 0.7 | 1.4 | +67% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.1 | 0.9 | +53% |
| Market dispersion | buy high, sell low | 1.6 | 0.2 | +14% |
| Ichimoku cloud distance | buy high, sell low | 0.5 | 1.3 | +79% |
| Halving cycle cos | buy high, sell low | 0.4 | 1.4 | +91% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.6 | +38% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1120 genomes, 6.47 luck checks failed on average, 336 beat the null, 30 passed all, their 40 best by practice score made a median -3.9% on the test (33% positive), best val score 0.55; without: 1120 genomes, 6.83 luck checks failed on average, 321 beat the null, 2 passed all, their 40 best by practice score made a median +1.3% on the test (53% positive), best val score 0.43.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -6.0% median on the test, 284 beat the null; without the data -0.1% median on the test, 282 beat the null.
