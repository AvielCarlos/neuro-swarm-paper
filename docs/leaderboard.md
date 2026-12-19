# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.74.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +7.5% | 1.97 | 8.1% |
| Buy & hold, all 20 equal weight | -39.3% | -3.87 | 50.7% |
| Buy & hold, BTC | -42.8% | -4.84 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Bot styles 18 (formula) | formula | 2.83 | 2.28 | 3.37 | 0.19 | 9.8% | +13.1% | 3.18 | 7.8% | 92% | -0.08 | 34% |
| 2 | past best | formula | 2.74 | 2.79 | 2.70 | 0.30 | 8.3% | +4.6% | 1.19 | 8.6% | 83% | -0.01 | 37% |
| 3 | past best | formula | 2.59 | 2.48 | 2.71 | 0.23 | 8.1% | +7.1% | 1.69 | 8.8% | 75% | 0.04 | 39% |
| 4 | past best | formula | 2.31 | 2.00 | 2.62 | 0.14 | 7.4% | +4.3% | 1.15 | 7.7% | 92% | -0.00 | 35% |
| 5 | past best | formula | 1.76 | 1.90 | 1.63 | 0.12 | 8.6% | +8.2% | 1.90 | 7.8% | 100% | 0.08 | 39% |
| 6 | Bot styles 18 (formula) | formula | 1.79 | 1.64 | 1.93 | 0.09 | 9.2% | +6.8% | 1.67 | 7.9% | 92% | 0.07 | 38% |
| 7 | Bot styles 18 (formula) | formula | 2.16 | 1.96 | 2.36 | 0.13 | 7.7% | +3.2% | 0.95 | 7.5% | 83% | 0.00 | 33% |
| 8 | Bot styles 18 (formula) | formula | 2.30 | 2.36 | 2.23 | 0.20 | 8.9% | -3.6% | -0.72 | 10.9% | 83% | 0.01 | 38% |
| 9 | No mirror 4h 78 (formula) | formula | 2.53 | 2.56 | 2.50 | 0.24 | 7.2% | +2.7% | 0.88 | 7.1% | 83% | 0.01 | 29% |
| 10 | Bot styles 18 (formula) | formula | 2.21 | 2.20 | 2.21 | 0.17 | 8.7% | -3.7% | -0.75 | 11.1% | 75% | 0.01 | 37% |
| 11 | Bot styles 18 (formula) | formula | 2.21 | 2.10 | 2.33 | 0.15 | 9.1% | -6.2% | -1.23 | 14.5% | 83% | 0.01 | 41% |
| 12 | past best | formula | 2.40 | 2.98 | 1.82 | 0.34 | 8.7% | +4.1% | 1.08 | 8.6% | 75% | 0.00 | 36% |
| 13 | Bot styles 18 (formula) | formula | 2.34 | 2.25 | 2.42 | 0.18 | 14.0% | -4.7% | -0.44 | 17.4% | 83% | 0.01 | 64% |
| 14 | Bot styles 18 (formula) | formula | 2.18 | 2.10 | 2.25 | 0.15 | 8.4% | +3.2% | 0.96 | 7.2% | 83% | -0.03 | 33% |
| 15 | Bot styles 18 (formula) | formula | 2.03 | 1.85 | 2.21 | 0.12 | 7.1% | +6.0% | 1.69 | 7.2% | 83% | 0.02 | 32% |

