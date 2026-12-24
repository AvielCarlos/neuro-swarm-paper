# Overnight research leaderboard

History 2020-01-05 to 2026-10-25 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-25 to 2026-12-24** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.67.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -9.7% | -2.64 | 15.4% |
| Buy & hold, all 50 equal weight | -38.6% | -3.73 | 47.7% |
| Buy & hold, BTC | -39.7% | -4.20 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 1.96 | 2.36 | 1.56 | 0.53 | 13.1% | +11.6% | 2.66 | 7.2% | 70% | -0.07 | 48% |
| 2 | Alts 1h 42 (chop) | neural | 2.06 | 2.48 | 1.65 | 0.60 | 10.6% | -4.6% | -0.99 | 11.3% | 74% | 0.16 | 45% |
| 3 | past best | neural | 1.94 | 2.33 | 1.54 | 0.51 | 15.4% | +1.3% | 0.46 | 10.1% | 72% | 0.07 | 48% |
| 4 | Core 1h 2 (chop) | neural | 1.96 | 2.49 | 1.44 | 0.61 | 8.6% | +0.0% | 0.10 | 6.8% | 72% | 0.09 | 36% |
| 5 | Alts 1h 42 (chop) | neural | 2.12 | 2.41 | 1.83 | 0.56 | 10.3% | -2.9% | -0.66 | 10.4% | 78% | 0.11 | 46% |
| 6 | Core 1h twin 9 (crossbred) | neural | 1.79 | 1.77 | 1.82 | 0.21 | 11.4% | +1.6% | 0.50 | 7.0% | 69% | 0.03 | 47% |
| 7 | Core 1h twin 9 (crossbred) | neural | 2.04 | 2.31 | 1.77 | 0.50 | 12.0% | +1.1% | 0.41 | 6.3% | 78% | 0.02 | 49% |
| 8 | Core 1h twin 9 (crossbred) | neural | 1.59 | 1.68 | 1.50 | 0.18 | 14.8% | +8.1% | 2.00 | 7.7% | 72% | -0.22 | 46% |
| 9 | past best | neural | 1.58 | 1.93 | 1.23 | 0.29 | 13.4% | +11.8% | 3.02 | 6.4% | 74% | -0.06 | 44% |
| 10 | past best | neural | 2.17 | 2.58 | 1.75 | 0.66 | 15.9% | +10.3% | 2.52 | 5.1% | 83% | -0.05 | 48% |
| 11 | Core 1h twin 9 (crossbred) | neural | 1.59 | 1.77 | 1.40 | 0.21 | 12.6% | -5.8% | -1.51 | 9.7% | 72% | 0.05 | 48% |
| 12 | Core 1h 4 (crossbred) | neural | 1.86 | 1.86 | 1.85 | 0.25 | 15.9% | +13.5% | 3.31 | 5.8% | 78% | -0.02 | 48% |
| 13 | Alts 1h 42 (chop) | neural | 1.87 | 2.10 | 1.65 | 0.38 | 11.3% | +2.8% | 0.77 | 9.7% | 76% | 0.08 | 47% |
| 14 | Core 1h 4 (crossbred) | neural | 1.86 | 2.27 | 1.45 | 0.48 | 11.6% | -2.1% | -0.50 | 8.5% | 67% | 0.07 | 47% |
| 15 | Core 1h twin 9 (crossbred) | neural | 1.77 | 1.75 | 1.79 | 0.20 | 13.6% | -3.0% | -0.63 | 10.0% | 74% | 0.05 | 49% |

