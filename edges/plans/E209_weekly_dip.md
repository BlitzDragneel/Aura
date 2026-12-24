# E209 The dip idea on weekly closes, NAS100 and US30 (24 Dec 2026)
Weekly closes (last close of each calendar week) of ^NDX (from 1985) and ^DJI (from 1992). In all rules the close must be above its 40-week average. Buy at the weekly close.
 A two lower weekly closes in a row, hold 1 week       B the same, out at the first higher weekly close, at most 4 weeks
 C three lower in a row, hold 1 week                   D the same, out at the first higher weekly close, at most 4 weeks     E three lower, hold 4 weeks
3 bp a round trip, 6.5% a year on calendar days. The two markets form one book: each week's average net return (flat = 0), so overlapping holds are not counted twice.
Newey-West t (4 lags) on all weeks. Excess = above the market's average week while over the 40-week average, same period.
Periods to 2004 / 2005-15 / 2016-26. PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 since 2005; t >= 2 in 2016-26; excess t >= 2 since 2005; luck: 1000 common random
shifts of both signals, ANY of the five meets the first three < 5%; second set, 18 other indices as one book since 2005, t >= 2.
Overlap with the live rule D3 is reported: a pass that is only D3 again adds nothing.
