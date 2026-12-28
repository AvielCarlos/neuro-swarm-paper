# Overnight research leaderboard

History 2020-01-09 to 2026-10-29 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-29 to 2026-12-28** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.32.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -2.2% | -0.63 | 8.6% |
| Buy & hold, all 50 equal weight | -39.9% | -3.95 | 47.5% |
| Buy & hold, BTC | -39.3% | -4.11 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Core 1h 4 (crossbred) | neural | 2.87 | 3.30 | 2.43 | 0.93 | 10.9% | -1.0% | -0.18 | 9.3% | 85% | 0.11 | 48% |
| 2 | 4h swing 22 (chop) | neural | 2.78 | 2.91 | 2.65 | 0.82 | 13.0% | +5.8% | 1.53 | 5.7% | 81% | 0.04 | 46% |
| 3 | No mirror 4h 79 (crossbred) | neural | 2.66 | 2.90 | 2.41 | 0.81 | 11.4% | -2.9% | -0.63 | 11.8% | 83% | 0.16 | 48% |
| 4 | Recent year 1h 54 (crossbred) | neural | 2.63 | 3.00 | 2.26 | 0.85 | 12.1% | -3.3% | -1.02 | 9.7% | 87% | 0.14 | 46% |
| 5 | past best | neural | 2.86 | 3.01 | 2.71 | 0.85 | 10.9% | -10.7% | -2.78 | 17.4% | 87% | 0.20 | 49% |
| 6 | 4h swing twin 29 (crossbred) | neural | 2.49 | 2.84 | 2.14 | 0.79 | 10.3% | -13.4% | -3.25 | 19.1% | 85% | 0.23 | 47% |
| 7 | past best | neural | 2.78 | 2.88 | 2.68 | 0.80 | 11.0% | -1.7% | -0.36 | 9.0% | 81% | 0.17 | 48% |
| 8 | past best | neural | 2.13 | 2.51 | 1.74 | 0.62 | 11.5% | +4.2% | 1.36 | 6.9% | 87% | -0.01 | 47% |
| 9 | past best | neural | 2.57 | 2.94 | 2.20 | 0.83 | 14.1% | -9.3% | -2.53 | 13.9% | 83% | 0.19 | 49% |
| 10 | past best | neural | 2.59 | 2.49 | 2.68 | 0.61 | 10.8% | -4.0% | -0.95 | 12.4% | 87% | 0.16 | 48% |
| 11 | past best | neural | 2.58 | 2.87 | 2.29 | 0.80 | 12.1% | -1.2% | -0.21 | 9.9% | 85% | 0.09 | 48% |
| 12 | past best | neural | 2.61 | 2.98 | 2.24 | 0.84 | 10.7% | -7.1% | -1.56 | 14.5% | 80% | 0.22 | 49% |
| 13 | 4h swing 22 (chop) | neural | 2.57 | 2.74 | 2.41 | 0.74 | 14.0% | +3.4% | 0.91 | 7.8% | 85% | 0.09 | 48% |
| 14 | past best | neural | 2.25 | 2.48 | 2.01 | 0.60 | 13.4% | +0.7% | 0.30 | 7.6% | 83% | 0.10 | 47% |
| 15 | Core 1h 4 (crossbred) | neural | 2.58 | 2.59 | 2.56 | 0.66 | 11.8% | -1.9% | -0.38 | 7.4% | 81% | 0.10 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.00, 50% positive. Correlation between validation score and test Sharpe: -0.37 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Volatility regime | 1.00 |
| Distance from 7d mean | 1.00 |
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Daily pivot distance | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Long/short account ratio | 1.00 |
| VIX level | 1.00 |
| XS rank 1d return | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +13.2% return, Sharpe 5.42, max drawdown 2.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.69·[(DI+ minus DI- - Quarter-hour buying pressure 4h)] -5.53·[Stablecoin supply 7d change × News: Fed & macro] +0.06·[Open interest 1d change when Implied minus realised vol > 0] +0.69·[Coinbase premium shift when BTC hash rate 14d change > 0] (every 7d) | 0.63 | 50% | -2.4% | -0.62 |
| 2 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 0.97 | 56% | +17.7% | 5.25 |
| 3 | +6.81·[Fear & Greed level] +1.88·[(Buying pressure 4h - VIX 5d change)] -1.59·[(News tone 24h - News tone shift (24h vs 7d))] +0.58·[BTC hash rate 14d change × Same-hour seasonality 60d] (every 7d) | 1.33 | 67% | +12.8% | 4.10 |
| 4 | -1.90·[(US dollar 5d change - Fear & Greed level)] -0.82·[MACD hist × Variance ratio (Hurst proxy)] +0.21·[BTC buying pressure 4h when Coinbase premium vs market > 0] +1.01·[(BTC on-chain transactions 7d change - Distance from 7d mean)] (every 7d) | 1.29 | 65% | +24.9% | 4.16 |
| 5 | -6.13·[News: Adoption & partnerships × Trend 30d (vol-scaled)] -0.08·[Elliott leg extension × VIX 5d change] +1.17·[max(Distance from 7d mean, Return 7d)] -0.06·[min(Permutation entropy 2d, Weekday cos)] (every 7d) | 0.63 | 46% | +12.1% | 3.90 |
| 6 | -0.06·[min(Return 1d, BTC 1d move)] +1.08·[Fear & Greed level] +0.23·[max(Regression projection 14d->3d, Stablecoin supply 7d change)] -1.61·[VIX level] (every 7d) | 1.36 | 65% | +18.6% | 4.78 |
| 7 | +0.92·[News: Fed & macro × Autocorrelation 3d] +0.36·[(Skewness 7d - Relative strength 7d)] +2.39·[(Coin news tone 7d - Quarter-hour buying pressure 4h)] -1.93·[Relative strength 7d] (every 7d) | 0.74 | 54% | +2.1% | 1.64 |
| 8 | +2.36·[min(News tone 24h, RSI)] +1.71·[XS rank 30d return] +1.86·[Moon phase sin (placebo) when BTC on-chain transactions 7d change > 0] +5.64·[Fear & Greed level] (every 7d) | 1.17 | 63% | +13.0% | 4.50 |
| 9 | -0.47·[min(Distance from 7d mean, Return 3d)] +1.33·[News tone 24h × Weekday sin] +2.65·[Fear & Greed level] +0.15·[(Return 3d - Elliott phase sin)] (every 7d) | 1.37 | 72% | +24.9% | 4.55 |
| 10 | -0.58·[BTC on-chain transactions 7d change × Correlation to BTC 7d] +2.04·[Fear & Greed level] -0.98·[S&P 500 20d return when Long/short account ratio > 0] -0.79·[MACD hist when Regression projection 3d->1d > 0] (every 7d) | 1.24 | 69% | +11.3% | 5.01 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +21.1% return, Sharpe 4.30, max drawdown 5.4%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +6.79·Trend-following -2.99·Hour-of-day seasonality +2.10·Funding carry +1.98·BTC lead-lag +1.84·Moving-average trend (every 3d) | Bot styles | 0.74 | 59% | +26.4% | 4.16 |
| 2 | +3.40·Trend-following -2.36·Hour-of-day seasonality -1.42·Short-term reversal +1.36·BTC lead-lag +1.36·DCA (buy the dip) (every 3d) | Core 1h | 0.75 | 56% | +27.9% | 4.49 |
| 3 | +4.98·Trend-following -2.20·Cascade fade -1.50·Hour-of-day seasonality +1.29·Breakout -1.25·Mean reversion (every 3d) | Core 1h | 0.74 | 57% | +18.1% | 4.43 |
| 4 | +17.04·Funding carry -3.40·Cascade fade -2.46·Momentum rotation -2.22·Pairs / relative value -1.98·Moving-average trend (every 7d) | Past best | 0.68 | 52% | +2.6% | 2.76 |
| 5 | +6.54·Trend-following +4.77·Grid +2.81·Moving-average trend -2.17·Cascade fade -2.08·Hour-of-day seasonality (every 3d) | Bot styles | 0.37 | 50% | +31.7% | 4.06 |
| 6 | +6.49·Trend-following -4.30·Hour-of-day seasonality +2.72·Funding carry +2.14·Short-term reversal +1.60·Pairs / relative value (every 3d) | Bot styles | 0.56 | 52% | +18.7% | 4.67 |
| 7 | -1.93·Hour-of-day seasonality +1.88·Momentum rotation -1.65·BTC lead-lag +1.56·Trend-following +1.37·Funding carry (every 7d) | Bot styles | 0.40 | 50% | +6.9% | 3.34 |
| 8 | +7.65·Trend-following +6.75·Moving-average trend -6.04·Hour-of-day seasonality +3.99·Funding carry +3.40·Grid (every 3d) | Majors 4h | 0.39 | 57% | +34.1% | 3.96 |
| 9 | +3.36·Trend-following -2.54·Hour-of-day seasonality +1.80·Short-term reversal -1.56·RSI reversion +1.48·Mean reversion (every 7d) | Core 1h triplet | 0.49 | 67% | +24.6% | 4.68 |
| 10 | +7.74·Trend-following +4.45·Cascade fade -3.41·Hour-of-day seasonality +3.09·BTC lead-lag -1.77·Momentum rotation (every 3d) | Bot styles | 0.44 | 48% | +17.8% | 4.10 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -4.2% | -3.9% | -8.0% | -3.7% |
| Core 1h twin (all 1h) | -5.3% | -5.3% | -16.3% | -3.9% |
| Core 1h triplet (all 1h) | +1.0% | +1.0% | -4.9% | +1.8% |
| Bot styles (all 1h) | -2.4% | -2.4% | -12.8% | -1.3% |
| 4h swing (all 4h) | -0.2% | -0.2% | -7.1% | +0.7% |
| 4h swing twin (all 4h) | -7.5% | -7.5% | -14.0% | -6.6% |
| Majors 1h (majors 1h) | -0.6% | -0.6% | -7.6% | +0.3% |
| Majors 4h (majors 4h) | -12.2% | -12.2% | -13.5% | -11.8% |
| Alts 1h (alts 1h) | -11.1% | -11.1% | -15.1% | -10.7% |
| Alts 4h (alts 4h) | +2.6% | +2.6% | -4.3% | +3.2% |
| Recent year 1h (all 1h recent) | -4.2% | -4.2% | -8.0% | -3.7% |
| Recent year 4h (all 4h recent) | -6.6% | -6.6% | -5.8% | -6.9% |
| Recent majors (majors 1h recent) | -11.3% | -11.0% | -17.3% | -10.7% |
| Recent alts (alts 1h recent) | -6.3% | -5.4% | -13.9% | -5.0% |
| No mirror 1h (all 1h) | -1.6% | -0.3% | -7.4% | -0.8% |
| No mirror 4h (all 4h) | -10.0% | -10.0% | -12.4% | -9.5% |