Across all 1939 hall-of-fame genomes: median test Sharpe 1.36, 66% positive. Correlation between validation score and test Sharpe: 0.04 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Funding carry vs market | 1.00 |
| 10y yield 5d change | 1.00 |
| Daily pivot distance | 1.00 |
| Coin news tone 7d | 1.00 |
| Wikipedia crypto attention | 1.00 |
| S&P 500 5d return | 1.00 |
| Long/short account ratio | 1.00 |
| XS rank 1d return | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Regression slope 3d | 1.00 |
| VIX level | 1.00 |
| Skewness 7d | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +7.4% return, Sharpe 2.87, max drawdown 3.0%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 2.41 | 80% | +13.9% | 4.61 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.83 | 76% | +3.0% | 0.84 |
| 3 | +5.35·[max(Regression projection 14d->3d, Fear & Greed 7d change)] +11.11·[(Buying pressure 4h - 10y yield 5d change)] -2.17·[min(Relative strength 1d, Weekday cos)] -0.26·[max(Up vs down volatility 24h, Halving cycle sin)] (every 7d) | 0.68 | 50% | +0.6% | 0.29 |
| 4 | -0.65·[Halving cycle cos × Weekday sin] -0.76·[(BTC implied vol (DVOL) - MACD hist)] +13.26·[(Fear & Greed level - Fear & Greed 7d change)] +0.38·[S&P 500 5d return × Long/short account ratio] (every bar) | 1.48 | 67% | +12.6% | 2.61 |
| 5 | -1.24·[Cascade shock (decaying) × Return 1h] +2.59·[Stablecoin supply 7d change] -1.33·[Return 7d] -0.72·[Wikipedia attention 7d change × Hacker News crypto attention] (every 7d) | 0.99 | 63% | +5.4% | 2.06 |
| 6 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.54 | 70% | +9.7% | 3.29 |
| 7 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.39 | 61% | +9.1% | 2.85 |
| 8 | -0.88·[Halving cycle cos × DI+ minus DI-] -0.26·[max(Permutation entropy 2d, Daily pivot distance)] +20.58·[(Fear & Greed level - Fear & Greed 7d change)] -1.69·[max(Volatility regime, Kaufman efficiency)] (every bar) | 1.47 | 63% | +12.1% | 3.85 |
| 9 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.58 | 65% | +5.1% | 1.42 |
| 10 | +0.26·[BTC buying pressure 4h when Funding rate > 0] +0.39·[Bollinger %B when Hour sin > 0] +6.18·[Return 12h × Moon phase cos (placebo)] +4.76·[(Nasdaq 5d return - 10y yield 5d change)] (every 7d) | 0.86 | 59% | +4.3% | 1.07 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +4.1% return, Sharpe 2.16, max drawdown 3.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -20.09·Grid -17.77·Moving-average trend -14.22·BTC lead-lag +10.53·Trend-following +10.25·Momentum rotation (every 7d) | Majors 4h | 1.48 | 59% | +6.6% | 2.61 |
| 2 | -27.89·Grid -21.96·Moving-average trend +13.94·Momentum rotation +13.66·RSI reversion -11.61·BTC lead-lag (every 7d) | Majors 4h | 1.50 | 65% | -0.6% | -0.45 |
| 3 | +14.92·RSI reversion +12.26·Pairs / relative value -9.41·BTC lead-lag -9.21·Moving-average trend -8.75·Grid (every 7d) | Majors 4h | 1.27 | 59% | +5.7% | 2.42 |
| 4 | -18.63·Moving-average trend -15.73·Grid +13.45·Breakout -13.12·BTC lead-lag +10.82·Momentum rotation (every 7d) | Majors 4h | 1.21 | 65% | +2.2% | 1.13 |
| 5 | -22.98·Grid -18.17·Moving-average trend +12.66·Momentum rotation -12.43·BTC lead-lag +10.40·Trend-following (every 7d) | Majors 4h | 1.39 | 59% | +5.9% | 2.57 |
| 6 | -27.23·Grid -19.54·Moving-average trend +13.59·Momentum rotation -9.11·BTC lead-lag +8.18·RSI reversion (every 7d) | Majors 4h | 0.96 | 52% | -0.2% | -0.13 |
| 7 | -22.82·Grid -16.97·Moving-average trend -13.72·BTC lead-lag +13.53·Momentum rotation +10.10·Pairs / relative value (every 7d) | Majors 4h | 1.22 | 57% | +10.1% | 2.95 |
| 8 | +8.63·Funding carry -7.94·BTC lead-lag +6.45·Trend-following +4.13·Momentum rotation -3.68·Grid (every 7d) | Majors 4h | 1.55 | 61% | +4.8% | 1.40 |
| 9 | -7.93·BTC lead-lag +7.69·Funding carry +6.16·RSI reversion +4.65·Momentum rotation +4.64·Trend-following (every 7d) | Majors 4h | 1.25 | 56% | +9.9% | 2.86 |
| 10 | -21.14·Grid -17.70·Moving-average trend -15.53·BTC lead-lag +12.22·Momentum rotation +11.96·Trend-following (every 7d) | Majors 4h | 1.39 | 59% | +3.9% | 2.80 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +3.8% | +4.9% | +3.3% | +3.9% |
| Core 1h twin (all 1h) | +3.6% | +4.3% | -5.2% | +4.2% |
| Core 1h triplet (all 1h) | +8.0% | +8.2% | +4.6% | +8.6% |
| Bot styles (all 1h) | +13.1% | +13.1% | +21.5% | +12.8% |
| 4h swing (all 4h) | +0.7% | +0.7% | -1.9% | +1.1% |
| 4h swing twin (all 4h) | +13.1% | +13.1% | +12.5% | +13.4% |
| Majors 1h (majors 1h) | +15.3% | +15.8% | +11.4% | +15.6% |
| Majors 4h (majors 4h) | +3.9% | +3.9% | +3.3% | +4.0% |
| Alts 1h (alts 1h) | -1.6% | -1.0% | -4.3% | -1.3% |
| Alts 4h (alts 4h) | +14.5% | +14.5% | +13.1% | +14.5% |
| Recent year 1h (all 1h recent) | -6.1% | -6.3% | -4.4% | -6.2% |
| Recent year 4h (all 4h recent) | +4.8% | +4.8% | +6.0% | +4.4% |
| Recent majors (majors 1h recent) | +8.5% | +8.3% | +7.4% | +9.1% |
| Recent alts (alts 1h recent) | +3.7% | +3.7% | +4.6% | +3.5% |
| No mirror 1h (all 1h) | +14.6% | +15.7% | +14.2% | +14.7% |
| No mirror 4h (all 4h) | +10.2% | +10.2% | +8.3% | +10.6% |

