# E215 The turn-of-month rule (E198), unchanged, on Bitcoin (25 Dec 2026)
Same dates as NAS100: buy at the 5th last US trading day of the month, sell at the 3rd US trading day of the next. Bitcoin prices at 00:00 UTC, 3-4 hours after those
US closes. One rule. Bitstamp from Sep 2014 to Nov 2026; 14 bp round trip, 11% a year. Periods 2014-18 / 2019-22 / 2023-26.
Excess = over Bitcoin's average day in the same period times the days held.
PASS (edges/HOURLY.md): net > 0 in all three; weekly t >= 3 on all; t >= 2 in 2023-26; excess t >= 2; luck: 1000 draws with each month's window moved by a random 0-29 days
meet the first three < 5%; second set, 11 other coins averaged per month, t >= 2.
About 147 months, so only a strong effect can pass.
