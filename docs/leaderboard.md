# Overnight research leaderboard

History 2020-01-09 to 2026-10-29 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-29 to 2026-12-28** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.19.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | -0.2% | 0.02 | 7.9% |
| Buy & hold, all 50 equal weight | -38.3% | -3.82 | 45.1% |
| Buy & hold, BTC | -38.4% | -4.00 | 48.8% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 3.15 | 3.90 | 2.39 | 0.99 | 11.1% | -1.7% | -0.38 | 9.6% | 87% | 0.13 | 48% |
| 2 | 4h swing twin 29 (crossbred) | neural | 2.78 | 2.89 | 2.68 | 0.80 | 12.0% | -4.7% | -1.29 | 11.7% | 81% | 0.18 | 48% |
| 3 | past best | neural | 2.69 | 3.06 | 2.32 | 0.87 | 15.4% | +2.7% | 0.84 | 8.5% | 87% | 0.10 | 49% |
| 4 | Core 1h 2 (chop) | neural | 2.87 | 3.14 | 2.61 | 0.89 | 16.2% | -0.2% | 0.07 | 13.7% | 83% | 0.13 | 49% |
| 5 | Bot styles 19 (crossbred) | neural | 2.79 | 2.71 | 2.87 | 0.72 | 8.1% | +2.3% | 0.95 | 4.7% | 89% | 0.01 | 36% |
| 6 | past best | neural | 2.63 | 3.30 | 1.96 | 0.93 | 9.0% | -1.0% | -0.27 | 7.8% | 81% | 0.11 | 36% |
| 7 | past best | neural | 2.76 | 3.27 | 2.25 | 0.92 | 13.1% | -0.2% | 0.05 | 7.8% | 89% | 0.11 | 49% |
| 8 | past best | neural | 3.06 | 3.39 | 2.72 | 0.95 | 10.4% | +5.3% | 1.63 | 6.0% | 87% | 0.06 | 47% |
| 9 | past best | neural | 2.67 | 2.89 | 2.44 | 0.81 | 12.4% | -0.3% | 0.04 | 13.5% | 80% | 0.21 | 48% |
| 10 | Alts 4h 49 (crossbred) | neural | 2.98 | 3.29 | 2.67 | 0.93 | 13.0% | +2.3% | 0.77 | 6.0% | 83% | 0.05 | 49% |
| 11 | past best | neural | 2.89 | 3.21 | 2.57 | 0.91 | 12.5% | -9.3% | -2.10 | 17.6% | 81% | 0.20 | 49% |
| 12 | Recent majors 62 (all) | neural | 2.49 | 2.65 | 2.32 | 0.70 | 11.0% | -19.4% | -5.78 | 20.2% | 81% | 0.24 | 29% |
| 13 | past best | neural | 2.80 | 2.99 | 2.60 | 0.85 | 13.3% | -6.0% | -1.42 | 13.5% | 83% | 0.24 | 48% |
| 14 | Alts 4h 49 (crossbred) | neural | 2.70 | 3.06 | 2.33 | 0.87 | 15.1% | +7.2% | 1.99 | 5.1% | 83% | -0.04 | 49% |
| 15 | past best | neural | 2.83 | 3.02 | 2.63 | 0.86 | 13.9% | +5.8% | 1.70 | 8.0% | 81% | 0.12 | 46% |

