# E232 Many weak signs together, NAS100 and US30, 5 sessions (27 Dec 2026)
Signs at each New York close, all from daily closes: the index's own last 1, 5 and 20 days (each divided by its 60-day deviation), distance from its 200-day average and from its 250-day high, place of the close in the day's range,
three lower closes in a row above the 200-day average, VIX against its last 250 days, VIX against its last 10, 20-day change of the 10-year yield, 20-day change of the dollar (the day before's close), the chip surprise of E226, the credit surprise of E225 (from 2007), days near month end (last 5, first 2).
A sign with no history yet counts as zero. Each is scaled on the training years and cut at 3 deviations.
Model: ridge regression on the next 5 sessions' return divided by its deviation, both markets together, penalty equal to the number of rows (halves every weight). Refitted each New Year on all earlier years, last 5 sessions left out. Trades 2001 to 23 Dec 2026.
 BOTH: buy when the forecast is above zero and above the 80th percentile of the training forecasts; sell short when below zero and below the 20th.  LONG: the buys only. Held 5 sessions, one position per market.
3 bp a round trip, longs pay 6.5% a year. t by week. Periods 2001-08 / 2009-17 / 2018-26.
PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 on 2005-26; t >= 2 in 2018-26; excess over each market's own average days in that period, t >= 2 on 2005-26;
luck: 1000 worlds with the prices that follow moved in time against the signs and the model refitted, either version meeting the first three < 5%; second set: the same recipe fitted on 16 foreign indices together, own prices, US signs from the evening before, no credit or month-end change, 6 bp, averaged by entry day, t >= 2 on 2005-26.
The signs were chosen after seeing earlier tests on these years, so a pass goes to paper only. No other model, signs or cuts if it fails.
