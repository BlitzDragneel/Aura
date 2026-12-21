# E179 NAS100 / US30: previous-day high/low sweep and reclaim during the New York session (Claude's index lane)
Belief tested: "liquidity sweep" - price takes the previous day's high (low), then closes back below (above) it,
and reverses. E153 tested sweeps on gold/BTC (FAIL); never on the indices.
Data (futures proxies, times converted UTC -> America/New_York with DST):
- A: TopstepX 1h archive github.com/axb0306/cme-futures-ohlc @ 60abd3fb, NQ/NQ_1h_20250321_20260415.csv and
  YM/YM_1h_20250321_20260415.csv (bar-open timestamps, UTC).
- B: bot-state memory/{NAS100,US30}_bars.csv (Yahoo NQ=F/YM=F 15m) aggregated to whole-hour bars (4 bars each,
  all present), snapshot bot-state e4edf9c5.
Day levels: PDH/PDL = highest high / lowest low of the previous weekday's 1h bars opening 09:00..15:00 NY.
Signal on the close of a 1h bar opening 10:00..14:00 NY: bar high > PDH and bar close < PDH -> SHORT; bar low < PDL
and close > PDL -> LONG. First signal of the day only (if a bar does both, skip the day).
Trade: enter at the next bar's open; stop = the signal bar's extreme (high for short, low for long); exit at the open
of the 16:00 bar if not stopped. If the stop is touched in a bar it is hit at the stop. Cost: owner spread
(NAS100 1.5 pts, US30 2.0 pts, auditor/core.py) + 1.0 pt slippage per round trip. Result in points and in R.
Controls: FOLLOW (same signals traded the other way, same stop distance) and the same days' 10:00->16:00 drift.
Periods: discovery = A 2025-03-24..2025-10-31; validation = A 2025-11-01..2026-04-15; final = B 2026-09-09..2026-12-18.
Pass (per index, never pooled): validation AND final each >= 20 trades, mean net R > 0, mean net R > FOLLOW, t >= 1.5;
validation+final combined t >= 2. Discovery only reported. Even a pass is paper-only until replicated by Astra.
