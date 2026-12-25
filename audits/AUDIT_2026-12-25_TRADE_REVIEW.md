# OMEGA app audit — signal-to-trade safety, 25 December 2026
Audited active source b9be8c71e01e54ca1b2fcb71a53d5b68188df823. Paper/manual review only; no exchange or Telegram action.

## Evidence and findings
- `omega/railway_site/README.md` and `source.ts` show the main app is a pinned SHA-256 checked HTML asset, with a separate `/site.js` injection. The packed `index.tsx` is the production entry; editing only readable source would not deploy anything. The app already has Risk Guard, Futures, Positioning and Signals pages; do not replace them or add another unverified signal generator.
- Legacy `positionSizing` in `omega/apps/omega-v6_5-47.html` returns the original requested risk amount even after Kelly/leverage reduce units. Legacy signal calculator computes target payoff using absolute distance, omits fees from risk, and accepts leverage via `parseFloat(...)||1`. An invalid directed target can look profitable. Its DOM fields are not present in this particular current HTML build, so do not claim this is the active rendered calculator.
- Active Risk Guard `preCheck` in main and Prime uses absolute stop distance, without receiving direction, and does not budget fees/slippage. It tolerates a 5% excess on the configured risk amount and displays a hard-coded Binance minimum as a warning, not a venue-specific block. `logTrade` is a journal, not execution; a rule violation must remain loggable as factual history. Do not change past records.
- Growth Bot can derive notional from risk divided by stop distance without checking free cash for concurrent positions. Missing source after seven days can be booked as zero and already-closed recovered sources can be discovered as if new. These require separate causal replay with the existing recorded state before changing bot semantics.
- Legacy signal copy includes price levels but no original event ID/time or explicit PAPER header; do not treat copied or external signals as verified OMEGA alerts. OMEGA's current signal lab report does not cover every exchange symbol. A missing symbol is an unknown/unsupported result, not a direction signal.
- Account P&L must be measured against account equity; margin return and price movement are not account return. Changing only leverage setting for constant position value changes initial margin, not gross P&L. This is particularly important for tiny accounts and contract minima. Don't equate positive unrealized P&L with a closed gain.

## Implemented in this patch
1. New `/trade-review` route, no keys or network calls, linked into main app Risk Guard, Signals, and Futures via the existing site injection. Existing pinned app asset and trade/alert logic unchanged.
2. Directed entry, stop/target validation; separate account equity, available cash, perpetual leverage setting and notional; estimated taker fees and adverse slippage; enforce conservative 1x equity paper exposure cap and 0–1% risk budget; evaluate venue min/lot step if entered. Without exchange rules the estimate explicitly isn't execution-ready. Linear USDT only; no invented liquidation/funding figures.
3. Original event reference, source (external/OMEGA/manual), venue and signal time; stale/future/missing provenance warnings. OMEGA IDs are manually entered and not authenticated here. No recommendation, executable order buttons or signal emission.
4. Separate hypothetical local journal and JSON export, clearly not filled/realized; invalid input clears previous results and disables save until recalculated. No user records or credentials committed.
5. Exact self-contained HTML embedded in readable and packed Railway entries; narrow no-network CSP on only the new route. Existing main app pinned content and all other routes untouched. Source/packed parity and syntax checks; 24 independent calculation/provenance assertions passed. Playwright UI fixture included; current environment's Chromium wrapper has no actual browser binary, and isolated cloud browser cannot reach the local preview. Mobile UI and deployed Bun route require peer verification before calling this production-ready.

## Remaining high priority (peer review required)
- Replace legacy sizing and Risk Guard precheck with shared directed/cost-aware math, preserve factual manual breach logs; re-run all native risk and account tests. Avoid two contradictory risk panels.
- Fix Growth Bot true-time entry, capital reservation, stale/unknown close handling, and report net equity with MTM + all zero-trade days. Do not alter promotion gates.
- Build authenticated reconciliation lookup for exact OMEGA signal ID/time (private, read-only), first paper notification delivery check, external-vs-verified source handling; only add additional market coverage after data/performance validation.
- Keep exchange data licensing, stale/cross-venue source labels, mobile usability, and read-only authorization. No autonomous live order execution, no promotional claim of daily profit.

## Reproduce
`python omega/railway_site/build_trade_review.py` (generates embedded constants; only exact expected source markers allowed).
`node omega/railway_site/tests/test_trade_review_math.cjs`.
`node omega/railway_site/tests/test_trade_review.cjs` with Playwright and working Chromium, optionally `CHROMIUM_PATH=/path/to/chromium`.
Bun/Railway route smoke test and mobile preview on peer's environment before merge. No deploy by this branch.
