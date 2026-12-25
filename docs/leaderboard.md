# Overnight research leaderboard

History 2020-01-06 to 2026-10-26 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-26 to 2026-12-25** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.47.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +1.0% | 0.38 | 5.0% |
| Buy & hold, all 50 equal weight | -37.2% | -3.54 | 47.7% |
| Buy & hold, BTC | -37.2% | -3.82 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | Bot styles 19 (crossbred) | neural | 1.95 | 1.87 | 2.03 | 0.26 | 14.3% | -2.0% | -0.32 | 8.8% | 80% | -0.03 | 47% |
| 2 | past best | neural | 1.68 | 1.84 | 1.51 | 0.24 | 13.6% | -1.6% | -0.31 | 7.7% | 78% | 0.05 | 46% |
| 3 | Bot styles 19 (crossbred) | neural | 1.87 | 1.86 | 1.87 | 0.25 | 13.6% | +7.2% | 2.15 | 4.5% | 76% | -0.04 | 44% |
| 4 | Bot styles 19 (crossbred) | neural | 1.77 | 1.69 | 1.85 | 0.18 | 15.1% | +1.7% | 0.53 | 7.0% | 80% | 0.01 | 47% |
| 5 | past best | neural | 1.90 | 2.19 | 1.60 | 0.43 | 15.5% | -1.2% | -0.15 | 8.2% | 74% | 0.08 | 45% |
| 6 | past best | neural | 1.96 | 1.96 | 1.95 | 0.30 | 16.0% | -11.6% | -2.67 | 12.0% | 72% | 0.16 | 48% |
| 7 | Bot styles 19 (crossbred) | neural | 1.84 | 1.82 | 1.86 | 0.23 | 12.2% | +3.3% | 1.05 | 5.7% | 74% | -0.03 | 40% |
| 8 | past best | neural | 1.60 | 1.52 | 1.69 | 0.12 | 13.4% | +0.3% | 0.19 | 6.5% | 72% | 0.01 | 41% |
| 9 | Bot styles 19 (crossbred) | neural | 1.81 | 1.71 | 1.90 | 0.19 | 15.6% | +2.3% | 0.68 | 8.6% | 81% | 0.01 | 46% |
| 10 | Bot styles 19 (crossbred) | neural | 1.79 | 1.82 | 1.76 | 0.23 | 14.9% | +5.0% | 1.42 | 6.5% | 78% | -0.09 | 39% |
| 11 | Bot styles 19 (crossbred) | neural | 1.64 | 1.48 | 1.79 | 0.11 | 15.8% | +1.5% | 0.50 | 6.7% | 80% | 0.01 | 46% |
| 12 | Bot styles 19 (crossbred) | neural | 1.70 | 1.75 | 1.65 | 0.20 | 15.8% | -5.3% | -1.05 | 9.6% | 72% | 0.03 | 47% |
| 13 | Bot styles 19 (crossbred) | neural | 1.64 | 1.88 | 1.40 | 0.26 | 18.7% | -0.0% | 0.11 | 8.5% | 70% | 0.09 | 48% |
| 14 | Bot styles 19 (crossbred) | neural | 1.48 | 1.76 | 1.21 | 0.21 | 14.2% | +0.3% | 0.21 | 9.2% | 74% | -0.12 | 47% |
| 15 | Bot styles 19 (crossbred) | neural | 1.49 | 1.40 | 1.58 | 0.09 | 16.7% | -1.6% | -0.25 | 7.5% | 72% | -0.03 | 48% |

