# Overnight research leaderboard

History 2022-01-20 to 2026-10-21 cut into 30-day blocks: every 3rd block is validation (19 blocks spread across bull, bear and sideways markets), the other 39 are training. **Test 2026-10-21 to 2026-12-20** (60 days) was never seen by any island. 20 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.72.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +6.2% | 2.01 | 5.4% |
| Buy & hold, all 20 equal weight | -41.9% | -4.28 | 50.6% |
| Buy & hold, BTC | -44.5% | -5.10 | 51.3% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Alts 1h 44 (crossbred) | neural | 3.06 | 2.98 | 3.13 | 0.00 | 10.9% | +1.5% | 0.56 | 8.2% | 100% | 0.12 | 48% |
| 2 | past best | neural | 2.82 | 2.84 | 2.80 | 0.00 | 11.1% | +3.7% | 1.07 | 6.6% | 100% | 0.02 | 48% |
| 3 | past best | neural | 3.00 | 2.81 | 3.19 | 0.00 | 11.2% | +3.9% | 1.23 | 5.8% | 100% | 0.08 | 47% |
| 4 | past best | neural | 2.91 | 2.79 | 3.04 | 0.00 | 11.0% | +3.4% | 1.04 | 10.2% | 100% | 0.03 | 48% |
| 5 | past best | neural | 2.82 | 3.01 | 2.63 | 0.00 | 10.9% | +17.4% | 3.98 | 6.9% | 100% | -0.07 | 47% |
| 6 | past best | neural | 2.74 | 2.68 | 2.80 | 0.00 | 11.3% | +1.6% | 0.53 | 7.7% | 100% | -0.06 | 47% |
| 7 | past best | neural | 2.69 | 2.76 | 2.63 | 0.00 | 11.2% | -1.9% | -0.35 | 9.4% | 100% | -0.01 | 47% |
| 8 | Alts 1h 44 (crossbred) | neural | 2.88 | 2.52 | 3.23 | 0.00 | 11.9% | +2.6% | 0.79 | 7.4% | 100% | -0.07 | 47% |
| 9 | Alts 1h 42 (chop) | neural | 2.89 | 2.55 | 3.23 | 0.00 | 10.9% | +5.5% | 1.48 | 7.4% | 100% | -0.05 | 47% |
| 10 | Alts 1h 44 (crossbred) | neural | 2.80 | 2.75 | 2.86 | 0.00 | 11.0% | +6.5% | 1.84 | 4.8% | 100% | -0.11 | 48% |
| 11 | Core 1h twin 9 (crossbred) | neural | 2.65 | 2.55 | 2.75 | 0.00 | 10.3% | +3.2% | 1.00 | 8.5% | 100% | 0.08 | 47% |
| 12 | 4h swing twin 29 (crossbred) | neural | 2.81 | 2.66 | 2.97 | 0.00 | 10.1% | +10.1% | 2.44 | 9.1% | 97% | -0.02 | 48% |
| 13 | No mirror 4h 76 (chop) | neural | 3.03 | 2.98 | 3.08 | 0.00 | 9.2% | +9.6% | 2.68 | 3.9% | 97% | -0.04 | 47% |
| 14 | past best | neural | 2.98 | 2.78 | 3.19 | 0.00 | 10.7% | -2.6% | -0.71 | 10.4% | 97% | 0.10 | 47% |
| 15 | past best | neural | 2.62 | 2.85 | 2.40 | 0.00 | 11.1% | +8.6% | 2.18 | 7.3% | 100% | -0.08 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.55, 56% positive. Correlation between validation score and test Sharpe: 0.07 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Fibonacci level gap | 1.00 |
| Regression slope 14d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Coin news tone 7d | 1.00 |
| Funding carry vs market | 1.00 |
| S&P 500 5d return | 1.00 |
| Skewness 7d | 1.00 |
| Distance from 7d mean | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Daily pivot distance | 1.00 |
| 10y yield 5d change | 1.00 |
| Long/short account ratio | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.9% return, Sharpe 2.71, max drawdown 4.1%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -13.15·[(Long/short account ratio - Coin news tone 7d)] +3.06·[Ichimoku cloud distance × Coin news tone 7d] -32.07·[10y yield 5d change] +0.16·[DeFi TVL 7d change] | 2.05 | 84% | +22.6% | 4.61 |
| 2 | +1.08·[Wikipedia attention 7d change × Weekday sin] +0.80·[Permutation entropy 2d × Elliott phase sin] -35.29·[VIX level × Moon phase sin (placebo)] -1.68·[Fear & Greed level] | 2.11 | 76% | -6.4% | -1.72 |
| 3 | +3.96·[Ichimoku tenkan-kijun when Cascade shock (decaying) > 0] +2.12·[min(Fear & Greed level, DeFi TVL 7d change)] -49.46·[(10y yield 5d change - Funding 7d avg)] +1.57·[min(Trend 30d (vol-scaled), Elliott phase cos)] | 1.53 | 66% | +3.4% | 1.05 |
| 4 | +0.61·[min(Permutation entropy 2d, Halving cycle sin)] -0.90·[(Relative strength 1d - Return 7d)] -35.26·[10y yield 5d change] +4.85·[(Fear & Greed level - Long/short account ratio)] | 1.62 | 68% | +14.3% | 3.01 |
| 5 | +1.87·[Trend 30d (vol-scaled) when Funding 7d avg > 0] -1.57·[(Spot ETF net flows 5d - News tone shift (24h vs 7d))] -21.08·[(10y yield 5d change - Moon phase sin (placebo))] -1.24·[DeFi TVL 7d change when Volatility of volatility > 0] | 1.32 | 61% | +5.2% | 1.31 |
| 6 | -2.08·[News: Fed & macro when US dollar 5d change > 0] -0.36·[max(BTC 1d move, Regression slope 14d)] -31.71·[(10y yield 5d change - Moon phase sin (placebo))] -1.00·[(News: Adoption & partnerships - Relative strength 7d)] | 1.31 | 61% | -8.1% | -1.86 |
| 7 | -2.41·[Hour sin × Permutation entropy 2d] +4.30·[BTC implied vol (DVOL) when VIX level > 0] -41.06·[(10y yield 5d change - VIX 5d change)] +0.47·[Elliott phase cos when Weekday cos > 0] | 1.40 | 74% | -1.2% | -0.19 |
| 8 | -0.06·[max(Return 12h, Implied minus realised vol)] -2.78·[min(OBV trend, Halving cycle sin)] -45.02·[(10y yield 5d change - VIX 5d change)] | 1.44 | 76% | -3.6% | -0.70 |
| 9 | +1.94·[News: ETF & institutional × Elliott phase cos] +0.30·[min(DeFi TVL 7d change, Volatility of volatility)] -20.72·[(10y yield 5d change - Moon phase sin (placebo))] +0.07·[(Kurtosis 7d - Distance from 7d mean)] | 1.34 | 63% | -2.4% | -0.57 |
| 10 | +2.90·[Funding rate] +3.20·[Wikipedia attention 7d change × Wikipedia crypto attention] -32.93·[(10y yield 5d change - Moon phase sin (placebo))] -0.75·[Return 7d when Return 12h > 0] | 1.21 | 61% | -2.9% | -0.75 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: -2.9% return, Sharpe -2.72, max drawdown 4.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +50.59·Funding carry +5.45·Moving-average trend +0.96·DCA (buy the dip) -0.94·Momentum rotation +0.87·Mean reversion | Past best | 0.71 | 61% | +5.4% | 4.33 |
| 2 | +20.47·Funding carry -9.70·Trend-following +1.34·Momentum rotation +1.16·Moving-average trend -1.09·DCA (buy the dip) | Past best | 0.43 | 58% | +3.6% | 2.82 |
| 3 | -12.41·Funding carry -9.44·Trend-following +4.67·Moving-average trend +2.71·Pairs / relative value +1.50·Momentum rotation | Past best | 0.32 | 47% | -11.2% | -5.83 |
| 4 | -3.76·Trend-following +2.91·Moving-average trend -2.44·Funding carry +0.79·Momentum rotation +0.34·DCA (buy the dip) | Past best | 0.30 | 50% | -15.5% | -5.34 |
| 5 | +20.38·Funding carry -9.57·Trend-following +5.46·Moving-average trend +4.08·Momentum rotation +2.06·Pairs / relative value | Past best | 0.51 | 47% | +4.3% | 3.61 |
| 6 | -3.42·Trend-following -2.65·Funding carry +1.59·Moving-average trend +1.00·Momentum rotation +0.54·Pairs / relative value | Past best | 0.25 | 53% | -15.5% | -5.36 |
| 7 | -4.40·Trend-following +2.71·Moving-average trend -2.29·Funding carry +0.68·Momentum rotation -0.64·Pairs / relative value | Past best | 0.53 | 50% | -13.5% | -5.04 |
| 8 | +14.77·Funding carry +8.45·Moving-average trend +3.90·Mean reversion +2.30·Trend-following +2.25·Pairs / relative value | Past best | 0.22 | 37% | +5.6% | 3.36 |
| 9 | +11.73·Funding carry -11.41·Trend-following +4.79·Moving-average trend -2.61·Pairs / relative value -2.28·Grid | Past best | 0.53 | 58% | -5.7% | -4.12 |
| 10 | +22.94·Funding carry -8.81·Trend-following +5.27·Moving-average trend +2.71·Mean reversion +1.59·DCA (buy the dip) | Past best | 0.46 | 47% | +1.5% | 1.55 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +8.1% | +8.8% | +10.8% | +7.4% |
| Core 1h twin (all 1h) | +4.0% | +4.5% | +3.0% | +4.6% |
| Core 1h triplet (all 1h) | +0.8% | -0.3% | +0.4% | +0.9% |
| Bot styles (all 1h) | +10.9% | +11.1% | +11.8% | +10.9% |
| 4h swing (all 4h) | +5.3% | +6.2% | +4.8% | +5.0% |
| 4h swing twin (all 4h) | +9.2% | +8.2% | +7.3% | +9.7% |
| Majors 1h (majors 1h) | -3.1% | -2.5% | -6.8% | -1.7% |
| Majors 4h (majors 4h) | -3.6% | -2.7% | -2.9% | -4.8% |
| Alts 1h (alts 1h) | +3.2% | +4.0% | +3.0% | +3.5% |
| Alts 4h (alts 4h) | +9.7% | +9.3% | +8.6% | +9.7% |
| Recent year 1h (all 1h recent) | -2.3% | -1.6% | -1.3% | -1.8% |
| Recent year 4h (all 4h recent) | +8.7% | +8.9% | +1.5% | +11.2% |
| Recent majors (majors 1h recent) | -3.3% | -3.3% | -5.8% | -2.6% |
| Recent alts (alts 1h recent) | -0.9% | -1.1% | -7.0% | +1.4% |
| No mirror 1h (all 1h) | -5.8% | -3.9% | -4.2% | -7.3% |
| No mirror 4h (all 4h) | +1.5% | +2.4% | +5.5% | +0.9% |

