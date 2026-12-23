# Idea log

Every idea tried, what happened, and whether it is closed. **Rule: a closed idea is not run again** unless there is new data or a found bug.

**How ideas are judged.** Settings are chosen on 2020-23 only. Then one look at 2024-26. All costs are charged. The more ideas are tried, the more likely one looks good by luck, so nothing counts as proven until it also earns on live paper prices after its rules were frozen.

## Open

| Idea | Result | Next |
|---|---|---|
| **All-coins team**: momentum, low beta, trend and funding, every Binance coin incl. dead ones | At the 8% yearly swing it runs at: 2020-26 about +10%/yr, Sharpe 1.18, t 3.0, worst drop 18%, 6 of 7 years up. On 2024-26 alone: Sharpe 0.96, t 1.6, while the average coin lost about half its value a year | Live on paper, rules frozen 23 Dec 2026 |

How that team was attacked (2024-26 unless stated):
- Same books with coins swapped at random, 2020-26, no fees: 40 copies averaged Sharpe 0.07, best 0.77. The real one scored 1.40.
- Random half of the coins: profitable 20 out of 20 times.
- **Weak spot:** without its 5 best coins Sharpe falls from 0.96 to 0.37, and without its 10 best coins to about zero. It lives off a few big moves.
- **Weak spot:** the funding rule lost money in 2024-26 (-6%/yr). It stays in, because dropping it now would be hindsight.
- The low beta and trend ideas had already been seen on 2024-26 prices of our 50 coins, so that exam was not fully blind.
- It trails off: 2024 best, 2026 weakest.

## Closed, 22-23 Dec 2026

Sharpe on tuning years / exam years. Our 50 coins, 0.2% a side, unless stated.

| Idea | Tune | Exam | Verdict |
|---|---:|---:|---|
| Low volatility coins beat wild ones | 0.02 | 0.69 | Nothing in tuning; on all coins 0.18 |
| Lottery-like coins lose | 0.09 | 0.43 | Too weak |
| Skewed coins | 0.06 | -0.45 | Fails |
| Hard-to-trade coins pay more | 0.74 | -0.89 | Reversed |
| Small coins pay more | 0.80 | -0.70 | Reversed |
| Growing trading volume | 0.54 | 0.09 | Gone |
| Momentum with the market removed | 0.26 | -0.41 | Fails |
| Smooth climbers | 0.30 | -0.25 | Fails |
| Coins near their high | 0.23 | 0.13 | Too weak |
| US hours against Asian hours | -0.33 | -1.19 | Fails |
| Pairs that snap back | -0.11 | -1.19 | Fails |
| Factor-model leftovers snap back | -0.86 | -2.03 | Fails, fees |
| Bitcoin against altcoins | 0.50 | -0.25 | Fails |
| Buy after crashes | 0.30 | 0.43 | Too weak |
| Day of the week | 0.49 | -0.26 | Fails |
| Breakout with trailing stop | 1.15 | 0.37 | Same thing as trend |
| Machine learning ranks coins (ridge and trees) | 0.00 | -0.77 | Fails |
| New listings fade (all coins) | 0.41 | -0.05 | Fails |
| Coins losing popularity (all coins) | 0.07 | 0.10 | Too weak |
| Crowded side gets squeezed (all coins) | 0.18 | 1.05 | Nothing in tuning, so the exam may be luck |
| Funding harvest, spot against perpetual (all coins) | 7.75 | 4.90 | Real but gone: +22% in 2021, about 0% in 2025 and 2026 |
| Trend on 23 stock, bond, gold and currency funds (tuned 2006-15, exam 2016-26) | 0.92 | 0.22 | Too weak since 2016 |
| Selling Bitcoin and Ether options volatility (first half / second half) | t 2.6 / 0.4 | t -0.3 / -2.0 | Stopped working |

## Tested 23 December: rules for rising, falling, sideways and crashing markets

Bar fixed beforehand: average Sharpe over **all** settings above 0.3 in both periods, and the chosen setting still above 0.3 in 2024-26 when traded a day late with double fees. Numbers are that all-settings average.

