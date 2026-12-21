# Overnight research leaderboard

History 2022-01-21 to 2026-10-22 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-22 to 2026-12-21** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.73.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +4.6% | 1.48 | 7.7% |
| Buy & hold, all 50 equal weight | -44.7% | -4.64 | 49.9% |
| Buy & hold, BTC | -44.7% | -5.12 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 3.10 | 2.91 | 3.29 | 0.00 | 10.7% | -5.7% | -1.40 | 13.7% | 100% | 0.14 | 46% |
| 2 | Core 1h 2 (chop) | neural | 3.30 | 2.86 | 3.74 | 0.00 | 10.4% | +10.7% | 2.55 | 8.0% | 97% | 0.12 | 48% |
| 3 | Alts 1h 42 (chop) | neural | 3.32 | 3.19 | 3.45 | 0.00 | 10.5% | +1.5% | 0.51 | 9.1% | 97% | 0.20 | 47% |
| 4 | Core 1h triplet 14 (crossbred) | neural | 3.01 | 2.95 | 3.07 | 0.00 | 9.9% | +3.0% | 0.87 | 9.8% | 95% | 0.01 | 47% |
| 5 | 4h swing twin 29 (crossbred) | neural | 2.99 | 3.03 | 2.95 | 0.00 | 11.3% | +12.6% | 2.92 | 6.3% | 97% | -0.06 | 47% |
| 6 | Core 1h 4 (crossbred) | neural | 2.88 | 2.77 | 2.99 | 0.00 | 11.9% | +8.5% | 2.66 | 3.8% | 100% | 0.01 | 47% |
| 7 | past best | neural | 2.74 | 3.01 | 2.47 | 0.00 | 10.5% | -6.0% | -1.66 | 13.7% | 100% | 0.20 | 46% |
| 8 | past best | neural | 3.08 | 3.02 | 3.13 | 0.00 | 11.7% | +19.5% | 4.73 | 6.6% | 95% | -0.10 | 47% |
| 9 | past best | neural | 2.82 | 2.84 | 2.81 | 0.00 | 11.4% | +2.0% | 0.81 | 5.9% | 95% | 0.08 | 47% |
| 10 | past best | neural | 3.03 | 3.05 | 3.01 | 0.00 | 11.6% | +4.8% | 1.29 | 10.3% | 95% | 0.01 | 47% |
| 11 | 4h swing 22 (chop) | neural | 2.73 | 2.48 | 2.98 | 0.00 | 11.2% | -19.4% | -5.45 | 20.1% | 100% | 0.26 | 34% |
| 12 | past best | neural | 2.88 | 2.79 | 2.97 | 0.00 | 11.9% | -0.4% | -0.00 | 7.9% | 95% | 0.17 | 47% |
| 13 | past best | neural | 2.83 | 2.87 | 2.80 | 0.00 | 11.5% | -1.1% | -0.24 | 11.4% | 97% | 0.14 | 46% |
| 14 | Core 1h 2 (chop) | neural | 2.62 | 2.74 | 2.51 | 0.00 | 10.8% | +17.0% | 4.22 | 4.3% | 97% | -0.01 | 45% |
| 15 | 4h swing 22 (chop) | neural | 3.01 | 2.65 | 3.37 | 0.00 | 9.6% | -19.5% | -5.26 | 20.2% | 97% | 0.26 | 33% |

