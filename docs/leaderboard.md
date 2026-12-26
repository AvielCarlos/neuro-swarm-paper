# Overnight research leaderboard

History 2020-01-07 to 2026-10-27 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-27 to 2026-12-26** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.28.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +9.2% | 2.85 | 4.7% |
| Buy & hold, all 50 equal weight | -39.0% | -3.78 | 47.7% |
| Buy & hold, BTC | -38.3% | -3.96 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.50 | 2.91 | 2.09 | 0.81 | 16.6% | +12.6% | 3.51 | 5.3% | 80% | -0.01 | 44% |
| 2 | past best | neural | 2.52 | 2.76 | 2.28 | 0.75 | 12.1% | +4.2% | 1.23 | 6.2% | 87% | 0.00 | 46% |
| 3 | past best | neural | 2.45 | 2.85 | 2.05 | 0.79 | 11.7% | +11.5% | 2.84 | 5.6% | 74% | -0.04 | 48% |
| 4 | past best | neural | 2.09 | 2.23 | 1.95 | 0.45 | 10.8% | +11.7% | 2.76 | 5.1% | 76% | -0.07 | 48% |
| 5 | No mirror 4h 79 (crossbred) | neural | 2.57 | 2.76 | 2.38 | 0.75 | 11.1% | +5.8% | 1.85 | 7.1% | 83% | 0.01 | 47% |
| 6 | past best | neural | 2.20 | 2.19 | 2.21 | 0.43 | 12.9% | +12.4% | 3.17 | 6.2% | 81% | -0.06 | 43% |
| 7 | 4h swing 22 (chop) | neural | 2.61 | 3.15 | 2.08 | 0.89 | 12.8% | +10.7% | 2.58 | 6.1% | 80% | -0.07 | 48% |
| 8 | past best | neural | 2.20 | 2.32 | 2.08 | 0.51 | 9.1% | -0.1% | 0.07 | 5.5% | 76% | 0.01 | 34% |
| 9 | Recent alts 69 (crossbred) | neural | 2.48 | 2.64 | 2.32 | 0.69 | 10.1% | +5.4% | 1.47 | 6.9% | 83% | -0.01 | 45% |
| 10 | past best | neural | 2.50 | 2.78 | 2.21 | 0.76 | 10.7% | +8.6% | 2.28 | 6.6% | 81% | -0.08 | 48% |
| 11 | past best | neural | 2.47 | 2.69 | 2.25 | 0.72 | 11.8% | +2.5% | 0.78 | 9.2% | 76% | -0.02 | 44% |
| 12 | past best | neural | 2.25 | 2.32 | 2.17 | 0.51 | 14.0% | +11.7% | 2.75 | 6.1% | 74% | -0.13 | 48% |
| 13 | past best | neural | 2.47 | 2.58 | 2.37 | 0.66 | 12.9% | +6.0% | 1.65 | 6.6% | 80% | -0.01 | 48% |
| 14 | past best | neural | 2.34 | 2.41 | 2.27 | 0.56 | 11.7% | +5.0% | 1.65 | 4.0% | 80% | -0.02 | 37% |
| 15 | past best | neural | 2.01 | 2.25 | 1.78 | 0.46 | 13.4% | +0.3% | 0.20 | 7.7% | 81% | 0.08 | 44% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.55, 75% positive. Correlation between validation score and test Sharpe: -0.08 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| VIX level | 1.00 |
| S&P 500 5d return | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Long/short account ratio | 1.00 |
| Funding rate | 1.00 |
| Daily pivot distance | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +2.3% return, Sharpe 1.13, max drawdown 3.6%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 1.95 | 81% | +14.2% | 4.70 |
| 2 | +0.34·[News tone 24h] +1.75·[max(10y yield 5d change, MACD hist)] +0.99·[(Autocorrelation 3d - BTC hash rate 14d change)] -2.01·[(Return 7d - Stablecoin supply 7d change)] (every 7d) | 1.18 | 61% | -4.6% | -2.19 |
| 3 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.23 | 59% | +13.5% | 4.81 |
| 4 | -0.85·[max(Return 3d, Return 1h)] +1.62·[max(Implied minus realised vol, OBV trend)] +4.52·[BTC 1d move] -0.61·[max(Relative strength 7d, Halving cycle sin)] (every 7d) | 1.33 | 72% | -14.3% | -2.77 |
| 5 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] (every bar) | 1.60 | 76% | +3.3% | 0.92 |
| 6 | +6.70·[BTC 1d move] +5.04·[Return 1h] +0.29·[(Return 12h - Return 12h)] (every 7d) | 0.86 | 56% | -8.2% | -3.51 |
| 7 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.51 | 74% | +5.2% | 1.46 |
| 8 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.22 | 69% | +9.1% | 2.87 |
| 9 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] (every bar) | 1.39 | 69% | +9.9% | 3.36 |
| 10 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] (every bar) | 1.33 | 65% | +13.2% | 4.84 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +7.4% return, Sharpe 4.39, max drawdown 2.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +15.13·Funding carry -8.55·Hour-of-day seasonality +6.09·Momentum rotation +5.27·Trend-following +3.18·Mean reversion (every 3d) | Bot styles | 0.96 | 57% | +7.1% | 4.18 |
| 2 | +7.55·Trend-following -3.82·Short-term reversal +3.67·Breakout +3.67·Funding carry +1.92·Pairs / relative value (every 3d) | 4h swing twin | 0.41 | 43% | +10.0% | 4.25 |
| 3 | +8.89·Funding carry -3.56·Pairs / relative value +2.23·Trend-following -2.22·Hour-of-day seasonality +1.89·Cascade fade (every 3d) | Past best | 0.59 | 52% | +4.6% | 3.23 |
| 4 | +7.26·Trend-following +3.52·BTC lead-lag -1.65·Pairs / relative value -0.98·Cascade fade -0.98·Grid (every 3d) | Past best | 0.54 | 50% | +11.2% | 4.42 |
| 5 | +8.45·Funding carry -2.70·Hour-of-day seasonality +2.35·Trend-following -2.30·Breakout -1.73·Moving-average trend (every 3d) | Past best | 0.93 | 67% | +3.5% | 3.06 |
| 6 | +6.84·Trend-following -2.58·BTC lead-lag -1.82·Funding carry -1.68·DCA (buy the dip) -1.47·Grid (every 3d) | Past best | 0.28 | 46% | +18.8% | 3.94 |
| 7 | +13.50·Funding carry +5.46·Trend-following -5.11·Hour-of-day seasonality -2.00·Grid -1.90·Cascade fade (every 3d) | Alts 4h | 0.59 | 48% | +7.9% | 3.01 |
| 8 | +5.05·Trend-following -2.24·Grid -1.57·Cascade fade -1.36·Momentum rotation -1.32·Hour-of-day seasonality (every 3d) | Past best | 0.55 | 48% | +12.9% | 4.20 |
| 9 | +7.62·Funding carry +2.98·Grid -2.61·Pairs / relative value -2.57·RSI reversion +2.41·Breakout (every 7d) | Bot styles | 0.48 | 54% | +4.5% | 1.97 |
| 10 | +4.72·Trend-following +2.23·Breakout +1.50·Moving-average trend +0.37·BTC lead-lag +0.24·DCA (buy the dip) (every 3d) | Past best | 0.57 | 50% | +15.6% | 4.38 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +4.7% | +5.6% | +5.5% | +4.3% |
| Core 1h twin (all 1h) | +2.7% | +3.2% | -0.4% | +3.3% |
| Core 1h triplet (all 1h) | +13.3% | +13.3% | +13.8% | +13.3% |
| Bot styles (all 1h) | +5.7% | +6.7% | +3.5% | +6.1% |
| 4h swing (all 4h) | +11.5% | +11.5% | +5.4% | +12.3% |
| 4h swing twin (all 4h) | +9.4% | +9.4% | +8.2% | +9.6% |
| Majors 1h (majors 1h) | +2.7% | +2.7% | +1.9% | +3.3% |
| Majors 4h (majors 4h) | +8.9% | +8.9% | +9.1% | +8.9% |
| Alts 1h (alts 1h) | +4.0% | +4.4% | +6.1% | +3.7% |
| Alts 4h (alts 4h) | +5.0% | +5.0% | +3.8% | +5.2% |
| Recent year 1h (all 1h recent) | +3.9% | +4.6% | +3.3% | +4.0% |
| Recent year 4h (all 4h recent) | +14.7% | +14.7% | +13.4% | +14.7% |
| Recent majors (majors 1h recent) | +2.7% | +3.2% | -0.9% | +3.2% |
| Recent alts (alts 1h recent) | +3.2% | +2.6% | -1.1% | +3.8% |
| No mirror 1h (all 1h) | +2.3% | +1.8% | +6.9% | +1.5% |
| No mirror 4h (all 4h) | +2.9% | +2.9% | +1.9% | +2.9% |

