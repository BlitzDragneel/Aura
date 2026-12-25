# E223 NAS100 in the hours after a scheduled Fed decision (25 Dec 2026)
Dates: `edges/data/fomc_dates.csv` (federalreserve.gov), 2011 to 13 Nov 2026. Release times, New York: 12:30 on 2011-04-27, 06-22, 11-02, 2012-01-25, 04-25, 06-20, 09-13, 12-12; 14:15 on the other dates to Jan 2013; 14:00 since. Known from the Fed's practice and compared with the loudest minute in the prices before this plan; only the size of minute ranges was looked at, no direction and no return.
Data: HistData NSXUSD minutes (edges/lib/histdata.py), sessions with at least 330 of 390 minutes. Second set: SPXUSD.
Reaction = last closed minute's price 30 (or 60) minutes after the release against the last price before it. Trade at the next minute's open, closed at 15:59's close.
 F30: with the 30-minute reaction. R30: against it. F60: with the 60-minute reaction (after most of the press conference). R60: against it.
Costs 5 bp per trade (spreads widen on these afternoons). Periods 2011-15 / 2016-20 / 2021-26.
PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 on all; t >= 2 in 2021-26; excess over the same trade at the same clock time on all other sessions of that period, t >= 2; luck: 1000 runs with random directions, any version meeting the first three < 5%; SPXUSD t >= 2.
Known before: E102's 4-hour follow on 26 meetings failed (+14 bp, t 1.5); E205 daily, failed.
