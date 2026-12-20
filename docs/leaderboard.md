# Overnight research leaderboard

History 2022-01-19 to 2026-10-20 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-20 to 2026-12-19** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.60.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -5.5% | -1.56 | 12.2% |
| Buy & hold, all 20 equal weight | -40.1% | -4.02 | 50.7% |
| Buy & hold, BTC | -43.1% | -4.89 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | 4h swing 22 (chop) | neural | 2.16 | 1.59 | 2.74 | 0.02 | 10.0% | -14.0% | -3.43 | 20.0% | 76% | 0.34 | 44% |
| 2 | No mirror 4h 79 (crossbred) | neural | 2.25 | 1.96 | 2.54 | 0.06 | 11.1% | -4.4% | -0.89 | 14.7% | 74% | 0.27 | 46% |
| 3 | Alts 1h 44 (crossbred) | neural | 1.74 | 1.75 | 1.73 | 0.03 | 11.7% | +1.8% | 0.60 | 12.3% | 71% | 0.12 | 49% |
| 4 | No mirror 4h 79 (crossbred) | neural | 1.82 | 1.98 | 1.66 | 0.06 | 11.5% | -11.1% | -2.86 | 17.4% | 79% | 0.30 | 41% |
| 5 | Bot styles 19 (crossbred) | neural | 1.70 | 2.17 | 1.24 | 0.09 | 11.5% | -0.2% | 0.06 | 11.4% | 68% | 0.17 | 42% |
| 6 | past best | neural | 1.37 | 1.83 | 0.91 | 0.04 | 12.0% | -7.3% | -2.94 | 9.4% | 68% | 0.14 | 30% |
| 7 | past best | neural | 1.99 | 2.17 | 1.80 | 0.10 | 11.3% | -19.7% | -5.55 | 20.5% | 63% | 0.26 | 35% |
| 8 | Alts 1h 44 (crossbred) | neural | 1.33 | 1.36 | 1.29 | 0.01 | 14.0% | +11.5% | 2.73 | 6.7% | 74% | -0.11 | 47% |
| 9 | Bot styles 19 (crossbred) | neural | 1.93 | 2.47 | 1.39 | 0.17 | 12.9% | +2.6% | 0.75 | 13.5% | 68% | 0.11 | 50% |
| 10 | past best | neural | 1.76 | 2.24 | 1.28 | 0.11 | 13.5% | -19.8% | -5.66 | 20.4% | 68% | 0.27 | 34% |
| 11 | 4h swing 22 (chop) | neural | 1.77 | 1.56 | 1.98 | 0.02 | 11.1% | -16.8% | -4.26 | 20.1% | 74% | 0.26 | 36% |
| 12 | Alts 1h 40 (bull) | neural | 1.85 | 1.92 | 1.79 | 0.05 | 12.1% | -19.3% | -5.52 | 20.1% | 74% | 0.25 | 42% |
| 13 | Bot styles 19 (crossbred) | neural | 1.59 | 2.13 | 1.04 | 0.09 | 14.6% | -11.0% | -3.47 | 12.7% | 74% | 0.22 | 46% |
| 14 | past best | neural | 1.96 | 2.46 | 1.46 | 0.17 | 15.4% | -18.8% | -4.04 | 20.6% | 74% | 0.34 | 45% |
| 15 | 4h swing 24 (crossbred) | neural | 1.76 | 1.54 | 1.98 | 0.02 | 11.5% | -8.9% | -2.35 | 14.5% | 76% | 0.29 | 41% |

