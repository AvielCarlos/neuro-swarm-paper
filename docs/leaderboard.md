# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.76.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +8.1% | 2.12 | 8.1% |
| Buy & hold, all 20 equal weight | -39.2% | -3.85 | 50.7% |
| Buy & hold, BTC | -42.8% | -4.84 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | formula | 2.92 | 2.38 | 3.46 | 0.09 | 9.8% | +12.8% | 3.14 | 7.8% | 92% | -0.08 | 34% |
| 2 | past best | formula | 2.85 | 2.90 | 2.81 | 0.17 | 8.3% | +4.4% | 1.14 | 8.6% | 83% | -0.01 | 37% |
| 3 | past best | formula | 2.71 | 2.59 | 2.84 | 0.12 | 8.1% | +6.9% | 1.64 | 8.8% | 75% | 0.04 | 39% |
| 4 | Bot styles 18 (formula) | formula | 2.73 | 2.16 | 3.29 | 0.07 | 10.5% | +12.1% | 2.87 | 7.7% | 92% | -0.08 | 36% |
| 5 | past best | formula | 2.42 | 2.11 | 2.72 | 0.07 | 7.4% | +4.1% | 1.11 | 7.7% | 92% | -0.00 | 35% |
| 6 | past best | formula | 1.85 | 1.95 | 1.75 | 0.05 | 8.6% | +8.9% | 2.04 | 7.8% | 100% | 0.07 | 39% |
| 7 | No mirror 4h 78 (formula) | formula | 2.37 | 2.04 | 2.69 | 0.06 | 8.0% | +3.1% | 0.89 | 7.8% | 83% | 0.01 | 35% |
| 8 | Bot styles 18 (formula) | formula | 2.07 | 2.16 | 1.98 | 0.07 | 9.1% | +4.3% | 1.00 | 9.5% | 75% | 0.01 | 44% |
| 9 | past best | formula | 2.25 | 2.05 | 2.45 | 0.06 | 7.7% | +3.0% | 0.90 | 7.5% | 83% | 0.00 | 33% |
| 10 | past best | formula | 2.40 | 2.47 | 2.32 | 0.10 | 8.9% | -3.7% | -0.77 | 10.9% | 83% | 0.01 | 38% |
| 11 | past best | formula | 2.32 | 2.19 | 2.46 | 0.07 | 8.3% | +3.0% | 0.91 | 7.2% | 92% | -0.03 | 33% |
| 12 | past best | formula | 2.63 | 2.66 | 2.60 | 0.13 | 7.2% | +2.5% | 0.84 | 7.1% | 83% | 0.01 | 29% |
| 13 | past best | formula | 2.30 | 2.30 | 2.31 | 0.08 | 8.8% | -3.8% | -0.80 | 11.1% | 75% | 0.01 | 37% |
| 14 | past best | formula | 2.31 | 2.20 | 2.42 | 0.07 | 9.2% | -6.4% | -1.27 | 14.5% | 83% | 0.01 | 41% |
| 15 | past best | formula | 2.51 | 3.09 | 1.92 | 0.21 | 8.7% | +3.9% | 1.04 | 8.6% | 75% | 0.00 | 36% |

