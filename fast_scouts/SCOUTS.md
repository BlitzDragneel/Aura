# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 11:01 UTC. Predictions so far: 10541; scored (horizon passed): 10361. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 210 | 20.0% | 11.9% | -38 bp/trade |
| DownScout | 0.685 | 122 | 41.0% | 16.3% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.5% | 4136 |
| UpScout | 10% to 20% | 13.8% | 5680 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.1% | 4164 |
| DownScout | 10% to 20% | 18.7% | 5402 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T10:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 19% | 0% | 32% |  |
| TIAUSDT | 19% | 24% | 0% | 38% | TURN↓ |
| ADAUSDT | 18% | 19% | 0% | 34% |  |
| FILUSDT | 17% | 18% | 30% | 0% |  |
| NEARUSDT | 16% | 21% | 0% | 37% |  |
| 1000PEPEUSDT | 16% | 14% | 0% | 26% |  |
| SEIUSDT | 16% | 14% | 24% | 0% |  |
| OPUSDT | 16% | 16% | 0% | 33% |  |
| AAVEUSDT | 16% | 13% | 0% | 29% |  |
| APTUSDT | 15% | 16% | 0% | 29% |  |
| INJUSDT | 14% | 16% | 27% | 0% |  |
| ETHUSDT | 14% | 13% | 0% | 26% |  |
| DOTUSDT | 14% | 15% | 0% | 29% |  |
| SOLUSDT | 13% | 15% | 0% | 28% |  |
| ETCUSDT | 13% | 15% | 0% | 28% |  |
| UNIUSDT | 12% | 11% | 0% | 25% |  |
| HBARUSDT | 12% | 11% | 0% | 27% |  |
| BCHUSDT | 11% | 11% | 0% | 25% |  |
| DOGEUSDT | 11% | 12% | 0% | 26% |  |
| LTCUSDT | 11% | 13% | 0% | 25% |  |
| AVAXUSDT | 11% | 13% | 0% | 26% |  |
| SUIUSDT | 11% | 13% | 0% | 26% |  |
| ARBUSDT | 11% | 13% | 0% | 28% |  |
| LINKUSDT | 11% | 12% | 0% | 27% |  |
| WIFUSDT | 11% | 11% | 0% | 27% |  |
| XRPUSDT | 10% | 11% | 0% | 23% |  |
| XLMUSDT | 10% | 11% | 0% | 24% |  |
| BNBUSDT | 9% | 9% | 0% | 21% |  |
| ATOMUSDT | 9% | 9% | 23% | 0% |  |
| BTCUSDT | 8% | 7% | 0% | 19% |  |
