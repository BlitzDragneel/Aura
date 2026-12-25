# E225 Junk bonds against NAS100 and US30, held 5 to 10 days (25 Dec 2026)
Credit = HYG over IEI, both daily with dividends (Yahoo adjusted close), from 11 Apr 2007. Indices: ^NDX, ^DJI daily closes. Everything decided on the close and traded at it (the index CFD trades on after 16:00). To 24 Dec 2026.
C20 = 20-day log change of credit. Surprise = 5-day log change of credit minus what the index's own 5-day change explains (slope and mean over the 250 days before, ending 5 days earlier).
 WARN: index within 2% of its highest close in 100 days and C20 below 0: sell short, 10 sessions.  EASE: index lower than 20 days ago and C20 above 0: buy, 10 sessions.
 LAG+: surprise above the 90th percentile of its last 250 values: buy, 5 sessions.  LAG-: below the 10th percentile: sell short, 5 sessions.
One position per market and version at a time. 3 bp a round trip, longs pay 6.5% a year on calendar days, shorts get nothing. NAS100 and US30 trades pooled, t by week.
Periods 2008-13 / 2014-19 / 2020-26. PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 on all; t >= 2 in 2020-26; excess over the market's own average day in that period, t >= 2;
luck: 1000 random time shifts of the credit series against the indices, any version meeting the first three < 5%; second set: 16 foreign indices, NAS100's signal days, bought or sold at their next close, same number of their sessions, 6 bp, mean per signal, t >= 2.
JNK in place of HYG is shown for information.
