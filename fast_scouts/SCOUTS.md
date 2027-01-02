# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 13:01 UTC. Predictions so far: 11411; scored (horizon passed): 11231. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.576 | 215 | 19.5% | 11.4% | -38 bp/trade |
| DownScout | 0.666 | 123 | 41.5% | 17.3% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.4% | 4597 |
| UpScout | 10% to 20% | 13.1% | 6065 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 10.4% | 4599 |
| DownScout | 10% to 20% | 19.9% | 5810 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T12:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| AVAXUSDT | 17% | 19% | 29% | 0% |  |
| BTCUSDT | 17% | 13% | 0% | 19% |  |
| ATOMUSDT | 16% | 10% | 0% | 22% |  |
| ETHUSDT | 16% | 14% | 0% | 23% |  |
| UNIUSDT | 15% | 14% | 25% | 0% |  |
| TRXUSDT | 14% | 13% | 0% | 23% |  |
| 1000PEPEUSDT | 13% | 10% | 0% | 19% |  |
| DOGEUSDT | 13% | 9% | 0% | 19% |  |
| BNBUSDT | 13% | 12% | 0% | 19% |  |
| LINKUSDT | 12% | 14% | 22% | 0% |  |
| AAVEUSDT | 12% | 12% | 24% | 0% |  |
| APTUSDT | 12% | 12% | 0% | 24% |  |
| XRPUSDT | 11% | 12% | 0% | 20% |  |
| NEARUSDT | 11% | 13% | 0% | 25% |  |
| SEIUSDT | 11% | 10% | 0% | 22% |  |
| INJUSDT | 11% | 12% | 20% | 0% |  |
| BCHUSDT | 11% | 11% | 0% | 18% |  |
| ARBUSDT | 11% | 10% | 0% | 20% |  |
| SOLUSDT | 10% | 11% | 0% | 21% |  |
| ADAUSDT | 9% | 10% | 18% | 0% |  |
| LTCUSDT | 9% | 9% | 0% | 20% |  |
| SUIUSDT | 9% | 12% | 0% | 23% |  |
| ETCUSDT | 9% | 10% | 0% | 22% |  |
| OPUSDT | 9% | 9% | 0% | 17% |  |
| TIAUSDT | 8% | 8% | 0% | 17% |  |
| WIFUSDT | 8% | 11% | 18% | 0% |  |
| DOTUSDT | 8% | 10% | 0% | 20% |  |
| HBARUSDT | 8% | 10% | 0% | 21% |  |
| XLMUSDT | 7% | 10% | 17% | 0% |  |
| FILUSDT | 7% | 9% | 0% | 19% |  |
