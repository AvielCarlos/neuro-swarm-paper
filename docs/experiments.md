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

## Idea hunt outside crypto, 24 December: five teams, 21 ideas, none sent on

212 funds and currencies (free Yahoo, FRED, CFTC and Cboe history, branch `lab-data-markets`). Teams saw 2005-16 only; 2017-26 stayed hidden and was never used, because nothing qualified. Needed on 2005-16: t of 2, Sharpe above 0.3 at double fees and a day late, both halves positive, and t of 1.5 beyond stocks, bonds, gold and a plain trend.

| Idea | Team | Sharpe | t | Double fees and a day late | Halves | t beyond the plain things |
|---|---|---:|---:|---:|---|---:|
| Month-end rebalancing: sell the month's winner of stocks and bonds into month end | volcal | 0.45 | 1.57 | -0.57 | 0.33 / 0.57 | 1.38 |
| Treasury auction cycle: short before mid-month sales, long after | rates | 0.40 | 1.38 | -0.16 | 0.80 / -0.01 | 1.45 |
| Short Treasuries sized up against long ones | rates | 0.37 | 1.27 | 0.34 | 0.51 / 0.20 | 0.59 |
| Known-date buying: month turn, day before holidays, scheduled Fed days (stocks) | volcal | 0.30 | 1.05 | -0.04 | 0.48 / 0.12 | 0.42 |
| Get paid for insuring hedgers (hedging pressure across futures) | commod | 0.24 | 0.84 | 0.15 | 0.63 / -0.09 | 0.28 |
| Currency carry, sized to volatility, with and without crash guard | fx | 0.21 | 0.71 | 0.13 | 0.43 / -0.01 | 0.29 |
| Variance premium (VIX over realised) as timer of stocks against bonds | volcal | 0.17 | 0.58 | 0.08 | 0.39 / -0.16 | 0.89 |
| Spread-roll commodity funds against front-month funds | commod | 0.16 | 0.50 | -0.03 | 0.45 / -0.19 | 0.35 |
| Calm sectors and countries over jumpy ones, equal market risk | stocks | 0.09 | 0.31 | -0.03 | -0.33 / 0.53 | 0.22 |
| Credit spread change points the way for stocks | rates | 0.05 | 0.18 | 0.02 | 0.04 / 0.07 | 0.31 |
| Momentum of what the group does not explain, sectors and countries | stocks | -0.01 | -0.04 | -0.23 | -0.38 / 0.33 | 0.01 |
| Currency carry plus long-run value, equal ranks | fx | -0.14 | -0.43 | -0.31 | -0.28 / -0.00 | -0.77 |
| Currencies whose rate gap is rising against those falling | fx | -0.13 | -0.44 | -0.32 | -0.20 / -0.06 | -0.49 |
| Stock moves reach credit late (credit net of stocks and Treasuries) | rates | -0.25 | -0.87 | -0.67 | 0.31 / -0.89 | -0.81 |
| Price levels where a lot of money traded (volume at price) | stocks | -0.25 | -0.87 | -1.20 | -0.16 / -0.34 | -0.62 |
| Bet against small futures traders across stocks, bonds, currencies and commodities | commod | -0.29 | -1.01 | -0.68 | 0.04 / -0.64 | -1.17 |
| Dollar carry: all currencies long or short by the average rate gap | fx | -0.48 | -1.65 | -0.51 | -0.44 / -0.51 | -1.89 |
| Countries that lagged for years catch up | stocks | -0.53 | -1.83 | -0.60 | -0.94 / -0.11 | -1.73 |
| Fade last weeks' speculator rush in futures | commod | -0.57 | -1.99 | -1.49 | -0.58 / -0.57 | -2.01 |
| Same calendar month seasonality in countries, sectors, commodities | volcal | -0.88 | -3.05 | -1.39 | -0.89 / -0.89 | -2.94 |
| Bounce at earlier highs and lows (support and resistance) | stocks | -2.25 | -7.79 | -3.54 | -2.15 / -2.35 | -8.42 |

- **Support and resistance** (asked for by Avi): buying just above an earlier low and shorting just below an earlier high lost 5% a year even before fees. On funds the levels broke more often than they held. The reverse is a breakout rule, already closed.
- **Volume at price** earned about 4% a year before fees (t 2.3) and fees took about 6%. A slower version is open only as a new idea, prompted by hindsight.
- **Betting against small traders** does not carry over from crypto to futures markets: nothing there even before fees.
- Closest: selling the month's winner of stocks and bonds into the month end (t 1.57, 10 of 12 years up), but it loses when traded one day late.
- Funds list drawn up in 2026, so closed funds are missing. Studies behind the ideas were recalled, not looked up.
- Yahoo stamps currency and futures days one day early in summer time. Uncorrected, that is a one-day look into the future; fixed in `tools/lab/hunt/prep/markets_build.py`.

