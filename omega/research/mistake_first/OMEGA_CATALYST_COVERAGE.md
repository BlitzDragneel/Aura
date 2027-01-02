# OMEGA catalyst and exposure coverage — v2 design / paper observation only

The existing automated official metadata intake checks Fed press and USGS; the EIA endpoint has returned 403 and remains paused. It is not a live comprehensive market feed. An owner-authorized scheduled public-source scan now checks hourly for material geopolitical/energy, macro, liquidity, infrastructure, weather and company-sector catalysts. This intake accepts verified source references and receipts; it does not fetch quotes, claim a causal direction or create orders. The two first evidence records are in catalyst_scan_20270102.json. The exact historical publication/receipt for any earlier event cannot be reconstructed.

| Market group | Main exposures to track (not directional rules) | Source onboarding targets |
|---|---|---|
| WTI, Brent, gas, energy equities | Physical loadings/production/inventory, capacity, sanctions, transport chokepoints, weather/demand, contract roll and session | EIA spot/fundamentals, official port/operator notices, OPEC releases, IMF PortWatch (aggregate/lagged), verified exchange calendars |
| USD, EUR, GBP, JPY, CHF, CAD, AUD, NZD, CNY/EMFX | Relative rates, surprises vs expectations, inflation/jobs/growth, policy/FX intervention, import/export terms, energy, funding | Official central bank schedules and statistics releases; Fed H10 delayed weekly source, not live |
| Gold and silver | Real yields, USD, growth/inflation regime, safe demand; silver industrial/PV demand | Official macro releases, exchange contract/session, industry surveys; no automatic crisis-hedge inference |
| BTC/ETH/SOL and liquid alts | USD/rate beta, equity risk, stablecoin liquidity/peg, chain/protocol events, unlocks/listings, venue-specific OI/funding, order-book integrity | Exact venue metadata, issuer/protocol notices, lifecycle identity, exchange status, public aggregate sources only as proxies |
| US500/NAS100/US30/global equity and stocks | Earnings/guidance, regulatory filings, index changes, sector commodity costs, duration, credit, flows | SEC accepted filing clock, official issuer IR, exchange status and calendars; don't infer constituent rank from current membership |
| Sovereign bonds/credit | Inflation/growth surprises, rate expectations, auctions, liquidity/funding stress and curve | Central bank decisions, Treasury announcements, independent rate and credit quote provenance |
| Agriculture/industrial metals/transport | Weather/harvest/output shocks, inventories, ports, route changes, inputs and currency | USDA WASDE, NOAA/USGS, IMF PortWatch, official operators and releases |

Public source reference candidates (catalogued, not necessarily ingested or entitled): 
- EIA: https://www.eia.gov/finance/markets/crudeoil/spot_prices.php and https://www.eia.gov/international/analysis/special-topics/World_Oil_Transit_Chokepoints
- IMF PortWatch: https://portwatch.imf.org/
- Policy/calendar: https://www.bls.gov/schedule/2027/ ; https://www.bea.gov/news/schedule/full ; https://www.bankofengland.co.uk/monetary-policy/upcoming-mpc-dates/ ; https://www.ecb.europa.eu/press/calendars/mgcgc/html/index.en.html ; https://www.boj.or.jp/en/mopo/mpmsche_minu/ ; https://www.bankofcanada.ca/press/upcoming-events/ ; https://www.rba.gov.au/schedules-events/calendar/ ; https://www.snb.ch/en/services-events/digital-services/event-schedule
- SEC EDGAR: https://www.sec.gov/search-filings/edgar-application-programming-interfaces (honor fair-access limits)
- USDA: https://www.ers.usda.gov/topics/farm-economy/commodity-outlook/usda-outlook-process

**Source gate**: two actual successful receipts, the exact provider/source, refresh and publication/effective/revision time, dedup/revision handling, rate-limit and stale/coverage diagnostics, exact instrument/venue and market clock. Unknown expectations or unavailable exact quotes stay unknown; source names and metadata are not proof of access. Treat threats/forecasts/scheduled events separately from confirmed operational impacts. For macro releases preserve actual vs frozen prior expectation, or do not score a surprise.

Registry metadata checked Jan2: Premiss lists 26 crypto, 2 indices, 4 commodities and 995 US stocks; 69 markets support perpetual testing. No FX group; WTI spot daily/weekly source and shorter Hyperliquid data are different instruments; Brent status/history metadata contradict and require qualification. Other plugins expose endpoints, not verified deployed OMEGA feeds. Never claim whole-market or real-time coverage. No new live feeds, paid data, orders, or auto-promotion.

**Release plan**: maintain a separate immutable event and quote chronology; use exposure context only, compare fixed hypotheses to matched benchmarks with out-of-sample regimes, costs and exact market availability, then prospective paper confirmation. A directional model is not a headline parser. Keep rejected and incomplete evidence logged.
