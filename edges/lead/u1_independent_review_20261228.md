# Independent U1 draft PR21 review — 2026-12-28

Pinned head 358a99a19b3fa40eeab2d9826e48d125a3d615bf. All three source
blobs matched exact Git object hashes. Original 13/13 unit tests rerun
locally, passing. Added eight synthetic counterexamples to current
behavior; all reproduced. These are not real incidents.

Block production activation until independent review closes:
1. Explicit nonpaper book mode/row flag false is accepted as a new lock;
   require verified paper book plus positive paper provenance (unknown
   cannot be made equivalent to paper). Ledger mode is not validated.
2. The same declared state SHA can be reused with different book bytes
   and later observation clock, allowing a new lock. Bind hashes to
   canonical exact snapshot bytes, retain independently verified commit
   identity/receipt; unchanged state is not a newly proven poll.
3. A trade with original time before activation but absent from the
   initial snapshot can lock. A missed/pre-activation ID must remain
   in a separate cohort, not a newly observed prospective event.
4. Invalid OHLC context (high below open/close, nonfinite low) passes;
   validate complete required OHLC and finalization/receipt clocks.
5. Declared funding query can contain out-of-range invalid-rate rows and
   still score. Validate every returned row, coverage boundary and
   actual pagination, not just rows used in arithmetic.
6. A 24-hour observation gap is reported, but the weak day is still
   counted complete. Distinguish all-known event settlement from
   verified observation coverage. Incomplete-by-record days remain in
   economic summary; report them as descriptive alongside complete
   day-only statistics and gate on coverage completeness.

The implementation does not authenticate external source or clocks,
as its README correctly warns. All additions are offline toy fixtures,
no market data retrieval, order, funding request, runner, credential,
ledger reset, deployment or changes to frozen U1 or E253. No claim of
actual misclassification. Do not acquire restricted data or run approval
gates until source scope and independent review are resolved.

Current user paper ledger separate from U1: 918 total closed, 35 open,
33 post-PR17 cohort open and 1 closed. The first post-PR17 closure was
the stored hourly UpScout timeout; original paper net -0.99704%, stored
matched-now proxy -0.93110%. Not account return or verified executable
fill; one event does not establish strategy performance.