Across all 1940 hall-of-fame genomes: median test Sharpe -1.74, 32% positive. Correlation between validation score and test Sharpe: -0.38 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Fear & Greed 7d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Ichimoku cloud distance | 1.00 |
| MACD hist | 1.00 |
| 10y yield 5d change | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Skewness 7d | 1.00 |
| Nasdaq 5d return | 1.00 |
| Distance from 7d mean | 1.00 |
| Regression slope 3d | 0.98 |
| Spot ETF net flows 5d | 0.97 |
| Fibonacci level gap | 0.95 |
| VIX level | 0.95 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.4% return, Sharpe 1.51, max drawdown 6.8%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -11.39·[(10y yield 5d change - Wikipedia crypto attention)] +1.16·[min(Volatility of volatility, Fear & Greed level)] -0.62·[Autocorrelation 3d] +3.75·[max(News tone shift (24h vs 7d), Elliott phase cos)] | 1.23 | 68% | -0.3% | 0.04 |
| 2 | -8.82·[(10y yield 5d change - Wikipedia attention 7d change)] -0.36·[min(News: Fed & macro, Same-hour seasonality 60d)] -0.47·[(Kaufman efficiency - Variance ratio (Hurst proxy))] +0.53·[Regression projection 14d->3d × S&P 500 5d return] | 1.44 | 71% | +12.4% | 3.34 |
| 3 | -0.89·[min(News: Fed & macro, Kurtosis 7d)] +0.81·[S&P 500 20d return when Volatility of volatility > 0] -17.87·[(10y yield 5d change - Wikipedia crypto attention)] | 1.51 | 68% | +1.9% | 0.68 |
| 4 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 0.98 | 63% | +6.3% | 1.56 |
| 5 | -10.58·[(10y yield 5d change - VIX 5d change)] +0.27·[Elliott leg extension] -1.54·[Open interest 1d change] +0.25·[(Skewness 7d - Return 3d)] | 1.28 | 68% | +0.8% | 0.33 |
| 6 | +0.50·[(Elliott phase sin - Weekday sin)] +1.28·[min(Wikipedia attention 7d change, Distance from 7d mean)] -34.51·[(10y yield 5d change - VIX 5d change)] -0.59·[min(Wikipedia crypto attention, Regression projection 3d->1d)] | 1.32 | 71% | -3.5% | -0.62 |
| 7 | +2.87·[min(Distance from 7d mean, BTC on-chain transactions 7d change)] -25.68·[(10y yield 5d change - VIX 5d change)] -0.68·[min(Funding carry vs market, Kurtosis 7d)] -0.13·[VIX 5d change] | 1.37 | 71% | -5.0% | -1.07 |
| 8 | +1.27·[max(XS rank 1d return, Kurtosis 7d)] -0.14·[MACD hist] -35.46·[(10y yield 5d change - Wikipedia crypto attention)] +0.21·[min(Fear & Greed level, MACD hist)] | 1.36 | 68% | +2.4% | 0.67 |
| 9 | -11.26·[Wikipedia attention 7d change] +0.30·[DeFi TVL 7d change] -14.66·[(10y yield 5d change - Moon phase sin (placebo))] | 1.17 | 61% | +2.4% | 0.65 |
| 10 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.10 | 66% | -1.5% | -0.31 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -8.3% return, Sharpe -5.55, max drawdown 9.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +12.71·Funding carry -10.65·Trend-following +3.29·Moving-average trend -1.80·Cascade fade -1.52·Grid | 4h swing twin | 0.68 | 58% | -6.3% | -5.56 |
| 2 | +11.53·Funding carry -11.05·Trend-following +4.37·Moving-average trend -2.17·Cascade fade -1.81·Grid | Past best | 0.56 | 53% | -11.8% | -4.72 |
| 3 | +11.66·Funding carry -9.01·Trend-following +6.38·Moving-average trend +2.40·DCA (buy the dip) +1.33·Mean reversion | Alts 4h | 0.73 | 50% | -7.0% | -5.91 |
| 4 | +13.92·Funding carry -10.39·Trend-following +7.38·Moving-average trend -2.96·Cascade fade +2.54·DCA (buy the dip) | Alts 4h | 0.55 | 55% | -8.4% | -5.05 |
| 5 | +11.51·Funding carry -10.35·Trend-following +6.69·Moving-average trend +1.90·Mean reversion +1.39·Pairs / relative value | Past best | 0.72 | 50% | -8.3% | -5.98 |
| 6 | +15.15·Funding carry -10.51·Trend-following +9.09·Moving-average trend +3.79·Grid +2.68·Mean reversion | Past best | 0.57 | 53% | -1.1% | -1.09 |
| 7 | +13.35·Funding carry -10.99·Trend-following +4.71·Moving-average trend -3.93·Cascade fade +3.48·Mean reversion | Past best | 0.64 | 63% | -7.5% | -4.71 |
| 8 | -11.07·Trend-following +4.66·Moving-average trend -1.82·RSI reversion +1.63·Mean reversion -1.27·Cascade fade | 4h swing twin | 0.44 | 61% | -11.8% | -4.32 |
| 9 | -10.80·Trend-following +9.70·Funding carry +4.06·Moving-average trend -3.99·Cascade fade +2.30·Momentum rotation | Past best | 0.49 | 53% | -10.2% | -5.82 |
| 10 | -10.22·Trend-following +9.55·Funding carry +5.28·Moving-average trend -3.85·Cascade fade +1.18·Mean reversion | Past best | 0.46 | 47% | -8.3% | -5.23 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -10.3% | -9.3% | -13.2% | -10.4% |
| Core 1h twin (all 1h) | -11.3% | -10.7% | -12.6% | -11.0% |
| Core 1h triplet (all 1h) | -9.6% | -9.3% | -14.4% | -7.9% |
| Bot styles (all 1h) | -2.8% | -1.4% | -2.7% | -3.2% |
| 4h swing (all 4h) | -13.2% | -10.8% | -13.6% | -15.4% |
| 4h swing twin (all 4h) | -8.4% | -8.6% | -10.9% | -7.7% |
| Majors 1h (majors 1h) | -4.9% | -5.2% | -3.7% | -4.5% |
| Majors 4h (majors 4h) | -6.1% | -6.3% | -4.6% | -9.2% |
| Alts 1h (alts 1h) | -2.0% | -0.7% | -1.6% | -0.1% |
| Alts 4h (alts 4h) | -1.9% | -0.5% | +1.9% | -2.7% |
| Recent year 1h (all 1h recent) | -12.1% | -10.9% | -15.3% | -12.2% |
| Recent year 4h (all 4h recent) | -3.9% | -3.8% | -7.0% | -2.4% |
| Recent majors (majors 1h recent) | -10.1% | -9.5% | -11.3% | -10.3% |
| Recent alts (alts 1h recent) | -1.7% | -2.9% | -4.9% | -1.5% |
| No mirror 1h (all 1h) | -5.1% | -3.6% | -4.2% | -5.3% |
| No mirror 4h (all 4h) | -9.0% | -7.8% | -12.3% | -7.8% |

