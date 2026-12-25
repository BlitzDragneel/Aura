# E224 NAS100 at night after a weak day (25 Dec 2026)
Source: Boyarchenko, Larsen, Whelan, "The Overnight Drift" (New York Fed staff report 917): US index futures gain around the European open, more after sell-offs. Read from memory, not re-read. E83 tested every night, close to open, and failed after costs.
Data: HistData NSXUSD minutes 2011 to 13 Nov 2026 (edges/lib/histdata.py), day returns from 15:59 to 15:59 of sessions with at least 330 of 390 minutes. Second set: SPXUSD.
Weak day: DOWN = the day's return is below 0. BIG = it is below minus the mean absolute daily return of the 20 sessions before.
Bought at the first price from 18:05 (EVE; Sunday after a Friday) or from 01:30 on the next weekday (EUR), at most 30 minutes late, sold at the first price from 03:30, at most 30 minutes late. New York time. No night financing is due between 18:05 and 03:30.
Four versions: EVE-DOWN, EVE-BIG, EUR-DOWN, EUR-BIG. Costs 3 bp a round trip. Periods 2011-15 / 2016-20 / 2021-26.
PASS (edges/HOURLY.md): net > 0 in all three; weekly t >= 3 on all; t >= 2 in 2021-26; excess over the same hours after all other days of that period, t >= 2; luck: 1000 random draws of as many nights in each period, any version meeting the first three < 5%; SPXUSD t >= 2.