## New kinds of technique on crypto, 24 December: one idea judged, a near miss

Two teams, 7 ideas, 2020-23 only. Pass mark for the whole period: t 3.0, because 74 ideas had been scored by then.

| Idea | Sharpe 2020-23 | t | Double fees and a day late | Halves | t beyond the running rules |
|---|---:|---:|---:|---|---:|
| Slowly learned votes of 33 weak ideas | 1.14 | 2.13 | 0.81 | 1.46 / 0.68 | 2.58 |
| Lowest-risk basket, market hedged out | 0.99 | 1.84 | 0.94 | 1.46 / 0.21 | 0.24 |
| Short wild coins against bitcoin when coins move together more than usual | 0.48 | 0.90 | 0.47 | 0.51 / 0.45 | 1.58 |
| Equal vote of the same 33 ideas | 0.35 | 0.66 | 0.08 | -0.04 / 1.08 | 1.25 |
| Drift of statistical factors | 0.08 | 0.15 | -0.14 | 0.51 / -0.60 | -0.81 |
| Bet only where idea families agree | -0.02 | -0.03 | -0.31 | -0.33 / 0.51 | 0.64 |
| Hold more when calm, less when wild | -0.89 | -1.67 | -0.94 | -1.09 / -0.65 | -0.83 |

**Slowly learned votes** was the only one sent to 2024-26. There it made about 15% a year (Sharpe 1.02, t 1.75, worst drop 10%; 2024 +20%, 2025 +25%, 2026 -0.3%), 0.78 with double fees and a day late. It passed three marks and missed the fourth: t 2.74 over all years against the 3.0 needed. So it does not pass. It still gets its own paper trial from 24 December, marked "not proven" (`swarm/votes.py`, `state/votes.json`): only new, live days can settle it. Doubts: it was designed after seeing how its members did in 2020-23, most of its 2024-26 gain came from 10 coins (Sharpe 0.28 without them), and 2026 is flat. Closed as a test on past prices. The live version was checked against the test: the same bets on all 2,526 days. It would have lost 3.1% from 1 to 22 December 2026, before the trial began.

## Project earnings, 23 December: one idea reached the exam and failed it

Data: DefiLlama fees, revenue, trading volume and value locked (workflow `lab-fundamentals`), matched to coins. Thin: 15 usable coins only from February 2021, about 45 by the end of 2023. The source fills history in afterwards and only the 500 biggest projects were taken, so the past looks a little better than it was.

| Idea | 2020-23 Sharpe | t | t beyond running rules | 2024-26 Sharpe | Verdict |
|---|---:|---:|---:|---:|---|
| Cheap against its own past price-to-fees, recent return taken out | 1.43 | 2.43 | 2.04 | **0.13** (t 0.22) | Fails the exam: -8.5% in 2024, -3.2% in 2025, +15.7% in 2026; below zero with double fees and a day's delay |
| Fees growing faster than price | 0.96 | 1.63 | 1.42 | not looked at | Misses the bar |
| Total fee growth as market timer | -0.37 | -0.62 | -0.35 | not looked at | Fails |
| Value locked growing beyond price | -0.53 | -0.81 | -0.72 | not looked at | Fails |
| Fees against futures volume | -0.68 | -1.16 | -1.15 | not looked at | Fails |

It had passed every check on 2020-23 (shuffled coins, random halves, delays), so those checks alone do not prove an edge. Ideas looked at so far: 67.

## Idea hunt, 23 December: five parallel teams, 23 ideas, none sent on

Five agents each took one area (order flow, futures and options, listings and other markets, calendar and hours, attention and world markets). They saw **2020-23 only**. An idea is the plain average of all its settings, fixed before scoring, with no sign flips and at most 6 tries per team.

To reach the 2024-26 exam an idea needed t of 2 or more, a Sharpe above 0.3 a day late with double fees, a t of 1.5 or more after removing what the six running rules explain, and both halves positive. None did, **so none was looked up on 2024-26**. That period stays unused for all of them.

