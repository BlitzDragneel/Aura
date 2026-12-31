# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-31 13:01 UTC. Predictions so far: 9761; scored (horizon passed): 9611. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.575 | 210 | 20.0% | 12.6% | -38 bp/trade |
| DownScout | 0.663 | 121 | 41.3% | 16.1% | -18 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.9% | 3694 |
| UpScout | 10% to 20% | 14.5% | 5374 |
| UpScout | 20% to 30% | 19.4% | 474 |
| DownScout | up to 10% | 10.0% | 3739 |
| DownScout | 10% to 20% | 17.2% | 5099 |
| DownScout | 20% to 30% | 38.8% | 743 |

## Latest call (2026-12-31T12:45 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| SOLUSDT | 21% | 24% | 0% | 38% | TURN↓ |
| ATOMUSDT | 18% | 18% | 30% | 0% |  |
| LTCUSDT | 17% | 18% | 0% | 30% |  |
| TRXUSDT | 17% | 26% | 0% | 36% | DOWN |
| ADAUSDT | 16% | 20% | 0% | 33% |  |
| SUIUSDT | 16% | 21% | 0% | 36% |  |
| BNBUSDT | 15% | 17% | 0% | 30% |  |
| ETCUSDT | 15% | 21% | 0% | 35% |  |
| SEIUSDT | 15% | 15% | 0% | 30% |  |
| 1000PEPEUSDT | 14% | 21% | 0% | 40% | TURN↓ |
| INJUSDT | 14% | 15% | 0% | 33% |  |
| NEARUSDT | 14% | 20% | 0% | 35% |  |
| XRPUSDT | 14% | 24% | 26% | 0% |  |
| TIAUSDT | 13% | 19% | 0% | 35% |  |
| AVAXUSDT | 13% | 21% | 25% | 0% |  |
| XLMUSDT | 13% | 23% | 0% | 41% | TURN↓ |
| LINKUSDT | 13% | 19% | 0% | 37% |  |
| DOGEUSDT | 13% | 19% | 27% | 0% |  |
| BTCUSDT | 13% | 16% | 0% | 30% |  |
| ETHUSDT | 13% | 15% | 0% | 29% |  |
| BCHUSDT | 12% | 17% | 23% | 0% |  |
| FILUSDT | 12% | 17% | 23% | 0% |  |
| APTUSDT | 12% | 18% | 0% | 33% |  |
| DOTUSDT | 12% | 17% | 22% | 0% |  |
| UNIUSDT | 12% | 17% | 0% | 33% |  |
| ARBUSDT | 11% | 19% | 25% | 0% |  |
| AAVEUSDT | 11% | 12% | 0% | 34% |  |
| HBARUSDT | 11% | 19% | 23% | 0% |  |
| OPUSDT | 11% | 12% | 0% | 30% |  |
| WIFUSDT | 8% | 12% | 0% | 24% |  |
