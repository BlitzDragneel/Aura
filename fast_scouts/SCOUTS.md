# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 04:01 UTC. Predictions so far: 9461; scored (horizon passed): 9311. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.573 | 210 | 20.0% | 12.8% | -38 bp/trade |
| DownScout | 0.666 | 121 | 41.3% | 16.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 9.1% | 3606 |
| UpScout | 10% to 20% | 14.9% | 5164 |
| UpScout | 20% to 30% | 19.5% | 472 |
| DownScout | up to 10% | 9.8% | 3495 |
| DownScout | 10% to 20% | 17.2% | 5044 |
| DownScout | 20% to 30% | 38.7% | 742 |

## Latest call (2026-12-31T03:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 18% | 7% | 0% | 23% |  |
| ATOMUSDT | 16% | 9% | 0% | 24% |  |
| BNBUSDT | 15% | 8% | 0% | 24% |  |
| BTCUSDT | 12% | 5% | 0% | 22% |  |
| AVAXUSDT | 12% | 6% | 0% | 24% |  |
| XRPUSDT | 12% | 6% | 0% | 24% |  |
| 1000PEPEUSDT | 12% | 6% | 27% | 0% |  |
| ADAUSDT | 12% | 6% | 0% | 21% |  |
| ETHUSDT | 11% | 5% | 0% | 21% |  |
| LTCUSDT | 11% | 6% | 0% | 22% |  |
| ETCUSDT | 11% | 6% | 0% | 22% |  |
| SUIUSDT | 11% | 7% | 0% | 24% |  |
| SEIUSDT | 11% | 6% | 0% | 24% |  |
| XLMUSDT | 11% | 6% | 0% | 23% |  |
| NEARUSDT | 11% | 8% | 0% | 25% |  |
| HBARUSDT | 11% | 6% | 0% | 22% |  |
| SOLUSDT | 11% | 6% | 0% | 22% |  |
| AAVEUSDT | 11% | 5% | 0% | 22% |  |
| BCHUSDT | 10% | 6% | 0% | 23% |  |
| LINKUSDT | 10% | 5% | 0% | 22% |  |
| DOGEUSDT | 10% | 6% | 0% | 23% |  |
| INJUSDT | 10% | 6% | 0% | 23% |  |
| UNIUSDT | 10% | 5% | 0% | 23% |  |
| APTUSDT | 10% | 6% | 0% | 23% |  |
| ARBUSDT | 9% | 6% | 0% | 22% |  |
| DOTUSDT | 9% | 6% | 0% | 22% |  |
| OPUSDT | 9% | 5% | 0% | 24% |  |
| FILUSDT | 9% | 6% | 0% | 21% |  |
| TIAUSDT | 8% | 6% | 0% | 23% |  |
| WIFUSDT | 7% | 6% | 0% | 23% |  |
