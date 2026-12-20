# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.73.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +3.6% | 1.40 | 5.1% |
| Buy & hold, all 20 equal weight | -41.4% | -4.21 | 50.7% |
| Buy & hold, BTC | -44.3% | -5.10 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.13 | 2.43 | 1.82 | 0.02 | 10.8% | -9.8% | -3.97 | 12.5% | 89% | 0.11 | 47% |
| 2 | Majors 4h 39 (crossbred) | neural | 2.37 | 2.91 | 1.84 | 0.08 | 11.8% | +3.6% | 1.03 | 6.1% | 92% | -0.01 | 47% |
| 3 | past best | neural | 2.07 | 2.04 | 2.10 | 0.01 | 10.8% | -2.4% | -0.73 | 10.0% | 92% | 0.08 | 47% |
| 4 | past best | neural | 1.93 | 1.85 | 2.02 | 0.00 | 11.6% | +12.0% | 3.20 | 4.8% | 89% | -0.12 | 47% |
| 5 | past best | neural | 2.13 | 2.58 | 1.67 | 0.04 | 14.0% | +14.5% | 3.51 | 5.6% | 87% | -0.13 | 47% |
| 6 | past best | neural | 1.84 | 1.95 | 1.73 | 0.00 | 10.3% | -7.6% | -2.56 | 12.6% | 82% | 0.13 | 46% |
| 7 | 4h swing 24 (crossbred) | neural | 1.73 | 1.63 | 1.83 | 0.00 | 12.3% | -10.5% | -3.18 | 14.6% | 89% | 0.18 | 48% |
| 8 | past best | neural | 2.26 | 1.99 | 2.54 | 0.01 | 10.9% | -7.9% | -2.24 | 13.1% | 82% | 0.22 | 47% |
| 9 | Core 1h 4 (crossbred) | neural | 2.24 | 2.57 | 1.92 | 0.03 | 12.4% | +14.2% | 3.41 | 5.4% | 92% | -0.11 | 47% |
| 10 | No mirror 4h 76 (chop) | neural | 1.96 | 1.74 | 2.18 | 0.00 | 10.4% | -10.8% | -3.16 | 16.3% | 95% | 0.18 | 44% |
| 11 | past best | neural | 1.90 | 2.05 | 1.75 | 0.01 | 15.6% | -10.9% | -2.97 | 15.0% | 87% | 0.23 | 46% |
| 12 | past best | neural | 1.89 | 1.90 | 1.89 | 0.00 | 13.6% | -6.9% | -2.11 | 12.5% | 82% | 0.17 | 49% |
| 13 | past best | neural | 1.80 | 1.78 | 1.82 | 0.00 | 13.8% | -6.9% | -2.25 | 10.9% | 89% | 0.19 | 45% |
| 14 | past best | neural | 2.02 | 1.82 | 2.21 | 0.00 | 13.1% | +8.2% | 2.32 | 6.7% | 89% | -0.00 | 48% |
| 15 | past best | neural | 1.88 | 1.77 | 1.99 | 0.00 | 12.6% | +18.2% | 4.02 | 5.3% | 87% | -0.15 | 47% |

