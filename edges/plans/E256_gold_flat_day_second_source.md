# E256 Gold's break after a flat day, on prices the rule has never seen (30 Dec 2026)
Written before any result on these files was computed. One rule, no choosing. It is the FLAT rule exactly as it stands in `omega/railway_site/gold_core.ts` at 085fa8b (days(), flat(), firstBreak(), follow()).
Known already, from the owner's report of 30 Dec: on its own long gold file 1,613 trades 2006-26, half won, $1.39 won per $1 lost, about nothing in 2017-21. The dates below overlap that file. So this checks the SOURCE and the CODE, not new time. It cannot prove the rule.
Rule: day = 17:00 to 17:00 New York, weekdays, shut days out. N = mean true range of the 20 days before. Yesterday flat = |close - close before| <= 0.25 N. From 18:00, first 5-minute bar to touch yesterday's high or low, in at that level (or at the open if beyond it), that way. Both touched in one bar: no trade. Stop 0.5 N. Out 16:55 New York.
Entry bar: if its range also reaches the stop, it counts as stopped.
Sources:
 A (judged): PAXGUSDT spot, 5 minutes, data.binance.vision, Sep 2020 to the last whole day available. A gold token: other buyers and sellers, own noise and premium. Weekend bars are left out.
 B (shown): XAUUSDT perpetual, 5 minutes, Dec 2025 on. This is the feed the watcher really reads.
 C (shown): GC=F hourly, `edges/data/yahoo_1h_GC.csv`, 30 Dec 2024 to 22 Dec 2026, for Astra's window. Front contract, not adjusted for rolls, so a roll day can look like a break. Hourly bars.
Costs: the watcher's cost(): 0.75 bp + 0.15 bp, 0.7 bp instead of 0.15 at a stop. Stress: 4 bp a round trip. Result in bp of the entry price, and in R (risk = 1).
PASS on A, all four: net > 0 with t >= 2 over all; net > 0 in both 2020-23 and 2024-26; above 95% of 2000 draws of the same number of days, year by year, from all days that had a first break; net > 0 at stress cost.
A pass means "holds on a second source, stays on paper". A fail means the size in the report leaned on its own file.
Shown, not judged: the same break on days that were not flat; entry one bar late; without the best 5% of trades; longest losing run; worst fall; by year; flat 0.15-0.35 by stop 0.35-1.0 (to see a plateau or a spike, nothing is picked from it).
Two codes: the watcher's own TypeScript, and a separate Python one. They must agree trade by trade on A or the result is held back.
Weak points known now: PAXG was thin in 2020-21; about 24,000 versions of ideas came before this one; same years as before.
