# E226 Chip shares leading NAS100, held 5 or 20 days (26 Dec 2026)
^SOX and ^NDX daily closes from 4 May 1994 (Yahoo), to 24 Dec 2026. Decided on the close, NAS100 traded at it (the CFD trades on after 16:00).
Chip surprise = 20-day log change of ^SOX minus what ^NDX's own 20-day change explains (slope and mean over the 250 days before, ending 20 days earlier).
Strong = above the 90th percentile of its last 250 values (today left out). Weak = below the 10th.
 UP5 / UP20: strong, buy NAS100, 5 / 20 sessions.  DOWN5 / DOWN20: weak, sell NAS100 short, 5 / 20 sessions. One position per version at a time.
3 bp a round trip, longs pay 6.5% a year on calendar days, shorts get nothing. t by week.
Periods 1996-2004 / 2005-14 / 2015-26. PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 on 2005-26; t >= 2 in 2015-26; excess over NAS100's own average day in that period, t >= 2 on 2005-26;
luck: 1000 random time shifts of the signals against the index, any version meeting the first three < 5%; second set: 16 foreign indices, same signal days, traded at their next close, same number of their sessions, 6 bp, mean per signal, all years, t >= 2.
^IXIC and ^GSPC move with NAS100 on the same days, so they prove nothing as a second set: they and US30 are shown for information.
Not repeated with other windows, percentiles or holds if it fails.