Across all 2100 hall-of-fame genomes: median test Sharpe -2.63, 17% positive. Correlation between validation score and test Sharpe: -0.26 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Wikipedia crypto attention | 1.00 |
| Distance from 7d mean | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| S&P 500 5d return | 1.00 |
| Nasdaq 5d return | 1.00 |
| Moon phase sin (placebo) | 1.00 |
| Regression slope 14d | 1.00 |
| VIX level | 1.00 |
| 10y yield 5d change | 0.92 |
| Spot ETF net flows 5d | 0.90 |
| News: Fed & macro | 0.81 |
| Options skew 25d | 0.73 |
| Headline volume 24h | 0.73 |
| DeFi TVL 7d change | 0.72 |
| BTC hash rate 14d change | 0.72 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.5% return, Sharpe 1.97, max drawdown 8.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.24·[(News: Regulation - News: Hacks & exploits)] -28.26·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.01·[(News: Regulation - News: Adoption & partnerships)] -1.08·[max(News: Regulation, BTC implied vol (DVOL))] | 2.83 | 92% | +13.1% | 3.18 |
| 2 | -0.71·[max(S&P 500 5d return, S&P 500 20d return)] -11.69·[S&P 500 5d return] -1.96·[(US dollar 5d change - Nasdaq 5d return)] -0.26·[(S&P 500 5d return - US dollar 5d change)] | 2.74 | 83% | +4.6% | 1.19 |
| 3 | +1.78·[max(Wikipedia attention 7d change, S&P 500 5d return)] -10.60·[S&P 500 5d return] -1.38·[min(US dollar 5d change, US dollar 5d change)] +0.17·[Wikipedia attention 7d change × Wikipedia crypto attention] | 2.59 | 75% | +7.1% | 1.69 |
| 4 | +1.35·[min(Fear & Greed level, Fear & Greed level)] -11.93·[S&P 500 5d return] -1.16·[Fear & Greed level × Moon phase sin (placebo)] +0.18·[max(Nasdaq 5d return, Moon phase cos (placebo))] | 2.31 | 92% | +4.3% | 1.15 |
| 5 | -0.27·[min(XS rank 30d return, DI+ minus DI-)] -9.18·[(Nasdaq 5d return - VIX level)] -1.35·[(VIX level - OBV trend)] +0.07·[Weekday sin] | 1.76 | 100% | +8.2% | 1.90 |
| 6 | +1.19·[min(News tone shift (24h vs 7d), OBV trend)] -15.13·[(Nasdaq 5d return - VIX level)] +1.63·[(Distance from 7d mean - S&P 500 5d return)] -1.14·[(Funding rate - Open interest 1d change)] | 1.79 | 92% | +6.8% | 1.67 |
| 7 | +2.67·[Fear & Greed level when Wikipedia crypto attention > 0] -21.91·[S&P 500 5d return] +0.08·[Spot ETF net flows 5d × Return 4h] -1.18·[Moon phase sin (placebo) when VIX level > 0] | 2.16 | 83% | +3.2% | 0.95 |
| 8 | +3.13·[Correlation to BTC 7d] -27.61·[(S&P 500 5d return - News tone shift (24h vs 7d))] -0.14·[Funding 7d avg] -0.11·[Long/short account ratio × Fear & Greed level] | 2.30 | 83% | -3.6% | -0.72 |
| 9 | +0.08·[Daily pivot distance × 10y yield 5d change] -11.69·[S&P 500 5d return] +0.44·[Moon phase sin (placebo) when Weekday sin > 0] -1.51·[US dollar 5d change] | 2.53 | 83% | +2.7% | 0.88 |
| 10 | +1.27·[Wikipedia crypto attention × XS rank 1d return] -28.12·[(S&P 500 5d return - News tone shift (24h vs 7d))] +0.71·[max(News: Adoption & partnerships, Halving cycle cos)] -0.90·[max(News: Fed & macro, Halving cycle sin)] | 2.21 | 75% | -3.7% | -0.75 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -9.6% return, Sharpe -5.79, max drawdown 11.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +4.53·Funding carry -2.29·Trend-following -2.09·Cascade fade -0.91·Momentum rotation +0.87·Grid | 4h swing | 0.45 | 50% | -8.0% | -5.97 |
| 2 | +3.06·Funding carry -2.15·Cascade fade -2.09·Trend-following -0.96·Pairs / relative value +0.92·Moving-average trend | 4h swing | 0.44 | 50% | -14.0% | -7.76 |
| 3 | +14.49·DCA (buy the dip) -9.42·Cascade fade +6.97·Funding carry +5.59·Pairs / relative value -4.54·Short-term reversal | Recent year 1h | 1.38 | 50% | -14.2% | -4.27 |
| 4 | +2.96·Funding carry -1.69·Trend-following -0.89·Cascade fade -0.88·Pairs / relative value -0.83·Moving-average trend | 4h swing | 0.45 | 67% | -9.3% | -5.15 |
| 5 | +6.18·Funding carry -3.15·Trend-following -1.88·Cascade fade -1.64·Momentum rotation -0.94·DCA (buy the dip) | 4h swing | 0.24 | 50% | -2.6% | -2.24 |
| 6 | +5.88·Funding carry -5.21·Trend-following -1.50·Cascade fade -0.82·Momentum rotation +0.76·Pairs / relative value | 4h swing | 0.49 | 50% | -8.6% | -4.91 |
| 7 | +4.56·Funding carry -2.57·Trend-following -1.92·Pairs / relative value -0.66·Cascade fade -0.65·RSI reversion | 4h swing | 0.37 | 58% | -7.9% | -4.89 |
| 8 | +3.54·Funding carry -2.08·Trend-following -1.39·Cascade fade -1.21·Grid -0.68·Pairs / relative value | 4h swing | 0.27 | 50% | -11.6% | -6.44 |
| 9 | +14.35·DCA (buy the dip) +6.40·Moving-average trend -6.18·Cascade fade +5.21·Momentum rotation -3.92·Short-term reversal | Recent year 1h | 0.57 | 17% | -15.6% | -4.76 |
| 10 | +5.76·Funding carry -3.94·Trend-following -2.37·Cascade fade -1.84·Momentum rotation -1.45·Pairs / relative value | 4h swing | 0.60 | 58% | -8.8% | -4.33 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -19.5% | -19.3% | -14.1% | -18.5% |
| Core 1h twin (all 1h) | +6.6% | +5.7% | +6.5% | +6.5% |
| Core 1h triplet (all 1h) | -10.0% | -10.1% | -9.5% | -9.6% |
| Bot styles (all 1h) | +7.7% | +8.2% | +8.8% | +7.1% |
| 4h swing (all 4h) | -12.1% | -11.1% | -13.6% | -12.9% |
| 4h swing twin (all 4h) | -1.5% | -0.3% | +0.9% | -1.8% |
| Majors 1h (majors 1h) | -16.3% | -15.9% | -18.0% | -16.0% |
| Majors 4h (majors 4h) | -6.0% | -5.5% | -0.9% | -7.9% |
| Alts 1h (alts 1h) | -7.1% | -4.0% | +1.2% | -11.7% |
| Alts 4h (alts 4h) | -10.4% | -8.5% | -9.5% | -10.0% |
| Recent year 1h (all 1h recent) | -14.4% | -13.7% | +0.2% | -13.9% |
| Recent year 4h (all 4h recent) | -2.0% | -0.4% | -0.6% | -2.7% |
| Recent majors (majors 1h recent) | -7.2% | -6.3% | -8.1% | -7.1% |
| Recent alts (alts 1h recent) | +1.2% | +1.4% | +6.3% | +1.7% |
| No mirror 1h (all 1h) | +3.5% | +4.0% | +2.4% | +5.1% |
| No mirror 4h (all 4h) | +3.7% | +3.9% | +3.4% | +4.0% |

