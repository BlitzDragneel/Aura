# E218 A close out of an unusually quiet day, followed, on all five markets (25 Dec 2026)
Quiet day: the smallest high-low range of the last 7 days (range > 0). Signal: the first close outside that day's high or low within the next 3 days.
Follow it at that close, up or down, for 1 day or 5 days: four versions (L1, L5, S1, S5). One position per market and side. No stop.
NAS100, US30, gold, silver from 2005; Bitcoin (Bitstamp days, UTC) from 2012. Results in each market's own 60-day sigma units, pooled, weekly t.
Costs and nights as in E208: 3 / 3 / 4 / 10 / 14 bp round trip; longs pay 6.5% a year (Bitcoin 11%), shorts receive nothing.
Periods 2005-11 / 2012-18 / 2019-26. Excess = over the market's own drift for the same days and side.
PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 on all; t >= 2 in 2019-26; excess t >= 2; luck: 300 random shifts, ANY version meeting the first three < 5%;
second set, 18 other indices at 6 bp, t >= 2. A version that passes on one market only is not a pass.
Known before: 20-day breakouts failed on metals and indices (E203, E216); indices tend to turn, not follow. E185 is a different rule (1-hour, volume).