Species teams on the test window: neural -2.2%; formula +13.2%; style +21.1%.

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

3180 genomes scored this batch. 55 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1687 |
| val drawdown | big losses in practice | 2199 |
| exposure | barely trading | 173 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 866 |
| months won | one lucky month carrying the rest | 1857 |
| up and down markets | only winning in one market direction | 1090 |
| deflated Sharpe | best-of-many-tries luck | 3117 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1978 |
| both coin groups | edge on only a few coins | 1023 |
| early and late | edge in only one stretch of time | 1530 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2644 |
| beats null | scores luck alone reaches on scrambled history | 2235 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -3.01 (Sharpe -0.14); Core 1h triplet reached val score -1.54 (Sharpe 0.68); 4h swing twin reached val score -2.08 (Sharpe -0.11); Majors 1h reached val score -1.25 (Sharpe 1.36). **The bar for real genomes: val score above -1.25.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 3.76 | 3.47 | 3.39 |
| formula | 4.03 | 2.15 | -0.07 |
| style | 3.05 | 1.87 | -0.87 |

## What works with what (ledger after 78 batch(es), older votes fade)

Worked best together: Permutation entropy 2d + Trade size surprise (-0.00); Autocorrelation 3d + Trade size surprise (-0.01); Coin news tone 7d + News: ETF & institutional (-0.01); Hour sin + Last 15 min push (-0.01); Kurtosis 7d + Margin longs vs shorts 7d change (-0.01); Coinbase premium shift + Fear & Greed 7d change (-0.02).

