# BLITZ-CONSOL-01 — review-only paper hypothesis (2026-12-28 UTC)

This is a proposed measurable interpretation of a discretionary observation, not a
reproduction of the user's actual entry/exit or a recommendation. Time frame was
not specified; 15 minutes is a frozen research convention. No new prices were
requested and no historical outcome was inspected in developing it. No orders,
leverage, deployment, alerts, historical record changes, or claimed edge.

## Related prior research (exact plans inspected)
Pinned research tree d452be96e57c099c71da9cec039b7bf7dca2e7c3:
E150 break acceptance (15m follow/fade); E162 candle-memory nearest neighbours;
E177 direction following a prior big-move alert; E80 stop/exit lab (different
entries); E81 DownScout; E85 trend/volatility controller (daily long/cash);
E92 daily directional momentum; E200 daily BTC trend; E201 forward breakout;
E208 daily failed breaks; E218 daily quiet-range break.
These overlap by mechanism, but no exact identical combination was found in
these eleven plan texts or the 159 registry filenames reviewed. This is bounded
deduplication, not exhaustive novelty or a claim earlier research proved it.

## Frozen feature/decision protocol
- Fixed UTC 15m OHLC bar series, final bars only, verified source/instrument
  and availability clocks, positive finite prices; strict continuity. No
  synthetic missing candles, filling or joining venue series. End timestamp
  is close, not open; receipt must be independently no later than decision.
- At decision bar t, pre-box regime bars t-31..t-8 inclusive (24 bars); prior
  baseline t-127..t-32 (96 bars). True range references the immediately prior
  close, requiring bar t-128. A = mean true range over 24; B=mean true range
  over 96. A,B positive; require A >= 1.25 B and regime end-close minus
  regime start-close <= -2A. These are proposed thresholds, not optimized.
- Six completed consolidation bars t-7..t-2; H-L <= 2A and <= 0.60 of
  previous six-bar high-low range (t-13..t-8). Require H>L. Compare the
  following two completed bars t-1,t: both close strictly below open,
  first closes below last box close, second below first and below L.
  Doji or equal low does not count. No further indicator or threshold.
- Decision at confirmed receipt of bar t, never time-stamped retrospectively.
  Fixture evaluates an idealized next bar open t+1 mark only (source
  receipt/quote execution not verified by OHLC); the fixture refuses late
  decision or green-check receipts for this idealized next-open convention. Future executable research
  uses first actual eligible bid after receipt with bounded 60s entry window;
  if no verified quote, unresolved/no executable claim. No forward-fill.
- Short markout from t+1 open, exit next open after first strictly green
  completed bar after entry, or t+9 open (8 intervals), whichever comes
  first. Doji does not exit. First eligible green bar is t+1, exit no earlier
  than t+2. Separate pre-fixed same-entry time-exit control at t+9. No
  stop/target in this directional diagnostic; not an executable strategy.
  No leverage, no position sizing, no capital recommendation. One signal per
  instrument per 8 bars regardless of early exit to keep common entries.
- Modeled marks: short return 10,000*(entry-exit)/entry in bp, subtract
  14bp fixed round trip, 28bp stress. Actual quotes must use bid/ask and
  applicable fee/funding receipts in future; avoid double count. No costs
  calibrated on results. A markout is not a real fill or account return.

## Future validation gates (not authorized to acquire data in this run)
Scope initially BTC/USD, ETH/USD, gold and silver individually, on exact
venue-supported short instrument only; fix venue identifiers and data rights
in a separate freeze before examining outcomes. If no shortable source,
exclude with reason; never label a spot short as executable. No switching
venues to rescue. Annual chronological 2023/24 diagnostics (or unavailable),
2025 validation, 2026 holdout only if not previously examined for this rule;
otherwise prospective from first post-freeze verified observation only.
Keep pre-freeze market knowledge disclosed, no tuning. Use two controls:
same-entry 8-bar exit (isolates green exit effect), and random time matched
same UTC day, instrument, regime and volatility bucket, selected from known
eligible past-only bars via fixed seed 28612 (preserve occupancy/costs,
report excluded days). Report always-short baseline on same eligible dates.
Report gross, net and stress, hit rate, all weeks and years including zeros,
per instrument results, frequency, no-trade/unresolved denominators, MFE/MAE
descriptive and drawdown proxy. No post-outcome exclusion or threshold rescue.
Require >=200 paired complete observations, >=52 weekly blocks with >=30
active weeks, >=95% source/entry/exit completeness, validation and holdout
net and paired incremental advantage >0 (week-cluster t>=2 separately for
entry vs matched, early vs fixed, Holm-adjust two tests at 5%), stress net
>0, net positive in >=60% of available years, and mean still positive
without top5% wins. Report costs/funding, shift and uncertainty; no promotion
if any gate fails. Future paper gate at least 60 verified independent
observations over 12 weeks, independent peer review required even after
pass. A profitable day is not guaranteed.

Only synthetic fixtures are executable now. The code expressly contains no
provider, exchange, broker, credentials, network, order, or production hooks.
