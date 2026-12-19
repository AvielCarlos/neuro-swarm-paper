"""Bar length for this process. Hourly by default; the high-frequency lab sets SWARM_BAR=300
(5-minute bars) before anything imports the swarm, so every annualisation and day->bars
conversion follows the bar size."""
import os

BAR = int(os.environ.get("SWARM_BAR", "3600"))          # seconds per bar
BPD = 86400 // BAR                                       # bars per day
BPY = BPD * 365                                          # bars per year (crypto trades every day)
NEWS_LAG = 600 if BAR < 3600 else 3600                   # seconds before a headline is usable
