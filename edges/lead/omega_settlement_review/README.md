# Paper settlement chronology — review-only candidate, Dec 28 2026

Existing paper broker source blob 5810167328194f188a0976cb2db0daca1da335ea
and V3 source 7e165c82a546dbdeb46baa84c660e54fb9cdcec4 share the relevant
check_position/exit/settle implementation. The original exact-source
replay (08f6d28293b7df2f0caff9e4f33382a78b130874) was rerun, unchanged.
This folder contains a pure proposal with no provider calls or production
integration, plus 19 synthetic unit tests. No historical scores or
real trades were processed.

The same synthetic path now produces the same $103 timeout price if
checked on time or after expiry; the late $95 post-deadline stop cannot
override it. A pre-deadline stop remains $95. Missing expected bars leave
the paper result unresolved instead of using $100 stale or $104 after
expiry. The chronological scan stops at the first resolved adverse bar;
missing/invalid/duplicate bars before that bar remain unresolved.
No-stop rows need the exact timeout bar, not prior bars for a stop.

Two explicit model changes for review, not silent fixes:
- gap at the first post-market-entry bar uses its open, not a fictitious
  stop fill; this requires independent execution-rule review.
- same limit-fill and stop OHLC bar is unresolved because order cannot be
  inferred from high/low; old model conservatively guessed a stop. Keep
  both labeled conventions in any future comparison; no retroactive
  rewriting or promoting a rule.

No provider-finalization proof is available in these fixtures; the helper
only uses bar-open index plus duration. Production review must establish
timeframe/source identity, finalized receipt, gap repair availability,
and immutable detection versus modeled event clocks. Need separate
settlement_pending state and retry/censor policy with no duplicate
entry, not reuse a past clock as the time the process found the event.
No invalid P&L, no silent fallbacks, no virtual capital release before
resolution. Existing Runner._close invokes _reach and venue quote
paths: this pure helper purposely does not call it. Integration would
require explicit approval and independent checks of paper-only isolation,
account risk accounting, log timestamps, retry behavior, and mixed-book
alerts. Exchange/live/testnet behavior is outside this proposal.

19 synthetic tests, five original same-path comparison cases, no incidence
or profitability claim. Prior observed paper ledger 917 closed (four stops
before deadline); no recorded late-stop incident established. Do not
widen stops on this basis.
