# E187 The day's open as a map: bias, trend days, and what flips them (owner's idea, 22 Dec 2026)
Data, 1h: BTC Binance perp 2020-01..2026-11; gold GC=F 2024-08..2026-12; NAS100 NQ=F and US30 YM=F 2024-07..2026-12; silver Binance
perp 2026-01..11. First 60% of each market's days = learn, last 40% = test (untouched until the learn numbers are fixed by this code).
Day: BTC 00:00-24:00 UTC. Others 18:00 New York to 17:00 next day. Days with under 90% of their hours dropped. ADR = mean range, 14 prior days.
dist = (price - open) / ADR. Decision times T: 3, 8, 10, 12 hours New York clock for all but BTC; BTC 4, 8, 13, 16 UTC.
1. BIAS. P(day closes on the current side of the open). Compared with a random-walk formula Phi(|dist| / (s*sqrt(hours left))), s = the
   learn-period hourly volatility in ADR units. A real directional effect must beat the formula: Brier score lower on test, and the
   "excess" (actual minus formula) same sign in learn and test. Being above the open and closing above it is not an edge by itself.
2. TREND DAY = |close-open| >= 60% of the range AND >= 0.5 ADR. Logistic model at each T on: |dist|, range so far / ADR, efficiency so far
   (|dist| / range), yesterday's range / ADR, ADR 5 / ADR 14 days, crossings of the open so far. Compared with the base rate and with
   |dist| alone (Brier, AUC on test).
3. FLIPS. After T, how often does the day change side, by |dist| bucket (0-.1, .1-.25, .25-.5, .5-.75, >.75). And after the first
   close back through the open from at least 0.3 ADR away: how the rest of the day goes.
4. TRADES to the day's close, owner's spread, P&L in ADR units, one per day per rule:
   F_T follow the side at T when |dist| >= 0.25, stop at the open. S_T fade when |dist| >= 1.0, stop 0.5 ADR further.
   X follow the first reclaim (section 3), stop 0.3 ADR.
   9 rules (4 F, 4 S, 1 X), pooled over markets. Pass: test mean > 0 with week-clustered t >= 2.8, learn mean > 0, at least 3 of 5 markets > 0.
Sections 1-3 may be shown to the owner as calibrated odds if test-period calibration error is under 5 points, labelled as odds, not signals.
Amendment after the first run (E187 -> E187b), rules and pass bar unchanged. The first run dropped zero-volume bars. Yahoo reports volume 0
for many 18:00 New York opening hours whose prices are real, so ~80% of gold/NAS100/US30 days were lost. E187b keeps those bars.
In the first run F1 (follow the side at 08:00 New York / 08:00 UTC for BTC, stop at the open) was learn +0.074 ADR (t 3.2), test
+0.058 (t 2.2). F1 is now the named candidate. The gold/NAS100/US30 days missing from the first run are an unseen sample for it:
confirmation = F1 mean > 0 with week-clustered t >= 2 on those new days alone, and > 0 in at least 2 of the 3 markets.
