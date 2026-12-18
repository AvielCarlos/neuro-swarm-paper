# Kill switch

Create a file named `KILL_SWITCH` (any content) in the repo root to flatten every
paper position and stop all simulated trading on the next run. Delete it to resume.
The swarm also creates it automatically if the swarm consensus drawdown passes the
`swarm_max_drawdown` limit in `config.json`.
