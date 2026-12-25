# E222 The published 5-minute opening range day trade on NAS100 (25 Dec 2026)
Source: Zarattini, Aziz, "Can Day Trading Really Be Profitable?" (2023), shown on QQQ and TQQQ, 2016 to early 2023. Rules from summaries and memory; the full paper was not read. One public replication on five indices says "net zero", seen before this test.
Data: HistData NSXUSD one-minute bid bars through edges/lib/histdata.py, sessions with at least 330 of 390 minutes. Second set: SPXUSD, same rules.
Rule: if 9:30-9:35 closes above its open, buy at 9:35's open; if below, sell short; equal, no trade. One trade a day, closed at the latest at 15:59's close.
 CLASSIC: stop at the other end of the 5-minute range (its low for a long), target 10 times the distance from entry to stop.  ATR: stop 5% of the mean true range of the last 14 sessions from entry, no target.
In a minute that touches both, the stop counts. A stop is filled at its price, or at the minute's open if that is worse.
Size as published: 1% of the account at risk, at most 4 times the account. Results are account returns at that size; the same trades at size 1 are shown too.
Costs: 3 bp of position per round trip; 1.5 bp shown. Periods 2011-15 / 2016-20 / 2021-26. Shown apart: 2016 to Feb 2023 (the paper's years) and all other years.
PASS (edges/HOURLY.md): net > 0 in all three; weekly t >= 3 on all; t >= 2 in 2021-26; excess over drift (side x size x minutes held x the period's mean minute return) t >= 2; luck: 1000 runs with each day's direction drawn at random by sign of the gross result, either version meeting the first three < 5%; SPXUSD t >= 2 on all.
