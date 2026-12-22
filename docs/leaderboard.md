# Overnight research leaderboard

History 2020-01-03 to 2026-10-23 cut into 30-day blocks: every 3rd block is validation (27 blocks spread across bull, bear and sideways markets), the other 56 are training. **Test 2026-10-23 to 2026-12-22** (60 days) was never seen by any island. 50 markets: BTC, ETH, SOL, XRP, DOGE, ADA, AVAX, LINK, LTC, DOT, BCH, XLM, ATOM, UNI, AAVE, NEAR, FIL, ETC, HBAR, ICP, SHIB, ALGO, XTZ, COMP, CRV, SNX, GRT, SUSHI, YFI, BAT, MANA, SAND, AXS, APE, CHZ, ENS, 1INCH, QNT, APT, ARB, OP, LDO, IMX, STX, FET, INJ, ZEC, MINA, FLOW, ANKR. Costs 0.2% per side plus financing. Genomes are ranked by validation score; the test columns are the honest exam. Buy-and-hold over the validation blocks: Sharpe 0.47.

## Test window: swarm vs buy-and-hold

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm consensus (top 5 by validation)** | +2.6% | 0.82 | 7.6% |
| Buy & hold, all 50 equal weight | -46.3% | -4.88 | 49.5% |
| Buy & hold, BTC | -44.8% | -5.10 | 49.5% |

## Top genomes, all species (ranked by validation, then scored on test)

Val up / down = validation Sharpe on the real months and on the same months upside down (must both be positive to deploy). Deflated Sharpe = probability the validation Sharpe is real after picking the best of many tries (gate 0.8).

| Rank | Swarm / island | Species | Val Sharpe | Val up | Val down | Deflated Sharpe | Val DD | Test return | Test Sharpe | Test DD | Val months won | Market beta | Avg exposure |
|---:|---|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 1 | past best | neural | 2.04 | 2.50 | 1.59 | 0.61 | 10.9% | +17.1% | 3.64 | 7.2% | 65% | -0.05 | 45% |
| 2 | Recent year 4h 59 (crossbred) | neural | 2.34 | 2.93 | 1.75 | 0.82 | 16.1% | +26.4% | 5.44 | 6.2% | 81% | -0.11 | 47% |
| 3 | past best | neural | 2.09 | 2.49 | 1.70 | 0.61 | 10.2% | +10.5% | 2.93 | 5.6% | 72% | -0.04 | 41% |
| 4 | past best | neural | 2.21 | 2.12 | 2.30 | 0.39 | 14.4% | +23.5% | 5.07 | 6.5% | 74% | -0.07 | 47% |
| 5 | past best | neural | 2.15 | 2.16 | 2.15 | 0.41 | 13.3% | +15.0% | 3.90 | 4.8% | 72% | -0.00 | 46% |
| 6 | Alts 4h 49 (crossbred) | neural | 2.24 | 2.39 | 2.09 | 0.55 | 13.7% | +14.1% | 3.87 | 5.1% | 81% | 0.02 | 47% |
| 7 | past best | neural | 2.19 | 2.17 | 2.21 | 0.42 | 12.7% | -2.3% | -0.52 | 12.2% | 72% | 0.24 | 47% |
| 8 | past best | neural | 2.21 | 2.50 | 1.92 | 0.61 | 15.4% | +14.3% | 3.62 | 6.6% | 74% | 0.04 | 47% |
| 9 | 4h swing 24 (crossbred) | neural | 1.96 | 2.38 | 1.54 | 0.54 | 13.3% | +1.7% | 0.59 | 10.2% | 69% | 0.08 | 46% |
| 10 | past best | neural | 1.88 | 1.88 | 1.87 | 0.26 | 11.8% | +6.3% | 2.08 | 6.9% | 76% | 0.07 | 46% |
| 11 | past best | neural | 2.09 | 2.14 | 2.05 | 0.40 | 16.3% | +15.2% | 3.84 | 4.1% | 76% | -0.03 | 48% |
| 12 | 4h swing 24 (crossbred) | neural | 2.01 | 2.42 | 1.60 | 0.57 | 11.6% | +2.6% | 0.81 | 11.5% | 74% | 0.08 | 46% |
| 13 | past best | neural | 1.99 | 2.29 | 1.70 | 0.49 | 13.5% | +20.9% | 4.35 | 7.0% | 69% | -0.12 | 45% |
| 14 | 4h swing 24 (crossbred) | neural | 1.56 | 1.44 | 1.68 | 0.10 | 10.9% | -6.9% | -2.15 | 14.0% | 72% | 0.17 | 42% |
| 15 | past best | neural | 2.00 | 1.80 | 2.21 | 0.22 | 14.2% | +1.3% | 0.46 | 10.3% | 74% | 0.15 | 47% |

