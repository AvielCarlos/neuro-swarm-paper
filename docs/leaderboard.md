# Overnight research leaderboard

History 2025-03-14 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (6 blocks spread across bull, bear and sideways markets), the other 13 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe -0.90.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -15.3% | -3.12 | 23.0% |
| Buy & hold, all 20 equal weight | -39.7% | -3.93 | 50.7% |
| Buy & hold, BTC | -43.4% | -4.94 | 51.3% |

## Top genomes (ranked by validation, then scored on test)

| Rank | Island | Generation | Val Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Neutrality gene | Avg exposure |
|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | 0 | 3.99 | 12.5% | +0.1% | 0.24 | 20.8% | 100% | 0.04 | 0.00 | 61% |
| 2 | past best | 0 | 4.40 | 9.8% | -12.6% | -2.44 | 20.4% | 100% | 0.11 | 0.00 | 45% |
| 3 | past best | 0 | 3.91 | 6.1% | -19.5% | -4.79 | 21.1% | 100% | 0.31 | 0.00 | 38% |
| 4 | past best | 0 | 4.14 | 5.3% | -17.2% | -4.19 | 21.3% | 100% | 0.20 | 0.00 | 39% |
| 5 | past best | 0 | 4.00 | 8.9% | -13.8% | -3.14 | 20.4% | 100% | 0.16 | 0.00 | 39% |
| 6 | 29 (crossbred) | 50 | 4.54 | 19.2% | -16.7% | -2.08 | 22.1% | 100% | 0.28 | 0.00 | 64% |
| 7 | 28 (chop) | 30 | 3.86 | 18.2% | -19.6% | -2.66 | 23.8% | 100% | 0.27 | 0.00 | 62% |
| 8 | past best | 0 | 4.27 | 13.2% | -11.5% | -1.87 | 20.0% | 100% | 0.11 | 0.00 | 58% |
| 9 | 19 (crossbred) | 710 | 3.92 | 17.5% | -7.1% | -0.61 | 22.0% | 100% | 0.15 | 0.00 | 79% |
| 10 | past best | 0 | 3.72 | 17.1% | +1.6% | 0.45 | 20.6% | 100% | 0.17 | 0.00 | 74% |
| 11 | past best | 0 | 3.42 | 6.7% | -18.4% | -5.04 | 20.5% | 100% | 0.21 | 0.00 | 31% |
| 12 | 59 (crossbred) | 420 | 3.64 | 8.2% | -18.4% | -4.20 | 20.4% | 100% | 0.30 | 0.00 | 43% |
| 13 | past best | 0 | 4.10 | 18.2% | -6.1% | -0.55 | 20.5% | 100% | 0.21 | 0.00 | 79% |
| 14 | 59 (crossbred) | 190 | 3.34 | 7.4% | -18.5% | -4.19 | 20.7% | 100% | 0.32 | 0.00 | 42% |
| 15 | 42 (chop) | 30 | 3.58 | 17.8% | -16.3% | -2.19 | 20.0% | 100% | 0.23 | 0.00 | 66% |