Exam pass mark for later rounds, fixed before the hunt: whole-period t above z(1 - 0.10 / ideas looked at), now 62 ideas, so about 2.9; exam t of 1.65 or more; two of three exam years positive; whole-period t of 2 or more beyond the running rules; no weight changes when the future is cut off.

| Idea (2020-23) | Team | Sharpe | t | Late, double fees | Halves | t beyond running rules |
|---|---|---:|---:|---:|---|---:|
| Follow buyers in a hurry | lead | 1.12 | 2.09 | 0.77 | 1.73 / 0.30 | 1.38 |
| Short coins just given an extra spot pair | events | 1.04 | 1.95 | 0.89 | 0.98 / 1.15 | 2.08 |
| Month turn and Fed days, net of average holding | calendar | 0.86 | 1.60 | 0.42 | 1.21 / 0.38 | 1.92 |
| Weekday winners over weekend winners | calendar | 0.81 | 1.51 | 0.53 | 1.86 / -0.87 | 1.83 |
| Easy money: dollar, real rates and credit trend as market timer | attention | 0.68 | 1.27 | 0.64 | 0.43 / 0.88 | 1.32 |
| Short coins that lost a spot pair unexpectedly | events | 0.49 | 0.92 | 0.30 | 0.93 / -0.27 | 0.34 |
| Crypto attention beyond what prices explain | attention | 0.46 | 0.87 | 0.42 | 0.52 / 0.49 | 0.60 |
| Short coins traded in amateur hours | calendar | 0.43 | 0.80 | 0.21 | 1.00 / -0.35 | 1.22 |
| Hidden premium: leverage demand that capped funding does not show | derivs | 0.23 | 0.43 | -0.21 | 0.58 / -0.32 | 0.54 |
| Listing wave: short the market when unusually many perpetuals and pairs are added, long when few | events | 0.24 | 0.41 | 0.21 | 0.73 / -0.33 | -0.03 |
| Implied against realised volatility as market timer | derivs | 0.17 | 0.27 | 0.01 | 0.71 / -0.71 | 0.13 |
| Calmed-down coins against newly wild coins, momentum taken out | attention | 0.12 | 0.23 | -0.19 | 1.20 / -1.45 | 0.73 |
| Altcoins against bitcoin when alt traders pay unusually little for leverage | derivs | 0.10 | 0.19 | -0.00 | 0.10 / 0.10 | -0.26 |
| Asian gains sold back in US hours, more often than usual | calendar | 0.10 | 0.18 | -0.04 | 1.00 / -1.33 | -0.23 |
| Short coins hot with weak-currency retail | events | 0.00 | 0.00 | -0.38 | -0.21 / 0.37 | 0.11 |
| Buy forced-selling wicks, short squeeze wicks | derivs | -0.33 | -0.61 | -1.01 | -0.51 / -0.01 | -1.11 |
| Spot-led buying over perpetual-led buying | flow | -0.35 | -0.66 | -0.48 | -0.41 / -0.28 | -0.18 |
| Coin-margined against dollar-margined premium | derivs | -0.56 | -0.95 | -0.69 | -0.69 / -0.38 | -0.41 |
| Follow big-ticket days: gains made on days of unusually large trades | flow | -0.59 | -1.10 | -1.00 | -0.85 / -0.24 | -1.12 |
| Patient money against fast money: dated futures basis minus funding as timer | derivs | -0.69 | -1.25 | -0.84 | -0.89 / -0.43 | -0.65 |
| Short coins with a low unit price | events | -1.29 | -2.42 | -1.39 | -2.13 / 0.11 | -2.68 |
| Short sudden-jump gains | flow | -1.58 | -2.95 | -2.06 | -2.72 / 0.04 | -2.16 |
| Fade impatient buyers: heavy taker buying that did not lift the price | flow | -1.74 | -3.26 | -2.00 | -2.27 / -1.07 | -2.69 |

- "Follow buyers in a hurry" is the exact opposite of the worst idea, sign taken from 2020-23. It was an open exception to the no-flip rule. It then missed the bar anyway (1.38 against 1.5).
- "Short coins just given an extra spot pair" missed by a hair (t 1.95). About 10 coins at a time, a slight look-ahead in its filter, and below zero without its 10 best coins. Closed unless rebuilt with clean data.
- Fed-meeting days: about 28 meetings, too few to judge. Worth watching live only.
- Common pattern: most ideas earned in 2020-21 and nothing in 2022-23, and every one except three market timers fell below zero without its 10 best coins.
- Not tested, because the source can't be reached from the research machine: developer activity. Project earnings were tested later the same day, see above.