Across all 1940 hall-of-fame genomes: median test Sharpe 1.69, 64% positive. Correlation between validation score and test Sharpe: 0.11 (near zero means validation skill did not carry forward).

## Signals the top genomes listen to most

Average attention gate (0 = ignored, 1 = fully used) across the top 10 genomes.

| Signal | Attention |
|---|---:|
| MACD hist | 1.00 |
| Ichimoku cloud distance | 1.00 |
| Regression slope 14d | 1.00 |
| Skewness 7d | 1.00 |
| Moon phase cos (placebo) | 1.00 |
| Funding carry vs market | 1.00 |
| Coin news tone 7d | 1.00 |
| Daily pivot distance | 1.00 |
| 10y yield 5d change | 1.00 |
| S&P 500 5d return | 1.00 |
| Distance from 7d mean | 1.00 |
| Long/short account ratio | 1.00 |
| Open interest 1d change | 1.00 |
| Funding rate | 1.00 |
| Fear & Greed 7d change | 1.00 |

## Formula species (readable rule genomes)

Top-5 formula team on the test window: +6.6% return, Sharpe 2.02, max drawdown 4.4%.

| Rank | Rule (signal = tanh of the sum) | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---:|---:|---:|---:|
| 1 | -1.13·[(S&P 500 20d return - US dollar 5d change)] +10.70·[(Fear & Greed level - Fear & Greed 7d change)] -0.58·[News tone 24h] -0.12·[News: Lawsuits & fraud when Elliott phase sin > 0] | 1.97 | 69% | +4.7% | 1.34 |
| 2 | -0.22·[Hour sin] +19.49·[(Fear & Greed level - DeFi TVL 7d change)] +0.67·[Return 1d × Ichimoku tenkan-kijun] +0.80·[min(Nasdaq 5d return, RSI)] | 2.26 | 78% | +3.4% | 0.94 |
| 3 | +0.08·[XS rank 1d return when 10y yield 5d change > 0] +11.97·[Halving cycle cos × S&P 500 5d return] -29.29·[(DeFi TVL 7d change - Fear & Greed level)] -0.44·[min(Cascade shock (decaying), Bollinger %B)] | 2.60 | 78% | +14.3% | 4.74 |
| 4 | +1.18·[Trend 30d (vol-scaled)] +12.26·[(Fear & Greed level - Fear & Greed 7d change)] -1.28·[News: Regulation when Coin Wikipedia attention > 0] -0.84·[News tone 24h when VIX level > 0] | 2.02 | 72% | +8.6% | 2.93 |
| 5 | +0.67·[min(OBV trend, ADX trend strength)] +15.69·[(Fear & Greed level - Fear & Greed 7d change)] +1.08·[Skewness 7d when MACD hist > 0] +1.86·[max(Halving cycle sin, XS rank 30d return)] | 1.73 | 59% | +1.9% | 0.61 |
| 6 | +1.02·[Moon phase cos (placebo) × Weekday cos] +11.98·[(Fear & Greed level - Fear & Greed 7d change)] +0.14·[min(News tone shift (24h vs 7d), VIX 5d change)] | 1.88 | 72% | +13.3% | 2.92 |
| 7 | -1.47·[(Weekday cos - Open interest 1d change)] -0.75·[Halving cycle sin when BTC on-chain transactions 7d change > 0] +10.66·[(Fear & Greed level - Fear & Greed 7d change)] -2.71·[min(News tone 24h, Coin news tone 7d)] | 1.77 | 65% | +5.2% | 1.25 |
| 8 | +0.10·[max(OBV trend, Daily pivot distance)] +6.67·[(Fear & Greed level - Fear & Greed 7d change)] -0.17·[min(Headline volume 24h, Funding carry vs market)] +0.81·[US dollar 5d change × Open interest 1d change] | 1.93 | 67% | +11.1% | 2.70 |
| 9 | -1.90·[Elliott phase cos when US dollar 5d change > 0] +11.72·[(Fear & Greed level - Fear & Greed 7d change)] -0.34·[min(BTC on-chain transactions 7d change, Variance ratio (Hurst proxy))] +0.08·[News: ETF & institutional] | 1.78 | 65% | +11.9% | 4.39 |
| 10 | -0.65·[Halving cycle cos × Weekday sin] -0.76·[(BTC implied vol (DVOL) - MACD hist)] +13.26·[(Fear & Greed level - Fear & Greed 7d change)] +0.38·[S&P 500 5d return × Long/short account ratio] | 1.71 | 70% | +12.2% | 2.57 |

