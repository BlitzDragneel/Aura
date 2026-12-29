# E255 Oil in the hours after a big stock-report surprise (29 Dec 2026)
From E254 and IDEAS.md: oil moves with the surprise on the report day and nothing is left by the close. Question: is any of that move still to be had five minutes after the report?
One version. Big surprise in the weekly US crude report, as in E254 (actual less forecast; its size above the 67th percentile of the 52 reports before it; Forex Factory calendar set by Ehsanrs2, third-party scrape, ends Apr 2025). Less in store than forecast = buy, more = sell short.
In at the price 5 minutes after the report (10:35 New York on Wednesdays; 11:05 on other days, when a holiday moves the report to 11:00). Out at 14:30 New York, the settlement. No stop, no target.
Prices: HistData one-minute bid bars, clock through edges/lib/histdata.py. WTI (WTIUSD) from 15 Nov 2010 to 1 Dec 2023, where the free yearly files stop; Brent (BCOUSD) after that. Entry = open of the first bar from the entry minute, exit = close of the last bar before 14:30; a day with either more than 3 minutes off is left out.
Looked at before this plan, no direction seen: the loudest minute on report days is 10:30 on Wednesdays and 11:00 on other days in most years, so clock and report times hold. HistData ticks, 23 sample months: spread 3 to 6 cents (median 5), 3 to 13 bp, no wider at 10:35 than at other times.
Costs: 5 cents plus 2 bp slippage a round trip. No overnight charge.
Periods: choosing 15 Nov 2010 to 31 Dec 2019, judged 2020 to Apr 2025. t by week.
PASS (edges/HUNTER.md): net > 0 with t >= 2 in both periods; t >= 3 over all; above 95% of 2000 draws of random days (non-report weekdays, same period, sides and clock times, same costs); Brent alone on all days > 0 with t >= 2.
Expected: about 17 trades a year, some 240 in all. If a trade swings about 1.5%, only an edge near 30 bp can reach t 3, so a FAIL means "no big edge seen".
Also shown, not judged: the move from one minute before the report to the entry (should go with the surprise); before costs; WTI alone; the opposite side.
Weakness known now: a few "actual" figures in the calendar were corrected after release. Not repeated with other entry times, exits or cut-offs if it fails.