Species teams on the test window: neural +9.2%; formula +2.3%; style +7.4%.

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
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |
| News tone 24h | low | 7 | +0.18% | 1.07x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 11 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1612 |
| val drawdown | big losses in practice | 2002 |
| exposure | barely trading | 173 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 929 |
| months won | one lucky month carrying the rest | 1766 |
| up and down markets | only winning in one market direction | 1074 |
| deflated Sharpe | best-of-many-tries luck | 3166 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2063 |
| both coin groups | edge on only a few coins | 912 |
| early and late | edge in only one stretch of time | 1586 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2967 |
| beats null | scores luck alone reaches on scrambled history | 2245 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.68 (Sharpe 0.54); Core 1h triplet reached val score -2.52 (Sharpe -0.38); 4h swing twin reached val score -1.30 (Sharpe 1.42); Majors 1h reached val score -2.24 (Sharpe 0.04). **The bar for real genomes: val score above -1.30.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.76 | 3.59 | 3.66 |
| formula | 3.71 | 1.49 | 1.91 |
| style | 2.72 | 1.06 | -0.16 |

## What works with what (ledger after 65 batch(es), older votes fade)

Worked best together: Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Coin Wikipedia attention + S&P 500 5d return (-0.00); News: Hacks & exploits + Quarter-hour buying pressure 4h (-0.00); Binance volume surprise + Coin Wikipedia attention (-0.01); Coin Wikipedia attention + Elliott phase cos (-0.01); Coin Wikipedia attention + Moon phase sin (placebo) (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-956.59); DeFi TVL 7d change + Fear & Greed level (-242.60); Relative strength 7d + Return 1d (-162.39); Regression projection 3d->1d + Volatility regime (-162.19); News tone 24h + Return 1h (-160.91); Regression slope 3d + Return 12h (-148.42).

