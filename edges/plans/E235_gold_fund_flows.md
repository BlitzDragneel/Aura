# E235 Gold after big money flows in the largest gold fund (27 Dec 2026)
Tonnes held by GLD each day, from the fund's own archive (api.spdrgoldshares.com), Nov 2004 to 24 Dec 2026. Gold = GLD's New York close (Yahoo).
Flow = change in tonnes over 5 sessions, in per cent. Big = above the 90th or below the 10th percentile of its last 250 values (today left out). The day's tonnes are known that evening, so every trade is made at the NEXT close.
 IN-FOLLOW: big inflow, buy.  IN-FADE: big inflow, sell short.  OUT-FOLLOW: big outflow, sell short.  OUT-FADE: big outflow, buy.  All held 10 sessions, one position per version at a time.
Round trip 5 bp, longs pay 6.5% a year, shorts get nothing. t by week.
Periods 2006-11 / 2012-18 / 2019-26. PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 on all; t >= 2 in 2019-26; excess over gold's average day in that period t >= 2;
luck: 1000 random time shifts of the signals, any version meeting the first three < 5%; second set: the same days in silver (SLV) and gold miners (GDX), 10 bp, mean of the two, t >= 2. SLV's own holdings could not be had free as a file, so the second set shares the signal: a pass would need a fresh one before the channel.
Not repeated with other windows or holds if it fails.
