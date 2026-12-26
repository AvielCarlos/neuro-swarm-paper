# Overnight research leaderboard

History 2020-01-07 to 2026-10-27 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-27 to 2026-12-26** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.34.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.8% | 1.07 | 5.3% |
| Buy & hold, all 50 equal weight | -38.7% | -3.74 | 47.7% |
| Buy & hold, BTC | -38.7% | -4.02 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Core 1h triplet 14 (crossbred) | neural | 2.34 | 2.48 | 2.20 | 0.60 | 11.9% | +10.5% | 2.94 | 5.1% | 80% | 0.00 | 44% |
| 2 | past best | neural | 2.49 | 2.70 | 2.29 | 0.72 | 11.8% | +3.1% | 0.94 | 6.2% | 83% | 0.01 | 46% |
| 3 | Alts 1h 44 (crossbred) | neural | 2.12 | 2.28 | 1.97 | 0.48 | 10.8% | +11.4% | 2.70 | 5.1% | 76% | -0.07 | 48% |
| 4 | Core 1h 4 (crossbred) | neural | 2.47 | 2.75 | 2.18 | 0.75 | 12.0% | +11.7% | 2.87 | 5.9% | 81% | -0.02 | 48% |
| 5 | past best | neural | 2.46 | 2.80 | 2.11 | 0.77 | 11.3% | +5.1% | 1.39 | 6.4% | 80% | 0.01 | 48% |
| 6 | Core 1h 2 (chop) | neural | 2.30 | 2.11 | 2.49 | 0.39 | 17.9% | +8.1% | 2.13 | 5.6% | 80% | 0.00 | 47% |
| 7 | past best | neural | 2.12 | 2.08 | 2.16 | 0.37 | 11.1% | +8.0% | 2.33 | 5.5% | 83% | -0.06 | 38% |
| 8 | Alts 1h 44 (crossbred) | neural | 2.26 | 2.46 | 2.06 | 0.59 | 14.3% | +10.3% | 2.44 | 5.8% | 74% | -0.13 | 48% |
| 9 | past best | neural | 2.59 | 2.48 | 2.69 | 0.60 | 12.8% | +4.7% | 1.32 | 7.1% | 80% | -0.01 | 47% |
| 10 | past best | neural | 2.22 | 2.79 | 1.65 | 0.77 | 14.4% | -6.4% | -1.72 | 8.2% | 80% | 0.12 | 46% |
| 11 | past best | neural | 2.07 | 2.17 | 1.97 | 0.42 | 9.6% | +6.9% | 2.10 | 5.1% | 80% | -0.07 | 38% |
| 12 | past best | neural | 2.42 | 2.37 | 2.47 | 0.54 | 11.8% | +8.1% | 2.17 | 5.7% | 81% | -0.08 | 48% |
| 13 | past best | neural | 1.93 | 2.23 | 1.64 | 0.45 | 13.6% | +0.4% | 0.22 | 7.7% | 78% | 0.08 | 44% |
| 14 | past best | neural | 2.25 | 2.68 | 1.82 | 0.71 | 12.0% | +11.4% | 2.57 | 6.0% | 76% | -0.12 | 47% |
| 15 | past best | neural | 2.07 | 2.25 | 1.90 | 0.47 | 11.9% | -1.6% | -0.28 | 7.4% | 81% | 0.03 | 46% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.42, 77% positive. Correlation between validation score and test Sharpe: -0.18 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Fear & Greed 7d change | 1.00 |
| VIX level | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Long/short account ratio | 1.00 |
| Funding rate | 1.00 |
| Daily pivot distance | 1.00 |
| Wikipedia crypto attention | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +6.7% return, Sharpe 2.91, max drawdown 3.2%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 1.96 | 81% | +14.2% | 4.68 |
| 2 | +0.34·[News tone 24h] +1.75·[max(10y yield 5d change, MACD hist)] +0.99·[(Autocorrelation 3d - BTC hash rate 14d change)] -2.01·[(Return 7d - Stablecoin supply 7d change)] (every 7d) | 1.23 | 59% | -4.2% | -1.92 |
| 3 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.13 | 61% | +15.1% | 5.05 |
| 4 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.62 | 78% | +3.2% | 0.90 |
| 5 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.55 | 74% | +5.1% | 1.43 |
| 6 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.26 | 69% | +9.0% | 2.83 |
| 7 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.43 | 69% | +9.9% | 3.35 |
| 8 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] (every bar) | 1.53 | 72% | +10.9% | 2.61 |
| 9 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] (every bar) | 1.36 | 70% | +13.2% | 4.81 |
| 10 | +6.70·[Trend 30d (vol-scaled)] -4.35·[(Return 7d - Open interest 1d change)] +0.11·[Wikipedia crypto attention when Autocorrelation 3d > 0] -2.34·[BTC 1d move × News: Lawsuits & fraud] (every 7d) | 1.06 | 59% | +11.6% | 3.22 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +1.5% return, Sharpe 1.12, max drawdown 3.0%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +8.45·Funding carry -2.70·Hour-of-day seasonality +2.35·Trend-following -2.30·Breakout -1.73·Moving-average trend (every 3d) | Past best | 1.37 | 61% | +4.8% | 3.90 |
| 2 | +15.63·BTC lead-lag -9.64·Cascade fade +5.02·Grid +2.50·Pairs / relative value -2.43·Moving-average trend (every 7d) | Majors 1h | 0.61 | 52% | +1.8% | 0.75 |
| 3 | -9.19·Cascade fade +7.48·Funding carry +7.08·BTC lead-lag -4.14·Grid -3.65·Momentum rotation (every 7d) | Majors 1h | 0.92 | 56% | +5.0% | 1.86 |
| 4 | +11.42·Funding carry +7.93·Momentum rotation +3.65·Trend-following -3.27·BTC lead-lag +2.73·Pairs / relative value (every 3d) | Past best | 0.94 | 56% | +2.9% | 2.21 |
| 5 | +3.47·Funding carry +1.94·Hour-of-day seasonality +1.59·Cascade fade +1.38·Momentum rotation -1.17·Moving-average trend (every 3d) | Majors 1h | 0.66 | 54% | -7.6% | -4.44 |
| 6 | +5.66·Trend-following +2.96·Grid -2.83·Funding carry -2.16·DCA (buy the dip) +2.01·Moving-average trend (every 3d) | Core 1h twin | 0.53 | 46% | +15.8% | 4.36 |
| 7 | +5.07·Trend-following -3.35·Moving-average trend -2.95·Cascade fade -2.25·Grid +1.34·Breakout (every 3d) | Majors 1h | 0.60 | 52% | +14.2% | 3.82 |
| 8 | +11.54·Funding carry +2.70·Trend-following +2.09·RSI reversion -1.55·Momentum rotation +1.19·Mean reversion (every 3d) | Past best | 1.37 | 56% | +6.5% | 2.61 |
| 9 | +6.05·Trend-following -2.63·BTC lead-lag -2.19·Breakout -2.05·Cascade fade -0.98·Pairs / relative value (every 3d) | Core 1h twin | 0.55 | 50% | +12.5% | 4.04 |
| 10 | +6.59·Trend-following -1.49·Short-term reversal -1.45·BTC lead-lag -1.41·Pairs / relative value -1.37·Breakout (every 3d) | Core 1h twin | 0.46 | 44% | +29.0% | 4.28 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +7.8% | +8.1% | +6.8% | +7.9% |
| Core 1h twin (all 1h) | +5.1% | +5.6% | +2.9% | +5.8% |
| Core 1h triplet (all 1h) | +13.7% | +13.7% | +13.4% | +13.7% |
| Bot styles (all 1h) | +8.0% | +8.0% | +6.5% | +8.0% |
| 4h swing (all 4h) | +4.3% | +4.3% | +4.5% | +4.2% |
| 4h swing twin (all 4h) | +10.3% | +10.3% | +8.3% | +10.6% |
| Majors 1h (majors 1h) | +2.7% | +3.0% | +2.5% | +2.7% |
| Majors 4h (majors 4h) | +1.2% | +1.2% | -0.3% | +1.4% |
| Alts 1h (alts 1h) | +9.3% | +9.4% | +10.1% | +9.1% |
| Alts 4h (alts 4h) | +6.8% | +6.8% | +0.3% | +7.7% |
| Recent year 1h (all 1h recent) | +1.7% | +1.8% | +2.7% | +1.8% |
| Recent year 4h (all 4h recent) | +8.5% | +8.5% | +10.5% | +8.1% |
| Recent majors (majors 1h recent) | -0.4% | +1.0% | -0.6% | -0.6% |
| Recent alts (alts 1h recent) | +2.3% | +2.9% | +1.2% | +2.4% |
| No mirror 1h (all 1h) | +5.1% | +4.9% | +5.8% | +5.0% |
| No mirror 4h (all 4h) | +3.4% | +3.4% | +2.8% | +3.6% |

