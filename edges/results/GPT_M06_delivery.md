# GPT-M06 | Do not deploy the agreement filter
Frozen plan 736ac44c60a55f5a12f50c7e98249e5664794ec3. Snapshot bot-state 257cce769136c35cc4b505b641645bd905707126. Nov 18–Dec 20 2026 UTC. OKX BTC, XAU and XAG USDT swaps per memory/live.py. No broker fills or orders. Costs assumed per round trip.

| Market | Agreement after 2 bp | Average gross bp | Average net bp | Existing filter net bp | All directional net bp |
|---|---:|---:|---:|---:|---:|
| BTC | 114/239 | -4.38 | -6.38 | -0.94 | -5.21 |
| Gold | 84/204 | +0.62 | -1.38 | -1.92 | -1.82 |
| Silver | 109/227 | +1.63 | -0.37 | -3.58 | -2.65 |

Each filter selects different timestamps. Silver net2 was -2.26 bp in November and +0.73 bp in December. Even this later period failed the 5 bp cost test. BTC agreement underperformed both alternatives. The research filter includes model probabilities from rows with no existing call. It must not override the blocked-call rules. No evidence here supports a directional alert.

All 9,492 recorded rows fell in the preregistered issuance window. This measures internal forecast logging only. The same 4 of 3,168 expected timestamps were missing per market (UTC Nov 25 15:30 and 15:45, Dec 7 19:00, Dec 20 14:00). No duplicate keys. 790 hourly forecasts per market had complete bars. Price exposure runs from 15 minutes after signal-bar close to one hour after it. Venue, spread, funding, latency and slippage could materially change results. Only 33 calendar days, correlated observations, rounded probabilities and evolving live models. These results cannot validate execution.

Run python -m edges.lead.gpt_m06 PATH_TO_PINNED_MEMORY > replay.json then python -m edges.lead.verify_m06 PATH_TO_PINNED_MEMORY replay.json. The second implementation independently matched the counts, wins and average net returns for the agreement rule.