Across all 1939 hall-of-fame genomes: median test Sharpe -0.68, 44% positive. Correlation between validation score and test Sharpe: -0.29 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| S&P 500 5d return | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| 10y yield 5d change | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Distance from 7d mean | 1.00 |
| VIX level | 1.00 |
| Funding carry vs market | 1.00 |
| Fibonacci level gap | 0.99 |
| Trend 30d (vol-scaled) | 0.95 |
| Regression slope 3d | 0.90 |
| Skewness 7d | 0.90 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +14.7% return, Sharpe 4.51, max drawdown 3.9%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 1.88 | 84% | +23.6% | 4.79 |
| 2 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.52 | 61% | +15.3% | 3.21 |
| 3 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.24 | 66% | +5.5% | 1.38 |
| 4 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.49 | 71% | +12.7% | 3.43 |
| 5 | +1.00·[min(Market dispersion, Halving cycle cos)] +0.30·[BTC 1h move when Wikipedia attention 7d change > 0] -32.73·[(10y yield 5d change - Fear & Greed level)] -0.79·[min(Headline volume 24h, Volatility of volatility)] | 0.61 | 50% | +15.4% | 4.47 |
| 6 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.23 | 61% | -7.8% | -1.79 |
| 7 | -0.65·[min(Regression slope 14d, BTC 1d move)] -0.09·[max(Return 1d, Regression slope 3d)] -41.47·[(10y yield 5d change - Wikipedia crypto attention)] -2.25·[(Fear & Greed level - Moon phase sin (placebo))] | 1.42 | 71% | +0.2% | 0.16 |
| 8 | +1.10·[Regression slope 14d when Options skew 25d > 0] -1.18·[Fibonacci level gap when Weekday cos > 0] -34.99·[(10y yield 5d change - Wikipedia crypto attention)] +1.10·[VIX level] | 1.44 | 68% | +2.1% | 0.71 |
| 9 | -11.39·[(10y yield 5d change - Wikipedia crypto attention)] +1.16·[min(Volatility of volatility, Fear & Greed level)] -0.62·[Autocorrelation 3d] +3.75·[max(News tone shift (24h vs 7d), Elliott phase cos)] | 1.14 | 68% | +0.0% | 0.12 |
| 10 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.29 | 66% | -2.1% | -0.50 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -7.3% return, Sharpe -5.80, max drawdown 8.4%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -13.58·Funding carry -5.08·Trend-following +3.43·Moving-average trend +2.83·Mean reversion +1.42·Pairs / relative value | Past best | 0.53 | 53% | -11.9% | -5.59 |
| 2 | -12.17·Funding carry -6.64·Trend-following +3.13·Moving-average trend +2.05·Pairs / relative value +1.84·Mean reversion | Past best | 0.41 | 50% | -12.0% | -5.68 |
| 3 | +21.85·Funding carry -11.37·Trend-following +7.64·Moving-average trend +3.53·Mean reversion +2.36·Momentum rotation | Past best | 0.75 | 55% | +0.5% | 0.58 |
| 4 | +11.66·Funding carry -9.01·Trend-following +6.38·Moving-average trend +2.40·DCA (buy the dip) +1.33·Mean reversion | Past best | 0.57 | 50% | -7.1% | -6.00 |
| 5 | +12.71·Funding carry -10.65·Trend-following +3.29·Moving-average trend -1.80·Cascade fade -1.52·Grid | Past best | 0.37 | 47% | -6.4% | -5.63 |
| 6 | +22.12·Funding carry -8.91·Trend-following +3.52·Moving-average trend +1.26·Momentum rotation -1.21·Cascade fade | Past best | 0.60 | 61% | -11.3% | -4.84 |
| 7 | +13.35·Funding carry -10.99·Trend-following +4.71·Moving-average trend -3.93·Cascade fade +3.48·Mean reversion | Past best | 0.38 | 58% | -7.8% | -4.90 |
| 8 | -11.87·Funding carry -6.11·Trend-following +4.59·Moving-average trend +2.96·Pairs / relative value +2.78·Mean reversion | Past best | 0.27 | 50% | -11.1% | -5.75 |
| 9 | +50.59·Funding carry +5.45·Moving-average trend +0.96·DCA (buy the dip) -0.94·Momentum rotation +0.87·Mean reversion | Past best | 0.69 | 61% | +5.3% | 4.18 |
| 10 | -9.70·Funding carry -4.72·Trend-following +3.91·Moving-average trend +2.20·Mean reversion +1.63·Pairs / relative value | Past best | 0.39 | 55% | -11.0% | -5.83 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +7.4% | +8.1% | +9.4% | +7.1% |
| Core 1h twin (all 1h) | -0.4% | +0.4% | +3.0% | -0.3% |
| Core 1h triplet (all 1h) | +1.9% | +3.4% | +3.4% | +1.4% |
| Bot styles (all 1h) | +3.5% | +3.4% | +3.2% | +2.9% |
| 4h swing (all 4h) | -6.9% | -4.6% | -2.3% | -8.6% |
| 4h swing twin (all 4h) | +3.2% | +4.4% | +0.3% | +3.7% |
| Majors 1h (majors 1h) | -1.9% | +0.3% | -0.2% | -2.0% |
| Majors 4h (majors 4h) | +11.0% | +12.1% | +7.1% | +13.2% |
| Alts 1h (alts 1h) | +3.5% | +1.7% | +0.3% | +3.9% |
| Alts 4h (alts 4h) | +0.1% | +1.2% | +7.1% | -2.9% |
| Recent year 1h (all 1h recent) | -8.6% | -9.0% | -11.8% | -9.6% |
| Recent year 4h (all 4h recent) | -12.9% | -13.4% | -14.8% | -11.5% |
| Recent majors (majors 1h recent) | -15.1% | -14.2% | -12.3% | -17.3% |
| Recent alts (alts 1h recent) | -12.8% | -9.5% | -11.0% | -13.2% |
| No mirror 1h (all 1h) | +4.4% | +6.5% | +7.8% | +4.2% |
| No mirror 4h (all 4h) | -11.1% | -10.2% | -10.6% | -11.0% |