Across all 1940 hall-of-fame genomes: median test Sharpe -0.04, 49% positive. Correlation between validation score and test Sharpe: -0.41 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Distance from 7d mean | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Daily pivot distance | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Wikipedia crypto attention | 1.00 |
| 10y yield 5d change | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |
| Funding carry vs market | 1.00 |
| Volatility regime | 1.00 |
| VIX level | 1.00 |
| S&P 500 5d return | 1.00 |
| News tone shift (24h vs 7d) | 1.00 |
| XS rank 1d return | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +17.6% return, Sharpe 4.16, max drawdown 4.7%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.27·[(Daily pivot distance - Cascade shock (decaying))] +2.98·[(Donchian position - Volatility of volatility)] +3.81·[Market dispersion × Trend 30d (vol-scaled)] +1.75·[max(Coinbase premium shift, DeFi TVL 7d change)] (every 7d) | 1.08 | 61% | +29.1% | 4.01 |
| 2 | -1.71·[Market dispersion] +3.05·[(Trend 30d (vol-scaled) - VIX 5d change)] -2.43·[Elliott leg extension × News tone 24h] +0.76·[Donchian position when Return 1d > 0] (every 7d) | 1.06 | 69% | +14.0% | 3.54 |
| 3 | -0.39·[XS rank 30d return] -0.33·[(XS rank 1d return - Ichimoku cloud distance)] -0.20·[(MACD hist - Weekday sin)] +3.64·[Trend 30d (vol-scaled)] (every 7d) | 1.06 | 56% | +19.2% | 4.43 |
| 4 | +1.05·[min(Regression projection 14d->3d, Wikipedia crypto attention)] +1.07·[Nasdaq 5d return] +0.57·[Hour sin] +3.56·[Trend 30d (vol-scaled)] (every 7d) | 0.74 | 57% | +14.2% | 4.45 |
| 5 | +1.45·[Trend 30d (vol-scaled) × News: Lawsuits & fraud] +0.59·[min(US dollar 5d change, Trend 30d (vol-scaled))] -0.16·[Wikipedia attention 7d change × News: ETF & institutional] -0.59·[VIX 5d change × BTC hash rate 14d change] (every 7d) | 0.91 | 61% | +11.6% | 3.51 |
| 6 | +1.32·[(Margin longs vs shorts 7d change - Return 3d)] -0.84·[Funding 7d avg × XS rank 30d return] +1.75·[OBV trend when Fibonacci level gap > 0] +2.84·[Trend 30d (vol-scaled)] (every 7d) | 0.83 | 61% | +17.1% | 4.03 |
| 7 | -0.42·[(News: Regulation - 10y yield 5d change)] -0.88·[Trade size surprise when Donchian position > 0] +8.34·[Trend 30d (vol-scaled)] +3.06·[DI+ minus DI- × Implied minus realised vol] (every 7d) | 0.95 | 57% | +14.6% | 4.37 |
| 8 | -0.29·[Options skew 25d × Correlation to BTC 7d] -0.11·[max(Return 3d, VIX 5d change)] +7.12·[Stablecoin supply 7d change] +0.46·[(Margin longs vs shorts 7d change - Stablecoin supply 7d change)] (every 12h) | 1.22 | 65% | +14.9% | 5.09 |
| 9 | -0.69·[max(Return 12h, Regression projection 3d->1d)] +4.35·[Trend 30d (vol-scaled)] -0.63·[max(Weekday cos, OBV trend)] (every 7d) | 0.90 | 54% | +29.0% | 4.42 |
| 10 | +4.04·[Trend 30d (vol-scaled)] +0.93·[Correlation to BTC 7d] +3.53·[10y yield 5d change] -1.35·[Return 12h] (every 7d) | 0.64 | 59% | +21.6% | 4.10 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +18.2% return, Sharpe 4.45, max drawdown 4.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | -5.47·Cascade fade +3.87·Short-term reversal +3.47·Trend-following -3.02·Momentum rotation +1.63·Pairs / relative value (every 7d) | Alts 4h | 1.37 | 69% | +6.9% | 4.17 |
| 2 | -15.73·Cascade fade +15.28·Funding carry +9.90·Trend-following -8.06·Breakout +5.08·Moving-average trend (every 7d) | Bot styles | 0.74 | 52% | +12.4% | 4.50 |
| 3 | +4.98·Trend-following +1.33·Short-term reversal +1.19·Funding carry -0.93·Hour-of-day seasonality -0.88·Grid (every 7d) | Past best | 0.92 | 56% | +19.4% | 4.14 |
| 4 | +5.33·Trend-following -4.99·Momentum rotation +2.30·Mean reversion -1.94·Hour-of-day seasonality -1.60·Cascade fade (every 7d) | Alts 4h | 1.14 | 74% | +27.9% | 4.54 |
| 5 | +4.76·Trend-following -4.00·Breakout -3.44·Momentum rotation +2.52·Moving-average trend -2.41·Cascade fade (every 7d) | Alts 4h | 1.09 | 69% | +24.8% | 4.32 |
| 6 | +18.56·Funding carry +8.45·Trend-following -6.59·Breakout -5.30·Cascade fade -4.78·Momentum rotation (every 7d) | Bot styles | 1.05 | 63% | +16.3% | 4.74 |
| 7 | +6.68·Trend-following -2.15·Hour-of-day seasonality +1.89·RSI reversion -1.06·BTC lead-lag +0.77·Funding carry (every 7d) | Alts 4h | 1.11 | 56% | +27.5% | 4.56 |
| 8 | +4.05·Trend-following +2.65·Moving-average trend +1.63·Hour-of-day seasonality +1.51·Grid +1.47·Breakout (every 7d) | Bot styles | 0.86 | 56% | +15.4% | 4.57 |
| 9 | +9.59·Trend-following +8.46·Funding carry +7.31·Mean reversion +6.87·BTC lead-lag -5.08·Cascade fade (every 7d) | Core 1h twin | 1.29 | 61% | +19.2% | 4.13 |
| 10 | -5.55·Cascade fade -4.44·Momentum rotation +3.22·Trend-following +2.96·Short-term reversal -2.00·Moving-average trend (every 7d) | Alts 1h | 1.36 | 70% | +17.6% | 4.38 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -1.1% | -1.1% | -3.9% | -0.5% |
| Core 1h twin (all 1h) | +2.1% | +2.1% | -1.4% | +2.8% |
| Core 1h triplet (all 1h) | -5.2% | -3.8% | -8.2% | -5.1% |
| Bot styles (all 1h) | +2.6% | +2.6% | -2.7% | +3.2% |
| 4h swing (all 4h) | -4.3% | -4.3% | -10.8% | -3.6% |
| 4h swing twin (all 4h) | +1.0% | +1.0% | -6.8% | +2.0% |
| Majors 1h (majors 1h) | -6.3% | -6.3% | -11.3% | -5.8% |
| Majors 4h (majors 4h) | -1.8% | -1.8% | -3.6% | -1.7% |
| Alts 1h (alts 1h) | -5.8% | -4.9% | -10.7% | -5.4% |
| Alts 4h (alts 4h) | +2.9% | +2.9% | +4.8% | +2.8% |
| Recent year 1h (all 1h recent) | -4.2% | -3.5% | -9.3% | -3.7% |
| Recent year 4h (all 4h recent) | -1.4% | -1.4% | -6.7% | -0.5% |
| Recent majors (majors 1h recent) | -9.6% | -8.2% | -13.5% | -9.4% |
| Recent alts (alts 1h recent) | -0.5% | +0.2% | -2.2% | -0.4% |
| No mirror 1h (all 1h) | +2.9% | +2.9% | -0.0% | +3.5% |
| No mirror 4h (all 4h) | -1.2% | -1.2% | -2.7% | -1.5% |

