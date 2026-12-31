# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 04:01 UTC. Predictions so far: 8569; scored (horizon passed): 7848. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.597 | 63 | 15.9% | 8.4% | +11 bp/trade |
| DownScout | 0.660 | 94 | 9.6% | 15.8% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 10.2% | 4905 |
| UpScout | 20% to 30% | 10.2% | 1028 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.0% | 4827 |
| DownScout | 20% to 30% | 30.8% | 601 |

## Latest call (2026-12-31T03:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 31% | 20% | 0% | 29% | UP |
| 1000PEPEUSDT | 29% | 15% | 0% | 28% | UP |
| ADAUSDT | 28% | 16% | 0% | 28% |  |
| NEARUSDT | 27% | 15% | 0% | 25% |  |
| BNBUSDT | 26% | 20% | 0% | 31% |  |
| SUIUSDT | 24% | 18% | 0% | 29% |  |
| LINKUSDT | 24% | 13% | 0% | 27% |  |
| LTCUSDT | 23% | 15% | 0% | 26% |  |
| XLMUSDT | 22% | 17% | 0% | 29% |  |
| TRXUSDT | 22% | 17% | 0% | 31% |  |
| DOGEUSDT | 22% | 14% | 0% | 26% |  |
| ETCUSDT | 22% | 14% | 0% | 25% |  |
| APTUSDT | 21% | 13% | 0% | 27% |  |
| ARBUSDT | 21% | 12% | 0% | 25% |  |
| HBARUSDT | 21% | 14% | 0% | 30% |  |
| SEIUSDT | 21% | 14% | 0% | 28% |  |
| AVAXUSDT | 21% | 15% | 0% | 28% |  |
| BCHUSDT | 20% | 15% | 0% | 29% |  |
| DOTUSDT | 20% | 12% | 0% | 26% |  |
| OPUSDT | 20% | 13% | 0% | 27% |  |
| AAVEUSDT | 19% | 13% | 0% | 26% |  |
| XRPUSDT | 18% | 14% | 0% | 29% |  |
| INJUSDT | 18% | 14% | 0% | 27% |  |
| UNIUSDT | 17% | 13% | 0% | 24% |  |
| ETHUSDT | 17% | 17% | 0% | 28% |  |
| SOLUSDT | 17% | 14% | 0% | 31% |  |
| BTCUSDT | 17% | 17% | 0% | 29% |  |
| FILUSDT | 17% | 14% | 0% | 26% |  |
| WIFUSDT | 16% | 12% | 23% | 0% |  |
| TIAUSDT | 15% | 13% | 0% | 28% |  |
