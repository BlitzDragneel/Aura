# CREED paper evidence guard — independent review (2027-01-02 UTC)

**Paper research only; do not deploy from this review.** Code base: `30cb642d116e052795d79be234d70c423c5296dc`, original HTML blob `07ec55ae3638867a9bc5bcfe340ad9fc68b2c8c9`; the fetched UTF-8 content independently matched Git blob SHA. No live orders, no new strategy, no threshold optimization and no retrospective ledger modification.

## What the actual archived data says

Re-scored `omega/research/archive-2026-10-20/creed83_{out,part2,part3,part4,part5}.json`, deduplicating identical market payloads for ADA, DOGE, AVAX and LINK (the first archive overlaps the second). 20 unique markets; 12946 displayed; 8230 late (63.57%). 4696 resolved on-time trades are recorded; 20 additional on-time displays have no resolved trade in these files. Do not score them as zero. Gross 0.04493R, cost 0.10477R, net -0.05984R/trade. 549 positive net trades. These are **archived modeled results, not executable fills**, are not the exact later 5,053-trade E29 design cohort, and may share markets/dates.

| Period | n | Net mean R |
|---|---:|---:|
| 2020 | 247 | -0.14603 |
| 2021 | 638 | 0.31450 |
| 2022 | 740 | -0.09480 |
| 2023 | 825 | -0.16445 |
| 2024 | 903 | -0.14145 |
| 2025 | 726 | -0.03200 |
| 2026 | 617 | -0.14394 |

Original X1 (no BE), X2 (BE 2R), X3 (2R target) and X4 (1.5R target), same stored fees in R, averaged -0.07367, -0.08005, -0.11341, -0.10765R. 55 four-hour liquidity sweeps (1 positive net; −0.49297R mean); 4,641 pullback-zone sweeps (−0.05471R). Long-only −0.02291R; short-only −0.09693R. Neither side establishes an edge. Do not optimize retrospectively.

The repo's independent historical report `omega/research/plans-new/E29_E32_RESULTS.md` records the separate design sample of 5,053 setups (−0.118R), E29 30 unseen coins / 3,122 setups (−0.100R), E31 another 30 / 2,802 setups (−0.118R); BTC-dip gating, panic gating and volatility buffer candidates failed. These are report claims, not independently re-run from original candles here. Prime already excludes CREED from tickets. Current Brain must not silently re-promote it.

## Source-confirmed defects and fixes

1. Original client `gather()` counts the CREED Scanner and desk separately at weight 2, adds in-sample analogy vote and assigns CREED entry/stop levels, causing a directional Lean verdict even though CREED failed E29/E31. The patch retains observations, dialogue and analogy context but direction=null/weight=0 and never uses CREED levels to justify an actionable thesis. CREED command permission is "paper only"; scanner notification does not print an entry instruction. Independent non-CREED evidence remains unchanged.
2. Browser CREED paper-bots originally filtered waiting-limit candles by `b.time > pd.placedBar` and could fill a bar already underway at order creation, or a bar after expiry. Approved and rejected prospective paper ledgers similarly could fill after expiry. Now paper entry eligibility requires the full 15-minute candle to be closed, open >= actual order-write time and close <= both expiry and observed current time; missing/invalid clock fails closed; partial bars rejected. Existing target-before-limit cancellation order is preserved. New simulated fill timestamps are candle-close *bounds* (not exchange receipts); fill-bar open and timing precision recorded where available. Legacy records are not rewritten. Retrospective exits use the recorded fill-bar-open to preserve the original stop-first model.
3. No changes to CREED strategy gates, sizing, actual order routes, stop/TP rule, instrument, deployment, or ongoing paper entry parameter selection. Pending expiry/partial guard is deliberately conservative; bar gaps and quote receipt are not solved. Immediate mark-based paper entries remain approximations, and browser mobile/real venue full integration was not tested. E29/E31 do not justify promotion; start a new prospectively frozen sample only if a candidate improves independently.

## Offline verification

`node omega/research/tools/test_creed_evidence_gate.js` against modified source, Node VM with source-extracted actual browser functions and mocked data/clock (no network): **14 assertions passed**. The same test in `EXPECT_OLD=1` against original code verified 13 historical behavior counterexamples/controls. Patched all four changed inline JavaScript scripts also compile in V8. Tests exercise long and short duplicate/armed CREED reads, opposite independent OMEGA signal, incomplete/expired/mid-bar writes, missing clock, valid paper fills, accepted and rejected ledger rules. Actual browser storage persistence/mobile UI and economics after this guard are not proven.

**Decision:** keep draft and require independent review; no promotion or deployment.