Species teams on the test window: neural +2.8%; formula +6.7%; style +1.5%.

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
| Stablecoin supply 7d change | high | 33 | +0.31% | 0.65x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 5 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1618 |
| val drawdown | big losses in practice | 1764 |
| exposure | barely trading | 225 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 949 |
| months won | one lucky month carrying the rest | 1827 |
| up and down markets | only winning in one market direction | 1186 |
| deflated Sharpe | best-of-many-tries luck | 3174 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2080 |
| both coin groups | edge on only a few coins | 1069 |
| early and late | edge in only one stretch of time | 1594 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3010 |
| beats null | scores luck alone reaches on scrambled history | 2228 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.52 (Sharpe -0.23); Core 1h triplet reached val score -2.04 (Sharpe 0.30); 4h swing twin reached val score -1.92 (Sharpe 0.02); Majors 1h reached val score -1.24 (Sharpe 0.96). **The bar for real genomes: val score above -1.24.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.80 | 3.75 | 3.63 |
| formula | 3.70 | 1.68 | 2.02 |
| style | 3.36 | 2.48 | -0.16 |

## What works with what (ledger after 64 batch(es), older votes fade)

Worked best together: Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Coin Wikipedia attention + S&P 500 5d return (-0.00); News: Hacks & exploits + Quarter-hour buying pressure 4h (-0.00); Binance volume surprise + Coin Wikipedia attention (-0.01); Coin Wikipedia attention + Elliott phase cos (-0.01); Coin Wikipedia attention + Moon phase sin (placebo) (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1008.23); DeFi TVL 7d change + Fear & Greed level (-238.96); Relative strength 7d + Return 1d (-191.05); 10y yield 5d change + US dollar 5d change (-153.32); 10y yield 5d change + Return 4h (-144.80); Regression projection 3d->1d + Volatility regime (-137.72).