**Placebo check:** moon-phase inputs rank 5 and 74 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: ADX trend strength, Wikipedia attention 7d change, Ichimoku tenkan-kijun, Regression projection 3d->1d, Kurtosis 7d, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 210 | 8.37 | -0.53 |
| 1 | 260 | 6.30 | -2.12 |
| 2 | 190 | 7.32 | 0.38 |
| 3 | 330 | 1.51 | -1.55 |
| 4 | 140 | 5.48 | 0.28 |
| 5 | 610 | 2.16 | -1.35 |
| 6 | 340 | 2.36 | -1.68 |
| 7 | 280 | 1.48 | -2.05 |
| 8 | 200 | 9.73 | -0.52 |
| 9 | 150 | 6.21 | 0.42 |
| 10 | 150 | 2.42 | -1.69 |
| 11 | 610 | 2.70 | -1.20 |
| 12 | 140 | 7.57 | 0.11 |
| 13 | 140 | 2.85 | -2.52 |
| 14 | 90 | 6.79 | 0.36 |
| 15 | 1000 | 5.20 | -1.14 |
| 16 | 1000 | -0.14 | -1.31 |
| 17 | 1000 | 2.38 | -1.37 |
| 18 | 1350 | 2.64 | -0.94 |
| 19 | 280 | 7.30 | 0.30 |
| 20 | 310 | 8.28 | -0.06 |
| 21 | 310 | 7.52 | -2.87 |
| 22 | 310 | 5.90 | 0.52 |
| 23 | 490 | 3.42 | -1.50 |
| 24 | 270 | 5.80 | -0.30 |
| 25 | 630 | 2.28 | -1.39 |
| 26 | 400 | 2.42 | -1.18 |
| 27 | 270 | 6.04 | -1.94 |
| 28 | 270 | 6.38 | -1.30 |
| 29 | 190 | 4.00 | -0.33 |
| 30 | 660 | 6.80 | -1.32 |
| 31 | 790 | 9.73 | -3.25 |
| 32 | 750 | 2.46 | -2.09 |
| 33 | 1590 | 5.29 | -0.63 |
| 34 | 950 | 6.42 | -0.59 |
| 35 | 2460 | 2.81 | -1.32 |
| 36 | 1890 | 4.56 | -1.09 |
| 37 | 870 | 4.24 | -1.65 |
| 38 | 860 | 9.82 | -1.45 |
| 39 | 990 | 3.31 | -0.32 |
| 40 | 220 | 8.41 | -0.85 |
| 41 | 280 | 7.70 | -2.58 |
| 42 | 190 | 4.76 | 0.33 |
| 43 | 330 | 2.55 | -1.73 |
| 44 | 180 | 7.35 | 0.01 |
| 45 | 680 | 5.07 | -1.85 |
| 46 | 170 | 2.05 | -1.42 |
| 47 | 150 | 2.59 | -2.16 |
| 48 | 150 | 5.61 | -0.62 |
| 49 | 100 | 5.76 | 0.47 |
| 50 | 240 | 13.83 | -0.54 |
| 51 | 340 | 14.43 | -4.18 |
| 52 | 150 | 8.69 | 0.09 |
| 53 | 320 | 7.73 | -2.08 |
| 54 | 140 | 8.00 | 0.08 |
| 55 | 510 | 5.29 | -2.21 |
| 56 | 290 | 5.73 | -1.52 |
| 57 | 250 | 4.52 | -3.05 |
| 58 | 180 | 7.53 | -2.10 |
| 59 | 180 | 8.86 | -2.96 |
| 60 | 1770 | 6.00 | -1.19 |
| 61 | 2430 | 2.79 | -1.91 |
| 62 | 650 | 9.53 | -1.53 |
| 63 | 1150 | 18.30 | -4.04 |
| 64 | 690 | 11.46 | -1.97 |
| 65 | 410 | 5.66 | -2.86 |
| 66 | 730 | 3.69 | -1.63 |
| 67 | 340 | 7.34 | -1.64 |
| 68 | 340 | 16.27 | -0.35 |
| 69 | 180 | 9.00 | 0.46 |
| 70 | 310 | 8.40 | -0.37 |
| 71 | 320 | 5.97 | -2.75 |
| 72 | 520 | 0.92 | -1.54 |
| 73 | 700 | 2.20 | -1.70 |
| 74 | 230 | 5.84 | 0.05 |
| 75 | 260 | 3.81 | -2.34 |
| 76 | 260 | 4.93 | 0.10 |
| 77 | 400 | 3.27 | -1.41 |
| 78 | 640 | 1.99 | -1.49 |
| 79 | 190 | 3.26 | 0.59 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.0). **0 of 106 signals passed** clearly; 20 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Halving cycle cos | buy high, sell low | 0.7 | 1.6 | +95% |
| Hour sin | buy high, sell low | 1.9 | 0.3 | +17% |
| Hour cos | sell high, buy low | 1.9 | 0.3 | +17% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 2.0 | +100% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.9 | 1.2 | +60% |
| Distance from 7d mean | buy high, sell low | 0.3 | 1.6 | +81% |
| Market dispersion | buy high, sell low | 1.7 | 0.1 | +9% |
| Donchian position | buy high, sell low | 0.1 | 1.7 | +86% |
| VIX level | buy high, sell low | 0.3 | 1.4 | +64% |
| Return 3d | buy high, sell low | 0.1 | 1.4 | +73% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.0 | 0.3 | +16% |
| Stablecoin supply 7d change | buy high, sell low | 0.2 | 1.1 | +62% |
| Elliott phase cos | buy high, sell low | 0.5 | 0.7 | +18% |
| Weekday sin | sell high, buy low | 0.1 | 0.9 | +46% |
| BTC implied vol (DVOL) | sell high, buy low | 0.5 | 0.3 | +8% |
| Funding 7d avg | sell high, buy low | 0.2 | 0.4 | +12% |
| Weekday cos | sell high, buy low | 0.0 | 0.5 | +26% |
| Elliott leg vs prior same-dir | buy high, sell low | 0.2 | 0.2 | +8% |
| VIX 5d change | buy high, sell low | 0.1 | 0.3 | +13% |
| News tone shift (24h vs 7d) | buy high, sell low | 0.0 | 0.1 | +5% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1199 genomes, 7.32 luck checks failed on average, 244 beat the null, 8 passed all, their 40 best by practice score made a median +5.2% on the test (72% positive), best val score 0.52; without: 1200 genomes, 7.6 luck checks failed on average, 95 beat the null, 0 passed all, their 40 best by practice score made a median +1.2% on the test (62% positive), best val score -0.06.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +4.8% median on the test, 169 beat the null; without the data +2.2% median on the test, 168 beat the null.