## Bot styles (classic strategies mixed and tuned by evolution)

Top-5 style team on the test window: +3.4% return, Sharpe 4.06, max drawdown 1.2%.

| Rank | Style mix | Swarm | Val Sharpe | Val months won | Test return | Test Sharpe |
|---:|---|---|---:|---:|---:|---:|
| 1 | +84.01·Funding carry +4.75·Moving-average trend +3.90·Trend-following -2.68·Momentum rotation +1.57·Cascade fade | Bot styles | 1.62 | 59% | +3.1% | 3.23 |
| 2 | +68.65·Funding carry -6.61·Momentum rotation +4.78·Grid -2.36·Moving-average trend +2.27·Pairs / relative value | Past best | 1.91 | 61% | +1.5% | 2.07 |
| 3 | +83.39·Funding carry +4.51·Moving-average trend +4.00·Trend-following -2.19·Momentum rotation +1.64·Pairs / relative value | Past best | 1.31 | 54% | +2.3% | 2.21 |
| 4 | +84.09·Funding carry +8.23·Trend-following -4.90·Momentum rotation +4.24·Cascade fade +3.33·Moving-average trend | Past best | 1.45 | 56% | +5.5% | 5.36 |
| 5 | +83.53·Funding carry +6.58·Trend-following +4.41·Moving-average trend -3.37·Momentum rotation +2.85·Cascade fade | Bot styles | 1.84 | 67% | +4.8% | 5.05 |
| 6 | +79.94·Funding carry +5.12·Trend-following +4.89·Moving-average trend -2.71·Momentum rotation +2.61·Cascade fade | Past best | 1.31 | 59% | +5.7% | 4.81 |
| 7 | +84.63·Funding carry +8.42·Trend-following +4.45·Moving-average trend -3.38·Momentum rotation +1.38·Mean reversion | Past best | 1.47 | 57% | +6.2% | 4.96 |
| 8 | +82.70·Funding carry +6.78·Trend-following -6.20·Momentum rotation +4.15·Moving-average trend +4.05·Cascade fade | 4h swing twin | 1.51 | 57% | +3.8% | 4.36 |
| 9 | +76.62·Funding carry +10.01·Moving-average trend +8.24·Trend-following +7.89·Mean reversion +4.54·Cascade fade | Past best | 1.49 | 52% | +4.4% | 4.42 |
| 10 | +79.86·Funding carry +5.82·Trend-following +4.57·Moving-average trend -4.50·Momentum rotation +1.37·Cascade fade | Bot styles | 1.35 | 48% | +4.6% | 4.16 |

## Swarms cross-tested on each other's data (test window, average of each swarm's top 3)

| Swarm (trained on) | All coins 1h | All coins 4h | Majors 1h | Alts 1h |
|---|---:|---:|---:|---:|
| Core 1h (all 1h) | +12.1% | +11.7% | +6.9% | +12.6% |
| Core 1h twin (all 1h) | +15.6% | +16.4% | +20.4% | +15.1% |
| Core 1h triplet (all 1h) | -2.2% | -2.3% | -4.0% | -2.3% |
| Bot styles (all 1h) | +10.3% | +9.7% | +10.2% | +10.2% |
| 4h swing (all 4h) | -0.9% | -0.2% | +3.6% | -1.5% |
| 4h swing twin (all 4h) | +20.3% | +20.2% | +17.0% | +20.6% |
| Majors 1h (majors 1h) | +3.6% | +3.4% | -0.4% | +4.3% |
| Majors 4h (majors 4h) | +13.0% | +13.5% | +11.6% | +13.2% |
| Alts 1h (alts 1h) | +12.7% | +12.6% | +9.7% | +13.2% |
| Alts 4h (alts 4h) | +18.0% | +17.2% | +15.9% | +18.1% |
| Recent year 1h (all 1h recent) | +7.5% | +7.3% | +4.9% | +8.3% |
| Recent year 4h (all 4h recent) | +18.7% | +18.9% | +20.6% | +19.0% |
| Recent majors (majors 1h recent) | +7.8% | +7.9% | +3.7% | +7.9% |
| Recent alts (alts 1h recent) | +16.1% | +14.5% | +15.7% | +16.1% |
| No mirror 1h (all 1h) | -0.9% | -0.8% | -1.1% | -1.0% |
| No mirror 4h (all 4h) | +10.4% | +10.2% | +5.6% | +10.3% |

