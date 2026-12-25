# Overnight research leaderboard

History 2020-01-06 to 2026-10-26 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-26 to 2026-12-25** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.43.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +5.4% | 1.59 | 4.7% |
| Buy & hold, all 50 equal weight | -37.9% | -3.63 | 47.7% |
| Buy & hold, BTC | -37.5% | -3.86 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | No mirror 4h 79 (crossbred) | neural | 1.98 | 1.95 | 2.01 | 0.29 | 12.7% | +4.3% | 1.37 | 5.7% | 80% | 0.05 | 44% |
| 2 | past best | neural | 2.00 | 1.87 | 2.13 | 0.26 | 16.5% | -3.5% | -0.77 | 9.1% | 78% | 0.06 | 48% |
| 3 | No mirror 1h 74 (crossbred) | neural | 2.06 | 2.34 | 1.79 | 0.52 | 12.3% | +7.3% | 1.83 | 7.2% | 74% | -0.06 | 45% |
| 4 | No mirror 4h 79 (crossbred) | neural | 1.88 | 1.69 | 2.07 | 0.18 | 12.6% | +14.2% | 3.64 | 4.2% | 78% | -0.08 | 46% |
| 5 | past best | neural | 1.73 | 1.60 | 1.86 | 0.14 | 14.5% | +3.7% | 0.96 | 6.8% | 70% | 0.00 | 47% |
| 6 | past best | neural | 1.87 | 1.79 | 1.95 | 0.22 | 11.6% | -1.0% | -0.18 | 6.1% | 74% | 0.04 | 40% |
| 7 | Alts 1h 44 (crossbred) | neural | 1.87 | 2.28 | 1.46 | 0.49 | 13.7% | +5.8% | 1.58 | 7.1% | 65% | -0.06 | 42% |
| 8 | past best | neural | 1.71 | 1.91 | 1.52 | 0.27 | 13.0% | -2.4% | -0.55 | 8.7% | 76% | 0.09 | 42% |
| 9 | past best | neural | 1.82 | 2.13 | 1.50 | 0.40 | 12.0% | -4.8% | -1.13 | 12.4% | 67% | 0.13 | 47% |
| 10 | past best | neural | 1.59 | 1.71 | 1.47 | 0.18 | 11.5% | +1.7% | 0.67 | 6.0% | 70% | 0.01 | 35% |
| 11 | past best | neural | 1.70 | 1.80 | 1.60 | 0.23 | 13.0% | +2.5% | 0.69 | 7.8% | 78% | -0.08 | 46% |
| 12 | 4h swing 24 (crossbred) | neural | 1.97 | 2.29 | 1.64 | 0.49 | 13.6% | +6.8% | 1.61 | 6.9% | 85% | 0.00 | 47% |
| 13 | Core 1h 4 (crossbred) | neural | 1.93 | 1.80 | 2.05 | 0.22 | 10.1% | +7.0% | 1.72 | 6.4% | 67% | -0.07 | 47% |
| 14 | past best | neural | 1.85 | 2.31 | 1.39 | 0.50 | 14.4% | +8.7% | 2.23 | 4.9% | 74% | 0.10 | 48% |
| 15 | 4h swing 24 (crossbred) | neural | 2.01 | 2.55 | 1.48 | 0.64 | 13.6% | -0.4% | 0.03 | 7.4% | 80% | 0.03 | 46% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.87, 67% positive. Correlation between validation score and test Sharpe: -0.08 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Fear & Greed 7d change | 1.00 |
| VIX level | 1.00 |
| 10y yield 5d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Long/short account ratio | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Regression slope 3d | 1.00 |
| Options skew 25d | 1.00 |
| Funding rate | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.3% return, Sharpe 1.64, max drawdown 4.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +5.29·[BTC buying pressure 4h] -1.15·[max(MACD hist, Buying pressure 4h)] -2.16·[(Funding rate - Trend 30d (vol-scaled))] -0.75·[ADX trend strength × News: Fed & macro] (every 7d) | 1.58 | 70% | +2.9% | 0.69 |
| 2 | +1.28·[min(Hacker News crypto attention, Stablecoin supply 7d change)] +1.41·[(BTC 1h move - BTC on-chain transactions 7d change)] -0.87·[(Return 7d - News: Adoption & partnerships)] +0.85·[Stablecoin supply 7d change when DI+ minus DI- > 0] (every 7d) | 1.15 | 65% | +1.9% | 0.65 |
| 3 | +3.90·[BTC buying pressure 4h] +0.22·[Quarter-hour buying pressure 4h] +0.89·[Fear & Greed level when Ichimoku cloud distance > 0] +0.13·[Last 15 min push] (every 7d) | 1.67 | 70% | -4.1% | -0.70 |
| 4 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 1.95 | 80% | +13.7% | 4.53 |
| 5 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.52 | 72% | +4.9% | 1.40 |
| 6 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.22 | 67% | +8.7% | 2.75 |
| 7 | +5.08·[BTC buying pressure 4h] -0.13·[DeFi TVL 7d change] +0.95·[(Regression slope 14d - Skewness 7d)] +0.09·[MACD hist × Funding rate] (every 7d) | 1.60 | 72% | -12.6% | -2.63 |
| 8 | -0.20·[max(Halving cycle sin, Hour cos)] +17.19·[Stablecoin supply 7d change] +3.54·[Return 7d] -1.25·[News: Lawsuits & fraud × S&P 500 5d return] (every 12h) | 0.56 | 56% | +19.3% | 3.65 |
| 9 | -1.22·[max(Donchian position, Stablecoin supply 7d change)] +3.01·[(Trend 30d (vol-scaled) - Ichimoku tenkan-kijun)] -0.31·[News tone shift (24h vs 7d) × Volume surprise] +0.39·[max(Market dispersion, Return 1h)] (every 7d) | 0.77 | 61% | +6.6% | 2.97 |
| 10 | +0.70·[BTC hash rate 14d change] -0.10·[min(Volatility regime, BTC implied vol (DVOL))] +4.93·[(Fear & Greed level - Fear & Greed 7d change)] +0.67·[min(Kurtosis 7d, ADX trend strength)] (every bar) | 1.39 | 70% | +7.8% | 2.63 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +9.1% return, Sharpe 4.15, max drawdown 3.5%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +10.06·Funding carry -2.60·Pairs / relative value +2.47·Grid +2.30·Breakout +2.27·Mean reversion (every 7d) | Past best | 1.26 | 70% | +6.4% | 4.16 |
| 2 | -2.58·Hour-of-day seasonality +2.40·Funding carry +1.48·Trend-following -1.41·Moving-average trend +1.28·RSI reversion (every 7d) | Past best | 1.32 | 61% | +11.7% | 3.83 |
| 3 | +5.58·Grid +5.33·Breakout -4.25·Hour-of-day seasonality -3.48·Moving-average trend +2.67·RSI reversion (every 7d) | Bot styles | 1.40 | 65% | +6.0% | 2.22 |
| 4 | -4.99·Pairs / relative value +3.98·Funding carry -3.96·Hour-of-day seasonality +2.76·Trend-following +2.39·DCA (buy the dip) (every 7d) | No mirror 1h | 1.37 | 61% | +12.4% | 4.06 |
| 5 | +9.32·Funding carry -7.08·Hour-of-day seasonality +5.95·RSI reversion +4.25·Grid +3.42·Breakout (every 7d) | 4h swing twin | 1.21 | 59% | +8.0% | 4.76 |
| 6 | +4.06·Grid +1.08·Trend-following +0.65·Short-term reversal -0.49·Hour-of-day seasonality -0.29·Mean reversion (every 7d) | Past best | 1.28 | 65% | +7.3% | 2.54 |
| 7 | +7.22·RSI reversion -6.03·Hour-of-day seasonality -5.82·Cascade fade -4.32·Moving-average trend +3.64·Trend-following (every 7d) | Core 1h triplet | 1.25 | 67% | +5.9% | 2.56 |
| 8 | -5.24·Hour-of-day seasonality +3.72·Funding carry +3.33·Trend-following -3.04·Moving-average trend +1.91·Breakout (every 7d) | Bot styles | 1.31 | 69% | +13.0% | 4.14 |
| 9 | +8.89·Breakout -8.83·Moving-average trend -8.48·Hour-of-day seasonality -8.09·Cascade fade +6.17·Funding carry (every 7d) | Majors 1h | 1.08 | 69% | +3.0% | 1.89 |
| 10 | +4.80·Grid -4.51·Hour-of-day seasonality +3.39·Funding carry -3.14·Pairs / relative value -2.73·Moving-average trend (every 7d) | Bot styles | 1.19 | 67% | +6.3% | 1.66 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +2.3% | +2.3% | +5.5% | +1.8% |
| Core 1h twin (all 1h) | +11.2% | +11.2% | +8.4% | +11.7% |
| Core 1h triplet (all 1h) | +6.5% | +6.5% | +2.9% | +6.9% |
| Bot styles (all 1h) | +6.4% | +6.4% | +5.3% | +6.6% |
| 4h swing (all 4h) | +5.0% | +5.0% | +6.0% | +5.0% |
| 4h swing twin (all 4h) | -1.6% | -1.6% | -2.8% | -1.5% |
| Majors 1h (majors 1h) | +5.3% | +5.3% | +4.6% | +5.7% |
| Majors 4h (majors 4h) | +6.9% | +6.9% | +0.3% | +7.9% |
| Alts 1h (alts 1h) | +3.4% | +3.4% | +7.9% | +2.7% |
| Alts 4h (alts 4h) | +3.7% | +3.7% | +6.1% | +3.6% |
| Recent year 1h (all 1h recent) | -4.6% | -4.6% | -9.2% | -3.8% |
| Recent year 4h (all 4h recent) | -2.5% | -2.5% | -2.6% | -2.6% |
| Recent majors (majors 1h recent) | +3.9% | +3.9% | +2.6% | +4.5% |
| Recent alts (alts 1h recent) | +0.7% | +1.2% | -0.8% | +0.9% |
| No mirror 1h (all 1h) | +11.0% | +11.0% | +8.9% | +11.4% |
| No mirror 4h (all 4h) | +8.0% | +8.0% | +9.3% | +8.0% |

