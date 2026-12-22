# Time machine, first run (before the always-long loophole was closed)

**Read this first:** most agents here were permanently long and ignored their signals. With signals scrambled the same agents earned the same (+10.3% a year with real signals, +9.5% with scrambled). All of the top-5 team's profit came from 2 of 20 quarters; without them it lost 50%. The "evolved vs random" line below only shows that random agents overtrade.

20 separate 90-day tests, Jan 2022 to now. Each swarm evolved only on data from before its test, then traded the next quarter unseen, after costs. No knowledge from later years was carried back. It still flatters a little: the coins are today's survivors, and people chose the signals after seeing these years.

| Strategy | Total return | Sharpe | Max drawdown | t-stat | Quarters positive |
|---|---:|---:|---:|---:|---:|
| **Evolved swarm (top 5 by practice score)** | +124.2% | 0.64 | 43.1% | 1.4 | 8 of 20 |
| **Learner (weights from live results only)** | -4.2% | 0.10 | 49.7% | 0.2 | 7 of 20 |
| Same bench, equal votes (no learning) | -22.2% | -0.16 | 44.2% | -0.3 | 7 of 20 |
| Evolved neural, all 20 averaged | +40.3% | 0.37 | 65.8% | 0.8 | 8 of 20 |
| Evolved formula, all 20 averaged | +8.0% | 0.19 | 39.4% | 0.4 | 6 of 20 |
| Evolved style, all 20 averaged | +41.6% | 0.40 | 34.1% | 0.9 | 7 of 20 |
| Random genomes (never evolved) | -97.7% | -11.39 | 97.7% | -25.3 | 0 of 20 |
| Hold all coins equally | -70.6% | -0.01 | 85.7% | -0.0 | 9 of 20 |
| Hold BTC | +10.3% | 0.29 | 66.2% | 0.6 | 9 of 20 |

A t-stat of 2 or more is the usual bar for "probably not luck".

## By kind of market

Average quarter return. Up = coins gained over 15% that quarter, down = lost over 15%.

| Strategy | up (6) | flat (5) | down (9) |
|---|---:|---:|---:|
| **Evolved swarm (top 5 by practice score)** | +45.0% | -8.1% | -6.4% |
| **Learner (weights from live results only)** | +18.8% | -6.8% | -6.0% |
| Same bench, equal votes (no learning) | +11.8% | -5.0% | -6.6% |
| Evolved neural, all 20 averaged | +5.0% | -1.3% | +5.5% |
| Evolved formula, all 20 averaged | +25.6% | -4.9% | -9.5% |
| Evolved style, all 20 averaged | +30.8% | -8.0% | -5.7% |
| Random genomes (never evolved) | -17.0% | -17.7% | -17.1% |
| Hold all coins equally | +57.7% | -3.6% | -32.7% |
| Hold BTC | +45.5% | +3.0% | -19.8% |

## What predicts what

Rank correlation inside each test, averaged over tests: 0 = useless, 1 = perfect. The t-stat is across tests.

| Predictor | Correlation | t-stat | Tests |
|---|---:|---:|---:|
| Practice score -> unseen quarter, all genomes | +0.02 | 0.2 | 20 |
| Practice score -> unseen quarter, neural | +0.05 | 0.4 | 20 |
| Practice score -> unseen quarter, formula | -0.01 | -0.1 | 20 |
| Practice score -> unseen quarter, style | -0.00 | -0.0 | 20 |
| First 30 live days -> next 60 days | +0.06 | 0.6 | 20 |
| First 45 live days -> next 45 days | +0.11 | 1.2 | 20 |
| First 90 live days -> next 90 days | -0.03 | -0.3 | 19 |

**Evolved vs random genomes:** +86.6% a year, t-stat 6.6 across 20 tests. This is the plainest test of whether evolution learned anything.

## Quarter by quarter

| Start | Evolved swarm (top 5 by practice score) | Learner (weights from live results only) | Same bench, equal votes (no learning) | Evolved neural, all 20 averaged | Evolved formula, all 20 averaged | Evolved style, all 20 averaged | Random genomes (never evolved) | Hold all coins equally | Hold BTC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 17 Jan 2022 | -17% | -13% | -11% | -14% | -9% | -9% | -16% | -17% | -5% |
| 17 Apr 2022 | -13% | +24% | +10% | +74% | -7% | +3% | -15% | -40% | -46% |
| 16 Jul 2022 | -17% | -8% | -7% | +2% | -9% | -13% | -18% | +0% | -9% |
| 14 Oct 2022 | +2% | -6% | -3% | +2% | -6% | -7% | -18% | -7% | -3% |
| 12 Jan 2023 | +25% | +7% | +10% | +38% | +5% | +20% | -17% | +40% | +58% |
| 12 Apr 2023 | -14% | +4% | +4% | +31% | -10% | -12% | -18% | -21% | +2% |
| 11 Jul 2023 | -0% | -9% | -7% | -6% | -6% | -7% | -18% | -18% | -10% |
| 09 Oct 2023 | +152% | +69% | +25% | -16% | +91% | +136% | -18% | +96% | +60% |
| 07 Jan 2024 | +7% | +8% | +10% | -1% | +8% | +7% | -16% | +57% | +56% |
| 06 Apr 2024 | +4% | -9% | -11% | -16% | -14% | +4% | -17% | -42% | -17% |
| 05 Jul 2024 | -6% | -4% | -1% | +14% | -4% | -10% | -17% | +1% | +8% |
| 03 Oct 2024 | -1% | +10% | +10% | +0% | +15% | -2% | -17% | +81% | +55% |
| 01 Jan 2025 | -9% | -14% | -11% | -3% | -7% | -11% | -17% | -42% | -9% |
| 01 Apr 2025 | -21% | -13% | -11% | -21% | -5% | -7% | -17% | +1% | +27% |
| 30 Jun 2025 | +11% | -2% | -4% | -9% | +9% | +5% | -18% | +17% | +3% |
| 28 Sep 2025 | -2% | -12% | -11% | -13% | -13% | -1% | -18% | -38% | -21% |
| 27 Dec 2025 | -5% | -8% | -5% | -1% | -9% | -6% | -19% | -31% | -25% |
| 27 Mar 2026 | +1% | -4% | -3% | -3% | -1% | -3% | -19% | -13% | -9% |
| 25 Jun 2026 | +77% | +22% | +18% | +17% | +26% | +19% | -16% | +54% | +41% |
| 23 Sep 2026 | -2% | -17% | -17% | -4% | -10% | -12% | -16% | -47% | -47% |
