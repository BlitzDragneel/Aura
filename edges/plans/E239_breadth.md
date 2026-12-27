# E239 Is the whole market rising or only a few giants? NAS100 and US30, 10 sessions (27 Dec 2026)
Gap = 20-session log change of the equal-weight S&P fund (RSP) less that of SPY, dividends included (Yahoo). Broad = above the 90th percentile of its last 250 values, narrow = below the 10th (today left out).
Four versions, NAS100 and US30 pooled, entered at that close, held 10 sessions, one position per market and version at a time: BROAD-BUY, BROAD-SHORT, NARROW-BUY, NARROW-SHORT.
3 bp, longs pay 6.5% a year, shorts get nothing. t by week.
Periods 2004-11 / 2012-18 / 2019-26. PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 on all; t >= 2 in 2019-26; excess over each market's own average day in that period, t >= 2;
luck: 1000 random time shifts of the signals, any version meeting the first three < 5%; second set: the same rule with small caps (^RUT less ^GSPC) as the gap, trades from 1993, t >= 2 on all years AND net > 0 on 1993-2003, which the first set never saw.
Not repeated with other windows or holds if it fails.