Across all 1940 hall-of-fame genomes: median test Sharpe 0.46, 58% positive. Correlation between validation score and test Sharpe: -0.07 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| VIX level | 1.00 |
| 10y yield 5d change | 1.00 |
| Funding carry vs market | 1.00 |
| Fear & Greed 7d change | 1.00 |
| Long/short account ratio | 1.00 |
| S&P 500 5d return | 1.00 |
| MACD hist | 1.00 |
| Options skew 25d | 1.00 |
| Wikipedia crypto attention | 1.00 |
| Funding rate | 1.00 |
| Trend 30d (vol-scaled) | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +4.3% return, Sharpe 2.22, max drawdown 2.5%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | +0.43·[(Distance from 1d mean - Autocorrelation 3d)] -2.80·[Donchian position] +1.08·[max(ADX trend strength, Regression slope 3d)] +2.78·[Return 1d × Halving cycle sin] (every 7d) | 1.52 | 69% | -2.7% | -0.97 |
| 2 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] (every bar) | 1.49 | 70% | +4.5% | 1.28 |
| 3 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] (every bar) | 1.92 | 81% | +13.3% | 4.40 |
| 4 | +2.20·[BTC buying pressure 4h] +0.96·[Fear & Greed level] -1.53·[Bollinger %B] -0.54·[max(Halving cycle sin, ADX trend strength)] (every 7d) | 1.21 | 63% | +9.0% | 2.08 |
| 5 | +1.10·[Volatility of volatility × XS rank 1d return] +0.42·[(XS rank 1d return - Same-hour seasonality 60d)] +0.88·[max(BTC implied vol (DVOL), US dollar 5d change)] +0.14·[(Volatility regime - BTC 1d move)] (every 7d) | 0.55 | 57% | -3.6% | -3.55 |
| 6 | -0.24·[(Fear & Greed level - Kurtosis 7d)] +12.51·[(Fear & Greed level - Fear & Greed 7d change)] -0.83·[min(Variance ratio (Hurst proxy), Spot ETF net flows 5d)] -1.10·[Cascade shock (decaying)] (every bar) | 1.18 | 65% | +8.3% | 2.64 |
| 7 | -0.75·[max(Return 12h, Return 7d)] +1.12·[(Volatility regime - Elliott phase sin)] +5.79·[Coin Wikipedia attention × Return 7d] (every 7d) | 0.94 | 61% | +3.0% | 1.61 |
| 8 | -1.86·[(Return 12h - MACD hist)] -1.13·[News: ETF & institutional when Trend 30d (vol-scaled) > 0] +0.45·[BTC buying pressure 4h] +0.43·[Volatility of volatility × BTC 1h move] (every 7d) | 0.94 | 54% | -6.5% | -1.79 |
| 9 | +1.24·[max(Coin news mentions 7d, Hour cos)] -2.27·[max(Regression slope 14d, Lag gap vs BTC 4h)] -3.12·[(News tone shift (24h vs 7d) - XS rank 1d return)] -2.44·[(Distance from 1d mean - Up vs down volatility 24h)] (every 7d) | 1.03 | 59% | -2.9% | -2.38 |
| 10 | +0.70·[BTC hash rate 14d change] -0.10·[min(Volatility regime, BTC implied vol (DVOL))] +4.93·[(Fear & Greed level - Fear & Greed 7d change)] +0.67·[min(Kurtosis 7d, ADX trend strength)] (every bar) | 1.34 | 69% | +7.5% | 2.50 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +0.3% return, Sharpe 0.46, max drawdown 1.7%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +15.01·Funding carry +10.52·Breakout -7.79·Moving-average trend +3.44·Hour-of-day seasonality +3.13·Trend-following (every 7d) | Past best | 1.29 | 67% | -0.4% | -0.41 |
| 2 | +13.59·Funding carry -11.77·Short-term reversal +9.49·Breakout -7.47·Moving-average trend +4.13·Hour-of-day seasonality (every 7d) | Past best | 1.03 | 74% | -3.3% | -2.95 |
| 3 | +12.83·Funding carry +3.51·Trend-following -3.42·Moving-average trend -2.24·Pairs / relative value -2.01·Breakout (every 7d) | Core 1h triplet | 1.02 | 67% | +1.9% | 1.76 |
| 4 | +2.64·Funding carry -2.31·Moving-average trend -1.26·Hour-of-day seasonality -0.60·Cascade fade +0.23·Trend-following (every 7d) | Core 1h | 1.33 | 67% | -0.3% | -0.26 |
| 5 | -8.33·Pairs / relative value +6.55·Funding carry +3.15·BTC lead-lag +2.52·RSI reversion -2.02·Hour-of-day seasonality (every 7d) | Core 1h triplet | 1.08 | 72% | +2.6% | 1.93 |
| 6 | +13.94·Funding carry -3.60·Momentum rotation +2.62·Cascade fade +1.65·Grid -1.36·Moving-average trend (every 7d) | Bot styles | 1.28 | 59% | -0.4% | -0.42 |
| 7 | +10.06·Funding carry -2.60·Pairs / relative value +2.47·Grid +2.30·Breakout +2.27·Mean reversion (every 7d) | Core 1h triplet | 1.08 | 63% | +4.0% | 2.81 |
| 8 | +14.23·Pairs / relative value +9.60·Funding carry +9.32·Cascade fade +8.33·Momentum rotation +8.23·Breakout (every 7d) | Recent majors | 0.48 | 50% | -3.3% | -3.76 |
| 9 | +15.87·Funding carry +7.50·Hour-of-day seasonality +5.73·Grid +5.29·Momentum rotation +5.23·Trend-following (every 7d) | Majors 4h | 0.64 | 56% | -3.4% | -2.05 |
| 10 | -23.65·Moving-average trend +12.59·Momentum rotation +11.15·Funding carry +6.95·Trend-following -6.62·Short-term reversal (every 7d) | Past best | 1.37 | 74% | -6.2% | -2.04 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | -3.0% | -3.0% | -6.0% | -2.6% |
| Core 1h twin (all 1h) | +1.2% | +3.1% | -0.5% | +1.5% |
| Core 1h triplet (all 1h) | +2.0% | +2.8% | -2.3% | +2.4% |
| Bot styles (all 1h) | +2.3% | +2.3% | +1.8% | +2.3% |
| 4h swing (all 4h) | +0.9% | +0.9% | -0.9% | +1.1% |
| 4h swing twin (all 4h) | -4.1% | -4.1% | -7.4% | -3.4% |
| Majors 1h (majors 1h) | +4.6% | +4.6% | +0.2% | +5.2% |
| Majors 4h (majors 4h) | +10.5% | +10.5% | +7.2% | +10.6% |
| Alts 1h (alts 1h) | -0.5% | -0.5% | -1.0% | -0.6% |
| Alts 4h (alts 4h) | +6.8% | +6.8% | +5.4% | +7.0% |
| Recent year 1h (all 1h recent) | +6.3% | +6.3% | +4.4% | +6.4% |
| Recent year 4h (all 4h recent) | +5.8% | +5.8% | +4.3% | +6.0% |
| Recent majors (majors 1h recent) | -4.1% | -4.1% | -5.9% | -3.3% |
| Recent alts (alts 1h recent) | -3.0% | -3.0% | -6.1% | -2.4% |
| No mirror 1h (all 1h) | -1.2% | +0.4% | -1.0% | -1.1% |
| No mirror 4h (all 4h) | +1.6% | +1.6% | -0.4% | +1.8% |