Species teams on the test window: neural -5.5%; formula +4.4%; style -8.3%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.25x |
| News tone 24h | high | 5 | +1.88% | 0.75x |
| BTC implied vol (DVOL) | low | 54 | -1.60% | 1.27x |
| Headline volume 24h | high | 36 | +1.08% | 1.37x |
| News tone shift (24h vs 7d) | low | 11 | -1.08% | 1.67x |
| BTC on-chain transactions 7d change | low | 16 | +0.60% | 1.10x |
| Implied minus realised vol | low | 22 | -0.60% | 1.73x |
| News: Lawsuits & fraud | high | 61 | +0.45% | 1.02x |
| News tone shift (24h vs 7d) | high | 22 | +0.45% | 0.82x |
| BTC hash rate 14d change | high | 5 | -0.40% | 0.50x |
| Hacker News crypto attention | high | 23 | -0.34% | 1.24x |
| News: Adoption & partnerships | high | 58 | +0.34% | 1.03x |
| News: Regulation | high | 57 | -0.33% | 1.14x |
| BTC implied vol (DVOL) | high | 33 | +0.14% | 1.26x |
| News: ETF & institutional | high | 60 | +0.13% | 0.90x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1997 |
| val drawdown | big losses in practice | 1124 |
| exposure | barely trading | 467 |
| months won | one lucky month carrying the rest | 2129 |
| up and down markets | only winning in one market direction | 978 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 21 |
| t-stat | returns not clearly above zero | 2964 |
| both coin groups | edge on only a few coins | 952 |
| early and late | edge in only one stretch of time | 2205 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3180 |
| beats null | scores luck alone reaches on scrambled history | 3076 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.93 (Sharpe -0.61); Core 1h triplet reached val score -2.23 (Sharpe 0.58); 4h swing twin reached val score -1.40 (Sharpe 0.51); Majors 1h reached val score -0.97 (Sharpe 0.60). **The bar for real genomes: val score above -0.97.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.96 | 1.73 | 1.56 |
| formula | 3.81 | 0.20 | 0.39 |
| style | 1.74 | -0.23 | 0.48 |

## What works with what (ledger after 14 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+635.71); Halving cycle sin + S&P 500 5d return (+532.78); Fear & Greed 7d change + S&P 500 5d return (+414.36); S&P 500 5d return + Volatility of volatility (+286.75); Market dispersion + S&P 500 5d return (+286.22); Nasdaq 5d return + S&P 500 5d return (+273.69).

Did not work: Skewness 7d + US dollar 5d change (-743.08); 10y yield 5d change + Moon phase sin (placebo) (-394.77); 10y yield 5d change + Wikipedia crypto attention (-343.96); Elliott phase cos + Long/short account ratio (-328.23); S&P 500 20d return + US dollar 5d change (-307.66); Fear & Greed level + Nasdaq 5d return (-307.21).

**Placebo check:** moon-phase inputs rank 16 and 19 of 93 (attention 0.89 / 0.84). A high rank would mean genomes are fitting noise.