Species teams on the test window: neural +1.1%; formula +7.5%; style -9.6%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 8 | +2.90% | 1.89x |
| Implied minus realised vol | high | 8 | -2.45% | 1.39x |
| Hacker News crypto attention | high | 9 | -1.25% | 1.34x |
| News: Adoption & partnerships | high | 13 | +1.24% | 0.78x |
| BTC implied vol (DVOL) | low | 28 | -0.96% | 0.98x |
| News: Fed & macro | high | 11 | +0.92% | 0.78x |
| Implied minus realised vol | low | 21 | -0.61% | 1.69x |
| News: ETF & institutional | high | 15 | +0.52% | 0.63x |
| News: Hacks & exploits | high | 11 | +0.50% | 0.49x |
| News tone shift (24h vs 7d) | high | 8 | +0.46% | 0.56x |
| News: Lawsuits & fraud | high | 15 | -0.37% | 0.56x |
| News: Regulation | high | 12 | -0.30% | 0.65x |
| BTC implied vol (DVOL) | high | 29 | +0.23% | 1.21x |
| Hacker News crypto attention | low | 25 | +0.15% | 0.65x |

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.34 | 3.44 | 1.11 |
| formula | 2.96 | 3.47 | 2.04 |
| style | -1.09 | -0.76 | 1.27 |

## What works with what (ledger after 4 batch(es), older votes fade)

Worked best together: Moon phase cos (placebo) + S&P 500 5d return (+115.46); News tone shift (24h vs 7d) + S&P 500 5d return (+108.11); Funding carry vs market + S&P 500 5d return (+89.57); Moon phase sin (placebo) + S&P 500 5d return (+80.74); Halving cycle cos + S&P 500 5d return (+77.03); S&P 500 5d return + Volatility of volatility (+75.28).

Did not work: S&P 500 20d return + Wikipedia crypto attention (-176.85); Fear & Greed 7d change + S&P 500 20d return (-173.83); Halving cycle sin + S&P 500 20d return (-100.70); S&P 500 20d return + Wikipedia attention 7d change (-88.80); Halving cycle cos + S&P 500 20d return (-80.45); Moon phase sin (placebo) + S&P 500 20d return (-70.12).