Across all 1700 hall-of-fame genomes: median test Sharpe 0.62, 55% positive. Correlation between validation score and test Sharpe: 0.12 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| MACD hist | 1.00 |
| Wikipedia crypto attention | 1.00 |
| VIX level | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Distance from 7d mean | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +16.3% return, Sharpe 6.51, max drawdown 1.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.02 | 74% | +24.3% | 4.79 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 1.93 | 76% | -5.4% | -1.43 |
| 3 | +0.64·[(Implied minus realised vol - DeFi TVL 7d change)] +0.60·[min(News tone shift (24h vs 7d), DeFi TVL 7d change)] -56.63·[max(10y yield 5d change, Long/short account ratio)] -0.15·[Halving cycle cos] | 1.59 | 66% | +20.2% | 5.47 |
| 4 | +0.86·[(BTC hash rate 14d change - Stablecoin supply 7d change)] -0.28·[Ichimoku tenkan-kijun when News: Regulation > 0] -56.47·[max(10y yield 5d change, Long/short account ratio)] -0.15·[max(Volatility of volatility, Options skew 25d)] | 1.63 | 68% | +21.6% | 5.50 |
| 5 | +0.32·[max(Variance ratio (Hurst proxy), Return 1h)] +1.44·[max(Fibonacci level gap, Return 3d)] -50.01·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[(Relative strength 1d - VIX 5d change)] | 1.68 | 61% | +21.0% | 5.65 |
| 6 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.46 | 66% | +15.3% | 3.18 |
| 7 | -0.49·[min(Weekday cos, Weekday cos)] -0.25·[max(Halving cycle cos, Bollinger %B)] -38.67·[(10y yield 5d change - Wikipedia attention 7d change)] -0.72·[max(BTC 1d move, Regression projection 14d->3d)] | 1.64 | 63% | +27.0% | 5.54 |
| 8 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.52 | 61% | +16.5% | 4.31 |
| 9 | +1.30·[(Stablecoin supply 7d change - S&P 500 5d return)] -0.72·[Funding carry vs market] -35.55·[(10y yield 5d change - Open interest 1d change)] +0.50·[min(Correlation to BTC 7d, Elliott phase cos)] | 1.83 | 74% | +3.3% | 1.01 |
| 10 | -0.91·[S&P 500 20d return × Cascade shock (decaying)] +0.19·[Ichimoku cloud distance] -56.34·[(10y yield 5d change - Open interest 1d change)] -0.37·[(Elliott phase cos - Hour cos)] | 1.83 | 74% | +3.2% | 1.04 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -11.3% return, Sharpe -5.13, max drawdown 12.3%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +19.17·Funding carry +11.80·Moving-average trend -11.43·Trend-following +5.09·Mean reversion +3.56·Momentum rotation | Recent year 4h | 0.10 | 42% | -10.8% | -4.97 |
| 2 | +23.17·Funding carry -8.38·Trend-following +7.31·Moving-average trend +2.79·Cascade fade +2.38·Pairs / relative value | Recent year 4h | 0.09 | 42% | -10.1% | -4.99 |
| 3 | +16.44·Funding carry -8.48·Trend-following +4.69·Moving-average trend +2.35·Mean reversion -1.23·Pairs / relative value | Past best | 0.33 | 42% | -10.5% | -4.97 |
| 4 | +11.83·Funding carry -11.20·Trend-following +6.97·Moving-average trend +3.26·Mean reversion -1.71·Cascade fade | Past best | 0.34 | 45% | -13.1% | -5.26 |
| 5 | +20.49·Funding carry -10.21·Trend-following +5.99·Moving-average trend +2.86·Momentum rotation +2.58·Mean reversion | Past best | 0.16 | 39% | -12.1% | -5.37 |
| 6 | +15.01·Funding carry -11.51·Trend-following +5.71·Moving-average trend -4.87·Grid +3.98·Momentum rotation | Recent year 4h | 0.23 | 39% | -13.0% | -5.08 |
| 7 | +20.35·Funding carry -11.41·Trend-following +7.20·Moving-average trend +5.68·Momentum rotation +5.35·Mean reversion | Recent year 4h | 0.10 | 42% | -15.0% | -5.49 |
| 8 | +3.86·Moving-average trend -3.47·Trend-following -3.26·Funding carry +1.67·DCA (buy the dip) +0.87·Short-term reversal | Bot styles | 0.72 | 58% | -16.6% | -5.25 |
| 9 | +14.55·Funding carry -12.12·Trend-following +6.80·Moving-average trend +1.90·Mean reversion +1.06·DCA (buy the dip) | Past best | 0.40 | 42% | -11.7% | -5.12 |
| 10 | +11.42·Funding carry -9.80·Trend-following +6.89·Moving-average trend +2.18·Mean reversion +0.84·Momentum rotation | Past best | 0.39 | 42% | -14.8% | -4.80 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +12.1% | +12.2% | +13.6% | +12.0% |
| Core 1h twin (all 1h) | +5.9% | +5.9% | +3.8% | +6.0% |
| Core 1h triplet (all 1h) | +7.4% | +7.9% | +2.2% | +8.0% |
| Bot styles (all 1h) | +8.6% | +9.0% | +7.4% | +8.7% |
| 4h swing (all 4h) | -16.6% | -16.6% | -7.3% | -17.2% |
| 4h swing twin (all 4h) | +9.0% | +8.0% | +6.3% | +9.4% |
| Majors 1h (majors 1h) | +17.9% | +17.6% | +9.8% | +18.9% |
| Majors 4h (majors 4h) | +3.7% | +3.9% | +1.4% | +3.9% |
| Alts 1h (alts 1h) | +10.8% | +11.0% | +6.3% | +11.2% |
| Alts 4h (alts 4h) | +4.0% | +3.8% | +9.4% | +3.4% |
| Recent year 1h (all 1h recent) | -6.7% | -6.8% | -6.2% | -6.8% |
| Recent year 4h (all 4h recent) | +3.9% | +3.5% | +5.9% | +3.4% |
| Recent majors (majors 1h recent) | +0.4% | -0.6% | -5.5% | +1.1% |
| Recent alts (alts 1h recent) | +5.2% | +5.5% | -1.4% | +5.7% |

