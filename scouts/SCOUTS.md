# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 14:01 UTC. Predictions so far: 8869; scored (horizon passed): 8148. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.634 | 83 | 31.3% | 10.1% | +76 bp/trade |
| DownScout | 0.648 | 94 | 9.6% | 15.2% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.5% | 5023 |
| UpScout | 20% to 30% | 15.1% | 1197 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.0% | 5109 |
| DownScout | 20% to 30% | 29.9% | 619 |

## Latest call (2026-12-31T13:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 35% | 16% | 0% | 26% | UP |
| SOLUSDT | 28% | 16% | 0% | 27% |  |
| TRXUSDT | 25% | 15% | 37% | 0% |  |
| ADAUSDT | 24% | 14% | 0% | 24% |  |
| LTCUSDT | 23% | 12% | 0% | 22% |  |
| XLMUSDT | 22% | 17% | 0% | 26% |  |
| ETCUSDT | 22% | 15% | 0% | 24% |  |
| SUIUSDT | 22% | 14% | 0% | 25% |  |
| NEARUSDT | 20% | 14% | 0% | 23% |  |
| ARBUSDT | 20% | 17% | 0% | 25% |  |
| DOGEUSDT | 20% | 12% | 0% | 22% |  |
| 1000PEPEUSDT | 20% | 16% | 24% | 0% |  |
| APTUSDT | 20% | 13% | 0% | 24% |  |
| LINKUSDT | 20% | 13% | 0% | 25% |  |
| XRPUSDT | 20% | 15% | 0% | 22% |  |
| SEIUSDT | 19% | 13% | 0% | 24% |  |
| BNBUSDT | 19% | 14% | 0% | 23% |  |
| BTCUSDT | 19% | 14% | 0% | 23% |  |
| BCHUSDT | 18% | 14% | 0% | 25% |  |
| ETHUSDT | 17% | 14% | 0% | 22% |  |
| AVAXUSDT | 17% | 13% | 0% | 25% |  |
| HBARUSDT | 17% | 15% | 0% | 23% |  |
| TIAUSDT | 16% | 14% | 0% | 26% |  |
| INJUSDT | 16% | 12% | 0% | 23% |  |
| FILUSDT | 16% | 13% | 0% | 25% |  |
| AAVEUSDT | 15% | 12% | 0% | 22% |  |
| OPUSDT | 15% | 13% | 23% | 0% |  |
| WIFUSDT | 15% | 14% | 0% | 27% |  |
| UNIUSDT | 14% | 12% | 0% | 23% |  |
| DOTUSDT | 13% | 13% | 0% | 24% |  |
