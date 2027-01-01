# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-01 04:01 UTC. Predictions so far: 10301; scored (horizon passed): 10121. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.577 | 210 | 20.0% | 12.0% | -38 bp/trade |
| DownScout | 0.679 | 122 | 41.0% | 16.7% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.5% | 3922 |
| UpScout | 10% to 20% | 13.8% | 5654 |
| UpScout | 20% to 30% | 19.3% | 476 |
| DownScout | up to 10% | 9.5% | 3950 |
| DownScout | 10% to 20% | 18.8% | 5376 |
| DownScout | 20% to 30% | 39.7% | 765 |

## Latest call (2027-01-01T03:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 15% | 10% | 0% | 22% |  |
| FILUSDT | 13% | 11% | 0% | 27% |  |
| BNBUSDT | 9% | 9% | 0% | 23% |  |
| SOLUSDT | 8% | 7% | 0% | 18% |  |
| WIFUSDT | 8% | 7% | 0% | 20% |  |
| ETHUSDT | 7% | 8% | 20% | 0% |  |
| TIAUSDT | 7% | 9% | 0% | 24% |  |
| INJUSDT | 7% | 8% | 0% | 25% |  |
| UNIUSDT | 7% | 7% | 0% | 24% |  |
| ADAUSDT | 7% | 8% | 20% | 0% |  |
| LTCUSDT | 7% | 8% | 0% | 22% |  |
| ETCUSDT | 7% | 7% | 0% | 20% |  |
| BCHUSDT | 7% | 7% | 0% | 19% |  |
| AAVEUSDT | 7% | 7% | 21% | 0% |  |
| SEIUSDT | 7% | 8% | 0% | 23% |  |
| BTCUSDT | 7% | 7% | 20% | 0% |  |
| SUIUSDT | 6% | 6% | 20% | 0% |  |
| XLMUSDT | 6% | 6% | 0% | 17% |  |
| LINKUSDT | 6% | 6% | 21% | 0% |  |
| HBARUSDT | 6% | 7% | 22% | 0% |  |
| APTUSDT | 6% | 6% | 0% | 18% |  |
| AVAXUSDT | 6% | 7% | 21% | 0% |  |
| 1000PEPEUSDT | 6% | 6% | 0% | 17% |  |
| DOGEUSDT | 6% | 6% | 0% | 19% |  |
| XRPUSDT | 6% | 6% | 0% | 17% |  |
| NEARUSDT | 6% | 6% | 18% | 0% |  |
| OPUSDT | 6% | 5% | 0% | 16% |  |
| ATOMUSDT | 5% | 5% | 0% | 19% |  |
| ARBUSDT | 5% | 6% | 20% | 0% |  |
| DOTUSDT | 5% | 5% | 0% | 18% |  |