Species teams on the test window: neural +4.6%; formula +16.3%; style -11.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.29x |
| News tone 24h | high | 5 | +2.16% | 0.82x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.30x |
| Implied minus realised vol | low | 22 | -0.67% | 1.62x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.09x |
| Headline volume 24h | high | 60 | +0.59% | 1.31x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.51x |
| Hacker News crypto attention | high | 23 | -0.31% | 1.24x |
| News: Adoption & partnerships | high | 102 | +0.31% | 1.00x |
| News: Lawsuits & fraud | high | 107 | +0.31% | 1.01x |
| News: ETF & institutional | high | 121 | +0.27% | 0.96x |
| Hacker News crypto attention | low | 75 | -0.17% | 0.89x |
| News: Fed & macro | high | 126 | +0.10% | 1.03x |
| News: Regulation | high | 110 | +0.09% | 1.03x |
| BTC implied vol (DVOL) | high | 33 | +0.08% | 1.32x |

## Luck filter (every check a genome must pass before it can go live)

2779 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 873 |
| val drawdown | big losses in practice | 427 |
| exposure | barely trading | 390 |
| months won | one lucky month carrying the rest | 1494 |
| up and down markets | only winning in one market direction | 506 |
| deflated Sharpe | best-of-many-tries luck | 2768 |
| enough trades | too few bets to judge | 2 |
| t-stat | returns not clearly above zero | 1562 |
| both coin groups | edge on only a few coins | 494 |
| early and late | edge in only one stretch of time | 1471 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2632 |
| beats null | scores luck alone reaches on scrambled history | 1887 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.68 (Sharpe -0.33); Core 1h triplet reached val score -2.44 (Sharpe 0.43); 4h swing twin reached val score -2.40 (Sharpe 0.04); Majors 1h reached val score -0.24 (Sharpe 1.37). **The bar for real genomes: val score above -0.24.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.58 | 2.23 | 2.27 |
| formula | 3.39 | 1.56 | -0.50 |
| style | 1.24 | -1.10 | 0.65 |

## What works with what (ledger after 37 batch(es), older votes fade)

Worked best together: Coin news tone 7d + Long/short account ratio (+31.98); Halving cycle cos + S&P 500 5d return (+13.79); Coin news tone 7d + Ichimoku cloud distance (+6.90); Market dispersion + S&P 500 5d return (+6.08); Fear & Greed 7d change + S&P 500 5d return (+4.68); S&P 500 5d return + VIX 5d change (+3.30).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3112.04); 10y yield 5d change + Moon phase sin (placebo) (-2051.26); 10y yield 5d change + VIX 5d change (-1485.61); 10y yield 5d change + Fear & Greed level (-976.56); 10y yield 5d change + Wikipedia attention 7d change (-820.39); 10y yield 5d change + Open interest 1d change (-804.70).