Did not work: Regression projection 3d->1d + Return 1h (-372.02); DeFi TVL 7d change + Fear & Greed level (-288.18); Funding carry vs market + Volatility of volatility (-243.92); Fear & Greed 7d change + Fear & Greed level (-216.83); Relative strength 7d + Return 1h (-210.81); BTC 1d move + Relative strength 1d (-189.89).

**Placebo check:** moon-phase inputs rank 7 and 81 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Kurtosis 7d, Variance ratio (Hurst proxy), Fibonacci level gap, BTC 1d move, News: ETF & institutional, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 170 | 8.72 | -0.72 |
| 1 | 240 | 7.52 | -2.45 |
| 2 | 150 | 8.49 | 0.48 |
| 3 | 290 | 4.72 | -1.33 |
| 4 | 150 | 5.98 | 0.70 |
| 5 | 510 | 3.80 | -1.89 |
| 6 | 280 | -0.25 | -1.64 |
| 7 | 240 | 2.96 | -1.45 |
| 8 | 150 | 8.40 | 0.08 |
| 9 | 110 | 8.55 | 0.32 |
| 10 | 410 | 1.49 | -1.52 |
| 11 | 640 | 3.07 | -1.26 |
| 12 | 260 | 9.16 | -0.13 |
| 13 | 260 | 3.12 | -1.54 |
| 14 | 190 | 8.60 | 0.08 |
| 15 | 930 | 4.34 | -1.32 |
| 16 | 930 | 3.96 | -1.83 |
| 17 | 920 | -0.12 | -1.50 |
| 18 | 1270 | 2.83 | -0.79 |
| 19 | 270 | 8.05 | 0.49 |
| 20 | 130 | 5.97 | 0.19 |
| 21 | 130 | 6.07 | -2.04 |
| 22 | 130 | 7.73 | 0.69 |
| 23 | 130 | 2.90 | -1.94 |
| 24 | 90 | 7.36 | 0.34 |
| 25 | 610 | 4.89 | -1.79 |
| 26 | 150 | 5.04 | -1.58 |
| 27 | 140 | 5.71 | -1.51 |
| 28 | 140 | -0.44 | -2.08 |
| 29 | 90 | 5.64 | 0.57 |
| 30 | 480 | 9.41 | -0.46 |
| 31 | 600 | 9.65 | -2.58 |
| 32 | 560 | 5.24 | -1.79 |
| 33 | 1180 | 5.22 | -0.70 |
| 34 | 690 | 5.76 | 0.21 |
| 35 | 2430 | 1.49 | -1.21 |
| 36 | 1840 | 2.40 | -0.70 |
| 37 | 870 | 1.61 | -1.23 |
| 38 | 870 | 9.44 | -0.55 |
| 39 | 1010 | 6.65 | -1.07 |
| 40 | 180 | 8.38 | -0.20 |
| 41 | 270 | 9.23 | -2.54 |
| 42 | 190 | 6.84 | 0.30 |
| 43 | 330 | 1.96 | -1.51 |
| 44 | 150 | 4.03 | 0.17 |
| 45 | 670 | 3.91 | -1.59 |
| 46 | 160 | 0.25 | -1.70 |
| 47 | 150 | 3.74 | -1.41 |
| 48 | 150 | 5.46 | -0.17 |
| 49 | 100 | 6.50 | -0.13 |
| 50 | 160 | 13.89 | -0.51 |
| 51 | 230 | 14.70 | -3.69 |
| 52 | 120 | 10.43 | -0.03 |
| 53 | 230 | 8.85 | -3.37 |
| 54 | 100 | 7.38 | 0.64 |
| 55 | 500 | 3.20 | -2.67 |
| 56 | 280 | 6.46 | -3.16 |
| 57 | 240 | 7.16 | -2.17 |
| 58 | 150 | 7.95 | -3.35 |
| 59 | 200 | 5.41 | -3.08 |
| 60 | 1440 | 9.27 | -2.63 |
| 61 | 1800 | 4.30 | -1.48 |
| 62 | 660 | 9.96 | 0.01 |
| 63 | 880 | 12.29 | -3.41 |
| 64 | 680 | 10.96 | 0.67 |
| 65 | 690 | 7.40 | -3.19 |
| 66 | 840 | 2.93 | -1.95 |
| 67 | 400 | 8.17 | -2.50 |
| 68 | 510 | 16.15 | -0.52 |
| 69 | 310 | 9.91 | -2.77 |
| 70 | 180 | 6.74 | -0.16 |
| 71 | 300 | 6.91 | -2.67 |
| 72 | 380 | 2.74 | -1.97 |
| 73 | 690 | 1.95 | -1.50 |
| 74 | 170 | 5.55 | 0.43 |
| 75 | 310 | 3.76 | -1.93 |
| 76 | 210 | 4.50 | 0.36 |
| 77 | 400 | 1.89 | -1.59 |
| 78 | 700 | 2.02 | -1.70 |
| 79 | 170 | 3.16 | 0.69 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.4). **0 of 106 signals passed** clearly; 17 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Trend 30d (vol-scaled) | buy high, sell low | 0.9 | 1.5 | +78% |
| Hour sin | buy high, sell low | 2.0 | 0.3 | +19% |
| Hour cos | buy high, sell low | 2.0 | 0.3 | +19% |
| Regression slope 14d | buy high, sell low | 0.5 | 1.7 | +96% |
| Market dispersion | buy high, sell low | 1.9 | 0.1 | +8% |
| Halving cycle cos | buy high, sell low | 0.5 | 1.6 | +99% |
| Ichimoku cloud distance | buy high, sell low | 0.5 | 1.1 | +61% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.0 | 0.4 | +25% |
| Same-hour seasonality 60d | sell high, buy low | 0.2 | 1.1 | +53% |
| Long/short account ratio | sell high, buy low | 0.6 | 0.6 | +5% |
| Elliott phase cos | buy high, sell low | 0.7 | 0.5 | +12% |
| Distance from 7d mean | buy high, sell low | 0.5 | 0.4 | +21% |
| Weekday cos | sell high, buy low | 0.1 | 0.7 | +45% |
| Implied minus realised vol | sell high, buy low | 0.5 | 0.4 | +11% |
| Wikipedia crypto attention | buy high, sell low | 0.6 | 0.3 | +16% |
| BTC implied vol (DVOL) | sell high, buy low | 0.5 | 0.2 | +7% |
| Donchian position | buy high, sell low | 0.4 | 0.3 | +17% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.29 luck checks failed on average, 142 beat the null, 4 passed all, their 40 best by practice score made a median -3.6% on the test (25% positive), best val score 0.19; without: 1200 genomes, 7.58 luck checks failed on average, 243 beat the null, 13 passed all, their 40 best by practice score made a median -0.6% on the test (47% positive), best val score 0.69.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -4.6% median on the test, 206 beat the null; without the data -1.5% median on the test, 232 beat the null.
