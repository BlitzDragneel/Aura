# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2027-01-02 03:45 UTC. Predictions so far: 11081; scored (horizon passed): 10901. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.567 | 215 | 19.5% | 11.7% | -38 bp/trade |
| DownScout | 0.673 | 123 | 41.5% | 17.3% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 4301 |
| UpScout | 10% to 20% | 13.2% | 6031 |
| UpScout | 20% to 30% | 18.4% | 499 |
| DownScout | up to 10% | 9.9% | 4352 |
| DownScout | 10% to 20% | 19.9% | 5727 |
| DownScout | 20% to 30% | 39.0% | 792 |

## Latest call (2027-01-02T03:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 9% | 16% | 28% | 0% |  |
| XRPUSDT | 9% | 12% | 27% | 0% |  |
| LTCUSDT | 8% | 11% | 26% | 0% |  |
| BTCUSDT | 7% | 7% | 0% | 22% |  |
| BNBUSDT | 7% | 8% | 0% | 24% |  |
| BCHUSDT | 7% | 8% | 24% | 0% |  |
| INJUSDT | 7% | 9% | 26% | 0% |  |
| AVAXUSDT | 6% | 9% | 24% | 0% |  |
| WIFUSDT | 6% | 9% | 26% | 0% |  |
| FILUSDT | 6% | 6% | 0% | 22% |  |
| UNIUSDT | 6% | 8% | 25% | 0% |  |
| OPUSDT | 6% | 8% | 24% | 0% |  |
| HBARUSDT | 6% | 8% | 0% | 21% |  |
| XLMUSDT | 6% | 10% | 23% | 0% |  |
| SEIUSDT | 6% | 8% | 24% | 0% |  |
| ETHUSDT | 5% | 8% | 0% | 22% |  |
| ARBUSDT | 5% | 9% | 24% | 0% |  |
| DOGEUSDT | 5% | 7% | 0% | 24% |  |
| LINKUSDT | 5% | 7% | 0% | 25% |  |
| SOLUSDT | 5% | 9% | 25% | 0% |  |
| TIAUSDT | 5% | 8% | 22% | 0% |  |
| NEARUSDT | 5% | 9% | 21% | 0% |  |
| APTUSDT | 5% | 8% | 20% | 0% |  |
| ETCUSDT | 5% | 8% | 20% | 0% |  |
| AAVEUSDT | 5% | 8% | 26% | 0% |  |
| SUIUSDT | 5% | 8% | 22% | 0% |  |
| ATOMUSDT | 5% | 9% | 20% | 0% |  |
| DOTUSDT | 4% | 8% | 23% | 0% |  |
| 1000PEPEUSDT | 4% | 7% | 18% | 0% |  |
| ADAUSDT | 4% | 6% | 21% | 0% |  |
