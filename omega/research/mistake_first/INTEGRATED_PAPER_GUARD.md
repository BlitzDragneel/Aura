# Integrated paper guard candidate, Jan 2, 2027

Based on code commit 30cb642d116e052795d79be234d70c423c5296dc. Combines the sender/receiver original-clock safeguards of PR19, paper-limit chronology of PR23 and watch-wording of PR22. No strategy promotions or live orders.

New changes:
- Reject limit first-fill claims across missing, invalid or duplicate eligible bars and intrabar/late-written orders.
- Stop evaluation cannot continue after the scheduled exit boundary; no stale/later fallback for exact timeout price. A missing stop path or deadline is explicitly pending and does not book P&L. Existing paper research history remains intact. This intentionally reduces confidence in older paper results; compare separate cohorts.
- Exact recorded instrument and normalization labels separately; 1000-multiplier raw entry/exit vs display, actual targets scaled consistently, raw timing metadata for comparison; v3 receiver rejects ambiguous multiplier. Legacy waiting entry-style alerts suppressed and all-caps order labels neutralized.
- Actual emergency stops vs guide stops/targets in all full/compact/stalled/closed wording; explicitly exclude known nonpaper records from home paper alerts. Unknown legacy provenance is not proof of fill.
- Grade C OI observations carry candle open/close and observation time separately; exact next-bar and timeout-open chronology, stop path/coverage validation; JSON native numeric types on closing results.
- Catalyst scan ledger, unit/clock checks and scope matrix. Source records observation-only, not forecasts or orders. Public search cadence is hourly, not live news-wire coverage.

Native targeted suites run with network disabled, pytest/requests installed in isolated test dependencies. At latest integrated check: 192 tests passed + 53 subtests, including catalyst intake, API signal serialization/coverage, guard/security/sizing and independent-review regressions. Scope includes paper runner, alert formatting, OI, API producer/receiver and mocked endpoint. No actual Telegram, Railway, broker or data calls. Independent review identified a manual kill/deadline regression; separate current completed-reference kill method, bounded 24h unknown settlement and absent/mismatched source checks added and tested. Explicit nonpaper state and direction labels are blocked; standalone kill uses the same mode gate and OI unresolved history is quarantined after 24h. Additional production route authentication and source integration require separately coordinated changes; this is not a full security audit or guaranteed fault-free system.