Species teams on the test window: neural +6.2%; formula +7.9%; style -2.9%.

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

3179 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1623 |
| val drawdown | big losses in practice | 406 |
| exposure | barely trading | 405 |
| months won | one lucky month carrying the rest | 1698 |
| up and down markets | only winning in one market direction | 789 |
| deflated Sharpe | best-of-many-tries luck | 3171 |
| enough trades | too few bets to judge | 14 |
| t-stat | returns not clearly above zero | 1817 |
| both coin groups | edge on only a few coins | 707 |
| early and late | edge in only one stretch of time | 1702 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2890 |
| beats null | scores luck alone reaches on scrambled history | 1783 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.86 (Sharpe -0.04); Core 1h triplet reached val score -2.64 (Sharpe 0.31); 4h swing twin reached val score -1.32 (Sharpe 0.53); Majors 1h reached val score -1.21 (Sharpe 0.88). **The bar for real genomes: val score above -1.21.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.42 | 2.41 | 2.65 |
| formula | 2.78 | 1.95 | 2.30 |
| style | 0.89 | -0.33 | 0.93 |

## What works with what (ledger after 25 batch(es), older votes fade)

Worked best together: Halving cycle cos + S&P 500 5d return (+96.92); Fear & Greed 7d change + S&P 500 5d return (+66.54); Market dispersion + S&P 500 5d return (+42.73); Coin news tone 7d + Long/short account ratio (+35.26); S&P 500 5d return + VIX 5d change (+23.22); S&P 500 5d return + Stablecoin supply 7d change (+18.99).

