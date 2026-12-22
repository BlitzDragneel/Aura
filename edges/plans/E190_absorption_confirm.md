# E190 Absorption (E189 rule W4), frozen, on coins it has never seen
E189 (partial view: parts A, C, D still running): W4 was positive before costs in all three BTC periods and on gold and silver, but only 52 BTC trades (1h).
Frozen W4: last 60 min taker imbalance beyond 2 std (past 20 days), volume >= 2x the 24h median hour, price moved the other way or less than
0.1 x the mean hourly range: trade against the takers at the next minute's open, stop 1.5 x mean hourly range, exit after 1h / 4h.
Unseen: Binance perps ETH, SOL, BNB, XRP, DOGE, ADA, LINK, LTC, 1m, 2022-01..2026-11. Cost 0.03% round trip (about the owner's BTC spread);
stress 0.10%.
PASS: 1h or 4h pooled mean > 0 with week-clustered t >= 2.3 (two looks), positive in both halves (2022-23, 2024-26), >= 5 of 8 coins positive.
Pass -> paper ledger on the owner's BTC, gold, silver plus Astra's replication. Fail -> closed; no loosened thresholds on this data.
