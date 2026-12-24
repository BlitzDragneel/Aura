# E203 The E200 breakout, unchanged, on gold and silver (24 Dec 2026)
T1: long on a close above the highest close of the previous 20 days, out on a close under the lowest of the previous 10. T5: T1 plus the mirror short. Nothing tuned.
Daily GC=F and SI=F 2000-2026 (unadjusted front month: rolls add a little to longs and take it from shorts). Earned from the next day. Costs a side: gold 2 bp,
silver 5 bp; longs pay 6.5% a year on calendar days, shorts receive nothing. Newey-West t (10 lags) on daily net returns.
Periods: to 2010 / 2011-18 / 2019-26. Four tests (2 rules x 2 metals).
PASS (edges/HOURLY.md): net > 0 in all three; t >= 3 on all; t >= 2 in 2019-26; alpha against holding with the same costs t >= 2; luck: 1000 random shifts, share in
which ANY of the four meets the first three < 5%; second set platinum and palladium t >= 2, downloaded only if a metal passes everything else.
Known before: gold momentum E108 (best t 1.97) and silver E125 failed on related rules, so a pass is unlikely and a weak one means nothing.
