# E193 Daily dip-buying on indices, held a few days (24 Dec 2026)
Why: intraday edges found so far (~1-2 bp) are smaller than the spread. A multi-day trade moves 50-200 bp. Rules and settings are the published ones
(Connors 2004-09; internal bar strength), not tuned here. E98 tested "dip in uptrend" on crypto only.
Data: Yahoo daily. Main: NAS100 ^NDX 1985+, US30 ^DJI 1992+. Unseen check: S&P 500, Russell 2000, DAX, Nikkei, FTSE 100, ASX 200, TSX, Hang Seng.
Information only: gold GC=F, silver SI=F 2000+, Bitcoin 2020+.
Signal at the daily close, entry at that close (the CFD trades on after it); robustness: one full day late.
 D1 RSI(2) < 10 and close > 200-day average: buy; exit first close > 5-day average, or 10 days
 D2 close in the lowest 20% of the day's range and close > 200-day average: buy; exit first close > yesterday's high, or 10 days
 D3 three lower closes in a row and close > 200-day average: buy; exit as D1
 D4 mirror short of D1 below the 200-day average (RSI(2) > 90)
 D5 D1 without the 200-day filter (control)
One position per market and rule. No price stop in the published rules; also reported: D1-D3 with a stop at 3 x 14-day ATR, checked intraday.
Costs: 3 bp per round trip, financing 6.5%/yr per calendar day held on longs (Exness figure of E83), none earned on shorts.
Periods: discovery to 2004, validation 2005-2015, final 2016-2026.
Excess = trade minus what the same number of days earned on average on days above the 200-day average in the same market and period.
PASS (per rule): NAS100+US30 pooled net mean > 0 in all three, week-clustered t >= 2 in validation and final; excess > 0 with t >= 2 over validation+final;
unseen indices pooled over 2005+ net t >= 2 with >= 6 of 8 positive. Five rules, so a lone t of 2.0 is weak: report the best-of-5 luck bar.
Pass -> paper ledger, then Astra's replication. A pass is a slow trade (maybe 10-20 a year per index), not a daily signal.