Species teams on the test window: neural +2.6%; formula +6.6%; style +3.4%.

## What news and alt-data actually did to prices (event study, history before the test window)

Average equal-weight market move over the next 24 hours after a signal went unusually high or low (beyond 2 standard deviations).

| Signal | Side | Episodes | Next-24h market move | Size of move vs normal |
|---|---|---:|---:|---:|
| Implied minus realised vol | high | 9 | -2.31% | 1.49x |
| BTC implied vol (DVOL) | low | 54 | -1.65% | 1.50x |
| News tone 24h | high | 9 | +1.13% | 0.67x |
| Headline volume 24h | high | 88 | +0.69% | 1.24x |
| Implied minus realised vol | low | 22 | -0.67% | 1.87x |
| BTC on-chain transactions 7d change | low | 16 | +0.64% | 1.26x |
| DeFi TVL 7d change | high | 11 | +0.57% | 0.66x |
| News tone shift (24h vs 7d) | low | 35 | -0.42% | 1.19x |
| BTC hash rate 14d change | high | 5 | -0.41% | 0.59x |
| News: Lawsuits & fraud | high | 156 | +0.32% | 1.00x |
| Headline volume 24h | low | 5 | +0.29% | 0.80x |
| Stablecoin supply 7d change | high | 33 | +0.29% | 0.65x |
| News: ETF & institutional | high | 172 | +0.20% | 0.97x |
| News tone 24h | low | 7 | +0.18% | 1.07x |
| News tone shift (24h vs 7d) | high | 46 | +0.18% | 0.73x |

## Luck filter (every check a genome must pass before it can go live)

3179 genomes scored this batch. 1 passed every check.

