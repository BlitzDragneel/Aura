# E247 The price of crash insurance (SKEW), NAS100 and US30, 20 sessions (27 Dec 2026)
^SKEW (Cboe, from Yahoo, 1990 on) rises when far-down S&P options cost more than usual against near ones.
High = above the 90th percentile of its last 250 values, low = below the 10th (today left out). It is published after the close, so every trade is made at the NEXT close.
 HIGH-BUY, HIGH-SHORT, LOW-BUY, LOW-SHORT: NAS100 and US30 pooled, held 20 sessions, one position per market and version at a time.
3 bp, longs pay 6.5% a year, shorts get nothing. t by week.
Periods from 1992 to 2004 / 2005-14 / 2015-26. PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 on 2005-26; t >= 2 in 2015-26; excess over each market's average day in that period, t >= 2 on 2005-26;
luck: 1000 random time shifts of the signals, any version meeting the first three < 5%; second set: 16 foreign indices, same trade days, their next close, 6 bp, mean per signal, t >= 2.
Not repeated with other windows or holds if it fails.