Species teams on the test window: neural +5.4%; formula +4.3%; style +9.1%.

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

3180 genomes scored this batch. 0 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1461 |
| val drawdown | big losses in practice | 2136 |
| exposure | barely trading | 235 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 724 |
| months won | one lucky month carrying the rest | 1843 |
| up and down markets | only winning in one market direction | 1009 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2165 |
| both coin groups | edge on only a few coins | 1161 |
| early and late | edge in only one stretch of time | 1390 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3161 |
| beats null | scores luck alone reaches on scrambled history | 2862 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -0.68 (Sharpe 1.82); Core 1h triplet reached val score -1.82 (Sharpe 0.04); 4h swing twin reached val score -2.15 (Sharpe 0.14); Majors 1h reached val score -0.91 (Sharpe 0.97). **The bar for real genomes: val score above -0.68.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 0.46 | 3.60 | 2.12 |
| formula | 3.85 | 3.23 | 1.77 |
| style | 3.81 | 0.90 | 1.16 |

## What works with what (ledger after 58 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Last 15 min push + News: Lawsuits & fraud (-0.00); Coin news tone 7d + Volatility regime (-0.00); Margin longs vs shorts 7d change + Return 12h (-0.00); Coin Wikipedia attention + Kaufman efficiency (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1740.99); 10y yield 5d change + US dollar 5d change (-397.96); Fear & Greed level + S&P 500 20d return (-304.92); 10y yield 5d change + Return 1d (-286.24); Kurtosis 7d + Return 12h (-285.05); DeFi TVL 7d change + Fear & Greed level (-264.59).