Species teams on the test window: neural +3.6%; formula +14.7%; style -7.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| Headline volume 24h | high | 60 | +0.61% | 1.33x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| Hacker News crypto attention | high | 23 | -0.34% | 1.24x |
| News: Lawsuits & fraud | high | 107 | +0.24% | 1.01x |
| News: Adoption & partnerships | high | 102 | +0.24% | 0.98x |
| News: ETF & institutional | high | 121 | +0.17% | 0.94x |
| News tone shift (24h vs 7d) | low | 19 | -0.16% | 1.48x |
| BTC implied vol (DVOL) | high | 33 | +0.14% | 1.26x |
| Hacker News crypto attention | low | 75 | -0.10% | 0.89x |
| News: Hacks & exploits | high | 96 | +0.10% | 0.99x |

## Luck filter (every check a genome must pass before it can go live)

3178 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1607 |
| val drawdown | big losses in practice | 668 |
| exposure | barely trading | 401 |
| months won | one lucky month carrying the rest | 1722 |
| up and down markets | only winning in one market direction | 805 |
| deflated Sharpe | best-of-many-tries luck | 3165 |
| enough trades | too few bets to judge | 55 |
| t-stat | returns not clearly above zero | 2520 |
| both coin groups | edge on only a few coins | 778 |
| early and late | edge in only one stretch of time | 1797 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3175 |
| beats null | scores luck alone reaches on scrambled history | 2309 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.14 (Sharpe 0.27); Core 1h triplet reached val score -1.85 (Sharpe 0.47); 4h swing twin reached val score -2.64 (Sharpe -0.80); Majors 1h reached val score -1.29 (Sharpe 0.79). **The bar for real genomes: val score above -1.29.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.09 | 2.12 | 1.78 |
| formula | 2.38 | 1.61 | 1.33 |
| style | 1.13 | -0.12 | 0.81 |

## What works with what (ledger after 21 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+185.76); Fear & Greed 7d change + S&P 500 5d return (+127.47); Halving cycle sin + S&P 500 5d return (+127.46); Market dispersion + S&P 500 5d return (+88.71); Funding carry vs market + S&P 500 5d return (+54.19); S&P 500 5d return + Stablecoin supply 7d change (+46.56).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-2554.94); 10y yield 5d change + VIX 5d change (-1961.02); 10y yield 5d change + S&P 500 5d return (-1726.15); 10y yield 5d change + Moon phase sin (placebo) (-1672.69); 10y yield 5d change + US dollar 5d change (-1291.83); Nasdaq 5d return + US dollar 5d change (-1215.65).

**Placebo check:** moon-phase inputs rank 6 and 26 of 93 (attention 1.00 / 0.10). A high rank would mean genomes are fitting noise.

