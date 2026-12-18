# Backtest honesty check

Evolved on 2880 hourly bars, chose champions on the next 504, then scored on the final 1440 bars (60 days) that evolution and selection never saw. Costs: 0.2% per side plus financing on leverage and shorts.

| Strategy | Return | Sharpe | Max drawdown |
|---|---:|---:|---:|
| Swarm consensus (top 5) | -18.6% | -4.58 | 19.6% |
| Champion genome | -19.5% | -5.31 | 20.6% |
| Buy & hold, equal weight | -44.7% | -4.95 | 50.1% |
| Buy & hold, BTC | -45.9% | -5.39 | 51.3% |
|   agent 1 of 5 | -19.5% | -5.31 | 20.6% |
|   agent 2 of 5 | -19.9% | -4.46 | 21.3% |
|   agent 3 of 5 | -19.4% | -7.25 | 20.3% |
|   agent 4 of 5 | -19.7% | -4.93 | 20.6% |
|   agent 5 of 5 | -19.7% | -5.04 | 20.3% |

Test window: 2026-10-19 to 2026-12-18 UTC.
One window is one sample: treat this as a smoke test, the live month is the real score.
