# E196 Seven more published daily rules on NAS100 (24 Dec 2026)
Aim: more multi-day trades next to E193 D3, and at least one that works below the 200-day average, where NAS100 is now. Published settings, no tuning.
Same data, close entry, costs (3 bp + 6.5%/yr), periods and one position per rule as E193. Buy only.
 R1 Double 7: close = lowest close of 7 days, above the 200-day average; exit at the highest close of 7 days, or 20 days
 R2 VIX stretch: VIX >= 1.05 x its 10-day average three days running, above the 200-day average; exit RSI(2) > 65, or 10 days
 R3 Fear spike, any trend: VIX closes above its 20-day average + 2 std; exit when VIX closes under its 10-day average, or 10 days
 R4 D3 below the 200-day average: three lower closes, close UNDER the average; exit first close > 5-day average, or 10 days
    (E193's D5 minus D1 hinted at this on NAS100, so for NAS100 it is not fresh; the other indices decide)
 R5 Turn of the month: buy the close 4 trading days before month end, sell the close of the 3rd trading day of the new month
 R6 Shock day, any trend: day's fall >= 2 x the 20-day std of daily moves; exit first close > 5-day average, or 10 days
 R7 Monday dip: Friday and Monday both close lower; buy Monday's close, exit as R6
Primary: NAS100. Unseen: S&P 500, Russell 2000, DAX, Nikkei, FTSE 100, ASX 200, TSX, Hang Seng from 2005 (VIX rules lag one day outside the US).
US30, gold, silver for information. Drift for "excess" = that market's average day in the same period and same side of the 200-day average on entry.
PASS: NAS100 net > 0 in all three periods, t >= 2 in validation and final; excess 2005+ t >= 2; unseen pooled t >= 2 with >= 6 of 8 positive; luck: share of 300
random shifts in which ANY of the seven meets the NAS100 bar < 5%. Also reported: with a 3-ATR stop, one day late, overlap with D3, by year.
A pass goes live like E195: signal marked new, Astra asked to replicate. Near misses go nowhere.