Least used: Return 3d, Elliott phase sin, Relative strength 1d, Wikipedia attention 7d change, ADX trend strength, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 530 | 11.41 | -1.57 |
| 1 | 530 | 5.30 | -3.21 |
| 2 | 530 | 10.58 | -0.59 |
| 3 | 590 | -2.90 | -1.66 |
| 4 | 400 | 3.50 | -0.82 |
| 5 | 2470 | 0.66 | -1.66 |
| 6 | 660 | -0.14 | -1.66 |
| 7 | 590 | -2.90 | -2.74 |
| 8 | 590 | 11.77 | -1.23 |
| 9 | 400 | 6.82 | -0.93 |
| 10 | 660 | -0.31 | -1.71 |
| 11 | 2350 | 1.50 | -1.62 |
| 12 | 590 | 10.85 | -1.49 |
| 13 | 600 | 0.63 | -2.23 |
| 14 | 400 | 7.10 | -1.16 |
| 15 | 880 | 2.34 | -1.64 |
| 16 | 900 | 1.03 | -1.66 |
| 17 | 890 | -1.08 | -1.73 |
| 18 | 3510 | -2.03 | -1.36 |
| 19 | 400 | 3.54 | -0.25 |
| 20 | 1220 | 13.93 | -0.69 |
| 21 | 1220 | 9.86 | -3.32 |
| 22 | 1250 | 10.17 | 0.24 |
| 23 | 2100 | -1.65 | -1.71 |
| 24 | 1400 | 5.39 | -0.49 |
| 25 | 3500 | -0.64 | -1.58 |
| 26 | 1660 | 1.36 | -1.06 |
| 27 | 1330 | -2.90 | -1.72 |
| 28 | 1280 | 5.81 | -1.43 |
| 29 | 1170 | 6.14 | -0.97 |
| 30 | 1820 | 11.56 | -1.82 |
| 31 | 1880 | 7.81 | -3.10 |
| 32 | 1840 | 6.93 | -0.39 |
| 33 | 2790 | -0.71 | -1.95 |
| 34 | 2700 | 8.15 | -1.02 |
| 35 | 4620 | -0.71 | -1.49 |
| 36 | 1390 | 3.38 | -1.91 |
| 37 | 1070 | -2.90 | -2.51 |
| 38 | 1070 | 11.56 | -1.76 |
| 39 | 930 | 8.51 | -1.20 |
| 40 | 1270 | 12.43 | -0.69 |
| 41 | 1300 | 6.86 | -3.71 |
| 42 | 1310 | 11.60 | -1.23 |
| 43 | 1750 | 1.83 | -1.74 |
| 44 | 1480 | 7.50 | -0.41 |
| 45 | 4560 | 2.70 | -1.73 |
| 46 | 2190 | 2.71 | -1.16 |
| 47 | 1620 | -0.94 | -1.77 |
| 48 | 1600 | 13.96 | -2.52 |
| 49 | 1590 | 8.10 | -1.01 |
| 50 | 1380 | 22.84 | -1.62 |
| 51 | 2140 | 26.56 | -5.22 |
| 52 | 930 | 15.10 | -0.56 |
| 53 | 1410 | 5.11 | -2.88 |
| 54 | 950 | 15.57 | -1.35 |
| 55 | 2680 | 5.34 | -1.78 |
| 56 | 680 | 7.12 | -1.84 |
| 57 | 610 | 8.49 | -2.20 |
| 58 | 600 | 10.74 | -2.95 |
| 59 | 420 | 11.00 | -2.27 |
| 60 | 3010 | 5.19 | -0.98 |
| 61 | 5040 | 4.49 | -1.90 |
| 62 | 2070 | 13.44 | -1.46 |
| 63 | 2780 | 15.60 | -3.35 |
| 64 | 2300 | 15.01 | -1.89 |
| 65 | 840 | 4.08 | -1.82 |
| 66 | 3020 | 7.45 | -1.80 |
| 67 | 740 | 1.58 | -2.65 |
| 68 | 1060 | 23.52 | -1.55 |
| 69 | 530 | 14.26 | -1.81 |
| 70 | 1210 | 14.37 | -1.74 |
| 71 | 1220 | 7.68 | -3.28 |
| 72 | 2220 | -0.81 | -1.67 |
| 73 | 2930 | -0.66 | -1.11 |
| 74 | 1000 | 5.75 | -1.13 |
| 75 | 1050 | 1.25 | -1.74 |
| 76 | 1040 | 10.48 | -1.09 |
| 77 | 1300 | 0.16 | -1.63 |
| 78 | 2730 | 2.10 | -1.04 |
| 79 | 840 | 7.59 | 0.04 |