**Placebo check:** moon-phase inputs rank 5 and 61 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Return 1h, Correlation to BTC 7d, Variance ratio (Hurst proxy), VIX 5d change, Regression projection 3d->1d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 280 | 9.74 | 0.06 |
| 1 | 280 | 5.53 | -4.20 |
| 2 | 280 | 7.63 | 1.89 |
| 3 | 290 | 2.30 | -1.90 |
| 4 | 200 | 3.88 | 1.73 |
| 5 | 1240 | -0.54 | -1.79 |
| 6 | 630 | 2.84 | -3.26 |
| 7 | 570 | 1.16 | -2.00 |
| 8 | 460 | 9.46 | 1.14 |
| 9 | 360 | 3.21 | 1.34 |
| 10 | 600 | -0.64 | -2.25 |
| 11 | 1340 | -0.17 | -1.98 |
| 12 | 440 | 8.85 | 0.30 |
| 13 | 550 | -2.90 | -2.44 |
| 14 | 350 | 2.10 | 1.79 |
| 15 | 1610 | 2.32 | -1.92 |
| 16 | 1610 | 0.67 | -1.71 |
| 17 | 1610 | 1.09 | -1.98 |
| 18 | 3290 | -0.89 | -1.63 |
| 19 | 520 | 2.43 | 1.46 |
| 20 | 520 | 10.38 | 0.81 |
| 21 | 600 | 8.67 | -3.74 |
| 22 | 540 | 8.25 | 1.69 |
| 23 | 780 | 0.68 | -1.94 |
| 24 | 460 | 4.42 | 1.63 |
| 25 | 1310 | 3.25 | -1.95 |
| 26 | 630 | -3.84 | -1.89 |
| 27 | 560 | -0.52 | -2.01 |
| 28 | 470 | 3.80 | -2.47 |
| 29 | 350 | 5.53 | 1.77 |
| 30 | 1350 | 11.38 | 0.48 |
| 31 | 1380 | 9.12 | -3.00 |
| 32 | 1370 | 3.40 | -0.81 |
| 33 | 2310 | -2.90 | -2.10 |
| 34 | 1660 | 7.26 | 0.46 |
| 35 | 6440 | 0.72 | -1.79 |
| 36 | 4060 | 2.73 | -2.38 |
| 37 | 2320 | -2.90 | -1.99 |
| 38 | 2180 | 9.88 | -0.28 |
| 39 | 2570 | 8.37 | 0.11 |
| 40 | 560 | 12.22 | 0.65 |
| 41 | 560 | 6.68 | -3.57 |
| 42 | 570 | 9.32 | 2.01 |
| 43 | 870 | -0.63 | -2.05 |
| 44 | 470 | 3.63 | 1.46 |
| 45 | 2340 | 0.72 | -2.04 |
| 46 | 1450 | 2.85 | -1.96 |
| 47 | 910 | -0.18 | -2.13 |
| 48 | 900 | 10.75 | 0.25 |
| 49 | 660 | 5.45 | 0.90 |
| 50 | 340 | 12.58 | 1.24 |
| 51 | 460 | 12.62 | -3.84 |
| 52 | 400 | 5.52 | 1.50 |
| 53 | 510 | -0.92 | -2.06 |
| 54 | 270 | 9.00 | 1.26 |
| 55 | 1420 | -0.09 | -1.77 |
| 56 | 330 | 0.09 | -1.49 |
| 57 | 320 | 0.26 | -2.01 |
| 58 | 320 | 9.43 | -2.04 |
| 59 | 210 | 6.55 | 1.63 |
| 60 | 5210 | 4.08 | -1.56 |
| 61 | 6700 | 1.31 | -1.65 |
| 62 | 2490 | 10.45 | 0.38 |
| 63 | 2830 | 14.80 | -3.18 |
| 64 | 3310 | 10.84 | 0.58 |
| 65 | 620 | 7.45 | -2.03 |
| 66 | 1140 | -0.40 | -0.49 |
| 67 | 480 | -0.10 | -2.16 |
| 68 | 440 | 11.34 | 0.60 |
| 69 | 320 | 4.76 | 1.37 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 93 signals passed** clearly; 17 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Stablecoin supply 7d change | buy high, sell low | 0.6 | 2.6 | +153% |
| Wikipedia crypto attention | buy high, sell low | 1.5 | 1.4 | +85% |
| Halving cycle cos | buy high, sell low | 0.7 | 1.4 | +84% |
| Wikipedia attention 7d change | buy high, sell low | 0.5 | 1.4 | +82% |
| DeFi TVL 7d change | buy high, sell low | 1.0 | 0.3 | +16% |
| Ichimoku cloud distance | buy high, sell low | 0.8 | 0.2 | +10% |
| Donchian position | buy high, sell low | 0.1 | 0.8 | +39% |
| Return 7d | buy high, sell low | 0.7 | 0.1 | +3% |
| Weekday sin | sell high, buy low | 0.3 | 0.5 | +29% |
| MACD hist | buy high, sell low | 0.4 | 0.3 | +16% |
| Elliott phase cos | buy high, sell low vs other coins | 0.0 | 0.7 | +6% |
| Weekday cos | sell high, buy low | 0.1 | 0.7 | +41% |
| BTC implied vol (DVOL) | sell high, buy low | 0.4 | 0.2 | +6% |
| US dollar 5d change | sell high, buy low | 0.5 | 0.0 | +3% |
| S&P 500 5d return | buy high, sell low | 0.5 | 0.0 | +1% |
| Funding 7d avg | buy high, sell low vs other coins | 0.1 | 0.0 | +0% |
| Funding carry vs market | buy high, sell low vs other coins | 0.1 | 0.0 | +0% |

**Screen A/B** (half the swarms evolve on screened signals, half on all of them): screened: 1278 genomes, 7.47 luck checks failed on average, 13 beat the null, 0 passed all, best val score 0.69; all signals: 1362 genomes, 3.21 luck checks failed on average, 816 beat the null, 0 passed all, best val score 1.89.
