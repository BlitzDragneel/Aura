# E221 The published "noise band" day trade on NAS100 (25 Dec 2026)
Source: Zarattini, Aziz, Barbon, "Beat the Market" (SFI paper 24-97, May 2024), shown on SPY 2007 to early 2024. Rules taken from public summaries; the full paper was not read.
Data: HistData NSXUSD one-minute bid bars, clock corrected (edges/lib/histdata.py), sessions 9:30-16:00 New York with at least 330 of 390 minutes. Second set: SPXUSD, same rules.
Rule: usual move at a time of day = mean over the last 14 sessions of |price at that time / that day's open - 1|. Upper = max(open, last close) x (1 + usual); lower = min(open, last close) x (1 - usual).
Checked at 10:00, 10:30 ... 15:30 on the last closed minute, filled at the next minute's open. Above upper: long. Below lower: short. Everything is closed at 15:59's close.
 FULL (the paper's final form): a long is closed at a check below max(upper, VWAP), a short above min(lower, VWAP).  OPP: held until the opposite band is crossed (then reversed) or the close.
Changes from the paper: the bars have no volume, so VWAP is the plain average of (h+l+c)/3 since the open; size is always 1, no volatility sizing. A day is left out if the session before it is over 5 calendar days older.
Costs: 3 bp per round trip (measured median spread about 1.5 bp in June 2025, plus slippage); 1.5 bp shown beside it. A day's trades are summed; days without a trade are not counted.
Periods 2011-15 / 2016-20 / 2021-26. Shown apart: since May 2024, after publication.
PASS (edges/HOURLY.md): net > 0 in all three; weekly t >= 3 on all; t >= 2 in 2021-26; excess over drift (side x minutes held x that period's mean minute return in the session) t >= 2; luck: 1000 runs with each day's gross sign drawn at random, either version meeting the first three < 5%; SPXUSD t >= 2 on all.