| Idea | 2020-23 | 2024-26 | Verdict |
|---|---:|---:|---|
| Bet against coins small traders pile into (accounts long per account short: level and 30-day change) | 0.48 | 0.84 | **Passes.** Paper trial `crowd` |
| Bet against coins whose supply is about to grow fastest | -0.63 | 1.20 | Misses the bar, but only 5 to 37 coins had schedules in the early years. Paper trial `supply` |
| Four rules at half size after the market falls 15% in 10 days | 1.62 | 1.14 | Hardly differs from no brake (1.47 / 1.02), version picked with hindsight. Paper trial `brake` |
| Crowd fear: buy when the whole market pays to be short | 0.29 | 0.45 | Just misses |
| Follow big traders against small ones | 0.21 | 0.36 | Fails |
| Fee collector only at high funding | 4.04 | -0.61 | Used to pay, gone since 2024 |
| Hold coins while stablecoin supply grows | 1.02 | 0.22 | Fails |
| Short before big token unlocks | -0.29 | 0.64 | Fails |
| Buy after big token unlocks | 0.24 | -0.68 | Fails |
| Open interest large next to volume | -0.11 | -0.79 | Fails |
| Open interest grew most | -0.31 | -0.58 | Fails |
| Hot money (perpetual volume dwarfs spot), level / rising | -0.49 / -0.21 | -0.05 / -1.11 | Fails |
| Linked coins: follow the closest peers | -0.40 | -0.20 | Fails |
| Fear and greed index: buy fear / sell greed | -0.29 / -1.18 | 0.09 / 0.06 | Fails |
| Breadth | 0.04 | -0.34 | Fails |
| Stock market mood | -0.33 | -0.40 | Fails |

**Attacking the crowd rule** (average of all 8 settings, ratio data starts in late 2021): 2022-23 Sharpe 1.03; 2024-26 Sharpe 1.20, t 2.05, positive in 2024, 2025 and 2026. A day late with double fees: 0.77. 20 of 20 random halves of the coins positive. Signals handed to the wrong coins 20 times (before fees): 2022-23 average -0.27, best 0.82, real 1.44; 2024-26 average 0.07, best 1.31, real 1.66. After removing what the four rules explain: 1.64 in 2022-23, 0.95 in 2024-26. Weak spots: without its 10 best coins the exam profit is about zero, the wider settings (top 150, 30-day change) lost in the tuning years, over half of the gain is funding received, and with about 18 ideas tested in one day one pass by luck is quite possible.

**Attacking the supply rule** (average of all 6 settings): 2024-26 Sharpe 1.44, t 2.45; late with double fees 1.21; signals handed to the wrong coins 20 times average 0.05, best 0.72, real 1.67; without its 10 best coins about zero; 2022-23 lost 4.9% a year.

**Joint book**, a third each of the four rules, crowd and supply: 2022-23 Sharpe 0.67, 2024-26 Sharpe 1.97, worst drop 3%. The supply rule was let in after seeing 2024-26, so that number is flattering. It is a paper trial, not a result.

## Closed, breeding formulas on every Binance coin

Formulas over 23 slow signals (trend, funding, volume, risk, age, market state), bred only on earlier years and judged on the next one, fees and a day's delay included.

| Bred on data before | Formulas tried | Sharpe in the years it saw | Sharpe in the next, unseen year |
|---|---:|---:|---:|
| 2022 | 8,197 | 7.10 | -0.59 |
| 2023 | 4,577 | 4.33 | -0.57 |
| 2024 | 2,744 | 3.14 | -0.50 |
| 2025 | 1,507 | 2.49 | -0.74 |
| 2026 (short run) | 337 | 2.14 | -0.45 |

Five out of five lost. The harder it searches, the better the past looks and the future does not improve. **Lesson: a big search over price history mostly memorises noise; a few simple rules with a reason behind them did better.** The back-to-back breeding batches were switched off for the same reason.

## Closed earlier

| Idea | Verdict |
|---|---|
| Evolved swarm on 50 coins, picked by practice score, 20 quarters | -20% over 5 years. Reading the market made agents 3.6% a year *worse* than scrambled signals (t -2.7). Practice score did not predict results |
| Learner that weights agents by live results | +1% over 5 years, no edge |
| 468 plain bots: 14 styles, 4 hours to 6 months, 3 market conditions | None passed; moves shorter than 3 days lose to fees |
| Switching bots by market condition | No better than one team for all conditions |
| Order flow data | No gain once the test halves were swapped |
| Screening signals before evolution | Invalid, run during a bug. Not repeated |
| 5- and 15-minute trading | Loses to fees |