Across all 2099 hall-of-fame genomes: median test Sharpe -2.01, 22% positive. Correlation between validation score and test Sharpe: -0.57 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Fear & Greed 7d change | 1.00 |
| MACD hist | 1.00 |
| S&P 500 5d return | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Regression slope 3d | 1.00 |
| Fibonacci level gap | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| 10y yield 5d change | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 1.00 |
| Moon phase sin (placebo) | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Skewness 7d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +9.2% return, Sharpe 2.29, max drawdown 7.3%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.25·[max(Regression projection 14d->3d, Volatility of volatility)] -16.25·[(Nasdaq 5d return - VIX level)] +1.17·[max(Kaufman efficiency, VIX 5d change)] -1.10·[min(Halving cycle cos, S&P 500 20d return)] | 2.23 | 100% | +10.7% | 2.04 |
| 2 | +0.13·[(Kurtosis 7d - Trend 30d (vol-scaled))] -12.53·[max(S&P 500 5d return, 10y yield 5d change)] +1.33·[min(Permutation entropy 2d, Halving cycle cos)] -0.60·[VIX level] | 2.77 | 100% | +8.4% | 2.09 |
| 3 | -0.22·[(Skewness 7d - Same-hour seasonality 60d)] -11.02·[max(10y yield 5d change, S&P 500 5d return)] -0.18·[Halving cycle cos × Regression projection 14d->3d] +0.21·[Correlation to BTC 7d when Kurtosis 7d > 0] | 2.79 | 100% | +10.2% | 2.26 |
| 4 | +0.28·[max(XS rank 30d return, Volatility regime)] -14.01·[(Nasdaq 5d return - VIX level)] +0.43·[max(Weekday cos, Fibonacci level gap)] | 1.79 | 100% | +9.3% | 2.01 |
| 5 | -0.67·[Fear & Greed level × Ichimoku cloud distance] -13.70·[max(S&P 500 5d return, Fear & Greed level)] -0.35·[Halving cycle sin × Wikipedia attention 7d change] +0.31·[Market dispersion × Wikipedia crypto attention] | 2.25 | 100% | +6.6% | 1.79 |
| 6 | +1.35·[min(Fear & Greed level, Fear & Greed level)] -11.93·[S&P 500 5d return] -1.16·[Fear & Greed level × Moon phase sin (placebo)] +0.18·[max(Nasdaq 5d return, Moon phase cos (placebo))] | 1.93 | 100% | +4.9% | 1.30 |
| 7 | +0.20·[Halving cycle cos] -13.64·[S&P 500 5d return when S&P 500 20d return > 0] +1.14·[max(Moon phase sin (placebo), Fear & Greed level)] -2.19·[(Moon phase cos (placebo) - Skewness 7d)] | 2.29 | 100% | +5.4% | 1.95 |
| 8 | +1.71·[Halving cycle cos when US dollar 5d change > 0] -12.04·[S&P 500 5d return] -0.37·[Fear & Greed level × Halving cycle sin] +0.19·[min(Fear & Greed 7d change, S&P 500 5d return)] | 2.92 | 83% | +4.8% | 1.24 |
| 9 | -0.71·[max(S&P 500 5d return, S&P 500 20d return)] -11.69·[S&P 500 5d return] -1.96·[(US dollar 5d change - Nasdaq 5d return)] -0.26·[(S&P 500 5d return - US dollar 5d change)] | 2.72 | 67% | +5.3% | 1.34 |
| 10 | +0.95·[Halving cycle cos when Volatility of volatility > 0] -13.39·[min(S&P 500 5d return, S&P 500 20d return)] +0.57·[Moon phase sin (placebo) when Moon phase sin (placebo) > 0] -2.00·[Moon phase cos (placebo)] | 1.72 | 100% | -2.9% | -0.96 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +13.7% return, Sharpe 4.43, max drawdown 3.1%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +1.93·Moving-average trend -0.61·DCA (buy the dip) +0.49·Funding carry -0.35·Trend-following -0.27·Cascade fade | No mirror 1h | 0.31 | 33% | +12.4% | 2.06 |
| 2 | -9.09·Cascade fade +8.41·Grid -7.91·Pairs / relative value +7.67·Mean reversion +7.62·Momentum rotation | Bot styles | 3.15 | 17% | -14.1% | -4.61 |
| 3 | +13.98·Grid +7.91·Mean reversion -6.93·Cascade fade +5.22·DCA (buy the dip) +4.77·Short-term reversal | Bot styles | 3.58 | 17% | +0.0% | 0.00 |
| 4 | +13.53·Grid +9.95·DCA (buy the dip) -5.68·Cascade fade +4.81·Mean reversion -4.59·Funding carry | Bot styles | 3.15 | 17% | -0.6% | -0.81 |
| 5 | +4.33·Funding carry -3.85·Momentum rotation -3.56·Moving-average trend +3.55·Trend-following -3.28·Pairs / relative value | 4h swing | 2.57 | 67% | -3.3% | -2.81 |
| 6 | +14.79·Grid +9.33·DCA (buy the dip) -8.34·Cascade fade -5.13·Trend-following +4.39·Momentum rotation | Bot styles | 3.15 | 17% | +0.0% | 0.00 |
| 7 | +11.70·Grid +9.06·DCA (buy the dip) -7.43·Cascade fade +5.78·Short-term reversal +5.26·Momentum rotation | Bot styles | 3.09 | 17% | +0.0% | 0.00 |
| 8 | +21.52·DCA (buy the dip) +14.19·Cascade fade -8.36·Mean reversion -7.70·Momentum rotation -6.07·Grid | Bot styles | 3.43 | 17% | +0.3% | 2.04 |
| 9 | +2.87·Grid -2.80·Momentum rotation -2.59·Cascade fade -1.89·Breakout -1.74·Funding carry | 4h swing twin | 3.21 | 17% | -1.0% | -3.42 |
| 10 | +10.99·Grid -8.78·Cascade fade +8.00·Momentum rotation -5.60·Pairs / relative value +5.37·Mean reversion | Bot styles | 2.93 | 17% | -10.3% | -4.56 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -8.3% | -9.5% | -3.4% | -9.8% |
| Core 1h twin (all 1h) | -10.0% | -9.6% | -7.2% | -14.5% |
| Core 1h triplet (all 1h) | -8.3% | -8.5% | -6.5% | -9.6% |
| Bot styles (all 1h) | -6.1% | -3.4% | -3.5% | -6.5% |
| 4h swing (all 4h) | -17.5% | -17.3% | -16.2% | -17.0% |
| 4h swing twin (all 4h) | -17.2% | -15.7% | -11.6% | -15.1% |
| Majors 1h (majors 1h) | -14.9% | -16.0% | -13.7% | -15.5% |
| Majors 4h (majors 4h) | -18.4% | -18.4% | -17.0% | -18.9% |
| Alts 1h (alts 1h) | -13.1% | -13.9% | -6.9% | -13.6% |
| Alts 4h (alts 4h) | -6.0% | -5.5% | -7.0% | -3.8% |
| Recent year 1h (all 1h recent) | -19.1% | -17.2% | -18.2% | -17.3% |
| Recent year 4h (all 4h recent) | -18.4% | -18.5% | -15.9% | -18.4% |
| Recent majors (majors 1h recent) | -17.9% | -18.3% | -16.7% | -17.8% |
| Recent alts (alts 1h recent) | -15.6% | -14.8% | -13.1% | -15.6% |
| No mirror 1h (all 1h) | -18.7% | -16.3% | -17.2% | -18.5% |
| No mirror 4h (all 4h) | +0.1% | +0.4% | +0.7% | +1.1% |

