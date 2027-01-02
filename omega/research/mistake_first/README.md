# OMEGA mistake-first audit — 2027-01-02

**Research-only / no order execution / no deployment.** User requested identify recurring mistakes before optimizing. This is a fixed stored-ledger audit, not a trade recommendation. Historical records are preserved; this audit classifies rejected records as ineligible for performance qualification, not silently deleted.

## Pinned inputs

- bot-state tree `5bc4d2706caeeedf0ffe8be16c38462a82df531c`; home/state.json `77486c11603495e8484e57da08e7e4067fefc308`; alerts/levels.json `5f652c14d1c6ed9b332b246ffbd4c7141e1a3bc1`.
- Main workflow reads CODE_REF `claude/trading-edge-research-bots-gpkvi1`; current branch resolved to `30cb642d116e052795d79be234d70c423c5296dc`. The exact historical checkout of each workflow is not certified.
- 1034 filled-record rows (988 closed, 46 open); 28 separate pending orders.
- All exchange_ids are marked paper. No actual fill receipts, account equity or executable quote provenance certified. Reported P&L is ledger sum, not account change.

## Loss ranking (recorded paper only)

| Rule | Closed | Wins | Losses | Mean return on recorded margin | Sum booked USDT | Profit factor |
|---|---:|---:|---:|---:|---:|---:|
| panic_h1 | 107 | 42 | 65 | -3.073% | -16.4408 | 0.555 |
| panic5m_watch | 231 | 77 | 154 | -2.051% | -23.6921 | 0.295 |
| panic15m_watch | 293 | 114 | 179 | -1.529% | -22.4064 | 0.464 |
| upscout_watch | 141 | 70 | 71 | 0.481% | 3.3914 | 1.289 |
| breadth15m_watch | 213 | 83 | 130 | -1.468% | -15.6386 | 0.513 |
| climax_a | 1 | 0 | 1 | -5.071% | -0.2536 | 0.000 |
| btc_gold_invvol | 2 | 0 | 2 | -11.655% | -1.1655 | 0.000 |

386 winners, 602 losers; total booked −76.20553 USDT across overlapping fixed-stake research rows. The three panic strategies account for −62.539269 USDT, 631 closes. Do not promote them based on isolated winners. UpScout is only a positive lead, not validated; same-symbol overlap and time clustering preclude treating 141 as independent observations. This report does not delete any prior trade or assert causation.

## Failures and objective removal gates

| Priority | Verified evidence | Reject / isolate before any executable claim |
|---|---|---|
| 1. Impossible or ambiguous chronology | 658 limit rows: 593 missing order/write/bar/expiry fields, 6 impossible (1 closed winner, 5 open), 11 intrabar unknown, 48 prebar only. | **Reject impossible**, quarantine unknown/intrabar; prebar does not prove sufficient bid/ask/liquidity. Retain rows in research audit. Require explicit exact fill evidence and original timestamps before any actionable classification. PR23 is draft. |
| 2. Entry observation lag | 904/1034 missing aware original/detection clock; 120 within 3 minutes, 10 later. | No recovery reported as current entry. Timestamp source, fill, detection and receipt separately. 3-minute classification is diagnostic, not proof of deliverability; price and venue must match. PR19 draft. |
| 3. Exposure duplicated across rules | 615 recorded rows began while another same-symbol row remained open, including 69 same-clock duplicates; maximum overlapping recorded positions 124, summed nominal notional 620 USDT. This is timing reconstruction, not an actual portfolio. | Consolidate one symbol/exposure idea across strategy labels; never multiply confidence or risk by number of agreeing bots. Require account equity and total open/pending risk; test prospective one-symbol and portfolio caps. |
| 4. Misleading guide levels / weak emergency risk | All 1,034 rows have recorded emergency stop distance ≥49% of entry; 132 matched guide records have display TP but no actual target and guide stop differs from actual; 902 no level record. Among recorded losers with level history, 14 touched a guide TP; 13 first touched TP, 33 losers touched guide stop. | Clearly label actual exit rules separately from yardsticks. Never call guide touch a realized win. Reject actual-unbounded or oversized nominal risk in executable mode. Test stops/TP ladder prospectively; historical touch does not establish fill or P&L. |
| 5. Instrument/price-unit ambiguity | 31 rows use 1000PEPEUSDT; 5 include the scaled plan. Two Jan2 losses recorded internal entry 0.00369320 / 0.00369869 but plan 0.000003693 / 0.000003699. `plans.py` deliberately divides by 1000, `paper_trades.py` strips 1000 from the display coin and scales entry/stop/exit. | Deliberate normalization is not an arithmetic bug. Show both exact source instrument and unit-labelled raw contract reference versus per-token display, explicitly non-executable until venue metadata and quote receipt verified; format regression fixture for both multipliers, cross-source mark and last. Do not send scaled values as order prices. |
| 6. Weak strategy and overfitting | Seven families, only UpScout positive in this ledger; three panic rules and breadth materially negative. Repeated overlapping simulations cannot certify independent edge. | Quarantine unvalidated rules as research only; never optimize on the failed test and call it new validation. Test new hypotheses on held periods, realistic costs, risk and uncertainty. PR21/24/25 are drafts. |