Across all 1938 hall-of-fame genomes: median test Sharpe -1.44, 24% positive. Correlation between validation score and test Sharpe: -0.17 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Wikipedia crypto attention | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Regression slope 14d | 1.00 |
| S&P 500 5d return | 1.00 |
| VIX level | 1.00 |
| Distance from 7d mean | 1.00 |
| Moon phase sin (placebo) | 1.00 |
| Nasdaq 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| VIX 5d change | 0.80 |
| Fibonacci level gap | 0.80 |
| Daily pivot distance | 0.80 |
| Fear & Greed 7d change | 0.80 |
| MACD hist | 0.80 |
| Regression slope 3d | 0.80 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +8.1% return, Sharpe 2.12, max drawdown 8.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.24·[(News: Regulation - News: Hacks & exploits)] -28.26·[(S&P 500 5d return - Stablecoin supply 7d change)] -1.01·[(News: Regulation - News: Adoption & partnerships)] -1.08·[max(News: Regulation, BTC implied vol (DVOL))] | 2.92 | 92% | +12.8% | 3.14 |
| 2 | -0.71·[max(S&P 500 5d return, S&P 500 20d return)] -11.69·[S&P 500 5d return] -1.96·[(US dollar 5d change - Nasdaq 5d return)] -0.26·[(S&P 500 5d return - US dollar 5d change)] | 2.85 | 83% | +4.4% | 1.14 |
| 3 | +1.78·[max(Wikipedia attention 7d change, S&P 500 5d return)] -10.60·[S&P 500 5d return] -1.38·[min(US dollar 5d change, US dollar 5d change)] +0.17·[Wikipedia attention 7d change × Wikipedia crypto attention] | 2.71 | 75% | +6.9% | 1.64 |
| 4 | -21.09·[(S&P 500 5d return - Stablecoin supply 7d change)] -0.54·[min(News tone 24h, BTC on-chain transactions 7d change)] -1.58·[News: Regulation when Weekday sin > 0] | 2.73 | 92% | +12.1% | 2.87 |
| 5 | +1.35·[min(Fear & Greed level, Fear & Greed level)] -11.93·[S&P 500 5d return] -1.16·[Fear & Greed level × Moon phase sin (placebo)] +0.18·[max(Nasdaq 5d return, Moon phase cos (placebo))] | 2.42 | 92% | +4.1% | 1.11 |
| 6 | -0.27·[min(XS rank 30d return, DI+ minus DI-)] -9.18·[(Nasdaq 5d return - VIX level)] -1.35·[(VIX level - OBV trend)] +0.07·[Weekday sin] | 1.85 | 100% | +8.9% | 2.04 |
| 7 | +1.88·[(Fear & Greed level - US dollar 5d change)] -28.96·[S&P 500 5d return] -0.39·[min(Hacker News crypto attention, Same-hour seasonality 60d)] -1.25·[(Regression slope 14d - Nasdaq 5d return)] | 2.37 | 83% | +3.1% | 0.89 |
| 8 | -1.31·[(Halving cycle cos - Fear & Greed level)] -19.33·[S&P 500 5d return] +0.95·[min(Funding carry vs market, News: Fed & macro)] +1.84·[(Wikipedia crypto attention - US dollar 5d change)] | 2.07 | 75% | +4.3% | 1.00 |
| 9 | +2.67·[Fear & Greed level when Wikipedia crypto attention > 0] -21.91·[S&P 500 5d return] +0.08·[Spot ETF net flows 5d × Return 4h] -1.18·[Moon phase sin (placebo) when VIX level > 0] | 2.25 | 83% | +3.0% | 0.90 |
| 10 | +3.13·[Correlation to BTC 7d] -27.61·[(S&P 500 5d return - News tone shift (24h vs 7d))] -0.14·[Funding 7d avg] -0.11·[Long/short account ratio × Fear & Greed level] | 2.40 | 83% | -3.7% | -0.77 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -5.9% return, Sharpe -4.59, max drawdown 6.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +8.87·Funding carry -4.59·Trend-following -4.51·Cascade fade +3.51·Moving-average trend -1.77·Grid | Bot styles | 1.08 | 83% | -8.7% | -6.05 |
| 2 | +6.87·Funding carry -3.72·Trend-following -3.32·Cascade fade +2.75·Moving-average trend -1.44·RSI reversion | Bot styles | 1.23 | 67% | -10.1% | -6.56 |
| 3 | +7.73·Funding carry -5.57·Cascade fade -3.49·Pairs / relative value +3.28·Moving-average trend +2.29·DCA (buy the dip) | No mirror 1h | 0.94 | 75% | -4.4% | -2.85 |
| 4 | +10.07·Funding carry -6.87·Cascade fade +5.36·Moving-average trend -4.73·Trend-following -2.76·Pairs / relative value | No mirror 1h | 0.62 | 58% | -2.0% | -1.68 |
| 5 | +7.43·Funding carry -5.57·Cascade fade +3.28·Moving-average trend +2.29·DCA (buy the dip) -2.27·Trend-following | No mirror 1h | 0.56 | 83% | -4.3% | -3.03 |
| 6 | +5.52·Funding carry -2.54·Cascade fade -2.39·Trend-following -2.38·Pairs / relative value -1.64·Momentum rotation | Bot styles | 0.86 | 75% | -6.0% | -5.24 |
| 7 | +8.48·Funding carry -5.71·Cascade fade -4.10·Trend-following +1.55·Mean reversion +1.33·Moving-average trend | Bot styles | 0.66 | 50% | -9.1% | -5.79 |
| 8 | +7.71·Funding carry -5.92·Cascade fade -3.94·Trend-following +2.65·Moving-average trend +1.43·DCA (buy the dip) | No mirror 1h | 0.84 | 75% | -4.7% | -3.07 |
| 9 | +6.73·Funding carry -3.64·Trend-following -3.10·Cascade fade +2.75·Moving-average trend -0.93·Pairs / relative value | Bot styles | 0.88 | 83% | -5.9% | -4.34 |
| 10 | +4.60·Funding carry -3.60·Trend-following -3.28·Cascade fade -1.29·Pairs / relative value +0.56·Moving-average trend | Bot styles | 0.72 | 58% | -11.5% | -5.97 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -5.3% | -1.4% | +2.0% | -8.5% |
| Core 1h twin (all 1h) | -0.2% | -0.3% | +1.3% | +0.1% |
| Core 1h triplet (all 1h) | -6.0% | -4.3% | +0.5% | -10.9% |
| Bot styles (all 1h) | +4.5% | +3.5% | +6.1% | +3.8% |
| 4h swing (all 4h) | -11.4% | -9.8% | +0.5% | -13.6% |
| 4h swing twin (all 4h) | -11.2% | -12.0% | -13.3% | -10.7% |
| Majors 1h (majors 1h) | -14.3% | -13.1% | -19.9% | -12.2% |
| Majors 4h (majors 4h) | -2.7% | -6.2% | -4.0% | -2.4% |
| Alts 1h (alts 1h) | -13.9% | -13.0% | -13.9% | -15.2% |
| Alts 4h (alts 4h) | -0.5% | -3.4% | -2.5% | -1.4% |
| Recent year 1h (all 1h recent) | -4.6% | -5.5% | -2.8% | -6.2% |
| Recent year 4h (all 4h recent) | -15.3% | -14.0% | -9.4% | -16.6% |
| Recent majors (majors 1h recent) | -15.7% | -15.7% | -12.7% | -17.7% |
| Recent alts (alts 1h recent) | +6.3% | +6.3% | +9.1% | +5.3% |
| No mirror 1h (all 1h) | -3.6% | -3.7% | -4.2% | -3.2% |
| No mirror 4h (all 4h) | +4.0% | +2.8% | +4.9% | +3.6% |

