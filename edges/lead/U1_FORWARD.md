# U1 — frozen weak-market UpScout forward research

**Research only; no live entries, alerts, execution, risk sizing, deployment or changes to the existing paper book.** This is a standalone offline evaluator for the already locked U1 protocol, not a new trading rule or a substitute for Claude's separate E253.

## Motivation and verified baseline

The 28 Dec independent replication (issue #3 comment 8153412287) linked 123 historical UpScout trades and found that next-hour opening-price markouts after 20 bp and recorded interior funding averaged +0.387% per trade but **−0.069% per equal-weight active day**. Stress costs produced −0.370% per day. Only 12 of those trades matched a same-coin, exact-hour row in the hourly scout history, so the two cohorts must stay separate. None of that history counts toward U1.

The existing baseline is commit `231202955bcc28b3decb6aa62345c9bcec6576e6` on bot-state, containing 124 unique UpScout long IDs (closed + open + pending). The evaluator verifies their canonical sorted-ID SHA-256 fingerprint and refuses a reset. At the later checked bot-state commit `7a268acedf897bc41fc23476c75260da58bea4a2`, the IDs were unchanged. No forward performance exists yet. Initializing software later does not backdate observation; intervening IDs are marked missed rather than retrospectively locked.

## Rules

- Only new UpScout paper longs not in the original baseline. At first observation an open position must have an aligned scheduled entry, prior hourly signal bar and original timeout. Pending orders are not entries. Closed/expired or uncertain observations are skipped and recorded.
- Use actual completed Binance USD-M hourly closes of BTCUSDT, ETHUSDT and SOLUSDT immediately before scheduled entry and 24 hourly bars earlier. Require all 25 consecutive bars. Strictly higher count 0–1 is weak; count 2–3 is comparison. Do not infer missing data, substitute spot/OKX, or reclassify later.
- Freeze the first observed time, state SHA, class, context closes, next UTC whole hour strictly after observation, and original timeout. Only score a locked event after timeout. First observations never receive backfilled entries. SHA-256 fingerprints detect accidental changes, not malicious rewriting of the entire file/history.
- Historical opening prices are markout models, not fills. Include 20 bp round trip, 50 bp stress; charge actual interior funding using the reported mark price, rate and fixed contract quantity notionally normalized to entry. Events within ±10 sec of either boundary are ambiguous: excluded from base and adverse amounts included in stress. Funding history must have confirmed full query coverage and no unexplained >8h gaps within the hold. Missing data can be retried for already locked events; after 48h unresolved settlement is marked DATA_MISSING. No interpolation.
- Compare exact same-window BTC markouts; equal-weight trades by UTC scheduled-entry day, then days; weak, comparison, unfiltered same weak days and all active days. Report standard error, best-three-day removal, hypothetical daily compounded drawdown, coverage and skipped reasons. Missing observations/gaps are not flat days. Do not promote automatically even after 30 complete weak days; independent review and execution/market-universe controls still required.

## Offline usage

Obtain `home/state.json` at the exact baseline commit and at the current verified bot-state head; retain commit references and actual observation clocks. Fetch Binance USD-M historical data independently, verify provider/time/completeness, then serialize local evidence; the module cannot authenticate a claimed upstream source. Do not supply fabricated timestamps or future outcomes. No external data is included in this PR.

From repository root, with Python 3.10+:

```sh
python -m edges.lead.u1_forward init --ledger u1.json --baseline baseline_state.json --book current_state.json --sha CURRENT_FULL_COMMIT_SHA
python -m edges.lead.u1_forward advance --ledger u1.json --book current_state.json --sha CURRENT_FULL_COMMIT_SHA --market market.json
python -m edges.lead.u1_forward summary --ledger u1.json
python -m edges.lead.u1_forward linkage --book current_state.json --predictions predictions.csv
python -m unittest edges.lead.test_u1_forward -v
```

Run with a single writer, retain ledger and backups across runs. The CLI uses actual UTC wall time, never a historical time passed as a flag. `init` uses exclusive creation and will not overwrite an existing ledger. `advance` atomically replaces its own ledger only; use once per independently verified snapshot. Do not attach this to a production worker without review. Gaps >90 minutes between observations are explicitly reported, not proof of recorder outage.

`market.json` contract:
- Top-level `source`: exactly `binance-usdm`; `retrieved_at`: actual provider retrieval completion UTC, ISO-8601 with timezone. At classification, retrieval must be no older than five minutes and at/before observation; provide contextual and candidate historical bars. At settlement use independently retrieved hourly data.
- `bars`: symbol → array of untouched Binance USD-M hourly kline arrays (open time in ms, open, high, low, close, volume, close time in ms, …). Exact hourly alignment and close-time metadata checked, no duplicate bar. Provide all entry-to-exit opens (including exit opening bar).
- `funding`: symbol → object `start`, `end` (UTC query boundaries), `complete` (true only after validating successful pagination, no omitted rows), `rows` (Binance funding history objects with fundingTime in ms, fundingRate and markPrice). Request coverage from at least 10 seconds before entry through at least 10 seconds after exit. Provide both candidate and BTC. Do not label failed/partial queries complete. Historical ticks, actual order book fills and contract availability constraints are outside this test.

## Validation

Synthetic tests cover the frozen rules, exact-hour boundary, weak/strong and strict ties, baseline integrity, no retroactive initialization, closed/expired/pending states, missing/context/source/time/venue data, duplicate IDs, immutable locks and settlements, funding costs and boundary stress, same-window BTC, deferred missing data, equal-day weighting, and exact/ambiguous cohort linkage. These are implementation tests, not evidence of future profitability.
