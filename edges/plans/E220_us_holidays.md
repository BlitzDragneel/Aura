# E220 Trading days next to a market holiday, NAS100 and US30 (25 Dec 2026)
Holiday: a weekday without prices in ^NDX and ^DJI, taken as scheduled; unscheduled closures are left out (11-14 Sep 2001, 11 Jun 2004, 2 Jan 2007, 29-30 Oct 2012, 5 Dec 2018, 9 Jan 2025). Counts are checked against the official calendar (about 9-10 a year).
 PRE: bought at the close two sessions before the holiday, sold at the close of the last session before it.  POST: bought at that last close, sold at the close of the first session after.  BOTH: PRE and POST held through.
Mean of the two markets per holiday, so one holiday is one trade. 3 bp round trip, 6.5% a year on calendar days. From 1993. Periods to 2004 / 2005-15 / 2016-26. Excess = over the same markets' average day in that period.
PASS (edges/HOURLY.md): net > 0 in all three; weekly t >= 3 since 2005; t >= 2 in 2016-26; excess t >= 2 since 2005; luck: 1000 random shifts of the dates, ANY version meeting the first three < 5%;
second set: foreign indices around their OWN holidays since 2005 (weekday gaps in their prices, US-holiday dates left out), one mean per date, 6 bp, t >= 2.
Known before: a rise before holidays is a published effect from before 1990, reported weaker since. Turn of the month (E197/E198) overlaps New Year.
