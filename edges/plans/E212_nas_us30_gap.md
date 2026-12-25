# E212 NAS100 against US30: does a big gap close or widen? (24 Dec 2026)
Gap move = change in log(^NDX / ^DJI) over L trading days, divided by the standard deviation of such changes over the 250 days before. Signal at a close when |z| >= 1.5.
 C5 L = 5, bet the gap closes (sell the leader, buy the laggard, equal money), hold 5 days    C20 L = 20, the same, hold 20 days
 W5 L = 5, bet it widens, hold 5 days                                                        W20 L = 20, the same, hold 20 days
Both directions are tests and both count. One position at a time per rule. Costs: 3 bp a leg round trip = 6 bp; the bought leg pays 6.5% a year, the sold leg earns nothing.
Daily closes 1993-2026; periods to 2004 / 2005-15 / 2016-26. Excess = over the pair's average drift, same period.
PASS (edges/HOURLY.md): net > 0 in all three; weekly t >= 3 since 2005; t >= 2 in 2016-26; excess t >= 2; luck: 1000 shifts, ANY of the four meets the first three < 5%;
second set, six other pairs together since 2005, t >= 2: S&P/Russell, DAX/CAC, DAX/FTSE, CAC/IBEX, AEX/SMI, KOSPI/TAIEX.
