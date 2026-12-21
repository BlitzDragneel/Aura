# E175 Follow the Bitcoin weekend move (from E172; claimed in issue #3, 21 Dec)
E172 (2022-26) found CME gaps are filled LESS often than a random level and fading them lost in 8 of 9 cells, i.e. the
weekend move tended to continue. That sample is spent. Fresh data: Binance spot BTCUSDT 15m, 2019-06 -> 2022-05
(data.binance.vision), plus every weekend after 20 Dec 2026 forward (OKX perp, the bots' memory).
Gap = price at the Sunday CME reopen (17:00 Chicago) minus the Friday CME close (16:00 Chicago), DST-aware; only
|gap| >= 1.0%. Entry at the Sunday reopen IN THE DIRECTION of the gap:
 F1 stop at the Friday close level (one gap back), target one gap further, at most 72h.
 F2 time exit only: hold 24h.
 F3 stop at the Friday close level, target two gaps further, at most 72h.
Costs: owner broker spread USD 10 per round trip; stress 0.14%. Same-bar stop/target ties = stop.
Periods: discovery 2019-06 -> 2020-12, validation 2021-01 -> 2022-05 (both fresh); E172's 2022-26 weekends are shown
mirrored for information only (already seen).
Pass (to start a forward paper record, not the channel): the rule chosen on discovery (best mean at USD 10) has
validation mean > 0 with t >= 2 (one trade per weekend, plain t) and discovery > 0. Then 30 forward weekends.
