# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-28 22:01 UTC. Predictions so far: 6949; scored (horizon passed): 6228. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.591 | 53 | 15.1% | 6.2% | +3 bp/trade |
| DownScout | 0.699 | 94 | 9.6% | 18.9% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.6% | 3589 |
| UpScout | 20% to 30% | 7.6% | 727 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 24.7% | 3283 |
| DownScout | 20% to 30% | 34.3% | 530 |

## Latest call (2026-12-28T21:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 14% | 38% | 0% |  |
| SEIUSDT | 23% | 15% | 32% | 0% |  |
| APTUSDT | 20% | 12% | 31% | 0% |  |
| LTCUSDT | 20% | 13% | 31% | 0% |  |
| ATOMUSDT | 20% | 14% | 28% | 0% |  |
| DOTUSDT | 19% | 12% | 29% | 0% |  |
| XLMUSDT | 19% | 15% | 27% | 0% |  |
| FILUSDT | 19% | 13% | 32% | 0% |  |
| LINKUSDT | 18% | 15% | 34% | 0% |  |
| AVAXUSDT | 18% | 14% | 29% | 0% |  |
| ARBUSDT | 18% | 12% | 25% | 0% |  |
| SUIUSDT | 18% | 15% | 27% | 0% |  |
| 1000PEPEUSDT | 17% | 12% | 33% | 0% |  |
| ETHUSDT | 17% | 13% | 0% | 21% |  |
| ETCUSDT | 17% | 15% | 30% | 0% |  |
| BTCUSDT | 16% | 13% | 0% | 21% |  |
| HBARUSDT | 16% | 13% | 27% | 0% |  |
| DOGEUSDT | 15% | 15% | 26% | 0% |  |
| OPUSDT | 15% | 13% | 25% | 0% |  |
| TIAUSDT | 15% | 12% | 29% | 0% |  |
| WIFUSDT | 14% | 12% | 28% | 0% |  |
| SOLUSDT | 14% | 12% | 0% | 22% |  |
| ADAUSDT | 14% | 12% | 27% | 0% |  |
| AAVEUSDT | 14% | 11% | 28% | 0% |  |
| XRPUSDT | 14% | 14% | 28% | 0% |  |
| BNBUSDT | 14% | 13% | 0% | 21% |  |
| BCHUSDT | 13% | 12% | 23% | 0% |  |
| NEARUSDT | 13% | 10% | 0% | 21% |  |
| UNIUSDT | 13% | 10% | 0% | 22% |  |
| INJUSDT | 11% | 12% | 27% | 0% |  |
