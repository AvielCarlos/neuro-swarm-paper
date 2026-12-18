# Past-year walk-forward replay

Each month was traded by a swarm evolved only on data before that month (4 regime specialists + 1 crossbred island, validation-picked top 5, 0.2% costs). Nothing from a later month leaked in. This is the closest thing to a year of live paper trading.

| Strategy | 12-month return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| **Swarm (walk-forward)** | -24.9% | -1.21 | 35.3% |
| Buy & hold, all 20 coins | -45.8% | -0.73 | 59.5% |
| Buy & hold, BTC | -47.6% | -1.16 | 57.8% |

## Month by month

| Month | Swarm | Buy & hold | Genomes passing gate |
|---|---:|---:|---:|
| Dec 2025 | -2.4% | +3.1% | 37 |
| Jan 2026 | +6.9% | -23.1% | 22 |
| Feb 2026 | +0.0% | -1.0% | 36 |
| Mar 2026 | -1.0% | +1.7% | 73 |
| Apr 2026 | -2.8% | +1.0% | 37 |
| May 2026 | -7.9% | -17.1% | 80 |
| Jun 2026 | -1.2% | +1.2% | 105 |
| Jul 2026 | -2.0% | +6.8% | 50 |
| Aug 2026 | -7.6% | +29.1% | 47 |
| Sep 2026 | -5.9% | -1.3% | 1 |
| Oct 2026 | +6.1% | -27.5% | 40 |
| Nov 2026 | -9.0% | -18.9% | 37 |

Swarm beat buy-and-hold in 5 of 12 months.

## Forward cross-test (row = month the team was born, column = month traded)

Shows whether an evolved team keeps working in later months or decays.

| Born \ Traded | Dec | Jan | Feb | Mar | Apr | May | Jun | Jul | Aug | Sep | Oct | Nov |
|---|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|---:|
| Dec | -2% | +3% | -1% | -0% | -2% | +2% | -1% | -2% | -5% | -1% | +6% | +5% |
| Jan |  | +7% | -1% | -2% | -6% | +1% | -2% | -4% | -12% | -3% | +5% | +2% |
| Feb |  |  | +0% | -1% | -2% | +6% | +0% | -3% | -10% | -1% | +9% | +7% |
| Mar |  |  |  | -1% | -2% | +5% | -1% | -2% | -9% | -1% | +8% | +7% |
| Apr |  |  |  |  | -3% | +4% | +0% | -3% | -11% | +0% | +6% | +3% |
| May |  |  |  |  |  | -8% | +3% | +4% | +3% | -9% | -8% | -5% |
| Jun |  |  |  |  |  |  | -1% | -2% | -9% | -1% | +8% | +7% |
| Jul |  |  |  |  |  |  |  | -2% | -9% | -1% | -3% | +5% |
| Aug |  |  |  |  |  |  |  |  | -8% | -5% | -6% | +4% |
| Sep |  |  |  |  |  |  |  |  |  | -6% | -7% | -4% |
| Oct |  |  |  |  |  |  |  |  |  |  | +6% | +7% |
| Nov |  |  |  |  |  |  |  |  |  |  |  | -9% |
