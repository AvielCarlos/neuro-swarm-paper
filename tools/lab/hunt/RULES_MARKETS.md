# Extra rules for teams on markets outside crypto (paper research only)

RULES.md holds here too (reasons first, few settings, no sign flips, nothing after day t). Differences:
- Bench: `import hm as h` (read hm.py first). You see up to 30 Dec 2016 only; scoring runs 2005 to 2016. **Never open msealed/, prep/, the repo's data/ or state/ folders, the branch lab-data-markets, /tmp, or /mnt/project-files. Never look up how a market or fund did after 2016 to choose or tune an idea.** The judge scores 2017 to 2026 once.
  You know roughly what happened after 2016. Do not use it: rest every idea on evidence published before 2017, or on a reason that needs no recent example, and say in your report where hindsight could have crept in.
- `h.score(name, settings, team)`: at most 5 calls per team. Every call raises the pass mark for all teams.
- Send in only if, on 2005-16: t >= 2 (>= 1.6 if it starts after 2010), late_double_fees > 0.3, leftover_t >= 1.5, both halves positive. None is a fine result.
- Tools: h.xs (long best, short worst), h.hold (staggered books), h.scale (size to 8% swings, gross at most 3), h.MONTHEND, h.pnl. Costs are 0.05% or 0.10% a side plus 0.5% a year on shorts.
- Closed: "Trend on 23 stock, bond, gold and currency funds" (12-month trend). Plain stocks, bonds, gold and 12-month trend are taken out by leftover().
- Ideas in ideas/<team>_<short>.py as in RULES.md, with an extra line `BENCH = "markets"`. Under 60 s, max 3 GB, one process at a time.
- Universe must be a rule or a fixed asset-class list, never funds picked for their results. h.age tells how old a fund is. The fund list was drawn up in 2026: closed funds are missing, so be wary of long-only ideas on small themes. Leveraged and inverse funds (UVXY SVXY SH PSQ TBT TBF) and active ones (BTAL DBMF KMLM CTA WTMF MNA HDGE) should not enter general rankings.

## Tables: h.table(name) gives (T, columns), h.columns(name) the column names. Already lagged to their publication.
- rates: 3-month rates of 16 currencies plus USD (2 months late). longrates: 10-year yields of 6 countries (same). macro: US yields, credit spreads, money, jobs, conditions indexes. NFCI, STLFSI and economic series are today's revised versions, so treat them with care.
- index: VIX family, SKEW, MOVE, oil and gold volatility, stock indexes. Closes only, same day. futures: front-month closes as Yahoo strings them together, with jumps at each roll. For signals only, not returns; do not read roll yield from the jumps without checking.
- fxspot: currency quotes. The tradable versions are the funds named FX_AUD and so on (spot move plus that country's 3-month rate).
- cot (T, contracts, 4): speculators', commercials' and small traders' net position over open interest, and open interest; weekly, usable from the next Monday.
- vixfutures (T, 4 contracts, [settle, days left]): from 2013 only.

## Data notes (checked by the judge)
- FX_ prices are taken around midnight London time at the start of their date, so they run most of a day behind the US close. A signal from day t still trades after it, but do not compare same-day moves of FX_ and US funds (lead-lag results would be false). FXE, FXY, FXB, FXA, FXC, FXF and CEW trade at the US close; FXE and FX_EUR are the same bet, so use one family only.
- Early funds had stale prices (EWK, EWO, KSA, QAT, CPER, BKLN, FLOT often do not change for a day). SHY, SHV, BIL, FLOT, VCSH hardly move: h.xs gives calm funds very big weights, so leave cash-like funds out of rankings or rank within a class.
- Funds from 2006-08 on dominate many classes. h.score starts when your weights start.
- vixfutures and VIX funds are too short in 2005-16 for much proof. index: ^VIX3M from about 2006, ^VIX6M 2008, ^VIX9D 2011, ^VVIX 2007.
- plain() has Sharpe 0.41 stocks, 0.55 bonds, 0.44 gold, 0.29 plain trend over 2005-16.