### Known impossible rows (retain, quarantine)
- 1535d685e77f4416 SEIUSDT closed: assigned 2026-12-28T07:15:00+00:00, write 2026-12-28T07:16:14.956366+00:00, expiry 2026-12-28T07:15:00+00:00, booked paper 0.201338 USDT.
- 0323acc2a5234108 ATOMUSDT open: assigned 2027-01-01T22:45:00+00:00, write 2027-01-01T22:46:05.974590+00:00, expiry 2027-01-01T22:45:00+00:00.
- b1936dcdcb904648 FILUSDT open: assigned 2027-01-02T00:15:00+00:00, write 2027-01-02T00:16:13.933074+00:00, expiry 2027-01-02T00:15:00+00:00.
- 41f523d5a48a41c3 BTCUSDT open: assigned 2027-01-02T00:25:00+00:00, write 2027-01-02T00:31:03.045634+00:00, expiry 2027-01-02T00:25:00+00:00.
- d1b67cd43c1e433c TRXUSDT open: assigned 2027-01-02T05:45:00+00:00, write 2027-01-02T05:45:55.194467+00:00, expiry 2027-01-02T05:45:00+00:00.
- b78eff6c9b76480f UNIUSDT open: assigned 2027-01-02T08:00:00+00:00, write 2027-01-02T08:01:28.738098+00:00, expiry 2027-01-02T08:00:00+00:00.

One defective closed record was a **winner**: eligibility is determined by chronology, not outcome. No post-hoc removal of losses to improve a win rate.

### Frozen diagnostic classifier
Use offset-aware clocks, no synthesized missing timestamps. For a limit entry, missing any of order-written, entry-bar-open, assigned entry, expiry => missing. If write > entry or expiry, entry > expiry, or bar > entry => impossible. Otherwise if write > bar => intrabar unknown; else prebar-only (not a fill certificate). Detection clock absent/naive => missing; detection before entry => inverted; delay >180s => late, else within-3-min. Fixture results: 9 limit cases and 4 entry-clock cases passed, including exact equality, missing/naive times, late write, intrabar, after expiry, reversed clock, market bypass. Applied to all 1,034 filled records. No row is eligible for live trading: provenance, independent strategy validation and explicit live authorization absent.

## Upgrade acceptance order
1. **Safety first**: peer-review PR19, PR23, PR25; new alerts must fail closed for impossible clocks, unknown instrument/scale/quote receipt and unreviewed rule. PR22 observation-only language; test other producers too. Preserve valid paper research and all historical evidence.
2. **Stop misleading results**: show exact contract, venue, raw reference vs per-token display, actual paper exit semantics vs guide levels, independently verified realized paper event; test exact source units, malformed inputs, mixed alerts and duplicates.
3. **Risk first**: one-symbol exposure cap and total account risk cap in a separate paper shadow; pre-trade costs, gap-aware liquidation/stop risk and no-trade outcome. Current ledger has no total equity series; do not invent a return or claim hypothetical savings.
4. **Only then improve**: repeat BTC trend pullback on independent historical regimes and cross-market FX/metals confirmation under a frozen protocol. Do not promote based on one month, or target daily income by leverage.

No production or live order change, no raw historical data redistribution. Full aggregate evidence: `mistake_first_audit_20270102.json`. Source files `edges/alerts/plans.py` blob 0d2be9cfef43faca00748b68eb45e3669464ca00 and `edges/alerts/paper_trades.py` (pinned code commit above).