| Check | What it guards against | Genomes failing |
|---|---|---:|
| val Sharpe | weak practice score | 1114 |
| val drawdown | big losses in practice | 2106 |
| exposure | barely trading | 741 |
| months won | one lucky month carrying the rest | 1925 |
| up and down markets | only winning in one market direction | 1329 |
| deflated Sharpe | best-of-many-tries luck | 3176 |
| enough trades | too few bets to judge | 192 |
| t-stat | returns not clearly above zero | 2250 |
| both coin groups | edge on only a few coins | 1406 |
| early and late | edge in only one stretch of time | 1881 |
| reality check | luck from trying thousands of genomes (White's reality check) | 3164 |
| beats null | scores luck alone reaches on scrambled history | 2839 |

Null islands (evolved on history scrambled in time, so there is nothing real to learn): Recent year 4h reached val score -2.77 (Sharpe -0.28); Core 1h triplet reached val score -1.87 (Sharpe 0.63); 4h swing twin reached val score -0.94 (Sharpe 1.36); Majors 1h reached val score -1.79 (Sharpe 0.69). **The bar for real genomes: val score above -0.94.**

## Regime router (validation Sharpe of each species' team by market regime)

| Species | Bull | Bear | Sideways |
|---|---:|---:|---:|
| neural | 2.59 | 2.71 | 3.63 |
| formula | 3.40 | 2.32 | 1.89 |
| style | 4.69 | 2.38 | -0.49 |

## What works with what (ledger after 46 batch(es), older votes fade)

Worked best together: Lag gap vs BTC 4h + XS rank 30d return (+0.00); Buying pressure 1h + Elliott phase sin (-0.00); Buying pressure vs market 24h + Implied minus realised vol (-0.00); Coin Wikipedia attention + Distance from 1d mean (-0.00); Coin news tone 7d + XS rank 1d return (-0.00); Kurtosis 7d + News: Hacks & exploits (-0.00).

Did not work: 10y yield 5d change + US dollar 5d change (-2284.28); Fear & Greed level + S&P 500 20d return (-2078.69); 10y yield 5d change + Wikipedia crypto attention (-1603.90); 10y yield 5d change + Fear & Greed level (-1581.65); Fear & Greed 7d change + Fear & Greed level (-1448.69); 10y yield 5d change + Moon phase sin (placebo) (-1179.65).

**Placebo check:** moon-phase inputs rank 5 and 88 of 106 (attention 1.00 / 0.00). A high rank would mean genomes are fitting noise.

Least used: XS rank 30d return, Return 1h, VIX 5d change, Variance ratio (Hurst proxy), BTC 1d move, Relative strength 7d.

## Islands

| Island | Generations | Final best train fitness | Best val score seen |
|---:|---:|---:|---:|
| 0 | 260 | 9.26 | -1.55 |
| 1 | 350 | 3.92 | -4.24 |
| 2 | 270 | 8.15 | -1.44 |
| 3 | 460 | 1.16 | -2.40 |
| 4 | 230 | 8.70 | -0.88 |
| 5 | 1300 | 0.15 | -2.67 |
| 6 | 830 | -5.26 | -0.75 |
| 7 | 550 | 1.84 | -2.47 |
| 8 | 550 | 11.03 | -2.24 |
| 9 | 400 | 8.72 | -0.25 |
| 10 | 700 | -1.29 | -2.01 |
| 11 | 1410 | 1.02 | -2.49 |
| 12 | 380 | 9.94 | -1.78 |
| 13 | 590 | -1.76 | -1.87 |
| 14 | 340 | 5.99 | -0.11 |
| 15 | 1230 | -0.02 | -2.09 |
| 16 | 1220 | 1.75 | -0.17 |
| 17 | 1210 | -2.90 | -2.41 |
| 18 | 2650 | 0.89 | -1.33 |
| 19 | 350 | 4.84 | -0.47 |
| 20 | 490 | 8.48 | -1.32 |
| 21 | 490 | 8.55 | -4.30 |
| 22 | 480 | 9.69 | -0.22 |
| 23 | 760 | 0.12 | -2.26 |
| 24 | 420 | 7.51 | -0.08 |
| 25 | 1810 | -0.71 | -2.23 |
| 26 | 1280 | 0.30 | -0.31 |
| 27 | 810 | -2.90 | -2.64 |
| 28 | 800 | 3.23 | -0.79 |
| 29 | 600 | 7.19 | -0.40 |
| 30 | 1470 | 11.75 | -2.24 |
| 31 | 1490 | 6.50 | -4.45 |
| 32 | 1460 | 7.39 | -1.57 |
| 33 | 2820 | 3.85 | -1.39 |
| 34 | 2040 | 6.72 | -1.14 |
| 35 | 6180 | -0.49 | -1.29 |
| 36 | 3930 | 4.34 | -0.64 |
| 37 | 2120 | -0.07 | -2.42 |
| 38 | 1790 | 10.68 | -2.55 |
| 39 | 2060 | 9.66 | -1.00 |
| 40 | 290 | 9.21 | -1.77 |
| 41 | 290 | 5.43 | -4.36 |
| 42 | 280 | 10.04 | -0.13 |
| 43 | 310 | 1.61 | -2.35 |
| 44 | 200 | 8.47 | -0.10 |
| 45 | 1430 | 0.39 | -2.04 |
| 46 | 350 | 2.81 | -1.09 |
| 47 | 320 | -2.90 | -2.48 |
| 48 | 320 | 9.56 | -2.83 |
| 49 | 210 | 5.66 | 0.16 |
| 50 | 310 | 19.69 | -1.49 |
| 51 | 330 | 18.67 | -4.67 |
| 52 | 260 | 14.94 | -0.82 |
| 53 | 280 | 4.42 | -2.19 |
| 54 | 190 | 11.81 | -0.51 |
| 55 | 1540 | 0.57 | -2.41 |
| 56 | 780 | 8.06 | -0.98 |
| 57 | 640 | 0.94 | -2.46 |
| 58 | 500 | 10.32 | -3.24 |
| 59 | 310 | 12.40 | -0.02 |
| 60 | 3790 | 2.25 | -2.57 |
| 61 | 5380 | 6.78 | -2.25 |
| 62 | 1820 | 15.64 | -1.47 |
| 63 | 2670 | 7.51 | -4.72 |
| 64 | 1890 | 14.90 | -1.46 |
| 65 | 1320 | 5.38 | -1.92 |
| 66 | 1920 | 1.92 | -1.01 |
| 67 | 850 | 8.80 | -2.25 |
| 68 | 980 | 19.49 | -1.61 |
| 69 | 630 | 13.21 | -2.01 |
| 70 | 290 | 8.86 | -1.02 |
| 71 | 290 | 4.90 | -4.30 |
| 72 | 300 | -1.01 | -0.84 |
| 73 | 1240 | 3.08 | -1.38 |
| 74 | 190 | 5.77 | -0.55 |
| 75 | 290 | -0.62 | -2.67 |
| 76 | 290 | 8.38 | -0.61 |
| 77 | 310 | -0.97 | -2.27 |
| 78 | 1330 | 2.49 | -0.75 |
| 79 | 190 | 2.90 | -0.45 |

## Signal screen (before evolution)

Every signal was tested on its own as a simple daily strategy (0.2% per side), on training months only: the buy/sell direction is set on half of them and must hold on the other half (t-stat >= 2.0) and beat the moon-phase placebo (t 0.71). **0 of 106 signals passed** clearly; 20 were at least profitable after costs on both halves. Too few clear passes, so islands evolve on the consistent ones (plus a few context signals); one wildcard island keeps every signal.

| Signal | Rule | t (half A) | t (half B) | Yearly return on B |
|---|---|---:|---:|---:|
| Market dispersion | buy high, sell low | 2.3 | 0.8 | +51% |
| Hour sin | sell high, buy low | 2.3 | 0.8 | +45% |
| Hour cos | sell high, buy low | 2.3 | 0.8 | +45% |
| Halving cycle cos | buy high, sell low | 1.6 | 0.9 | +52% |
| Return 7d | buy high, sell low | 0.3 | 2.1 | +116% |
| Implied minus realised vol | sell high, buy low | 0.9 | 1.2 | +33% |
| Variance ratio (Hurst proxy) | sell high, buy low | 1.5 | 0.6 | +32% |
| Stablecoin supply 7d change | buy high, sell low | 0.6 | 1.5 | +90% |
| 10y yield 5d change | sell high, buy low | 1.5 | 0.5 | +22% |
| Trend 30d (vol-scaled) | buy high, sell low | 0.8 | 1.2 | +60% |
| Regression slope 14d | buy high, sell low | 0.2 | 1.8 | +92% |
| Binance volume surprise | buy high, sell low | 0.8 | 0.8 | +36% |
| BTC implied vol (DVOL) | sell high, buy low | 0.8 | 0.8 | +22% |
| US dollar 5d change | sell high, buy low | 0.8 | 0.6 | +28% |
| VIX level | buy high, sell low | 0.0 | 1.3 | +59% |
| Distance from 7d mean | buy high, sell low | 0.1 | 1.2 | +65% |
| Wikipedia crypto attention | buy high, sell low | 0.1 | 1.2 | +70% |
| Donchian position | buy high, sell low | 0.1 | 1.2 | +62% |
| Volume surprise | buy high, sell low | 0.8 | 0.3 | +14% |
| Elliott phase cos | buy high, sell low | 0.6 | 0.4 | +11% |

**Order-flow A/B** (half the islands can use the 1-minute buying-pressure data, half are blind to it. The halves hold different kinds of islands and swap every batch, so one batch alone says nothing): with: 1199 genomes, 7.64 luck checks failed on average, 47 beat the null, 0 passed all, their 40 best by practice score made a median +4.7% on the test (78% positive), best val score -0.16; without: 1200 genomes, 8.45 luck checks failed on average, 1 beat the null, 0 passed all, their 40 best by practice score made a median +1.7% on the test (53% positive), best val score -0.45.

**Fair order-flow comparison (last two swapped batches averaged):** with the data +2.1% median on the test, 24 beat the null; without the data +3.2% median on the test, 12 beat the null.
