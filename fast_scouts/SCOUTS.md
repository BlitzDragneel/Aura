# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 04:01 UTC. Predictions so far: 11111; scored (horizon passed): 10931. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 215 | 19.5% | 11.7% | -38 bp/trade |
| DownScout | 0.672 | 123 | 41.5% | 17.4% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 4311 |
| UpScout | 10% to 20% | 13.2% | 6051 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 10.0% | 4353 |
| DownScout | 10% to 20% | 20.0% | 5756 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T03:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| BCHUSDT | 8% | 9% | 27% | 0% |  |
| XRPUSDT | 8% | 10% | 25% | 0% |  |
| UNIUSDT | 7% | 9% | 26% | 0% |  |
| TRXUSDT | 7% | 13% | 25% | 0% |  |
| LTCUSDT | 7% | 11% | 25% | 0% |  |
| BTCUSDT | 6% | 6% | 0% | 22% |  |
| INJUSDT | 6% | 8% | 24% | 0% |  |
| HBARUSDT | 6% | 7% | 0% | 26% |  |
| WIFUSDT | 6% | 8% | 24% | 0% |  |
| BNBUSDT | 6% | 7% | 0% | 22% |  |
| FILUSDT | 5% | 6% | 0% | 22% |  |
| XLMUSDT | 5% | 9% | 22% | 0% |  |
| LINKUSDT | 5% | 7% | 0% | 24% |  |
| TIAUSDT | 5% | 8% | 0% | 27% |  |
| AVAXUSDT | 5% | 8% | 24% | 0% |  |
| ARBUSDT | 5% | 8% | 21% | 0% |  |
| ATOMUSDT | 5% | 8% | 20% | 0% |  |
| NEARUSDT | 5% | 8% | 19% | 0% |  |
| OPUSDT | 5% | 7% | 23% | 0% |  |
| DOGEUSDT | 5% | 6% | 0% | 23% |  |
| ETHUSDT | 5% | 7% | 0% | 22% |  |
| SEIUSDT | 4% | 7% | 21% | 0% |  |
| APTUSDT | 4% | 7% | 22% | 0% |  |
| ETCUSDT | 4% | 7% | 21% | 0% |  |
| AAVEUSDT | 4% | 8% | 0% | 22% |  |
| 1000PEPEUSDT | 4% | 6% | 14% | 0% |  |
| SOLUSDT | 4% | 8% | 0% | 22% |  |
| SUIUSDT | 4% | 7% | 21% | 0% |  |
| DOTUSDT | 4% | 7% | 20% | 0% |  |
| ADAUSDT | 4% | 6% | 0% | 21% |  |
