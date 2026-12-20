# E172 Bitcoin "CME gap fill" (popular trader belief; edges/IDEAS.md)
CME Bitcoin futures stop Friday 16:00 Chicago time and reopen Sunday 17:00 Chicago time (DST-aware); Bitcoin keeps
trading. Gap = BTC price at the Sunday reopen minus the price at the Friday close (OKX perp 15m, the bots' memory,
2022-06 -> 2026-12). Belief: price returns to the Friday close ("fills the gap").
Rules (fixed now), entered at the Sunday reopen, only when |gap| >= 1.0% of price:
 G1 fade the gap with target = the Friday close, stop = the same distance beyond entry (1:1), at most 72h, else exit.
 G2 fade the gap, time exit only: hold 24h.
 G3 fade the gap, target = half the gap, stop = 1 gap beyond, at most 72h.
Also reported (not a rule): how often the gap is touched within 24h / 72h / 7 days for gaps >= 1%, and for random
Sunday-evening moments with a fake "gap" of the same size (the luck baseline: does price come back to any level
that close anyway?).
Cost 0.14% round trip (gross reported too). Periods: discovery 2022-07 -> 2024-06, validation 2024-07 -> 2025-06,
final 2025-07 -> 2026-12. Pass: final mean net > 0 with t >= 2 (one trade per week, plain t), validation > 0,
discovery > 0, and fill rate beats the baseline.
