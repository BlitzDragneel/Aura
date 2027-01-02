# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 08:01 UTC. Predictions so far: 11231; scored (horizon passed): 11081. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.572 | 215 | 19.5% | 11.6% | -38 bp/trade |
| DownScout | 0.664 | 123 | 41.5% | 17.5% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.6% | 4454 |
| UpScout | 10% to 20% | 13.1% | 6058 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 10.6% | 4494 |
| DownScout | 10% to 20% | 20.1% | 5765 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T07:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| INJUSDT | 14% | 15% | 28% | 0% |  |
| UNIUSDT | 12% | 13% | 29% | 0% |  |
| BCHUSDT | 10% | 12% | 29% | 0% |  |
| XRPUSDT | 10% | 12% | 29% | 0% |  |
| SUIUSDT | 10% | 13% | 25% | 0% |  |
| 1000PEPEUSDT | 10% | 14% | 25% | 0% |  |
| APTUSDT | 9% | 13% | 26% | 0% |  |
| LTCUSDT | 9% | 12% | 26% | 0% |  |
| ETHUSDT | 9% | 11% | 27% | 0% |  |
| OPUSDT | 9% | 10% | 27% | 0% |  |
| LINKUSDT | 8% | 10% | 26% | 0% |  |
| BTCUSDT | 8% | 10% | 24% | 0% |  |
| FILUSDT | 8% | 11% | 25% | 0% |  |
| BNBUSDT | 8% | 10% | 26% | 0% |  |
| TRXUSDT | 8% | 12% | 26% | 0% |  |
| AVAXUSDT | 8% | 11% | 0% | 30% |  |
| ARBUSDT | 8% | 11% | 25% | 0% |  |
| AAVEUSDT | 8% | 8% | 24% | 0% |  |
| DOGEUSDT | 7% | 9% | 24% | 0% |  |
| DOTUSDT | 7% | 9% | 25% | 0% |  |
| ADAUSDT | 7% | 10% | 24% | 0% |  |
| XLMUSDT | 7% | 9% | 23% | 0% |  |
| HBARUSDT | 7% | 12% | 22% | 0% |  |
| SEIUSDT | 7% | 8% | 24% | 0% |  |
| SOLUSDT | 6% | 10% | 21% | 0% |  |
| NEARUSDT | 6% | 9% | 22% | 0% |  |
| TIAUSDT | 6% | 10% | 22% | 0% |  |
| ATOMUSDT | 6% | 8% | 0% | 31% |  |
| WIFUSDT | 6% | 9% | 19% | 0% |  |
| ETCUSDT | 5% | 8% | 20% | 0% |  |