**Placebo check:** moon-phase inputs rank 11 and 81 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Wikipedia attention 7d change, ADX trend strength, Correlation to BTC 7d, Ichimoku tenkan-kijun, Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 130 | 5.59 | -0.46 |
| 1 | 160 | 7.99 | -1.95 |
| 2 | 130 | 6.45 | 0.46 |
| 3 | 210 | 1.57 | -1.37 |
| 4 | 100 | 5.37 | 0.57 |
| 5 | 650 | 2.66 | -1.65 |
| 6 | 420 | 2.58 | -1.05 |
| 7 | 270 | 3.78 | -1.73 |
| 8 | 260 | 7.41 | -0.27 |
| 9 | 190 | 6.96 | 0.33 |
| 10 | 490 | 3.39 | -1.24 |
| 11 | 640 | 4.04 | -1.43 |
| 12 | 300 | 7.20 | -0.15 |
| 13 | 310 | 2.63 | -2.06 |
| 14 | 220 | 2.95 | 0.98 |
| 15 | 630 | 2.23 | -1.27 |
| 16 | 630 | 3.70 | -1.56 |
| 17 | 630 | 1.05 | -1.51 |
| 18 | 970 | 4.36 | -1.69 |
| 19 | 200 | 6.43 | 0.36 |
| 20 | 130 | 7.28 | -0.39 |
| 21 | 130 | 7.42 | -2.63 |
| 22 | 130 | 4.03 | -0.01 |
| 23 | 140 | 3.50 | -1.52 |
| 24 | 90 | 5.94 | 0.24 |
| 25 | 720 | 1.00 | -1.67 |
| 26 | 410 | 4.35 | -1.36 |
| 27 | 310 | 2.67 | -2.10 |
| 28 | 280 | 4.67 | -1.94 |
| 29 | 170 | 3.68 | 0.33 |
| 30 | 680 | 7.20 | -1.14 |
| 31 | 700 | 8.85 | -2.81 |
| 32 | 690 | 4.48 | -1.41 |
| 33 | 1490 | 5.15 | -0.65 |
| 34 | 950 | 7.90 | -0.59 |
| 35 | 2130 | 3.16 | -1.46 |
| 36 | 730 | 3.31 | -0.96 |
| 37 | 470 | 2.54 | -1.60 |
| 38 | 460 | 6.51 | -0.70 |
| 39 | 400 | 5.46 | -0.27 |
| 40 | 130 | 6.48 | -0.40 |
| 41 | 140 | 9.45 | -2.83 |
| 42 | 140 | 3.32 | -0.05 |
| 43 | 150 | 2.34 | -1.55 |
| 44 | 100 | 7.41 | 0.39 |
| 45 | 760 | 2.20 | -1.97 |
| 46 | 400 | 0.82 | -1.50 |
| 47 | 340 | 5.84 | -2.18 |
| 48 | 250 | 7.07 | -0.18 |
| 49 | 220 | 3.36 | 0.38 |
| 50 | 190 | 14.23 | 0.01 |
| 51 | 280 | 13.04 | -3.89 |
| 52 | 150 | 8.87 | 0.02 |
| 53 | 240 | 3.80 | -2.29 |
| 54 | 120 | 9.85 | 0.01 |
| 55 | 610 | 5.20 | -2.15 |
| 56 | 150 | 5.49 | -1.21 |
| 57 | 140 | 6.38 | -3.14 |
| 58 | 140 | 7.60 | -3.26 |
| 59 | 90 | 7.73 | -3.24 |
| 60 | 740 | 6.20 | -3.38 |
| 61 | 2100 | 4.24 | -1.47 |
| 62 | 460 | 9.43 | -0.48 |
| 63 | 540 | 16.00 | -3.33 |
| 64 | 390 | 9.98 | -0.74 |
| 65 | 340 | 6.74 | -3.17 |
| 66 | 660 | 4.14 | -1.92 |
| 67 | 290 | 8.14 | -2.65 |
| 68 | 280 | 14.95 | -0.26 |
| 69 | 180 | 8.05 | -0.09 |
| 70 | 170 | 6.97 | -0.69 |
| 71 | 210 | 5.12 | -3.03 |
| 72 | 300 | 0.90 | -1.27 |
| 73 | 500 | 2.23 | -2.13 |
| 74 | 120 | 4.61 | 0.07 |
| 75 | 140 | 1.97 | -2.14 |
| 76 | 140 | 6.78 | 0.08 |
| 77 | 150 | 3.72 | -1.67 |
| 78 | 630 | 2.22 | -1.55 |
| 79 | 90 | 4.95 | 0.24 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 21 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour sin | buy high, sell low | 2.0 | 0.4 | +25% |
| Hour cos | buy high, sell low | 2.0 | 0.4 | +25% |
| Halving cycle cos | buy high, sell low | 0.6 | 1.6 | +97% |
| Market dispersion | buy high, sell low | 1.7 | 0.3 | +16% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.9 | 1.0 | +52% |
| Return 7d | buy high, sell low | 0.1 | 1.7 | +91% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.1 | 0.5 | +26% |
| VIX level | buy high, sell low | 0.3 | 1.2 | +58% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 1.3 | +73% |
| Stablecoin supply 7d change | buy high, sell low | 0.2 | 1.2 | +74% |
| Elliott phase cos | buy high, sell low | 0.5 | 0.6 | +16% |
| Margin longs vs shorts 7d change | sell high, buy low | 0.4 | 0.7 | +44% |
| Long/short account ratio | sell high, buy low | 0.9 | 0.2 | +1% |
| Distance from 7d mean | buy high, sell low | 0.3 | 0.7 | +40% |
| Return 3d | buy high, sell low | 0.2 | 0.6 | +32% |
| Weekday cos | sell high, buy low | 0.1 | 0.5 | +30% |
| US dollar 5d change | sell high, buy low | 0.1 | 0.4 | +20% |
| Weekday sin | sell high, buy low | 0.1 | 0.4 | +22% |
| Funding 7d avg | sell high, buy low | 0.2 | 0.2 | +6% |
| BTC implied vol (DVOL) | sell high, buy low | 0.1 | 0.1 | +4% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.74 luck checks failed on average, 94 beat the null, 0 passed all, their 40 best by practice score made a median +4.4% on the test (82% positive), best val score 0.1; without: 1200 genomes, 7.36 luck checks failed on average, 241 beat the null, 1 passed all, their 40 best by practice score made a median +3.3% on the test (70% positive), best val score 0.46.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +4.3% median on the test, 112 beat the null; without the data +3.6% median on the test, 144 beat the null.
