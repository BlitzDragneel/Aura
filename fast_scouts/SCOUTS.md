# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 12:01 UTC. Predictions so far: 11381; scored (horizon passed): 11201. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 215 | 19.5% | 11.5% | -38 bp/trade |
| DownScout | 0.665 | 123 | 41.5% | 17.4% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.5% | 4567 |
| UpScout | 10% to 20% | 13.1% | 6065 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 10.4% | 4571 |
| DownScout | 10% to 20% | 19.9% | 5808 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T11:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BTCUSDT | 17% | 10% | 0% | 20% |  |
| TRXUSDT | 16% | 15% | 0% | 24% |  |
| ATOMUSDT | 16% | 11% | 0% | 20% |  |
| DOGEUSDT | 15% | 9% | 0% | 18% |  |
| 1000PEPEUSDT | 14% | 11% | 0% | 21% |  |
| AVAXUSDT | 14% | 13% | 25% | 0% |  |
| UNIUSDT | 14% | 13% | 24% | 0% |  |
| ETHUSDT | 14% | 10% | 0% | 27% |  |
| INJUSDT | 14% | 14% | 24% | 0% |  |
| XRPUSDT | 13% | 11% | 0% | 22% |  |
| APTUSDT | 13% | 10% | 0% | 20% |  |
| ARBUSDT | 13% | 9% | 0% | 22% |  |
| ADAUSDT | 12% | 13% | 22% | 0% |  |
| BNBUSDT | 12% | 10% | 0% | 19% |  |
| AAVEUSDT | 11% | 11% | 24% | 0% |  |
| OPUSDT | 11% | 9% | 0% | 27% |  |
| BCHUSDT | 11% | 10% | 0% | 21% |  |
| SEIUSDT | 11% | 8% | 0% | 21% |  |
| FILUSDT | 10% | 9% | 0% | 22% |  |
| DOTUSDT | 10% | 9% | 0% | 20% |  |
| LINKUSDT | 10% | 10% | 0% | 21% |  |
| SOLUSDT | 10% | 9% | 0% | 21% |  |
| NEARUSDT | 10% | 9% | 0% | 24% |  |
| ETCUSDT | 10% | 10% | 0% | 23% |  |
| HBARUSDT | 9% | 10% | 0% | 23% |  |
| SUIUSDT | 9% | 11% | 0% | 20% |  |
| LTCUSDT | 9% | 9% | 0% | 20% |  |
| TIAUSDT | 9% | 7% | 0% | 18% |  |
| WIFUSDT | 8% | 10% | 0% | 24% |  |
| XLMUSDT | 8% | 10% | 0% | 24% |  |
