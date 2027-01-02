# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 07:01 UTC. Predictions so far: 11201; scored (horizon passed): 11021. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.570 | 215 | 19.5% | 11.6% | -38 bp/trade |
| DownScout | 0.670 | 123 | 41.5% | 17.4% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.7% | 4394 |
| UpScout | 10% to 20% | 13.1% | 6058 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 10.1% | 4439 |
| DownScout | 10% to 20% | 20.0% | 5760 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T06:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 10% | 15% | 27% | 0% |  |
| BCHUSDT | 7% | 8% | 25% | 0% |  |
| HBARUSDT | 7% | 9% | 24% | 0% |  |
| OPUSDT | 7% | 9% | 23% | 0% |  |
| UNIUSDT | 7% | 8% | 24% | 0% |  |
| BTCUSDT | 7% | 7% | 26% | 0% |  |
| FILUSDT | 7% | 10% | 21% | 0% |  |
| ARBUSDT | 7% | 9% | 23% | 0% |  |
| ATOMUSDT | 6% | 10% | 20% | 0% |  |
| BNBUSDT | 6% | 8% | 24% | 0% |  |
| ETHUSDT | 6% | 8% | 25% | 0% |  |
| XRPUSDT | 6% | 9% | 25% | 0% |  |
| LINKUSDT | 6% | 8% | 21% | 0% |  |
| ADAUSDT | 6% | 9% | 22% | 0% |  |
| INJUSDT | 6% | 9% | 22% | 0% |  |
| SEIUSDT | 6% | 8% | 21% | 0% |  |
| APTUSDT | 6% | 9% | 20% | 0% |  |
| SUIUSDT | 6% | 8% | 22% | 0% |  |
| WIFUSDT | 5% | 9% | 19% | 0% |  |
| DOTUSDT | 5% | 8% | 22% | 0% |  |
| LTCUSDT | 5% | 9% | 21% | 0% |  |
| AAVEUSDT | 5% | 7% | 20% | 0% |  |
| 1000PEPEUSDT | 5% | 9% | 19% | 0% |  |
| NEARUSDT | 5% | 8% | 19% | 0% |  |
| TIAUSDT | 5% | 8% | 19% | 0% |  |
| AVAXUSDT | 5% | 7% | 21% | 0% |  |
| XLMUSDT | 5% | 8% | 17% | 0% |  |
| DOGEUSDT | 4% | 6% | 18% | 0% |  |
| SOLUSDT | 4% | 8% | 21% | 0% |  |
| ETCUSDT | 3% | 7% | 15% | 0% |  |
