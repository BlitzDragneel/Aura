# E206 NAS100 in monthly options-expiry week and the week after (24 Dec 2026)
Expiry week = the calendar week holding the third Friday (known years ahead). ^NDX daily closes 1985-2026.
 O1 buy the last close before expiry week, sell its last close   O2 the same, but sell the Thursday close (or the last one before Friday)
 O3 SHORT from expiry week's last close to the next week's last close
Net of 3 bp, longs 6.5% a year on calendar days. Periods to 2004 / 2005-15 / 2016-26. Excess = over NAS100's average return for as many trading days, same period.
PASS (edges/HOURLY.md): net > 0 in all three; weekly t >= 3 on all; t >= 2 in 2016-26; excess t >= 2; luck: expiry week drawn at random among each month's weeks,
1000 draws, ANY of the three meets the first three < 5%; second set S&P 500 + Russell 2000 + US30 averaged t >= 2 (same weeks, weak support only).
Known before: papers from about 2010 report strong expiry weeks in large US stocks with heavy options trading, so 2016-26 decides.