## Closed, breeding formulas on every Binance coin

Formulas over 23 slow signals (trend, funding, volume, risk, age, market state), bred only on earlier years and judged on the next one, fees and a day's delay included.

| Bred on data before | Formulas tried | Sharpe in the years it saw | Sharpe in the next, unseen year |
|---|---:|---:|---:|
| 2022 | 8,197 | 7.10 | -0.59 |
| 2023 | 4,577 | 4.33 | -0.57 |
| 2024 | 2,744 | 3.14 | -0.50 |
| 2025 | 1,507 | 2.49 | -0.74 |
| 2026 (short run) | 337 | 2.14 | -0.45 |

Five out of five lost. The harder it searches, the better the past looks and the future does not improve. **Lesson: a big search over price history mostly memorises noise; a few simple rules with a reason behind them did better.** The back-to-back breeding batches were switched off for the same reason on 23 December, and back on the next day at Avi's request. They use free runners and stay apart from the paper teams.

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

## Weird data and strange attractors, 24 December: 8 tests, none sent on

Asked for by Avi: track things that seem unrelated, and look for synchronisation between strange attractors. Hidden years (crypto 2024-26, other markets 2017-26) stayed closed.

**Weird series.** 21 series: moon phase and distance, tides, day length, four planet cycles, and warmth and rain in New York, Chicago, San Francisco, Anchorage, Germany and Sydney (NOAA). Each was compared with up to 20 markets in five ways (level or change leading the next week, locked 10-40 and 40-130 day cycles, cross mapping), against 300 copies with the same rhythm and scrambled timing.
- In 2 of 15 checks there were more matches than in nearly all scrambled worlds, both in 2008-16: 10-40 day cycles (44 matches of 420, chance 21, New York rain at the top) and 5-day changes (41).
- Neither came back in 1999-2007 or in crypto 2020-23, where all counts were ordinary. So no trading rule was built on them.
- **Second round, 32 more series** (branch `lab-data-weird`): sunspots, magnetic storms, solar radio, earthquakes, length of the day, carbon dioxide, four air-pressure patterns, four rivers and 18 Wikipedia topics from Moon to Pizza (crypto years only, as the page counts start in 2015; two topics failed to download). Match counts were ordinary in 13 of 15 checks. The 10-40 day cycles were slightly high in both fund periods (8 of 70 and 24 of 280, chance 4 and 14).
- Follow-up on that: if such a link were real, the timing between the two cycles would be the same in 1999-2007 and 2008-16. Of 35 series, 2 passed the 5% line where chance gives 2, and none came near the level needed for one real find. Closed, no rule built.

**Attractor methods** (average of 4 settings each, fixed beforehand, code in `tools/lab/hunt/teams/weird`):

| Idea | Bench | Sharpe | t | Double fees and a day late | Halves | t beyond known rules |
|---|---|---:|---:|---:|---|---:|
| Hidden drivers (cross mapping): follow the markets that push this one | crypto | 0.09 | 0.17 | -0.57 | -0.11 / 0.36 | 0.16 |
| History's nearest days: own what did well after days that looked like today | crypto | -0.19 | -0.30 | -0.56 | -0.48 / 0.12 | -0.05 |
| Closest past patterns: bet on what followed the most similar charts | crypto | -0.57 | -0.89 | -1.75 | -0.94 / 0.04 | -0.73 |
| History's nearest days: own what did well after days that looked like today | funds | -0.37 | -1.29 | -0.91 | -0.03 / -0.76 | -2.13 |
| Locked cycles: laggards follow the markets they are in sync with | crypto | -0.88 | -1.65 | -1.01 | -1.10 / -0.61 | -1.26 |
| Locked cycles: laggards follow the markets they are in sync with | funds | -0.73 | -2.54 | -1.15 | -0.79 / -0.69 | -2.74 |
| Closest past patterns: bet on what followed the most similar charts | funds | -1.25 | -4.34 | -2.94 | -1.06 / -1.50 | -4.62 |
| Hidden drivers (cross mapping): follow the markets that push this one | funds | -1.81 | -6.26 | -3.69 | -1.51 / -2.23 | -6.52 |

- **The synchronisation is real:** 51% of fund pairs and 28% of coin pairs have locked 10-80 day cycles, where scrambled copies give 1%. A likely reason is that similar markets share the same news (not checked).
- **It did not pay:** betting that the laggard catches up lost money even before fees. Markets running ahead kept their lead more often than the others caught up.
- Before fees the other methods measured earned a little, never clearly (best t 1.3); the fund version of cross mapping was not measured without fees.