Species teams on the test window: neural -9.7%; formula +7.4%; style +4.1%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 88 | +0.69% | 1.23x |
| Implied minus realised vol | low | 22 | -0.67% | 1.86x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 35 | -0.42% | 1.19x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Stablecoin supply 7d change | high | 33 | +0.30% | 0.65x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 2 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1636 |
| val drawdown | big losses in practice | 2108 |
| exposure | barely trading | 176 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 802 |
| months won | one lucky month carrying the rest | 2173 |
| up and down markets | only winning in one market direction | 1106 |
| deflated Sharpe | best-of-many-tries luck | 3175 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2489 |
| both coin groups | edge on only a few coins | 1139 |
| early and late | edge in only one stretch of time | 1618 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3151 |
| beats null | scores luck alone reaches on scrambled history | 2245 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.36 (Sharpe 0.34); Core 1h triplet reached val score -2.05 (Sharpe 0.35); 4h swing twin reached val score -2.21 (Sharpe -0.58); Majors 1h reached val score -2.09 (Sharpe -0.20). **The bar for real genomes: val score above -2.05.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.04 | 4.41 | 3.32 |
| formula | 3.83 | 1.13 | 2.23 |
| style | 2.98 | 2.02 | 0.60 |

## What works with what (ledger after 50 batch(es), older votes fade)

Worked best together: Lag gap vs BTC 4h + XS rank 30d return (+0.00); Buying pressure 1h + Elliott phase sin (-0.00); Coin news tone 7d + XS rank 1d return (-0.00); Kurtosis 7d + News: Hacks & exploits (-0.00); Same-hour seasonality 60d + Variance ratio (Hurst proxy) (-0.00); Elliott leg vs prior same-dir + Hacker News crypto attention (-0.00).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1808.94); 10y yield 5d change + US dollar 5d change (-1192.41); Fear & Greed level + S&P 500 20d return (-1092.11); 10y yield 5d change + Fear & Greed level (-885.62); Fear & Greed level + Nasdaq 5d return (-849.22); 10y yield 5d change + Wikipedia crypto attention (-837.24).

