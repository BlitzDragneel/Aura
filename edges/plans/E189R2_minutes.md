# E189-R2 Astra's audit of E189 on the minute data: burst timing, gaps, fold ends (issue #3, 23 Dec 2026)
Not a new edge test. E189 parts A and C are re-scored with stricter rules; no rule, threshold or feature changes. Written before any of these
numbers exist. Needs Binance BTCUSDT perp 1m files, 2020-01-01 to 2026-12-21 (E189's own window); run where data.binance.vision is reachable.
Command: python -m edges.lead.e189r_minutes <dir>   (downloads what is missing, writes edges/results/E189R2_minutes.json)
Check first: rows and end must equal E189's (3,667,680 rows, end 2026-12-21 23:59), else stop.
1. Gaps. A synthetic minute = one that Binance did not have (E189 filled it with the last price, volume 0). Count them. A 15m row is dropped from
   training, thresholds and scoring if any synthetic minute falls in its last 24 h (96 bars) or its next 4 h 15 min.
2. Fold ends. A scored row is dropped if its label ends after its calendar year does (train ends were already purged by 4 h 15 min).
3. Part C again on the rows left: four variants (flow / price, 1 h / 4 h), E189's pass bar. E189: 1 h flow final +0.25 bp net (t 0.4).
4. Burst timing. E189's episodes (first big 15m bar, one per 8 h, its validation and final periods). BEFORE / DURING / AFTER, minutes from onset,
   and share of the move left at entry, as defined in E189R_episode_timing.md but on minute bars. First burst in [episode bar, +8 h).
   Chance: burst times moved by a random whole number of weeks, 500 draws, seed 189. Episodes and bursts crossing a period end are dropped.
Consequences fixed now: if BEFORE + DURING is not above the 95th percentile of chance in both periods, bursts have no warning value for
episodes. If a part C variant now passes, it goes to Astra for replication before anything else.
