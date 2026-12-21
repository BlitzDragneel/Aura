# E174 Trading the break at Bitcoin big-move alert moments (claimed in issue #3, 21 Dec)
Alerts: the E173 procedure exactly (purged, gap-free, threshold locked from the training predictions, 1 per 4h):
model trained before validation for validation alerts, before final for final alerts. Range = high/low of the last
4 closed 15m bars (the past hour) at the alert. Within the next 4h (16 bars):
 B1 stop orders both sides: buy at range high / sell at range low, first touched wins; stop at the other side of the
    range; target 2x range from entry; exit at 4h. (A bar touching both sides first = loss.)
 B2 wait for the first 15m CLOSE outside the range; enter at the next open in that direction; stop at the other side;
    target 2x range from entry; exit at 4h from the alert.
 B3 the owner's "fakeout" idea: same as B2 but enter AGAINST the break; stop = the break bar's extreme; target =
    the other side of the range; exit at 4h from the alert.
 Control: B2's entries with random direction (seed 5).
Costs: the owner's broker spread on BTCUSD (USD 10 round trip, edges/auditor/core.py) and, as a stress, 0.14%.
Same-bar stop/target ties count as stops.
Choice: the variant with the best VALIDATION mean (at USD 10) is judged on FINAL.
Pass: FINAL mean net > 0 at USD 10 with day-clustered t >= 2, > the random control, VALIDATION > 0. A pass goes to a
forward paper record (no channel) until 30+ live alerts confirm it.
