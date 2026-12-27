# E244 Bitcoin against what its holders paid, MVRV (27 Dec 2026)
MVRV = market value over the value of all coins at the price each last moved (Coin Metrics, free, daily, to 26 Dec 2026). Below 1 the average holder is losing; often published as the best time to buy.
Known a day late: day d's value, trade at the close of d + 1. Bitcoin from 2012.
 CHEAP-20 and CHEAP-60: MVRV below 1, buy, hold 20 / 60 days.  DEAR-20 and DEAR-60: MVRV above the 90th percentile of its last 1000 values (today left out), sell short, hold 20 / 60 days. While the state lasts a new trade starts when the last one ends.
10 bp round trip, longs pay 11% a year, shorts get nothing.
Trades inside one long spell are not separate evidence, so t is taken over SPELLS (trades that start less than 180 days after the one before belong to one spell; the spell's mean trade is one value), beside the weekly t.
Periods 2012-16 / 2017-21 / 2022-26. PASS (edges/HOURLY.md): net > 0 in all three; weekly t >= 3 on all; weekly t >= 2 in 2022-26; spell t >= 2 with at least 5 spells; excess over Bitcoin's average day in that period t >= 2;
luck: 1000 random time shifts of the states, any version meeting the first three < 5%; second set: ether (from 2017) and Litecoin (from 2014) with their own MVRV, 20 bp, pooled, t >= 2.
Not repeated with other levels or holds if it fails.