**Placebo check:** moon-phase inputs rank 5 and 75 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: ADX trend strength, Variance ratio (Hurst proxy), Kurtosis 7d, Ichimoku tenkan-kijun, BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 6.61 | -0.48 |
| 1 | 130 | 7.73 | -3.04 |
| 2 | 130 | 7.25 | -0.15 |
| 3 | 130 | -1.33 | -1.77 |
| 4 | 90 | 3.10 | 0.00 |
| 5 | 640 | 2.64 | -1.44 |
| 6 | 410 | 2.35 | -1.12 |
| 7 | 270 | 4.25 | -1.86 |
| 8 | 260 | 7.05 | -1.25 |
| 9 | 200 | 4.96 | -0.18 |
| 10 | 590 | 2.98 | -0.65 |
| 11 | 790 | 1.93 | -2.02 |
| 12 | 370 | 8.61 | -0.83 |
| 13 | 380 | 5.56 | -1.83 |
| 14 | 280 | 5.07 | -0.19 |
| 15 | 520 | 6.29 | -1.00 |
| 16 | 520 | 3.52 | -0.70 |
| 17 | 510 | 2.52 | -0.45 |
| 18 | 1040 | 3.96 | -1.94 |
| 19 | 160 | 5.74 | -0.07 |
| 20 | 130 | 8.14 | -0.96 |
| 21 | 130 | 7.93 | -2.81 |
| 22 | 130 | 7.69 | -0.36 |
| 23 | 140 | 4.93 | -1.27 |
| 24 | 90 | 7.94 | 0.01 |
| 25 | 720 | 2.67 | -1.73 |
| 26 | 390 | 1.74 | -0.62 |
| 27 | 300 | 7.43 | -1.60 |
| 28 | 270 | 1.33 | -2.15 |
| 29 | 170 | 4.44 | -0.22 |
| 30 | 640 | 7.90 | -1.31 |
| 31 | 710 | 8.92 | -3.01 |
| 32 | 710 | 6.76 | -1.09 |
| 33 | 1410 | 4.74 | -1.23 |
| 34 | 950 | 4.99 | -0.89 |
| 35 | 2300 | 2.65 | -1.10 |
| 36 | 1800 | 2.09 | -0.75 |
| 37 | 890 | 4.26 | -1.58 |
| 38 | 780 | 9.32 | -1.46 |
| 39 | 810 | 4.00 | -0.72 |
| 40 | 140 | 7.15 | -1.32 |
| 41 | 140 | 8.71 | -2.74 |
| 42 | 140 | 5.95 | -0.13 |
| 43 | 150 | -1.14 | -1.28 |
| 44 | 100 | 6.46 | -0.02 |
| 45 | 710 | 4.08 | -1.56 |
| 46 | 470 | 2.13 | -1.23 |
| 47 | 300 | 4.05 | -2.05 |
| 48 | 290 | 7.48 | -0.39 |
| 49 | 210 | 4.36 | -0.07 |
| 50 | 290 | 15.09 | -1.13 |
| 51 | 310 | 18.43 | -3.91 |
| 52 | 220 | 11.46 | -0.56 |
| 53 | 350 | 6.74 | -2.78 |
| 54 | 190 | 10.03 | -0.78 |
| 55 | 630 | 5.25 | -1.93 |
| 56 | 420 | 7.56 | -2.88 |
| 57 | 270 | 7.15 | -2.56 |
| 58 | 270 | 9.25 | -1.12 |
| 59 | 200 | 8.02 | -2.86 |
| 60 | 2770 | 4.93 | -0.65 |
| 61 | 3040 | 5.10 | -0.36 |
| 62 | 1020 | 11.27 | -2.55 |
| 63 | 1220 | 14.27 | -3.04 |
| 64 | 1300 | 12.14 | -2.46 |
| 65 | 400 | 4.78 | -2.80 |
| 66 | 730 | 4.28 | -1.57 |
| 67 | 340 | 6.58 | -2.17 |
| 68 | 280 | 16.41 | -0.94 |
| 69 | 180 | 8.51 | -0.66 |
| 70 | 250 | 6.68 | -0.95 |
| 71 | 270 | 6.01 | -3.26 |
| 72 | 400 | 4.67 | -0.45 |
| 73 | 640 | 2.99 | -0.73 |
| 74 | 190 | 7.58 | 0.22 |
| 75 | 140 | 2.54 | -2.16 |
| 76 | 140 | 7.32 | -0.49 |
| 77 | 150 | 1.07 | -0.76 |
| 78 | 630 | 2.74 | -1.75 |
| 79 | 90 | 6.08 | 0.40 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.82). **0 of 106 signals passed** clearly; 13 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Return 7d | buy high, sell low | 0.4 | 2.2 | +120% |
| Hour sin | sell high, buy low | 1.6 | 1.0 | +59% |
| Hour cos | sell high, buy low | 1.6 | 1.0 | +59% |
| Market dispersion | buy high, sell low | 1.5 | 0.7 | +41% |
| Halving cycle cos | buy high, sell low | 0.5 | 1.3 | +81% |
| VIX level | buy high, sell low | 0.6 | 1.2 | +58% |
| Trend 30d (vol-scaled) | buy high, sell low | 1.0 | 0.7 | +35% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.0 | 0.7 | +39% |
| Ichimoku cloud distance | buy high, sell low | 0.2 | 1.4 | +78% |
| Same-hour seasonality 60d | sell high, buy low | 0.5 | 1.0 | +47% |
| Distance from 7d mean | buy high, sell low | 0.3 | 1.1 | +61% |
| Donchian position | buy high, sell low | 0.2 | 1.2 | +61% |
| Weekday cos | sell high, buy low | 0.1 | 1.2 | +71% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.81 luck checks failed on average, 8 beat the null, 0 passed all, their 40 best by practice score made a median +5.3% on the test (82% positive), best val score -0.37; without: 1200 genomes, 7.4 luck checks failed on average, 49 beat the null, 0 passed all, their 40 best by practice score made a median -0.1% on the test (50% positive), best val score -0.08.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +1.3% median on the test, 90 beat the null; without the data -0.8% median on the test, 83 beat the null.