Least used: News tone 24h, Autocorrelation 3d, Wikipedia attention 7d change, Elliott phase cos, Relative strength 7d, ADX trend strength.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 720 | 11.11 | -0.85 |
| 1 | 830 | 4.86 | -3.38 |
| 2 | 750 | 10.49 | 0.32 |
| 3 | 1030 | 2.37 | -2.26 |
| 4 | 720 | 7.32 | 0.77 |
| 5 | 2420 | 3.34 | -1.54 |
| 6 | 660 | 0.30 | -1.68 |
| 7 | 590 | -2.10 | -2.80 |
| 8 | 600 | 11.19 | -0.94 |
| 9 | 400 | 7.14 | -0.11 |
| 10 | 660 | -0.40 | -1.60 |
| 11 | 2540 | -0.74 | -1.66 |
| 12 | 600 | 9.94 | -0.96 |
| 13 | 610 | -0.84 | -1.85 |
| 14 | 420 | 7.97 | -0.17 |
| 15 | 2820 | 2.11 | -1.65 |
| 16 | 2820 | 1.06 | -1.28 |
| 17 | 2770 | 1.02 | -1.68 |
| 18 | 5880 | 1.34 | -1.19 |
| 19 | 1060 | 8.18 | 0.43 |
| 20 | 990 | 10.84 | -0.99 |
| 21 | 990 | 10.79 | -3.51 |
| 22 | 980 | 12.36 | -0.29 |
| 23 | 1530 | 1.22 | -1.63 |
| 24 | 980 | 7.10 | 1.01 |
| 25 | 2800 | -0.74 | -1.60 |
| 26 | 1300 | 0.24 | -1.39 |
| 27 | 1010 | 7.58 | -2.06 |
| 28 | 950 | 5.53 | -2.80 |
| 29 | 790 | 5.85 | 0.61 |
| 30 | 950 | 8.24 | -0.99 |
| 31 | 950 | 6.13 | -3.40 |
| 32 | 940 | 3.19 | -0.57 |
| 33 | 1230 | 2.10 | -1.69 |
| 34 | 910 | 7.59 | -0.27 |
| 35 | 5570 | -1.16 | -1.58 |
| 36 | 2800 | -0.07 | -1.41 |
| 37 | 1930 | -2.90 | -2.44 |
| 38 | 1750 | 12.24 | -1.05 |
| 39 | 2010 | 7.03 | 0.62 |
| 40 | 660 | 11.94 | -0.87 |
| 41 | 660 | 6.45 | -3.78 |
| 42 | 660 | 10.37 | -0.48 |
| 43 | 750 | -0.88 | -1.79 |
| 44 | 530 | 7.44 | 0.59 |
| 45 | 3280 | -0.30 | -1.70 |
| 46 | 810 | 3.61 | -1.25 |
| 47 | 730 | 0.10 | -1.91 |
| 48 | 730 | 11.68 | -1.26 |
| 49 | 530 | 6.43 | 0.55 |
| 50 | 1240 | 15.55 | -0.15 |
| 51 | 1450 | 6.01 | -3.83 |
| 52 | 1410 | 19.95 | -0.42 |
| 53 | 1950 | 3.94 | -1.25 |
| 54 | 1330 | 13.02 | -0.70 |
| 55 | 2910 | 2.25 | -1.59 |
| 56 | 1810 | 5.45 | -1.24 |
| 57 | 1190 | 10.11 | -3.07 |
| 58 | 1170 | 12.43 | -2.38 |
| 59 | 1010 | 14.25 | 0.21 |
| 60 | 1410 | 6.58 | -1.21 |
| 61 | 4500 | -0.30 | -1.60 |
| 62 | 1060 | 10.66 | -0.07 |
| 63 | 1240 | 14.71 | -3.49 |
| 64 | 910 | 14.29 | -0.22 |
| 65 | 2800 | 1.66 | -1.87 |
| 66 | 4330 | 5.87 | -0.49 |
| 67 | 1710 | 7.55 | -2.94 |
| 68 | 1750 | 14.60 | -0.51 |
| 69 | 1750 | 15.61 | -0.06 |
| 70 | 1130 | 12.35 | -0.98 |
| 71 | 1140 | 11.56 | -3.44 |
| 72 | 1800 | -1.33 | -1.27 |
| 73 | 2740 | -1.34 | -1.57 |
| 74 | 950 | 7.12 | 0.51 |
| 75 | 1350 | 1.29 | -1.78 |
| 76 | 1180 | 14.18 | 0.76 |
| 77 | 1650 | 2.33 | -1.74 |
| 78 | 3750 | 0.72 | -0.91 |
| 79 | 1100 | 8.56 | 0.16 |