**Placebo check:** moon-phase inputs rank 3 and 69 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Ichimoku tenkan-kijun, Variance ratio (Hurst proxy), ADX trend strength, Relative strength 7d, Regression projection 3d->1d, BTC 1d move.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 4.24 | -1.60 |
| 1 | 130 | 8.67 | -3.19 |
| 2 | 130 | 7.52 | -0.01 |
| 3 | 130 | 5.46 | -1.94 |
| 4 | 90 | 3.41 | -0.19 |
| 5 | 820 | 1.20 | -1.51 |
| 6 | 630 | 6.81 | -1.68 |
| 7 | 400 | 4.01 | -1.63 |
| 8 | 370 | 6.03 | -1.72 |
| 9 | 280 | 5.20 | -0.05 |
| 10 | 420 | 3.05 | -2.07 |
| 11 | 650 | 3.91 | -1.94 |
| 12 | 260 | 8.42 | -1.38 |
| 13 | 270 | 3.47 | -2.05 |
| 14 | 190 | 5.16 | -0.76 |
| 15 | 590 | 2.34 | -1.48 |
| 16 | 590 | 3.25 | -1.45 |
| 17 | 590 | 1.89 | -1.82 |
| 18 | 940 | 2.85 | -1.48 |
| 19 | 190 | 5.50 | -1.60 |
| 20 | 170 | 2.88 | -2.17 |
| 21 | 250 | 7.54 | -2.96 |
| 22 | 160 | 7.38 | -0.58 |
| 23 | 320 | 1.56 | -1.25 |
| 24 | 170 | 3.47 | -0.86 |
| 25 | 500 | 2.60 | -1.45 |
| 26 | 270 | 2.97 | -1.67 |
| 27 | 230 | 4.21 | -1.84 |
| 28 | 170 | 4.21 | -2.31 |
| 29 | 130 | 3.93 | -1.03 |
| 30 | 630 | 10.49 | -1.22 |
| 31 | 790 | 8.52 | -3.19 |
| 32 | 700 | 3.96 | -2.03 |
| 33 | 1550 | 3.93 | -0.32 |
| 34 | 910 | 7.45 | -0.29 |
| 35 | 3100 | 3.71 | -1.40 |
| 36 | 2930 | 4.09 | -0.04 |
| 37 | 1090 | 5.17 | -1.60 |
| 38 | 1090 | 7.32 | -2.52 |
| 39 | 1430 | 6.27 | -1.30 |
| 40 | 200 | 8.09 | -1.52 |
| 41 | 280 | 8.38 | -3.25 |
| 42 | 200 | 6.27 | -0.12 |
| 43 | 340 | 4.94 | -1.81 |
| 44 | 170 | 2.89 | -0.86 |
| 45 | 730 | 3.84 | -1.88 |
| 46 | 360 | 1.83 | -1.33 |
| 47 | 310 | 1.91 | -1.93 |
| 48 | 210 | 8.06 | -0.85 |
| 49 | 190 | 2.53 | -0.64 |
| 50 | 170 | 11.56 | -1.34 |
| 51 | 170 | 14.47 | -3.47 |
| 52 | 120 | 9.86 | -0.31 |
| 53 | 130 | 7.65 | -2.18 |
| 54 | 90 | 5.58 | -0.76 |
| 55 | 620 | 5.79 | -2.25 |
| 56 | 410 | 4.83 | -2.11 |
| 57 | 270 | 7.94 | -2.82 |
| 58 | 270 | 8.14 | -2.36 |
| 59 | 200 | 7.91 | -3.35 |
| 60 | 2000 | 8.00 | -1.97 |
| 61 | 2680 | 3.54 | -1.21 |
| 62 | 850 | 10.15 | -1.09 |
| 63 | 1260 | 18.32 | -3.91 |
| 64 | 890 | 10.62 | -2.33 |
| 65 | 470 | 4.49 | -1.99 |
| 66 | 710 | 4.96 | -2.02 |
| 67 | 290 | 6.44 | -2.35 |
| 68 | 380 | 17.02 | -3.08 |
| 69 | 220 | 6.85 | -2.85 |
| 70 | 360 | 7.75 | -1.57 |
| 71 | 380 | 9.78 | -3.05 |
| 72 | 610 | 0.96 | -1.15 |
| 73 | 790 | 0.73 | -1.71 |
| 74 | 260 | 4.19 | -0.94 |
| 75 | 300 | 1.53 | -2.16 |
| 76 | 230 | 6.34 | -0.89 |
| 77 | 400 | 3.28 | -1.69 |
| 78 | 720 | 1.10 | -1.75 |
| 79 | 160 | 4.17 | -0.37 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.7). **0 of 106 signals passed** clearly; 8 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour cos | sell high, buy low | 1.4 | 1.2 | +77% |
| Market dispersion | buy high, sell low | 1.2 | 0.8 | +56% |
| Halving cycle cos | buy high, sell low | 1.0 | 1.1 | +70% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.6 | 1.2 | +75% |
| Elliott phase cos | buy high, sell low | 0.5 | 1.2 | +31% |
| Binance volume surprise | buy high, sell low | 0.3 | 1.4 | +75% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.1 | 0.4 | +23% |
| Donchian position | buy high, sell low | 0.2 | 0.8 | +48% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 8.36 luck checks failed on average, 63 beat the null, 0 passed all, their 40 best by practice score made a median +2.3% on the test (65% positive), best val score -0.88; without: 1200 genomes, 6.87 luck checks failed on average, 323 beat the null, 1 passed all, their 40 best by practice score made a median -3.0% on the test (33% positive), best val score 0.02.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -1.1% median on the test, 102 beat the null; without the data +1.2% median on the test, 170 beat the null.