**Placebo check:** moon-phase inputs rank 3 and 6 of 93 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: Elliott leg vs prior same-dir, US dollar 5d change, Elliott phase cos, Return 3d, BTC 1d move, Correlation to BTC 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1270 | 15.15 | -1.52 |
| 1 | 1270 | 14.70 | -3.23 |
| 2 | 1260 | 9.38 | -1.19 |
| 3 | 1480 | 0.94 | -1.59 |
| 4 | 1300 | 9.13 | -1.96 |
| 5 | 4260 | -0.62 | -1.10 |
| 6 | 1730 | -0.36 | -1.77 |
| 7 | 1460 | 2.75 | -0.14 |
| 8 | 1420 | 11.97 | -2.24 |
| 9 | 1180 | 10.00 | -0.67 |
| 10 | 1760 | -0.90 | -2.33 |
| 11 | 4550 | -0.36 | -0.61 |
| 12 | 1490 | 13.61 | -1.53 |
| 13 | 1440 | 13.92 | -2.06 |
| 14 | 1310 | 7.29 | -1.12 |
| 15 | 3000 | 1.83 | -1.65 |
| 16 | 3000 | -0.90 | -2.31 |
| 17 | 2940 | 0.93 | -1.65 |
| 18 | 5040 | 1.05 | 1.43 |
| 19 | 1050 | 8.57 | -0.89 |
| 20 | 1150 | 13.09 | -1.43 |
| 21 | 1130 | 15.75 | -3.33 |
| 22 | 1120 | 9.99 | -1.70 |
| 23 | 1590 | 1.39 | -0.56 |
| 24 | 1090 | 8.38 | -1.32 |
| 25 | 3710 | -0.44 | 0.05 |
| 26 | 1310 | 0.04 | -2.17 |
| 27 | 1160 | 2.44 | -1.67 |
| 28 | 1150 | 10.86 | -1.66 |
| 29 | 940 | 6.15 | -1.30 |
| 30 | 1920 | 13.32 | -2.80 |
| 31 | 1940 | 12.07 | -2.47 |
| 32 | 1920 | 10.95 | -2.44 |
| 33 | 2690 | 0.59 | -1.41 |
| 34 | 2640 | 8.42 | -1.63 |
| 35 | 6030 | -0.54 | -0.17 |
| 36 | 2470 | -0.05 | -1.24 |
| 37 | 1840 | -0.90 | -1.86 |
| 38 | 1840 | 13.39 | -3.13 |
| 39 | 1810 | 7.35 | -2.39 |
| 40 | 740 | 9.14 | -0.19 |
| 41 | 750 | 12.67 | -3.09 |
| 42 | 740 | 9.53 | -1.39 |
| 43 | 820 | -0.90 | -1.63 |
| 44 | 560 | 8.43 | -0.38 |
| 45 | 4790 | -0.34 | 0.61 |
| 46 | 900 | -0.90 | -2.84 |
| 47 | 830 | 0.73 | -1.57 |
| 48 | 830 | 10.26 | -1.92 |
| 49 | 590 | 8.43 | -0.54 |
| 50 | 2070 | 18.21 | -2.04 |
| 51 | 2090 | 28.74 | -4.71 |
| 52 | 770 | 11.94 | -1.63 |
| 53 | 950 | 1.86 | -1.07 |
| 54 | 650 | 12.71 | -1.63 |
| 55 | 3290 | 2.92 | 0.18 |
| 56 | 1930 | 0.62 | -3.00 |
| 57 | 1330 | 4.97 | -1.79 |
| 58 | 1330 | 12.16 | -3.24 |
| 59 | 1120 | 14.48 | -2.06 |
| 60 | 3320 | 0.74 | -1.98 |
| 61 | 5810 | 1.72 | 0.24 |
| 62 | 2330 | 13.20 | -2.21 |
| 63 | 5800 | 25.16 | -3.71 |
| 64 | 2650 | 13.05 | -2.14 |
| 65 | 2190 | 0.25 | -1.44 |
| 66 | 3800 | 2.55 | -0.07 |
| 67 | 1580 | 5.28 | -1.63 |
| 68 | 4080 | 18.63 | 0.35 |
| 69 | 1450 | 13.53 | -0.96 |
| 70 | 1790 | 20.62 | -2.17 |
| 71 | 2310 | 22.03 | -3.58 |
| 72 | 1560 | -0.18 | -2.84 |
| 73 | 2920 | 0.02 | -0.07 |
| 74 | 920 | 10.38 | -1.74 |
| 75 | 1330 | 10.24 | -1.30 |
| 76 | 1260 | 9.60 | -2.53 |
| 77 | 1560 | 1.06 | -2.17 |
| 78 | 3650 | 3.21 | 0.76 |
| 79 | 1160 | 10.34 | -1.75 |
