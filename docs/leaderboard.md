# Overnight research leaderboard

History 2020-01-03 to 2026-10-23 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-23 to 2026-12-22** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.32.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.1% | 2.86 | 4.8% |
| Buy & hold, all 50 equal weight | -44.9% | -4.67 | 49.9% |
| Buy & hold, BTC | -44.7% | -5.12 | 49.6% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Bot styles 19 (crossbred) | neural | 1.69 | 1.70 | 1.67 | 0.18 | 15.3% | +17.4% | 3.77 | 7.2% | 65% | -0.04 | 43% |
| 2 | 4h swing 22 (chop) | neural | 1.57 | 1.49 | 1.66 | 0.11 | 12.7% | -0.7% | -0.04 | 15.0% | 69% | 0.14 | 48% |
| 3 | 4h swing 22 (chop) | neural | 1.89 | 2.16 | 1.62 | 0.41 | 16.7% | +9.2% | 2.13 | 7.8% | 65% | -0.11 | 48% |
| 4 | Recent year 4h 55 (formula) | formula | 1.57 | 1.59 | 1.56 | 0.25 | 14.9% | +15.0% | 4.37 | 4.7% | 70% | -0.19 | 28% |
| 5 | Core 1h 4 (crossbred) | neural | 1.90 | 1.89 | 1.92 | 0.27 | 13.6% | +3.9% | 1.09 | 11.5% | 69% | 0.05 | 47% |
| 6 | Core 1h 4 (crossbred) | neural | 1.90 | 2.43 | 1.38 | 0.57 | 13.5% | +14.7% | 3.66 | 5.1% | 69% | -0.00 | 48% |
| 7 | Recent alts 66 (formula) | formula | 1.46 | 1.78 | 1.14 | 0.35 | 20.2% | +19.4% | 4.76 | 5.2% | 67% | -0.24 | 33% |
| 8 | Bot styles 19 (crossbred) | neural | 1.75 | 2.00 | 1.49 | 0.32 | 13.4% | -6.6% | -1.63 | 17.3% | 65% | 0.11 | 49% |
| 9 | Core 1h 4 (crossbred) | neural | 1.24 | 0.96 | 1.52 | 0.02 | 11.6% | +8.1% | 2.08 | 10.2% | 59% | 0.04 | 47% |
| 10 | 4h swing 22 (chop) | neural | 1.76 | 1.66 | 1.86 | 0.17 | 13.6% | +9.7% | 2.63 | 7.9% | 74% | -0.10 | 47% |
| 11 | Core 1h 4 (crossbred) | neural | 1.58 | 2.09 | 1.07 | 0.37 | 13.1% | +6.2% | 1.58 | 9.0% | 67% | -0.01 | 48% |
| 12 | Core 1h triplet 14 (crossbred) | neural | 1.73 | 1.51 | 1.95 | 0.12 | 13.7% | +14.2% | 3.47 | 4.8% | 65% | -0.02 | 48% |
| 13 | 4h swing 24 (crossbred) | neural | 1.81 | 1.99 | 1.63 | 0.32 | 14.2% | +7.9% | 1.93 | 9.1% | 69% | -0.05 | 47% |
| 14 | No mirror 1h 74 (crossbred) | neural | 1.61 | 1.54 | 1.68 | 0.13 | 12.7% | -0.1% | 0.10 | 8.1% | 67% | 0.08 | 46% |
| 15 | Core 1h triplet 14 (crossbred) | neural | 1.61 | 1.60 | 1.62 | 0.14 | 15.7% | +10.0% | 2.50 | 7.2% | 69% | 0.01 | 46% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.67, 56% positive. Correlation between validation score and test Sharpe: 0.03 (near zero means validation skill did not carry forward).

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
| Fear & Greed 7d change | 1.00 |
| MACD hist | 1.00 |
| S&P 500 5d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| VIX level | 1.00 |
| Daily pivot distance | 1.00 |
| Funding 7d avg | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +11.5% return, Sharpe 4.37, max drawdown 3.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.67·[Stablecoin supply 7d change × Regression slope 14d] -13.99·[(Nasdaq 5d return - Fear & Greed level)] -0.60·[News: Adoption & partnerships when News tone 24h > 0] +0.78·[max(10y yield 5d change, Halving cycle cos)] | 1.57 | 70% | +15.0% | 4.37 |
| 2 | +0.24·[Skewness 7d when Autocorrelation 3d > 0] +0.48·[Donchian position × US dollar 5d change] -32.06·[(Nasdaq 5d return - Fear & Greed level)] -1.03·[max(Open interest 1d change, VIX level)] | 1.46 | 67% | +19.4% | 4.76 |
| 3 | -0.80·[max(S&P 500 20d return, Hacker News crypto attention)] +0.50·[max(Weekday sin, Elliott leg vs prior same-dir)] -20.04·[(Nasdaq 5d return - Fear & Greed level)] -0.45·[(Permutation entropy 2d - Relative strength 1d)] | 1.54 | 67% | +13.8% | 4.30 |
| 4 | -0.12·[(Market dispersion - Fear & Greed level)] -29.03·[Funding carry vs market] -0.54·[Moon phase cos (placebo) when Daily pivot distance > 0] | 1.91 | 67% | -6.4% | -3.84 |
| 5 | +1.00·[min(Market dispersion, Halving cycle cos)] +0.30·[BTC 1h move when Wikipedia attention 7d change > 0] -32.73·[(10y yield 5d change - Fear & Greed level)] -0.79·[min(Headline volume 24h, Volatility of volatility)] | 1.88 | 74% | +16.7% | 4.78 |
| 6 | +0.23·[max(Moon phase cos (placebo), BTC implied vol (DVOL))] +1.35·[min(Kurtosis 7d, Open interest 1d change)] -29.87·[(S&P 500 5d return - Fear & Greed level)] | 1.40 | 67% | +14.4% | 3.68 |
| 7 | +1.13·[Skewness 7d × US dollar 5d change] -0.07·[Spot ETF net flows 5d] -48.89·[(10y yield 5d change - Fear & Greed level)] -0.39·[Wikipedia crypto attention when Open interest 1d change > 0] | 1.83 | 69% | +16.4% | 4.63 |
| 8 | -0.86·[Headline volume 24h × Distance from 7d mean] -10.83·[(Fear & Greed 7d change - Fear & Greed level)] +1.03·[10y yield 5d change when Variance ratio (Hurst proxy) > 0] -3.37·[Funding rate × Fear & Greed 7d change] | 2.00 | 65% | +5.4% | 2.24 |
| 9 | -0.47·[Wikipedia attention 7d change when Buying pressure 24h > 0] +1.70·[max(Correlation to BTC 7d, Weekday sin)] -29.04·[(Nasdaq 5d return - Fear & Greed level)] +0.20·[(Long/short account ratio - Volatility of volatility)] | 1.37 | 61% | +20.2% | 4.68 |
| 10 | -0.68·[max(Wikipedia crypto attention, Buying pressure 1h)] +1.73·[max(Fear & Greed 7d change, Permutation entropy 2d)] -29.87·[(S&P 500 5d return - Fear & Greed level)] | 1.31 | 63% | +16.3% | 4.13 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +2.7% return, Sharpe 2.89, max drawdown 1.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +65.78·Funding carry +8.37·Trend-following -6.66·Momentum rotation +4.50·Moving-average trend +2.70·Pairs / relative value | Majors 4h | 1.19 | 52% | +2.0% | 1.53 |
| 2 | +69.26·Funding carry +8.50·Moving-average trend +8.15·Trend-following -3.80·Momentum rotation +3.64·Cascade fade | Majors 4h | 0.93 | 46% | +5.4% | 2.45 |
| 3 | +2.25·Trend-following +1.89·DCA (buy the dip) +0.55·Cascade fade +0.51·Short-term reversal -0.51·Breakout | Alts 1h | 1.03 | 50% | +2.8% | 1.47 |
| 4 | +69.04·Funding carry +8.84·Moving-average trend +8.06·Trend-following +2.75·Pairs / relative value +2.36·Cascade fade | Majors 4h | 1.13 | 50% | +4.7% | 2.70 |
| 5 | +1.76·Trend-following +1.52·DCA (buy the dip) +0.90·Pairs / relative value +0.64·Momentum rotation -0.51·Moving-average trend | Alts 1h | 0.73 | 50% | -2.6% | -1.44 |
| 6 | +1.54·Moving-average trend +0.79·Pairs / relative value +0.72·Mean reversion -0.71·Funding carry +0.64·Trend-following | Majors 1h | 0.22 | 48% | +9.9% | 2.71 |
| 7 | +2.68·DCA (buy the dip) -0.78·Momentum rotation -0.67·Cascade fade -0.53·Mean reversion +0.44·RSI reversion | Bot styles | 0.82 | 52% | -19.3% | -5.21 |
| 8 | +1.26·Trend-following +1.03·Cascade fade +0.97·Moving-average trend -0.19·Pairs / relative value -0.16·Momentum rotation | No mirror 4h | 0.63 | 54% | +50.4% | 4.15 |
| 9 | +68.34·Funding carry -7.96·Momentum rotation +7.94·Trend-following +6.33·Moving-average trend +3.20·Mean reversion | Majors 4h | 0.68 | 44% | +5.0% | 2.71 |
| 10 | +1.89·Moving-average trend -1.23·Funding carry +1.21·Trend-following -0.69·Momentum rotation +0.59·Mean reversion | Majors 1h | 0.39 | 50% | +11.4% | 3.95 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +8.9% | +9.9% | +6.2% | +9.3% |
| Core 1h twin (all 1h) | +16.4% | +16.6% | +10.1% | +17.4% |
| Core 1h triplet (all 1h) | +12.0% | +12.2% | +8.7% | +12.7% |
| Bot styles (all 1h) | +4.8% | +4.3% | +5.1% | +4.6% |
| 4h swing (all 4h) | +6.1% | +6.9% | +2.8% | +6.9% |
| 4h swing twin (all 4h) | +4.9% | +5.2% | +2.9% | +5.0% |
| Majors 1h (majors 1h) | -0.2% | +0.1% | -3.2% | +0.1% |
| Majors 4h (majors 4h) | +4.3% | +6.1% | +6.7% | +4.2% |
| Alts 1h (alts 1h) | +3.1% | +5.2% | +0.1% | +3.5% |
| Alts 4h (alts 4h) | +4.1% | +4.7% | +0.7% | +4.6% |
| Recent year 1h (all 1h recent) | +6.2% | +5.6% | +2.0% | +6.4% |
| Recent year 4h (all 4h recent) | +8.8% | +8.8% | +8.3% | +8.8% |
| Recent majors (majors 1h recent) | +4.4% | +4.8% | +12.7% | +3.7% |
| Recent alts (alts 1h recent) | +15.9% | +15.7% | +16.0% | +15.9% |
| No mirror 1h (all 1h) | +3.0% | +3.1% | +1.1% | +3.5% |
| No mirror 4h (all 4h) | +5.8% | +6.3% | +6.7% | +5.4% |