Species teams on the test window: neural -15.3%; formula +9.2%; style +13.7%.

## What works with what (ledger after 3 batch(es), older votes fade)

Worked best together: S&P 500 20d return + S&P 500 5d return (+227.00); Moon phase cos (placebo) + S&P 500 5d return (+71.89); Correlation to BTC 7d + S&P 500 5d return (+52.89); Moon phase sin (placebo) + S&P 500 5d return (+46.85); Nasdaq 5d return + VIX level (+46.73); Halving cycle cos + S&P 500 5d return (+42.31).

Did not work: S&P 500 20d return + Wikipedia crypto attention (-129.07); Fear & Greed 7d change + S&P 500 20d return (-124.17); S&P 500 20d return + Wikipedia attention 7d change (-87.34); Cascade shock (decaying) + Moon phase sin (placebo) (-67.99); S&P 500 20d return + Weekday cos (-65.93); Halving cycle sin + S&P 500 20d return (-57.19).

**Placebo check:** moon-phase inputs rank 7 and 13 of 70 (attention 1.00 / 1.00). A high rank would mean genomes are fitting noise.

Least used: Return 3d, Market dispersion, Wikipedia attention 7d change, Regression projection 3d->1d, Elliott phase sin, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 470 | 13.76 | 1.66 |
| 1 | 560 | 12.66 | -0.69 |
| 2 | 460 | 8.13 | 2.02 |
| 3 | 380 | -0.25 | -1.46 |
| 4 | 320 | 6.23 | 2.52 |
| 5 | 970 | -0.07 | -1.04 |
| 6 | 720 | -0.03 | -1.95 |
| 7 | 930 | -0.90 | -1.92 |
| 8 | 1100 | 10.11 | 1.27 |
| 9 | 660 | 8.39 | 0.98 |
| 10 | 550 | -0.42 | -1.53 |
| 11 | 740 | 0.46 | -0.99 |
| 12 | 650 | 12.37 | 2.10 |
| 13 | 650 | 3.67 | 1.46 |
| 14 | 440 | 7.85 | 2.31 |
| 15 | 1660 | 0.26 | -1.64 |
| 16 | 1600 | -0.70 | -1.09 |
| 17 | 1610 | 0.29 | -1.21 |
| 18 | 2140 | 1.12 | 1.63 |
| 19 | 860 | 9.97 | 2.71 |
| 20 | 920 | 13.97 | 2.32 |
| 21 | 1090 | 15.57 | -0.73 |
| 22 | 900 | 9.53 | 1.53 |
| 23 | 2000 | 0.48 | -0.98 |
| 24 | 780 | 7.59 | 1.69 |
| 25 | 2010 | -0.12 | -0.83 |
| 26 | 1270 | 0.41 | -0.33 |
| 27 | 520 | 0.88 | -1.05 |
| 28 | 520 | 8.55 | 2.86 |
| 29 | 340 | 7.53 | 2.74 |
| 30 | 1390 | 13.09 | 0.57 |
| 31 | 1360 | 5.88 | -1.23 |
| 32 | 1360 | 11.28 | 0.11 |
| 33 | 910 | -0.20 | -1.55 |
| 34 | 1450 | 7.73 | 0.35 |
| 35 | 2320 | -0.28 | -0.85 |
| 36 | 2030 | 0.56 | -0.70 |
| 37 | 1260 | -0.90 | -2.49 |
| 38 | 1260 | 12.98 | 1.22 |
| 39 | 1010 | 7.65 | 0.41 |
| 40 | 1090 | 10.45 | 1.78 |
| 41 | 1270 | 7.64 | -1.62 |
| 42 | 1090 | 8.95 | 2.82 |
| 43 | 830 | 0.36 | -1.41 |
| 44 | 970 | 7.60 | 2.68 |
| 45 | 1800 | -0.09 | -0.22 |
| 46 | 1270 | 1.18 | -1.05 |
| 47 | 590 | -1.28 | -1.12 |
| 48 | 700 | 10.54 | 1.40 |
| 49 | 390 | 9.07 | 3.44 |
| 50 | 1350 | 16.00 | 2.11 |
| 51 | 1940 | 25.69 | -1.88 |
| 52 | 700 | 13.23 | 1.78 |
| 53 | 550 | 0.48 | -1.43 |
| 54 | 550 | 12.27 | 2.48 |
| 55 | 3110 | 0.75 | -0.67 |
| 56 | 2700 | -0.90 | -1.42 |
| 57 | 1200 | 2.18 | -2.10 |
| 58 | 1230 | 12.91 | 2.26 |
| 59 | 920 | 11.69 | 2.71 |
| 60 | 1050 | 1.32 | -2.22 |
| 61 | 1360 | 0.85 | -0.77 |
| 62 | 1580 | 12.16 | 1.55 |
| 63 | 2980 | 9.73 | -0.57 |
| 64 | 1410 | 12.70 | 0.61 |
| 65 | 690 | 3.42 | -1.93 |
| 66 | 910 | 2.43 | -0.53 |
| 67 | 970 | 2.16 | -1.13 |
| 68 | 1810 | 15.83 | 2.13 |
| 69 | 680 | 12.95 | 2.23 |
| 70 | 1490 | 17.51 | 2.39 |
| 71 | 2790 | 26.78 | -1.83 |
| 72 | 810 | 2.05 | -1.17 |
| 73 | 1080 | 0.54 | -1.37 |
| 74 | 770 | 9.30 | 1.45 |
| 75 | 910 | 9.82 | -0.03 |
| 76 | 910 | 9.31 | 1.11 |
| 77 | 1900 | 2.61 | -1.22 |
| 78 | 2270 | 4.16 | 1.53 |
| 79 | 630 | 9.39 | 0.63 |
