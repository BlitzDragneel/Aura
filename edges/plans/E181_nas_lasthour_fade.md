# E181 NAS100 last-hour fade: trade 15:00->16:00 NY AGAINST the 14:00->15:00 move (fresh-data test of an E180 observation)
Origin: in E180 the opposite of S2 was positive on NAS100 in all three periods (+4.3 / +3.5 / +5.2 bp net, t 1.4 / 1.0
/ 0.8). That was seen after the fact, so it is judged ONLY on data never used by E179/E180:
Yahoo NQ=F and YM=F 1h bars (range=730d, fetched 21 Dec 2026, saved to edges/data/yahoo_1h_{NQ,YM}.csv), windows
W1 = 2024-07-31..2025-03-20 and W2 = 2026-04-16..2026-09-08 (NY dates). Everything else in those files is not scored.
Rule: on NY weekdays with 1h bars opening at 14:00, 15:00 and 16:00 NY present (Yahoo timestamps converted from UTC with
DST; bars must start on the hour), side = -sign(open15 - open14); return = side * (open16 - open15); cost NAS100 2.5 pts,
US30 3.0 pts. Skip days whose 14:00->15:00 move is exactly 0.
Pass (NAS100 primary): W1 and W2 each mean net bp > 0; W1+W2 combined >= 150 trades, mean net > 0, t >= 2.0. US30
reported with the same rule, not used for the verdict. Pass -> paper forward ledger only (no channel) + Astra replication.