Species teams on the test window: neural -0.2%; formula +17.6%; style +18.2%.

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
| Stablecoin supply 7d change | high | 32 | +0.31% | 0.66x |
| News: Lawsuits & fraud | high | 156 | +0.31% | 1.00x |
| Headline volume 24h | low | 5 | +0.29% | 0.79x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 45 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3180 genomes scored this batch. 316 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1046 |
| val drawdown | big losses in practice | 1971 |
| exposure | barely trading | 138 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 524 |
| months won | one lucky month carrying the rest | 1567 |
| up and down markets | only winning in one market direction | 660 |
| deflated Sharpe | best-of-many-tries luck | 2797 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 1798 |
| both coin groups | edge on only a few coins | 625 |
| early and late | edge in only one stretch of time | 1288 |
| reality check | luck from trying thousands of genomes (White's reality check) | 2156 |
| beats null | scores luck alone reaches on scrambled history | 1785 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -1.20 (Sharpe 0.98); Core 1h triplet reached val score -2.38 (Sharpe -0.11); 4h swing twin reached val score -1.27 (Sharpe 0.82); Majors 1h reached val score -2.02 (Sharpe 0.31). **The bar for real genomes: val score above -1.20.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 4.70 | 3.56 | 3.64 |
| formula | 2.80 | 1.44 | -0.16 |
| style | 1.89 | 1.36 | 0.03 |

## What works with what (ledger after 84 batch(es), older votes fade)

Worked best together: Autocorrelation 3d + Trade size surprise (-0.00); Coin news tone 7d + News: ETF & institutional (-0.00); Binance volume surprise + Elliott phase cos (-0.01); Daily pivot distance + Spot ETF net flows 5d (-0.01); Quarter-hour buying pressure 4h + RSI (-0.01); Buying pressure 24h + Return 3d (-0.02).

Did not work: DeFi TVL 7d change + Fear & Greed level (-240.11); Ichimoku cloud distance + Ichimoku tenkan-kijun (-217.01); Return 1d + Return 1h (-192.70); Bollinger %B + Trend 30d (vol-scaled) (-187.84); BTC 1d move + Trend 30d (vol-scaled) (-181.30); Bollinger %B + Quarter-hour buying pressure 4h (-177.92).

**Placebo check:** moon-phase inputs rank 6 and 83 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: ADX trend strength, Fibonacci level gap, Regression projection 3d->1d, BTC 1d move, Relative strength 7d, Kurtosis 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 190 | 5.91 | 0.14 |
| 1 | 250 | 8.71 | -3.03 |
| 2 | 170 | 7.44 | 1.05 |
| 3 | 320 | 2.24 | -1.05 |
| 4 | 170 | 2.87 | 0.81 |
| 5 | 650 | 1.38 | -1.49 |
| 6 | 330 | 6.01 | -0.87 |
| 7 | 270 | 4.91 | -1.41 |
| 8 | 180 | 8.14 | 0.52 |
| 9 | 150 | 7.13 | 0.66 |
| 10 | 290 | 1.56 | -0.98 |
| 11 | 530 | 4.68 | -0.86 |
| 12 | 170 | 7.03 | 0.29 |
| 13 | 250 | 2.92 | -2.44 |
| 14 | 130 | 4.45 | 0.64 |
| 15 | 590 | 2.87 | -0.83 |
| 16 | 590 | 2.87 | -0.75 |
| 17 | 590 | -1.00 | -0.98 |
| 18 | 940 | 2.40 | -0.69 |
| 19 | 190 | 9.34 | 1.04 |
| 20 | 130 | 7.10 | 0.29 |
| 21 | 130 | 5.32 | -2.61 |
| 22 | 130 | 6.78 | 0.87 |
| 23 | 140 | 3.67 | -1.14 |
| 24 | 90 | 4.42 | 0.72 |
| 25 | 640 | 2.62 | -1.28 |
| 26 | 420 | 5.68 | -0.95 |
| 27 | 270 | 4.74 | -1.47 |
| 28 | 270 | 5.45 | -1.27 |
| 29 | 200 | 6.96 | 1.11 |
| 30 | 510 | 9.65 | -0.14 |
| 31 | 590 | 9.66 | -2.95 |
| 32 | 600 | 7.71 | -2.00 |
| 33 | 1130 | 4.46 | -0.57 |
| 34 | 650 | 8.88 | -0.01 |
| 35 | 2150 | 0.95 | -0.94 |
| 36 | 720 | 0.42 | -0.56 |
| 37 | 470 | 5.03 | -0.87 |
| 38 | 470 | 8.85 | -1.06 |
| 39 | 400 | 6.61 | -0.18 |
| 40 | 330 | 9.95 | 0.17 |
| 41 | 330 | 8.12 | -2.32 |
| 42 | 330 | 6.91 | 0.27 |
| 43 | 560 | 4.59 | -0.86 |
| 44 | 280 | 8.09 | 0.66 |
| 45 | 700 | 3.30 | -1.52 |
| 46 | 470 | 3.91 | -0.83 |
| 47 | 300 | 6.77 | -1.71 |
| 48 | 290 | 7.44 | 0.21 |
| 49 | 220 | 4.11 | 0.86 |
| 50 | 170 | 13.84 | 0.03 |
| 51 | 170 | 11.57 | -3.40 |
| 52 | 120 | 11.00 | 0.47 |
| 53 | 130 | 7.26 | -1.42 |
| 54 | 90 | 10.61 | 0.74 |
| 55 | 660 | 4.75 | -2.47 |
| 56 | 390 | 6.97 | -1.26 |
| 57 | 300 | 6.77 | -2.50 |
| 58 | 190 | 8.33 | -1.47 |
| 59 | 150 | 10.45 | 0.74 |
| 60 | 1890 | 8.49 | -1.66 |
| 61 | 2420 | 3.84 | -1.66 |
| 62 | 830 | 10.58 | -0.38 |
| 63 | 990 | 12.13 | -3.49 |
| 64 | 950 | 13.04 | -0.20 |
| 65 | 170 | 6.47 | -1.48 |
| 66 | 660 | 5.03 | -1.83 |
| 67 | 160 | 7.23 | -2.27 |
| 68 | 200 | 13.87 | -0.27 |
| 69 | 100 | 10.23 | 0.63 |
| 70 | 170 | 6.35 | 0.48 |
| 71 | 280 | 7.98 | -3.06 |
| 72 | 340 | 2.84 | -1.13 |
| 73 | 590 | 3.87 | -1.30 |
| 74 | 150 | 3.88 | 0.68 |
| 75 | 300 | 5.31 | -1.55 |
| 76 | 210 | 6.41 | 0.88 |
| 77 | 380 | 0.57 | -0.98 |
| 78 | 680 | 2.36 | -1.28 |
| 79 | 180 | 5.01 | 0.62 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.22). **0 of 106 signals passed** clearly; 21 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Trend 30d (vol-scaled) | buy high, sell low | 1.2 | 1.6 | +86% |
| Return 7d | buy high, sell low | 1.2 | 1.5 | +80% |
| Market dispersion | buy high, sell low | 2.3 | 0.2 | +12% |
| Ichimoku cloud distance | buy high, sell low | 1.0 | 1.4 | +76% |
| 10y yield 5d change | sell high, buy low | 2.4 | 0.0 | +1% |
| Regression slope 14d | buy high, sell low | 0.9 | 1.3 | +69% |
| Hour sin | sell high, buy low | 2.2 | 0.0 | +2% |
| Hour cos | buy high, sell low | 2.2 | 0.0 | +2% |
| Halving cycle cos | buy high, sell low | 0.4 | 1.7 | +102% |
| VIX level | buy high, sell low | 1.0 | 1.0 | +45% |
| Donchian position | buy high, sell low | 1.1 | 0.7 | +35% |
| Distance from 7d mean | buy high, sell low | 1.1 | 0.5 | +27% |
| Trend 30d (vol-scaled) | buy high, sell low vs other coins | 1.1 | 0.3 | +6% |
| Wikipedia crypto attention | buy high, sell low | 0.6 | 0.8 | +47% |
| Weekday cos | sell high, buy low | 0.4 | 0.9 | +54% |
| Elliott phase cos | buy high, sell low | 1.0 | 0.1 | +2% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.0 | 0.0 | +1% |
| Long/short account ratio | buy high, sell low | 0.4 | 0.5 | +4% |
| Hacker News crypto attention | buy high, sell low | 0.3 | 0.4 | +25% |
| Open interest 1d change | sell high, buy low | 0.1 | 0.4 | +4% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 6.63 luck checks failed on average, 320 beat the null, 37 passed all, their 40 best by practice score made a median -1.1% on the test (42% positive), best val score 0.52; without: 1200 genomes, 5.95 luck checks failed on average, 373 beat the null, 90 passed all, their 40 best by practice score made a median -5.8% on the test (17% positive), best val score 1.05.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -1.7% median on the test, 332 beat the null; without the data -2.8% median on the test, 344 beat the null.
