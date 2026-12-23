# Time machine: honest forward tests across five years

20 separate 90-day tests, Jan 2022 to now. Each swarm evolved only on data from before its test, then traded the next quarter unseen, after costs. No knowledge from later years was carried back. It still flatters a little: the coins are today's survivors, and people chose the signals after seeing these years.

| Strategy | Total return | Sharpe | Max drawdown | t-stat | Quarters positive |
|---|---:|---:|---:|---:|---:|
| **Evolved swarm (top 5 by practice score)** | -19.8% | -0.07 | 38.9% | -0.2 | 9 of 20 |
| **Learner (weights from live results only)** | +1.4% | 0.15 | 36.5% | 0.3 | 7 of 20 |
| Same bench, equal votes (no learning) | -14.0% | -0.06 | 37.3% | -0.1 | 5 of 20 |
| Evolved neural, all 20 averaged | +258.4% | 0.88 | 33.1% | 2.0 | 11 of 20 |
| Evolved formula, all 20 averaged | -0.3% | 0.11 | 43.5% | 0.2 | 7 of 20 |
| Evolved style, all 20 averaged | -61.3% | -0.92 | 65.3% | -2.0 | 2 of 20 |
| Same agents, scrambled signals (control) | +46.7% | 0.51 | 28.8% | 1.1 | 7 of 20 |
| Random genomes (never evolved) | -97.7% | -11.39 | 97.7% | -25.3 | 0 of 20 |
| Hold all coins equally | -70.6% | -0.01 | 85.7% | -0.0 | 9 of 20 |
| Hold BTC | +10.3% | 0.29 | 66.2% | 0.6 | 9 of 20 |

A t-stat of 2 or more is the usual bar for "probably not luck".

## By kind of market

Average quarter return. Up = coins gained over 15% that quarter, down = lost over 15%.

| Strategy | up (6) | flat (5) | down (9) |
|---|---:|---:|---:|
| **Evolved swarm (top 5 by practice score)** | +4.8% | -9.9% | +0.7% |
| **Learner (weights from live results only)** | +16.8% | -8.0% | -3.4% |
| Same bench, equal votes (no learning) | +8.9% | -5.4% | -2.9% |
| Evolved neural, all 20 averaged | +31.3% | +2.0% | -0.6% |
| Evolved formula, all 20 averaged | +16.6% | -5.1% | -5.7% |
| Evolved style, all 20 averaged | -3.8% | -8.1% | -2.7% |
| Same agents, scrambled signals (control) | +13.9% | -2.2% | -1.8% |
| Random genomes (never evolved) | -17.0% | -17.7% | -17.1% |
| Hold all coins equally | +57.7% | -3.6% | -32.7% |
| Hold BTC | +45.5% | +3.0% | -19.8% |

## What predicts what

Rank correlation inside each test, averaged over tests: 0 = useless, 1 = perfect. The t-stat is across tests.

| Predictor | Correlation | t-stat | Tests |
|---|---:|---:|---:|
| Practice score -> unseen quarter, all genomes | -0.09 | -1.9 | 20 |
| Practice score -> unseen quarter, neural | +0.09 | 1.2 | 20 |
| Practice score -> unseen quarter, formula | +0.07 | 1.3 | 20 |
| Practice score -> unseen quarter, style | -0.05 | -0.9 | 20 |
| First 30 live days -> next 60 days | +0.06 | 0.6 | 20 |
| First 45 live days -> next 45 days | +0.17 | 1.6 | 20 |
| First 90 live days -> next 90 days | -0.08 | -0.8 | 18 |

**What reading the market added:** -3.6% a year over the same agents with scrambled signals, t-stat -2.7 across 20 tests. This is the plainest test of whether evolution learned anything.

## Quarter by quarter

| Start | Evolved swarm (top 5 by practice score) | Learner (weights from live results only) | Same bench, equal votes (no learning) | Evolved neural, all 20 averaged | Evolved formula, all 20 averaged | Evolved style, all 20 averaged | Same agents, scrambled signals (control) | Random genomes (never evolved) | Hold all coins equally | Hold BTC |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| 17 Jan 2022 | -7% | -8% | -8% | -11% | -3% | -4% | -4% | -16% | -17% | -5% |
| 17 Apr 2022 | +1% | -3% | -4% | -13% | +2% | -0% | -4% | -15% | -40% | -46% |
| 16 Jul 2022 | -8% | -10% | -10% | -2% | -10% | -12% | -5% | -18% | +0% | -9% |
| 14 Oct 2022 | -9% | -11% | -9% | -4% | -6% | -8% | -5% | -18% | -7% | -3% |
| 12 Jan 2023 | -6% | +2% | +5% | +28% | +10% | -5% | +10% | -17% | +40% | +58% |
| 12 Apr 2023 | +0% | +7% | +8% | +31% | -8% | -0% | +9% | -18% | -21% | +2% |
| 11 Jul 2023 | -4% | -6% | -3% | -2% | +3% | -9% | -3% | -18% | -18% | -10% |
| 09 Oct 2023 | +19% | +89% | +58% | +138% | +68% | +18% | +66% | -18% | +96% | +60% |
| 07 Jan 2024 | +15% | -0% | -8% | -11% | -4% | -8% | -8% | -16% | +57% | +56% |
| 06 Apr 2024 | +3% | -5% | -4% | -9% | -14% | -0% | -4% | -17% | -42% | -17% |
| 05 Jul 2024 | -13% | -8% | -4% | +4% | +4% | -11% | +1% | -17% | +1% | +8% |
| 03 Oct 2024 | +15% | +3% | -4% | +1% | -3% | -14% | -5% | -17% | +81% | +55% |
| 01 Jan 2025 | +6% | -3% | -0% | +3% | -7% | -9% | -3% | -17% | -42% | -9% |
| 01 Apr 2025 | -9% | -6% | -4% | +6% | -10% | -8% | -3% | -17% | +1% | +27% |
| 30 Jun 2025 | -12% | +2% | +1% | +18% | +13% | -12% | +9% | -18% | +17% | +3% |
| 28 Sep 2025 | +2% | -4% | -2% | -5% | -7% | +2% | -2% | -18% | -38% | -21% |
| 27 Dec 2025 | -3% | +0% | -1% | +3% | -10% | -2% | -1% | -19% | -31% | -25% |
| 27 Mar 2026 | -10% | -4% | -1% | +5% | -2% | -2% | +1% | -19% | -13% | -9% |
| 25 Jun 2026 | -2% | +4% | +2% | +14% | +15% | -2% | +11% | -16% | +54% | +41% |
| 23 Sep 2026 | +9% | -9% | -11% | -2% | -7% | -1% | -4% | -16% | -47% | -47% |