Species teams on the test window: neural -12.0%; formula +8.1%; style -5.9%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Headline volume 24h | high | 8 | +2.90% | 1.89x |
| Implied minus realised vol | high | 8 | -2.45% | 1.39x |
| Hacker News crypto attention | high | 9 | -1.25% | 1.34x |
| News: Adoption & partnerships | high | 13 | +1.23% | 0.77x |
| BTC implied vol (DVOL) | low | 28 | -0.96% | 0.98x |
| News: Fed & macro | high | 11 | +0.92% | 0.78x |
| Implied minus realised vol | low | 21 | -0.61% | 1.69x |
| News: ETF & institutional | high | 15 | +0.51% | 0.63x |
| News: Hacks & exploits | high | 11 | +0.50% | 0.49x |
| News tone shift (24h vs 7d) | high | 8 | +0.46% | 0.56x |
| News: Lawsuits & fraud | high | 15 | -0.37% | 0.56x |
| News: Regulation | high | 12 | -0.30% | 0.65x |
| BTC implied vol (DVOL) | high | 29 | +0.23% | 1.21x |
| Hacker News crypto attention | low | 25 | +0.15% | 0.65x |

## Luck filter (every check a genome must pass before it can go live)

3178 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1281 |
| val drawdown | big losses in practice | 1498 |
| exposure | barely trading | 727 |
| months won | one lucky month carrying the rest | 2177 |
| up and down markets | only winning in one market direction | 1295 |
| deflated Sharpe | best-of-many-tries luck | 3177 |
| enough trades | too few bets to judge | 339 |
| t-stat | returns not clearly above zero | 3057 |
| both coin groups | edge on only a few coins | 1703 |
| early and late | edge in only one stretch of time | 1771 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3178 |
| beats null | scores luck alone reaches on scrambled history | 2764 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -0.86 (Sharpe 0.51); Core 1h triplet reached val score -1.65 (Sharpe 0.35); 4h swing twin reached val score -1.54 (Sharpe 0.05); Majors 1h reached val score -2.09 (Sharpe -0.91). **The bar for real genomes: val score above -0.86.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.54 | 1.61 | 5.25 |
| formula | 2.53 | 4.22 | 2.07 |
| style | 2.09 | 0.70 | 0.52 |

## What works with what (ledger after 5 batch(es), older votes fade)

Worked best together: News tone shift (24h vs 7d) + S&P 500 5d return (+284.87); Funding carry vs market + S&P 500 5d return (+203.04); Funding 7d avg + S&P 500 5d return (+195.87); Moon phase cos (placebo) + S&P 500 5d return (+181.71); Halving cycle sin + S&P 500 5d return (+164.68); BTC on-chain transactions 7d change + S&P 500 5d return (+146.72).

Did not work: Halving cycle cos + S&P 500 20d return (-256.44); S&P 500 20d return + Trend 30d (vol-scaled) (-175.42); S&P 500 20d return + Wikipedia crypto attention (-175.31); Fear & Greed 7d change + S&P 500 20d return (-174.94); Nasdaq 5d return + S&P 500 20d return (-154.98); DeFi TVL 7d change + US dollar 5d change (-130.30).

