# E205 NAS100 around scheduled Fed decisions and first Fridays (24 Dec 2026)
Dates: federalreserve.gov, scheduled meetings 1994-2026, decision day = the last day. Conference calls, unscheduled, cancelled and vote-only entries are left out
(nobody could plan for them). ^NDX daily closes. Known in advance, so entries at a close are possible.
 F1 buy the close before decision day, sell decision day's close     F2 buy two closes before, sell the close before
 F3 buy decision day's close, sell the next close                     J1 buy Thursday's close before the first Friday of the month, sell Friday's close
J1 stands in for the US jobs report, which is usually but not always that day; the official calendar (bls.gov) refuses automated visits, so CPI is NOT tested.
Net of 3 bp and 6.5% a year. Periods 1994-2004 / 2005-15 / 2016-26. Excess = over NAS100's average day in the same period.
PASS (edges/HOURLY.md): net > 0 in all three; weekly t >= 3 on all; t >= 2 in 2016-26; excess t >= 2; luck: 1000 random shifts of the day flags, ANY of the four
meets the first three < 5%; second set S&P 500 + Russell 2000 + US30 pooled per day t >= 2 (same days, so only weak support; a pass still needs Astra).
Known before: Lucca and Moench (published 2011-15) found US stocks rose about 0.5% in the 24 hours before Fed decisions, 1994-2011. So the years after 2011 decide.
Note (24 Dec): first run matched no Fed days (time-zone bug) and missed 6 meetings that cross a month end; both fixed, J1 had been seen, rules unchanged.