Did not work: 10y yield 5d change + Wikipedia crypto attention (-3949.66); 10y yield 5d change + Moon phase sin (placebo) (-2525.40); 10y yield 5d change + VIX 5d change (-2382.07); 10y yield 5d change + Fear & Greed level (-1788.88); 10y yield 5d change + US dollar 5d change (-1715.61); 10y yield 5d change + S&P 500 5d return (-1537.71).

**Placebo check:** moon-phase inputs rank 5 and 48 of 93 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: DI+ minus DI-, Return 1h, Correlation to BTC 7d, Regression projection 3d->1d, VIX 5d change, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 530 | 12.18 | 0.96 |
| 1 | 680 | 3.42 | -3.36 |
| 2 | 540 | 10.44 | 1.66 |
| 3 | 920 | -0.87 | -1.55 |
| 4 | 460 | 10.53 | 1.54 |
| 5 | 2760 | 1.76 | -1.28 |
| 6 | 650 | 1.99 | -1.54 |
| 7 | 590 | -2.22 | -1.52 |
| 8 | 580 | 12.46 | 0.83 |
| 9 | 410 | 9.57 | 1.78 |
| 10 | 1490 | 1.22 | -1.39 |
| 11 | 3480 | -0.88 | -1.47 |
| 12 | 930 | 11.90 | 0.90 |
| 13 | 1200 | -1.52 | -2.64 |
| 14 | 830 | 6.49 | 1.71 |
| 15 | 2760 | 1.23 | -1.46 |
| 16 | 2750 | 2.96 | -1.15 |
| 17 | 2750 | -2.15 | -1.54 |
| 18 | 4450 | -1.77 | -1.33 |
| 19 | 920 | 7.47 | 1.73 |
| 20 | 830 | 11.59 | 1.30 |
| 21 | 1120 | 4.92 | -3.32 |
| 22 | 800 | 10.67 | 1.72 |
| 23 | 1420 | -1.97 | -1.49 |
| 24 | 830 | 10.44 | 1.61 |
| 25 | 3160 | -0.71 | -1.42 |
| 26 | 1740 | -1.43 | -1.33 |
| 27 | 1340 | 2.10 | -1.46 |
| 28 | 950 | 4.51 | -1.30 |
| 29 | 820 | 7.63 | 1.86 |
| 30 | 940 | 11.75 | -0.04 |
| 31 | 950 | 8.63 | -3.40 |
| 32 | 940 | 7.07 | -2.28 |
| 33 | 1220 | 1.67 | -2.44 |
| 34 | 900 | 6.21 | 0.91 |
| 35 | 4430 | 0.26 | -1.58 |
| 36 | 1390 | -1.60 | -1.94 |
| 37 | 1080 | -2.90 | -1.72 |
| 38 | 1060 | 11.67 | 0.65 |
| 39 | 940 | 9.06 | 1.14 |
| 40 | 650 | 11.95 | 0.71 |
| 41 | 650 | 5.37 | -3.71 |
| 42 | 650 | 9.83 | 1.17 |
| 43 | 750 | -0.11 | -1.74 |
| 44 | 520 | 7.44 | 2.14 |
| 45 | 3660 | -1.27 | -1.62 |
| 46 | 840 | 0.13 | -1.24 |
| 47 | 740 | -0.24 | -1.71 |
| 48 | 740 | 11.80 | 1.04 |
| 49 | 540 | 8.95 | 1.63 |
| 50 | 1150 | 17.39 | 0.78 |
| 51 | 1300 | 20.56 | -3.32 |
| 52 | 970 | 14.46 | 1.26 |
| 53 | 1440 | 6.22 | -1.69 |
| 54 | 950 | 14.74 | 0.91 |
| 55 | 3240 | 5.87 | -1.15 |
| 56 | 1700 | 6.23 | -1.09 |
| 57 | 1330 | 15.04 | -1.74 |
| 58 | 840 | 10.81 | -2.61 |
| 59 | 940 | 13.24 | 1.55 |
| 60 | 2860 | 6.51 | -1.25 |
| 61 | 5110 | 0.45 | -1.42 |
| 62 | 2000 | 14.45 | 0.22 |
| 63 | 2650 | 22.02 | -4.15 |
| 64 | 2260 | 13.81 | 0.02 |
| 65 | 840 | 5.92 | -1.79 |
| 66 | 3120 | 3.92 | -0.93 |
| 67 | 740 | -0.59 | -2.01 |
| 68 | 870 | 16.88 | 0.86 |
| 69 | 530 | 13.66 | 1.45 |
| 70 | 1290 | 13.48 | 1.20 |
| 71 | 1290 | 6.22 | -3.10 |
| 72 | 2340 | 1.10 | -1.44 |
| 73 | 3220 | 0.41 | -1.29 |
| 74 | 1140 | 6.04 | 1.62 |
| 75 | 600 | 3.11 | -1.49 |
| 76 | 600 | 10.60 | 1.81 |
| 77 | 670 | 1.46 | -1.50 |
| 78 | 3350 | 2.73 | -0.46 |
| 79 | 420 | 7.71 | 1.81 |