Species teams on the test window: neural +1.0%; formula +4.3%; style +0.3%.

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
| val Sharpe | weak practice score | 1579 |
| val drawdown | big losses in practice | 2152 |
| exposure | barely trading | 239 |
| reads the market | earning the same with scrambled signals (always long, lucky risk settings) | 775 |
| months won | one lucky month carrying the rest | 1942 |
| up and down markets | only winning in one market direction | 1195 |
| deflated Sharpe | best-of-many-tries luck | 3180 |
| enough trades | too few bets to judge | 0 |
| t-stat | returns not clearly above zero | 2606 |
| both coin groups | edge on only a few coins | 1182 |
| early and late | edge in only one stretch of time | 1499 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3176 |
| beats null | scores luck alone reaches on scrambled history | 2385 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.89 (Sharpe -0.65); Core 1h triplet reached val score -1.81 (Sharpe 0.01); 4h swing twin reached val score -1.84 (Sharpe 0.37); Majors 1h reached val score -2.00 (Sharpe 0.00). **The bar for real genomes: val score above -1.81.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 1.06 | 3.81 | 1.52 |
| formula | 3.49 | 2.77 | 2.66 |
| style | 2.86 | 1.95 | 1.50 |

## What works with what (ledger after 57 batch(es), older votes fade)

