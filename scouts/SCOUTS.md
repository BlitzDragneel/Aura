# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 12:01 UTC. Predictions so far: 8809; scored (horizon passed): 8088. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.629 | 80 | 28.7% | 9.9% | +68 bp/trade |
| DownScout | 0.650 | 94 | 9.6% | 15.3% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.3% | 4994 |
| UpScout | 20% to 30% | 14.3% | 1168 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.2% | 5049 |
| DownScout | 20% to 30% | 29.9% | 619 |

## Latest call (2026-12-31T11:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 36% | 17% | 0% | 26% | UP |
| TRXUSDT | 25% | 15% | 35% | 0% |  |
| LTCUSDT | 24% | 13% | 0% | 26% |  |
| SEIUSDT | 24% | 13% | 0% | 28% |  |
| ADAUSDT | 23% | 14% | 0% | 27% |  |
| NEARUSDT | 22% | 12% | 0% | 24% |  |
| DOGEUSDT | 22% | 12% | 0% | 26% |  |
| APTUSDT | 21% | 14% | 0% | 29% |  |
| SUIUSDT | 21% | 14% | 0% | 28% |  |
| XRPUSDT | 21% | 15% | 0% | 25% |  |
| TIAUSDT | 21% | 14% | 0% | 29% |  |
| BNBUSDT | 21% | 15% | 0% | 28% |  |
| ARBUSDT | 20% | 16% | 0% | 31% |  |
| BCHUSDT | 20% | 15% | 0% | 28% |  |
| ETHUSDT | 20% | 15% | 0% | 23% |  |
| BTCUSDT | 20% | 15% | 0% | 26% |  |
| ETCUSDT | 20% | 12% | 0% | 25% |  |
| SOLUSDT | 19% | 15% | 0% | 28% |  |
| LINKUSDT | 19% | 13% | 0% | 26% |  |
| XLMUSDT | 18% | 16% | 0% | 30% |  |
| AVAXUSDT | 18% | 14% | 0% | 30% |  |
| 1000PEPEUSDT | 17% | 14% | 0% | 23% |  |
| FILUSDT | 17% | 13% | 0% | 29% |  |
| INJUSDT | 16% | 13% | 0% | 26% |  |
| HBARUSDT | 16% | 15% | 0% | 28% |  |
| OPUSDT | 16% | 13% | 0% | 21% |  |
| AAVEUSDT | 16% | 12% | 0% | 25% |  |
| UNIUSDT | 15% | 14% | 0% | 24% |  |
| WIFUSDT | 15% | 14% | 0% | 30% |  |
| DOTUSDT | 15% | 14% | 0% | 27% |  |
