# OMEGA Market Observatory — v1 (2026-12-25)

**Status: paper research only.** This is a living research library and read-only metadata intake, not a live signal generator. It is designed to answer Blitz's question: what happens in markets, why it happens, and whether any reaction can be anticipated and traded after costs. It cannot catalog every historical event or promise a profitable trade each day.

## Three layers, never conflated

1. **Evidence library**: `observatory_registry.json`, with 24 selected historical episodes (1694 through 2026), 28 mechanisms, 15 dated structural changes, 39 primary source references and 16 research lanes. These are explanatory observations, conditional hypotheses, data availability facts, and failures. They are not endorsements.
2. **Point-in-time observation ledger**: `market_observatory.py` collects official source metadata, records actual receipt and source timestamps, preserves source versions, quarantines ambiguous IDs, and makes no trade decisions. Raw provider datasets remain local, with hashes and source URLs; third-party terms govern use. Start with official Fed announcements, EIA energy analysis and USGS significant earthquakes, then add sources only after actual read-only verification. A historical feed entry first observed today must never be relabeled as contemporaneously received in the past.
3. **Preregistered testing and paper results**: a candidate gets a separate frozen plan, exact inputs, availability and source-license review, held-out test, matched control and forward evidence. Only a peer-reviewed paper strategy can be considered for an OMEGA display; no automatic execution.

## How to interpret event transmission

A headline is not direction. A causal chain is an explicit hypothesis, not a certainty.

| Shock / behavior | Possible transmission | What to measure |
|---|---|---|
| Conflict, sanctions and trade restrictions | Physical supply/export capacity, risk premiums, uncertainty, fiscal/monetary response | Actual product/route/country exposure; announcement vs effective dates; GPR vintage; shipping/energy |
| Drought, crop loss, famine | Local physical scarcity and input costs, trade/export restrictions, FX import exposure | Forecast revisions, stocks-to-use, localized exposure, transport; distinguish humanitarian classification from commodity price |
| Pandemic, disaster | Labor/demand disruption, logistics, policy, liquidity squeeze | Actual first public reports, affected regions and industry supply, mobility/production and market spread |
| Inflation and growth shocks | Rate expectations, real rates, discount factors and cashflows; different gold reactions | First-release macro vintages, surprise vs previously recorded expectation, real yields, dollar |
| Credit/liquidity crises | Deleveraging, collateral and funding pressure, cross-asset liquidation, even normally safe assets | Credit spreads, funding, depth, volatility, duration/FX exposure, mark-to-market |
| Mechanical flows and order feedback | Dealer hedging, stops, passive rebalancing, settlement, options expiry | Actual executable order/flow evidence, funding and market clock; don't infer hidden orders from price alone |
| Data/venue changes | Different quote units, latency, market hours and product structure change what a model can know | Source version, effective/publication dates, contract/venue, actual timestamps, price basis |

A growth shock and an inflation/supply shock may both depress equities but have opposite real-yield responses. Do NOT hardcode a permanent stock/gold/BTC relationship. Use an exposure graph and measured state variables. The event labels never automatically choose direction.

## Event intake schema (target for app/worker integration)

Separate all clocks, and use timezone-aware UTC. A date-only historical record is never promoted to intraday precision.

- **Identity/metadata**: stable source/native ID, source URL, category/subtype, geographic/sector exposure, verified facts, data version/rights, reference period and precision.
- **Occurrence**: event start/end (if known, nullable); official schedule and schedule known-at/version; legal/market effective time if applicable.
- **Availability**: source publication timestamp/precision, source revision timestamp, observed local receipt and acquisition hash; value as first received, previous vintage, correction/withdrawal, verified publication vs a claimed timestamp.
- **Expectations**: prior expected value and immutable snapshot timestamp, source, units, actual first release and subsequent revisions. A missing consensus is unknown, NOT zero surprise. Derived event-study surprise is available only after its underlying measurement interval ends.
- **Context**: market/contract identifiers, venue/regime, sessions/halts, quote basis, real rates/dollar/credit, volatility/spread/depth, known position or financing proxy, asset exposure evidence and uncertainty.
- **Hypothesis/result**: separate plan ID/immutable digest, information available at decision, exact action delay, benchmark/control, exposure/causal claim (or descriptive), trade/no-trade/unobservable, actual paper return and costs, uncertainty, chronological results, rejected/monitoring/independent/future status.
- **Rule**: `available_at = max(all required verified input availability times, actually recorded receipt)`. If any required input is unknown, the signal is ineligible. The earliest event alone is not the earliest executable order. Source accuracy is not the same as trading-venue executability.

