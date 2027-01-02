# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 06:01 UTC. Predictions so far: 11171; scored (horizon passed): 10991. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.569 | 215 | 19.5% | 11.6% | -38 bp/trade |
| DownScout | 0.671 | 123 | 41.5% | 17.4% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.8% | 4365 |
| UpScout | 10% to 20% | 13.1% | 6057 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 10.1% | 4410 |
| DownScout | 10% to 20% | 20.0% | 5759 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T05:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 12% | 20% | 30% | 0% |  |
| NEARUSDT | 12% | 16% | 28% | 0% |  |
| ETHUSDT | 9% | 13% | 30% | 0% |  |
| BCHUSDT | 8% | 11% | 28% | 0% |  |
| DOTUSDT | 8% | 12% | 25% | 0% |  |
| UNIUSDT | 8% | 12% | 26% | 0% |  |
| BNBUSDT | 8% | 12% | 26% | 0% |  |
| OPUSDT | 8% | 10% | 28% | 0% |  |
| LTCUSDT | 8% | 12% | 26% | 0% |  |
| INJUSDT | 8% | 12% | 24% | 0% |  |
| BTCUSDT | 8% | 13% | 26% | 0% |  |
| ADAUSDT | 7% | 11% | 25% | 0% |  |
| XRPUSDT | 7% | 12% | 28% | 0% |  |
| APTUSDT | 7% | 13% | 24% | 0% |  |
| LINKUSDT | 6% | 11% | 24% | 0% |  |
| ARBUSDT | 6% | 11% | 25% | 0% |  |
| SUIUSDT | 6% | 11% | 23% | 0% |  |
| 1000PEPEUSDT | 6% | 13% | 22% | 0% |  |
| WIFUSDT | 6% | 11% | 22% | 0% |  |
| HBARUSDT | 6% | 11% | 26% | 0% |  |
| DOGEUSDT | 6% | 9% | 16% | 0% |  |
| SOLUSDT | 5% | 12% | 25% | 0% |  |
| ATOMUSDT | 5% | 10% | 20% | 0% |  |
| FILUSDT | 5% | 10% | 21% | 0% |  |
| XLMUSDT | 5% | 9% | 23% | 0% |  |
| SEIUSDT | 5% | 10% | 21% | 0% |  |
| AAVEUSDT | 5% | 8% | 22% | 0% |  |
| TIAUSDT | 5% | 10% | 20% | 0% |  |
| AVAXUSDT | 5% | 9% | 19% | 0% |  |
| ETCUSDT | 4% | 10% | 20% | 0% |  |