Worked best together: Coin news tone 7d + XS rank 1d return (-0.00); Coin news mentions 7d + Lag gap vs BTC 4h (-0.00); Last 15 min push + News: Lawsuits & fraud (-0.00); Coin news tone 7d + Volatility regime (-0.00); Margin longs vs shorts 7d change + Return 12h (-0.00); Coin Wikipedia attention + Kaufman efficiency (-0.01).

Did not work: Fear & Greed 7d change + Fear & Greed level (-1929.93); 10y yield 5d change + US dollar 5d change (-468.19); Fear & Greed level + S&P 500 20d return (-358.73); 10y yield 5d change + Return 1d (-336.75); Kurtosis 7d + Return 12h (-335.36); 10y yield 5d change + Fear & Greed level (-283.91).

**Placebo check:** moon-phase inputs rank 4 and 72 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: Regression projection 3d->1d, Wikipedia attention 7d change, Kurtosis 7d, Variance ratio (Hurst proxy), BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 120 | 5.42 | -1.02 |
| 1 | 130 | 7.86 | -2.99 |
| 2 | 120 | 7.52 | -0.31 |
| 3 | 130 | 0.00 | -0.82 |
| 4 | 90 | 7.33 | -0.96 |
| 5 | 650 | 1.78 | -1.65 |
| 6 | 420 | 2.71 | -1.24 |
| 7 | 270 | 1.25 | -1.71 |
| 8 | 260 | 6.10 | -1.62 |
| 9 | 190 | 6.38 | -0.32 |
| 10 | 390 | 1.72 | -0.73 |
| 11 | 700 | 2.51 | -1.13 |
| 12 | 200 | 8.15 | -1.14 |
| 13 | 310 | 2.86 | -1.96 |
| 14 | 150 | 8.48 | -0.57 |
| 15 | 610 | 2.50 | -1.53 |
| 16 | 610 | 3.54 | -0.93 |
| 17 | 610 | 1.53 | -1.30 |
| 18 | 1120 | 0.98 | -1.22 |
| 19 | 170 | 5.83 | 0.36 |
| 20 | 230 | 5.38 | -0.65 |
| 21 | 230 | 6.48 | -2.92 |
| 22 | 230 | 6.69 | -0.39 |
| 23 | 360 | 1.65 | -1.49 |
| 24 | 200 | 4.38 | -0.43 |
| 25 | 620 | 0.26 | -1.07 |
| 26 | 150 | 3.72 | -1.45 |
| 27 | 140 | 3.38 | -2.24 |
| 28 | 140 | 3.06 | -1.84 |
| 29 | 90 | 5.47 | -0.59 |
| 30 | 660 | 11.07 | -1.61 |
| 31 | 710 | 6.56 | -2.58 |
| 32 | 700 | 6.42 | -1.69 |
| 33 | 1530 | 3.23 | -1.08 |
| 34 | 990 | 3.32 | -0.71 |
| 35 | 3130 | 2.68 | -1.55 |
| 36 | 2880 | 5.36 | -0.35 |
| 37 | 1110 | 2.90 | -1.98 |
| 38 | 1100 | 8.73 | -1.05 |
| 39 | 1500 | 3.10 | -1.13 |
| 40 | 240 | 6.71 | -0.84 |
| 41 | 250 | 8.54 | -2.74 |
| 42 | 240 | 5.97 | -0.69 |
| 43 | 380 | 2.18 | -1.56 |
| 44 | 210 | 5.81 | -0.70 |
| 45 | 870 | 3.69 | -1.52 |
| 46 | 670 | 2.15 | -1.33 |
| 47 | 400 | 1.67 | -2.09 |
| 48 | 390 | 7.23 | -1.93 |
| 49 | 310 | 6.69 | -0.54 |
| 50 | 410 | 16.69 | -1.57 |
| 51 | 430 | 19.56 | -4.18 |
| 52 | 300 | 9.55 | -1.24 |
| 53 | 500 | 7.37 | -1.24 |
| 54 | 280 | 9.52 | -0.75 |
| 55 | 630 | 4.12 | -2.09 |
| 56 | 420 | 7.96 | -1.72 |
| 57 | 270 | 6.51 | -2.37 |
| 58 | 270 | 8.50 | -3.38 |
| 59 | 200 | 7.88 | -0.71 |
| 60 | 2850 | 6.10 | -1.86 |
| 61 | 3140 | 3.76 | -1.25 |
| 62 | 1060 | 10.52 | -1.23 |
| 63 | 1220 | 12.66 | -3.50 |
| 64 | 1330 | 12.61 | -2.12 |
| 65 | 280 | 5.54 | -1.97 |
| 66 | 530 | 5.38 | -2.31 |
| 67 | 250 | 5.80 | -3.32 |
| 68 | 220 | 14.54 | -1.16 |
| 69 | 120 | 8.11 | -0.41 |
| 70 | 140 | 6.89 | -1.17 |
| 71 | 140 | 5.34 | -2.23 |
| 72 | 150 | 2.07 | -1.55 |
| 73 | 630 | 2.25 | -1.33 |
| 74 | 90 | 5.11 | -0.37 |
| 75 | 140 | 5.04 | -2.21 |
| 76 | 140 | 4.35 | -0.94 |
| 77 | 150 | 2.41 | -1.42 |
| 78 | 620 | 1.56 | -1.60 |
| 79 | 90 | 5.10 | -0.58 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.45). **0 of 106 signals passed** clearly; 15 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Hour sin | buy high, sell low | 1.4 | 1.0 | +62% |
| Hour cos | sell high, buy low | 1.4 | 1.0 | +62% |
| Market dispersion | buy high, sell low | 1.3 | 0.9 | +55% |
| Halving cycle cos | buy high, sell low | 0.5 | 1.4 | +84% |
| VIX level | buy high, sell low | 0.5 | 1.3 | +63% |
| Variance ratio (Hurst proxy) | sell high, buy low | 0.8 | 0.7 | +42% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.7 | 0.7 | +37% |
| Ichimoku cloud distance | buy high, sell low | 0.1 | 1.3 | +68% |
| Donchian position | buy high, sell low | 0.3 | 1.0 | +54% |
| Elliott phase cos | buy high, sell low | 0.5 | 0.7 | +19% |
| Distance from 7d mean | buy high, sell low | 0.4 | 0.8 | +43% |
| Weekday sin | sell high, buy low | 0.2 | 0.9 | +50% |
| Same-hour seasonality 60d | sell high, buy low | 0.1 | 0.8 | +37% |
| Same-hour seasonality 60d | buy high, sell low vs other coins | 0.3 | 0.5 | +8% |
| VIX 5d change | buy high, sell low | 0.3 | 0.4 | +20% |
| Funding 7d avg | sell high, buy low | 0.5 | 0.2 | +8% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1200 genomes, 7.69 luck checks failed on average, 172 beat the null, 0 passed all, their 40 best by practice score made a median -2.8% on the test (28% positive), best val score -0.3; without: 1200 genomes, 8.0 luck checks failed on average, 117 beat the null, 0 passed all, their 40 best by practice score made a median -1.5% on the test (42% positive), best val score -0.38.

**Fair order-flow comparison (last two swapped batches averaged):** with the data -1.3% median on the test, 118 beat the null; without the data -3.2% median on the test, 134 beat the null.