Versioned records are append-only by design; if a data provider reuses an ID for conflicting entries in one response, quarantine those candidates and keep unrelated valid observations. Later revisions are separate from original public facts. Maintain source errors, missingness, and clock-policy version. Do not treat an empty result or failed feed as no events.

## Integration and research protocol

- Add an Observatory read-only view to OMEGA: history, regimes, evidence/source registry, verified rule changes, observation backlog, hypothesis queue, and separately the latest research results. Show which feeds are working, last confirmed receipt, source age/status, whether an item is an initial baseline, and coverage/unknown status.
- The observer worker must do read-only bounded pulls with source-specific cadence; append metadata only. No email subscriptions, accounts, paid providers, publisher outreach or public redistribution without approval.
- Before scoring any hypothesis: freeze event/label definition, eligible instruments, historical period, contemporaneous controls, actual pre-event/signal receipt time, executable entry/exit sampling, realistic fees/spread/funding/financing/slippage and untouched evaluation periods. Count all event days (including skips/unavailable) and overlapping exposure; distinguish per-trade versus account return. Do not claim a causal effect merely from a trend after a headline.
- Count failed and ambiguous events as well as favorable examples. Include placebo/non-event comparisons matched on prior volatility, time of day, calendar, instrument and market regime. Cluster by event/week and account for multiple hypothesis tests; report uncertainty, worst loss, and failed conditions. Only independent replication plus prospective paper evidence could justify promotion review.
- Humanitarian conflicts, famine and disasters are researched as economic exposures and risk context. Avoid sensational detail, unsupported narratives and casualty ranking. A person affected by a disaster is not a trading input.
- Current ongoing shadow TP ladder and crash-universe research remain distinct. Prior failed tests are not erased or retuned with knowledge of their results.

## Initial verified capture

2026-12-25 21:06 UTC, read-only local observer:

- Fed press RSS: 20 unique records; repeated run new=0, revised=0.
- EIA analysis RSS: 21 rows, one duplicate native URL represented by conflicting title/date pairs; quarantined both conflicting candidates, 19 independent records kept.
- USGS significant-week feed: 1 unique event; no new/revised on repeat.
- Total **40 unique metadata records** and 1 quarantined conflicting source ID; 0 trade signals. These are initial baseline disclosures, not 40 market shocks or historic receipt evidence.
- GDACS endpoint probe returned HTML instead of the expected RSS; no collector added until documented usable endpoint is verified.

`python market_observatory.py --self-test` passed nine synthetic tests (dedup, source/receipt time separation, versions, error retention, future timestamp discrepancy, occurrence vs update, duplicate conflict quarantine, DTD rejection). `python market_observatory.py --ledger <separate-state-path>` fetches the three allowlisted public sources. The source facts and protocol are committed to the research branch; raw snapshot/metadata ledger remains local, and no production service has been modified pending review.

## Priorities for weekly research

1. Same-instrument rule/clock versioning (COT, CME, Deribit, funding/roll, exchange book semantics) and data integrity as a risk-control system.
2. BEA/BLS/FOMC actual publication clocks and temporal alignment, never market-derived surprises before their measuring window.
3. Physical supply and exposure: PortWatch, energy inventory, NOAA advisories, crop forecast vintages; study risk and volatility before claiming direction.
4. ADL state / actual depth / quote-currency distortions as execution and tail-risk evidence, then independent prediction tests.
5. Long horizon: historical 1870+ research series and 1900+ geopolitical risk sources, compare regimes at resolution supported by actual data. Historical event case studies must not falsely provide tick-level execution evidence.
6. Track the new research queue and report only meaningfully new verified evidence, actual source/strategy failures, or actionable blockers. Daily market coverage can legitimately yield no trade.

**No fixed return target is a pass condition.** The goal is discovering durable, executable evidence and reducing risk from missing or stale information. Every new observation goes in the library; only tested hypotheses reach the paper results.