## Stock and oil contracts inside the "all-coins" team, 28 December

Since January 2026 Binance has listed about 240 contracts on shares, funds, oil and metals next to its coins. The team's rules take every contract, so these grew from 3% of its book in February to 65% in November. On 27 December they were 50%. The team and the "average coin" it is compared with (240 of 915 contracts) are no longer coins only.

What they did, on past prices with the team's own timing and costs:

| Period | Team | Coins only |
|---|---:|---:|
| Jul 2020 to Dec 2023 | Sharpe 1.36 | 1.39 |
| 2024 and 2025 | 1.28 | 1.59 |
| Jan to Nov 2026 | 0.31 | 0.71 |
| All | 1.18 | 1.36 |

- From February to 27 December 2026 the contracts that are not coins cost the team about 2.8%, and its coins made about 5.0%.
- **Not proven.** The gap has a t of 1.5, and it was looked for after seeing the live book. These years had already been used to judge the four rules.
- The four frozen rules stay as they are. A separate paper book, **coins**, runs the same code on real coins only (`swarm/trials.py`). First live day 30 December.
- What counts as a coin is a rule, not a list: over 90 days its typical weekend day has at least 0.4 of the volume of its typical weekday. Against a hand-made list of the 250 most traded contracts it let through three names marked as not coins (one of them, DIA, is a real coin) and dropped the two gold-backed tokens.

## Three ideas, 28 December: none sent on

| Idea | Bench | Sharpe | t | Double fees and a day late | Halves | t beyond known rules |
|---|---|---:|---:|---:|---|---:|
| Coins near their high of 180 or 365 days over coins far below it | crypto | 0.56 | 1.04 | 0.41 | 0.76 / 0.35 | 0.83 |
| Slowly learned votes of all 21 fund ideas | funds | -0.03 | -0.09 | -0.41 | 0.19 / -0.35 | -1.04 |
| Unusually high trading for a coin, its price move taken out | crypto | -0.37 | -0.69 | -0.57 | -0.54 / -0.13 | -1.98 |

- **The votes recipe did not carry over.** It was copied unchanged from crypto, where it nearly passed. That weakens the case that it is a general method; its crypto trial goes on. 2017-26 stayed closed.
- **Broke our own rule:** "Coins near their high" and "Growing trading volume" were already closed on 22-23 December in simpler forms. They were run again by mistake because the log was checked too late. Both failed again, and the pass mark counts them.

## Two ideas, 31 December 2026: both closed

Fixed beforehand, judged on 2020-23. 2024-26 was not opened.

- **Trade less often (four-rule team).** Leave a position alone until it is 0.25, 0.5 or 1 average position away from its target. Fees fell from 2.0% a year to 0.5-1.2%, but the team earned 1.0% a year less (t -0.7; Sharpe 1.30 against 1.37). Bigger bands did worse. Fees are not what holds this team back.
- **Old losers rebound.** Buy the coins that fell most over the past year and sell the biggest winners, leaving out the last two or three months. Sharpe -0.07, t -0.13, halves -0.55 / 0.60. The 240-day version lost, the 360-day version gained: no pattern to trust.

## Fibonacci scaling, 2 January 2027: on paper trial, not proven

Asked for by Avi. Fixed beforehand, 2020-23 only, 2024-26 not opened. Code: swarm/fib.py, test: tools/lab/hunt/teams/fib/v.py. Sharpe after fees:

| | Fibonacci numbers | Plain twin | Random numbers |
|---|---:|---:|---|
| Pullback ladder (steps 23.6 / 38.2 / 50 / 61.8%, sizes 1-2-3-5, exits 127.2 and 161.8%) | 0.36 | 0.44 | 200 sets: average 0.37, Fibonacci beats 38% |
| The four rules with Fibonacci day counts | 1.38 | 1.46 | 40 sets: average 1.47, Fibonacci beats 25% |
| Both together | 1.25 | 1.18 | difference t 0.3 |

- **The Fibonacci numbers add nothing that can be measured.** Any sensible numbers do about as well. What earns is the four rules.
- The ladder alone is weak (t 0.7) and would not have been sent in.
- It runs live as its own account ("fib") next to the plain twin ("fibplain"), first live day 3 January 2027. The gap between the two is the live test. The frozen team is unchanged (checked: identical targets).
- Look-ahead check: 0.0.
