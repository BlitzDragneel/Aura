# E208 Failed breakdowns and failed breakouts on daily closes, all five markets (24 Dec 2026)
Break: a close under the lowest close of the previous 20 days (that low = the level). Failure: within the next 3 days a close back above the level. Trade at that close.
 L5 buy, hold 5 trading days   L10 buy, hold 10   S5 the mirror (failed new high) short, 5 days   S10 the mirror, 10 days
One position per market. ^NDX, ^DJI, GC=F, SI=F, Bitstamp BTC (from Sep 2014). Trades from 2005. Closes only.
Round trip: NAS100, US30 3 bp, gold 4, silver 10, BTC 14; longs pay 6.5% a year (BTC 11%), shorts receive nothing.
Judged pooled over the five, each trade's net divided by that market's 60-day daily deviation known at entry, so BTC and silver do not drown the rest.
Single markets are description only: a good one among 20 cells is NOT a pass.
Periods 2005-11 / 2012-18 / 2019-26. PASS (edges/HOURLY.md): pooled > 0 in all three; weekly t >= 3 on all; t >= 2 in 2019-26; excess over each market's own drift t >= 2;
luck: 300 draws, each market's signals shifted at random, ANY of the four meets the first three < 5%; second set (18 other indices, 11 other coins) t >= 2.
Known before: the 15-minute version (sweep and reclaim) lost, t -6.2.
