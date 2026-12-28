# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-28 07:56 UTC. Predictions so far: 7151; scored (horizon passed): 7001. Current models trained to 2026-11-03; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.


Prospective paper markouts: prospective_fastup_summary.json (separate hashed model cohorts; no real fills).
| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.586 | 187 | 20.3% | 10.5% | -46 bp/trade |
| DownScout | 0.700 | 113 | 44.2% | 17.3% | -15 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 8.0% | 3306 |
| UpScout | 10% to 20% | 12.0% | 3272 |
| UpScout | 20% to 30% | 20.1% | 354 |
| DownScout | up to 10% | 9.7% | 3207 |
| DownScout | 10% to 20% | 19.9% | 3151 |
| DownScout | 20% to 30% | 44.0% | 614 |

## Latest call (2026-12-28T07:30 UTC)

| coin | says up move 4h | says down move 4h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ARBUSDT | 27% | 19% | 39% | 0% | UP TURN↑ |
| TRXUSDT | 26% | 16% | 42% | 0% | UP TURN↑ |
| OPUSDT | 26% | 16% | 37% | 0% | UP |
| 1000PEPEUSDT | 25% | 13% | 0% | 26% | UP |
| LINKUSDT | 25% | 16% | 39% | 0% | UP TURN↑ |
| HBARUSDT | 25% | 12% | 38% | 0% | UP TURN↑ |
| ADAUSDT | 25% | 13% | 39% | 0% | UP TURN↑ |
| ATOMUSDT | 25% | 17% | 38% | 0% | UP TURN↑ |
| DOTUSDT | 25% | 15% | 37% | 0% | UP TURN↑ |
| APTUSDT | 25% | 15% | 37% | 0% | UP TURN↑ |
| ETCUSDT | 25% | 17% | 38% | 0% | UP TURN↑ |
| BCHUSDT | 25% | 18% | 39% | 0% | UP TURN↑ |
| FILUSDT | 25% | 12% | 38% | 0% | UP TURN↑ |
| XRPUSDT | 25% | 17% | 39% | 0% | UP TURN↑ |
| SEIUSDT | 24% | 17% | 38% | 0% | UP TURN↑ |
| SUIUSDT | 24% | 14% | 37% | 0% | UP |
| LTCUSDT | 24% | 18% | 37% | 0% |  |
| BNBUSDT | 24% | 21% | 38% | 0% | TURN↑ |
| DOGEUSDT | 24% | 16% | 37% | 0% | TURN↑ |
| AVAXUSDT | 24% | 17% | 38% | 0% | TURN↑ |
| XLMUSDT | 24% | 14% | 39% | 0% | TURN↑ |
| AAVEUSDT | 24% | 15% | 38% | 0% | TURN↑ |
| TIAUSDT | 24% | 15% | 37% | 0% | TURN↑ |
| NEARUSDT | 24% | 13% | 35% | 0% |  |
| WIFUSDT | 23% | 12% | 38% | 0% | TURN↑ |
| ETHUSDT | 23% | 18% | 38% | 0% | TURN↑ |
| SOLUSDT | 23% | 15% | 38% | 0% | TURN↑ |
| BTCUSDT | 23% | 16% | 39% | 0% | TURN↑ |
| INJUSDT | 23% | 14% | 37% | 0% |  |
| UNIUSDT | 20% | 11% | 37% | 0% |  |