**Placebo check:** moon-phase inputs rank 2 and 7 of 93 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: BTC 1d move, Kaufman efficiency, Kurtosis 7d, Wikipedia attention 7d change, Correlation to BTC 7d, Return 3d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 1100 | 11.44 | -0.80 |
| 1 | 1100 | 10.49 | -3.70 |
| 2 | 1100 | 9.55 | -1.58 |
| 3 | 1600 | 0.19 | -1.81 |
| 4 | 1030 | 9.07 | -0.95 |
| 5 | 3560 | -0.48 | -0.14 |
| 6 | 1840 | 0.52 | -1.34 |
| 7 | 1270 | -0.90 | -1.60 |
| 8 | 1280 | 13.95 | -1.50 |
| 9 | 1030 | 8.06 | -0.60 |
| 10 | 700 | -0.31 | -1.18 |
| 11 | 3550 | -0.42 | -0.86 |
| 12 | 650 | 10.81 | -0.71 |
| 13 | 650 | -0.90 | -1.65 |
| 14 | 440 | 7.80 | -0.25 |
| 15 | 2800 | -0.88 | 0.19 |
| 16 | 2830 | 0.20 | -0.15 |
| 17 | 2860 | -0.55 | -0.18 |
| 18 | 4860 | 1.26 | 1.49 |
| 19 | 1020 | 8.02 | -0.92 |
| 20 | 1130 | 10.79 | -0.27 |
| 21 | 1130 | 14.41 | -3.64 |
| 22 | 1140 | 10.16 | -1.27 |
| 23 | 1360 | 0.37 | -1.50 |
| 24 | 1150 | 8.55 | -0.00 |
| 25 | 3770 | -0.47 | -1.46 |
| 26 | 1890 | -0.52 | -0.01 |
| 27 | 1300 | 7.20 | -1.10 |
| 28 | 1310 | 5.42 | -1.69 |
| 29 | 1080 | 9.45 | -1.00 |
| 30 | 1080 | 13.82 | -2.09 |
| 31 | 1080 | 13.52 | -3.99 |
| 32 | 1070 | 5.57 | -2.85 |
| 33 | 1370 | 0.69 | -1.48 |
| 34 | 1000 | 7.11 | -1.44 |
| 35 | 7380 | -0.37 | -1.03 |
| 36 | 3440 | -0.90 | -1.06 |
| 37 | 2390 | -0.90 | -2.30 |
| 38 | 2430 | 13.20 | -2.98 |
| 39 | 2770 | 9.65 | -1.92 |
| 40 | 1330 | 10.95 | -1.14 |
| 41 | 1310 | 10.41 | -3.00 |
| 42 | 1330 | 11.63 | -1.58 |
| 43 | 1830 | 0.85 | -1.04 |
| 44 | 1420 | 9.40 | -0.47 |
| 45 | 4500 | -0.40 | -0.95 |
| 46 | 1810 | 1.62 | 0.41 |
| 47 | 1290 | -0.90 | -2.08 |
| 48 | 1280 | 11.09 | -0.45 |
| 49 | 970 | 6.82 | -0.22 |
| 50 | 3130 | 18.03 | -1.22 |
| 51 | 3240 | 27.41 | -4.39 |
| 52 | 1240 | 13.25 | -1.88 |
| 53 | 1450 | 1.65 | -1.25 |
| 54 | 1250 | 13.70 | -1.64 |
| 55 | 4000 | 4.34 | -0.50 |
| 56 | 1850 | 1.18 | -0.65 |
| 57 | 1490 | 5.62 | -1.44 |
| 58 | 1520 | 11.69 | -1.02 |
| 59 | 1370 | 12.87 | -0.78 |
| 60 | 2580 | 1.18 | -2.22 |
| 61 | 5140 | 1.45 | -1.26 |
| 62 | 1930 | 12.75 | -2.39 |
| 63 | 4960 | 26.78 | -4.45 |
| 64 | 2210 | 13.44 | -2.34 |
| 65 | 2220 | 0.64 | -1.26 |
| 66 | 4320 | 2.09 | 0.15 |
| 67 | 1820 | 6.01 | -1.54 |
| 68 | 4540 | 15.87 | -1.57 |
| 69 | 1720 | 13.46 | -0.54 |
| 70 | 1570 | 17.06 | -0.77 |
| 71 | 2920 | 23.35 | -4.38 |
| 72 | 1310 | -0.28 | 0.12 |
| 73 | 2700 | 3.00 | -1.20 |
| 74 | 810 | 9.56 | -0.56 |
| 75 | 1690 | 12.39 | -0.95 |
| 76 | 1680 | 9.32 | -1.29 |
| 77 | 3170 | 2.75 | -0.25 |
| 78 | 4240 | 1.52 | 1.25 |
| 79 | 1600 | 10.04 | -0.65 |