Species teams on the test window: neural +9.0%; formula +11.5%; style +2.7%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| News tone 24h | high | 5 | +2.16% | 0.95x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| Implied minus realised vol | low | 22 | -0.67% | 1.87x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| Headline volume 24h | high | 60 | +0.59% | 1.52x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News: Lawsuits & fraud | high | 113 | +0.33% | 1.16x |
| News: Adoption & partnerships | high | 103 | +0.33% | 1.16x |
| News tone shift (24h vs 7d) | low | 20 | -0.29% | 1.67x |
| Stablecoin supply 7d change | high | 33 | +0.29% | 0.65x |
| News: ETF & institutional | high | 121 | +0.27% | 1.10x |
| Headline volume 24h | low | 6 | -0.26% | 0.78x |
| Hacker News crypto attention | low | 93 | -0.19% | 1.04x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1487 |
| val drawdown | big losses in practice | 2437 |
| exposure | barely trading | 729 |
| months won | one lucky month carrying the rest | 2394 |
| up and down markets | only winning in one market direction | 1774 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 274 |
| t-stat | returns not clearly above zero | 2898 |
| both coin groups | edge on only a few coins | 1782 |
| early and late | edge in only one stretch of time | 2279 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3179 |
| beats null | scores luck alone reaches on scrambled history | 2889 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.53 (Sharpe 0.70); Core 1h triplet reached val score -2.89 (Sharpe 0.31); 4h swing twin reached val score -1.62 (Sharpe 0.90); Majors 1h reached val score -2.61 (Sharpe -0.35). **The bar for real genomes: val score above -1.53.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.32 | 2.05 | 1.54 |
| formula | 3.68 | 2.54 | -0.25 |
| style | 3.26 | 0.67 | -1.80 |

