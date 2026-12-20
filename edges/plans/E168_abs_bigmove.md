# E167 Big move in PIPS (absolute), not relative to recent volatility
Why: the live candle memory's "big move in 4h" (range > 4x the 15m ATR) came true 66-75% of the time when called, but on
20 Dec the check showed those windows do NOT move more pips than usual (gold 0.21% vs 0.76% median): the model mostly
spots quiet markets about to move "a lot for a quiet market". The owner wants to be warned of real big moves (pips).
Target (per market, past-only threshold): the next 4 hours' high-low range, in % of price, is in the top 20% of all 4h
ranges of the previous 20 trading days (rolling 80th percentile, computed only from windows fully closed before now).
Decision every 15m candle close. Data: seed 15m (BTC 2022-06 ->, gold 2025-12 ->, silver 2026-01 ->) + live bars to
20 Dec 2026; NAS100/US30 live bars only (60 days) - too short, reported but not used for pass/fail.
Periods per market, chronological: discovery first 50%, validation next 25%, final last 25%.
Model: LightGBM (200 trees, leaves 15, lr 0.05) on the 40 RICH features + ATR % of price + realised range of the last 4h
and 24h in % (relative to their 20-day median) + hour of day + weekday; fit on discovery (validation untouched until
evaluated, then refit on discovery+validation for final).
Alert rule: P >= the cut that would alert on 5% of discovery candles (fixed before validation/final).
Baselines at the same alert rate: (1) hour-of-week schedule (rate of big windows per hour of week, discovery);
(2) current volatility only (realised 4h range rank); (3) the live model's ATR-relative big-move flag is not available
historically, so not compared.
Pass (per market, BTC/gold/silver): FINAL precision >= 2x the base rate (20%) i.e. >= 40%, AND beats both baselines'
precision by >= 5 points on FINAL, AND same holds on VALIDATION. Passing markets get a live "big move in pips likely"
alert (no direction), scored live; failing markets get none.
