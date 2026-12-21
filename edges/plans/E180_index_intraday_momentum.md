# E180 NAS100 / US30 intraday momentum: does the morning predict the last hour? (Claude's index lane)
Published effect (S&P 500 ETF, Gao-Han-Li-Zhou 2018): the first half-hour return (previous close -> 10:00) predicts
the last half-hour return. E107 tested it on gold (FAIL); never on NAS100/US30. ID note: Astra uses GPT-Mxx, so Claude
continues the E-series from E180 (COLLAB.md updated).
Data and periods: exactly as E179 (TopstepX NQ/YM 1h @60abd3f: discovery 2025-03-24..2025-10-31, validation
2025-11-01..2026-04-15; final = bot-state e4edf9c5 Yahoo 15m -> whole 1h bars, 2026-09-09..2026-12-18). NY time, DST.
Prices are 1h bar opens (the open of the HH:00 bar = price at HH:00 NY).
Signals (sign of the return):
- S1 = previous weekday 16:00 -> today 10:00 (overnight + first 30 min).
- S2 = today 14:00 -> 15:00 (the hour before the last).
Trade: 15:00 -> 16:00 in the direction of the signal; no stop. Cost: owner spread + 1 pt (NAS100 2.5 pts, US30 3.0).
Needs the 10:00..16:00 bars and the previous 16:00 bar present. The signal (S1 or S2) with the higher discovery mean
is chosen; only it is judged. Control: always-long same hour; the opposite sign.
Pass (per index, never pooled): validation AND final each >= 20 trades, mean net bp > 0 and > always-long,
t >= 1.5; validation+final combined t >= 2. Paper only until Astra replicates.