## What works with what (ledger after 40 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+8.47); Market dispersion + S&P 500 5d return (+3.73); Funding carry vs market + S&P 500 5d return (+1.17); S&P 500 5d return + XS rank 1d return (+1.11); BTC on-chain transactions 7d change + S&P 500 5d return (+0.75); News tone shift (24h vs 7d) + S&P 500 5d return (+0.74).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3501.96); 10y yield 5d change + Moon phase sin (placebo) (-2163.02); 10y yield 5d change + Open interest 1d change (-1735.75); 10y yield 5d change + VIX 5d change (-1597.65); 10y yield 5d change + Wikipedia attention 7d change (-1497.36); 10y yield 5d change + Fear & Greed 7d change (-1268.24).

**Placebo check:** moon-phase inputs rank 5 and 76 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Correlation to BTC 7d, VIX 5d change, Variance ratio (Hurst proxy), Regression projection 3d->1d, BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 470 | 9.53 | -2.34 |
| 1 | 490 | 7.28 | -4.33 |
| 2 | 480 | 7.57 | -2.26 |
| 3 | 730 | -0.29 | -2.74 |
| 4 | 400 | 0.59 | -0.63 |
| 5 | 1770 | 1.38 | -2.26 |
| 6 | 1250 | -1.90 | -2.37 |
| 7 | 810 | 1.69 | -2.57 |
| 8 | 800 | 12.11 | -3.78 |
| 9 | 590 | -0.65 | -0.93 |
| 10 | 1110 | 0.59 | -2.44 |
| 11 | 1510 | 2.45 | -2.46 |
| 12 | 710 | 9.83 | -2.22 |
| 13 | 720 | -2.90 | -2.89 |
| 14 | 520 | 2.05 | -0.73 |
| 15 | 940 | -2.90 | -2.34 |
| 16 | 950 | 1.60 | -2.45 |
| 17 | 940 | 0.50 | -2.24 |
| 18 | 1750 | 1.21 | -1.29 |
| 19 | 280 | 5.92 | -0.32 |
| 20 | 400 | 10.50 | -2.03 |
| 21 | 480 | 9.29 | -4.35 |
| 22 | 390 | 7.80 | -0.53 |
| 23 | 570 | -1.23 | -2.30 |
| 24 | 350 | 1.11 | -0.70 |
| 25 | 1590 | -0.23 | -2.03 |
| 26 | 850 | -0.24 | -1.95 |
| 27 | 640 | -2.90 | -2.78 |
| 28 | 510 | 2.65 | -1.57 |
| 29 | 370 | 2.83 | -1.36 |
| 30 | 1820 | 13.21 | -3.22 |
| 31 | 1860 | 6.59 | -4.56 |
| 32 | 1830 | 5.82 | -2.01 |
| 33 | 4020 | 0.45 | -1.49 |
| 34 | 2850 | 6.17 | -1.00 |
| 35 | 5500 | -0.50 | -2.08 |
| 36 | 3850 | 0.69 | -0.57 |
| 37 | 1870 | -2.90 | -2.65 |
| 38 | 1870 | 12.41 | -2.55 |
| 39 | 2200 | 7.16 | -1.10 |
| 40 | 440 | 9.28 | -1.37 |
| 41 | 580 | 5.67 | -4.34 |
| 42 | 530 | 6.67 | -1.93 |
| 43 | 680 | 0.25 | -1.71 |
| 44 | 450 | 5.60 | -0.67 |
| 45 | 2610 | -0.15 | -1.72 |
| 46 | 1440 | -0.50 | -2.31 |
| 47 | 850 | 0.41 | -2.12 |
| 48 | 840 | 10.80 | -3.87 |
| 49 | 640 | 4.92 | -1.18 |
| 50 | 310 | 16.46 | -3.28 |
| 51 | 370 | 22.80 | -4.97 |
| 52 | 260 | 14.30 | -3.94 |
| 53 | 270 | 5.09 | -2.40 |
| 54 | 190 | 11.32 | -1.59 |
| 55 | 1760 | 5.50 | -0.54 |
| 56 | 1200 | 5.26 | -4.16 |
| 57 | 790 | 2.51 | -2.50 |
| 58 | 790 | 11.29 | -2.15 |
| 59 | 580 | 14.21 | -1.84 |
| 60 | 5130 | 6.65 | -2.76 |
| 61 | 6030 | 6.03 | -1.11 |
| 62 | 2320 | 15.46 | -3.23 |
| 63 | 3060 | 10.91 | -5.06 |
| 64 | 3040 | 16.89 | -3.69 |
| 65 | 690 | 1.00 | -2.40 |
| 66 | 1290 | 2.94 | -0.76 |
| 67 | 590 | 2.55 | -2.36 |
| 68 | 460 | 16.76 | -2.55 |
| 69 | 330 | 12.28 | -2.85 |
| 70 | 390 | 10.72 | -2.72 |
| 71 | 470 | 9.25 | -4.63 |
| 72 | 630 | -2.28 | -2.52 |
| 73 | 1000 | 1.32 | -1.70 |
| 74 | 260 | 3.15 | -0.75 |
| 75 | 300 | 0.49 | -2.88 |
| 76 | 300 | 7.60 | -1.92 |
| 77 | 310 | 0.44 | -1.98 |
| 78 | 1440 | 2.22 | -1.67 |
| 79 | 190 | 4.38 | -1.38 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.49). **0 of 106 signals passed** clearly; 16 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| 10y yield 5d change | sell high, buy low | 2.8 | 0.5 | +24% |
| Hour cos | buy high, sell low | 2.3 | 1.0 | +63% |
| Market dispersion | buy high, sell low | 2.1 | 0.7 | +46% |
| Long/short account ratio | sell high, buy low | 1.9 | 0.9 | +8% |
| Variance ratio (Hurst proxy) | sell high, buy low | 2.0 | 0.6 | +33% |
| BTC 1h move | sell high, buy low | 1.4 | 1.1 | +66% |
| Halving cycle cos | buy high, sell low | 1.4 | 1.0 | +62% |
| Stablecoin supply 7d change | buy high, sell low | 0.5 | 1.2 | +79% |
| BTC implied vol (DVOL) | sell high, buy low | 1.2 | 0.5 | +14% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.3 | 1.4 | +70% |
| VIX level | buy high, sell low | 0.4 | 1.1 | +52% |
| Elliott phase cos | buy high, sell low | 1.4 | 0.1 | +2% |
| Funding 7d avg | sell high, buy low | 0.6 | 0.5 | +16% |
| Donchian position | buy high, sell low | 0.7 | 0.3 | +15% |
| Distance from 7d mean | buy high, sell low | 0.4 | 0.5 | +27% |
| News: Regulation | sell high, buy low | 0.4 | 0.4 | +19% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it): with: 1200 genomes, 8.57 luck checks failed on average, 16 beat the null, 0 passed all, their 40 best by practice score made a median +9.4% on the test (85% positive), best val score -0.5; without: 1200 genomes, 9.0 luck checks failed on average, 3 beat the null, 0 passed all, their 40 best by practice score made a median +4.1% on the test (75% positive), best val score -1.05.
