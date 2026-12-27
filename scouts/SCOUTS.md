# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-27 18:01 UTC. Predictions so far: 6109; scored (horizon passed): 5388. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.590 | 53 | 15.1% | 7.1% | +3 bp/trade |
| DownScout | 0.645 | 92 | 7.6% | 14.8% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 3.2% | 1610 |
| UpScout | 10% to 20% | 8.8% | 3099 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 8.3% | 2206 |
| DownScout | 10% to 20% | 18.5% | 2652 |
| DownScout | 20% to 30% | 26.0% | 462 |

## Latest call (2026-12-27T17:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 23% | 21% | 0% | 30% |  |
| BNBUSDT | 22% | 19% | 0% | 41% | TURN↓ |
| BTCUSDT | 21% | 19% | 0% | 35% |  |
| ETHUSDT | 20% | 19% | 0% | 39% | TURN↓ |
| BCHUSDT | 19% | 19% | 0% | 41% | TURN↓ |
| LTCUSDT | 19% | 15% | 0% | 37% |  |
| UNIUSDT | 19% | 12% | 0% | 30% |  |
| XLMUSDT | 18% | 27% | 0% | 41% | TURN↓ |
| XRPUSDT | 17% | 21% | 0% | 32% |  |
| OPUSDT | 17% | 23% | 0% | 41% | TURN↓ |
| AAVEUSDT | 17% | 19% | 0% | 41% | TURN↓ |
| LINKUSDT | 16% | 20% | 0% | 43% | TURN↓ |
| INJUSDT | 16% | 19% | 0% | 36% |  |
| NEARUSDT | 16% | 18% | 21% | 0% |  |
| ADAUSDT | 15% | 16% | 0% | 31% |  |
| FILUSDT | 14% | 16% | 0% | 38% |  |
| SOLUSDT | 14% | 19% | 0% | 39% | TURN↓ |
| DOGEUSDT | 14% | 19% | 0% | 29% |  |
| SUIUSDT | 14% | 20% | 0% | 37% |  |
| AVAXUSDT | 13% | 18% | 0% | 31% |  |
| TIAUSDT | 13% | 17% | 0% | 34% |  |
| APTUSDT | 13% | 17% | 0% | 33% |  |
| SEIUSDT | 13% | 18% | 0% | 30% |  |
| HBARUSDT | 13% | 15% | 0% | 32% |  |
| 1000PEPEUSDT | 13% | 20% | 0% | 35% |  |
| DOTUSDT | 13% | 24% | 0% | 33% |  |
| ETCUSDT | 12% | 24% | 0% | 41% | TURN↓ |
| ARBUSDT | 12% | 15% | 21% | 0% |  |
| ATOMUSDT | 12% | 19% | 0% | 28% |  |
| WIFUSDT | 11% | 21% | 0% | 38% | TURN↓ |
