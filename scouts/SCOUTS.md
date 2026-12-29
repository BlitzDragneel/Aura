# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 13:01 UTC. Predictions so far: 7399; scored (horizon passed): 6678. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 53 | 15.1% | 6.3% | +3 bp/trade |
| DownScout | 0.676 | 94 | 9.6% | 18.0% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.8% | 3985 |
| UpScout | 20% to 30% | 7.3% | 781 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 22.6% | 3683 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T12:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 25% | 19% | 0% | 26% |  |
| XLMUSDT | 24% | 15% | 29% | 0% |  |
| ETCUSDT | 23% | 15% | 0% | 27% |  |
| LTCUSDT | 22% | 15% | 0% | 24% |  |
| DOGEUSDT | 21% | 13% | 28% | 0% |  |
| FILUSDT | 19% | 15% | 0% | 24% |  |
| SEIUSDT | 19% | 14% | 0% | 23% |  |
| 1000PEPEUSDT | 19% | 17% | 0% | 28% |  |
| LINKUSDT | 19% | 14% | 0% | 23% |  |
| APTUSDT | 18% | 14% | 0% | 23% |  |
| ATOMUSDT | 18% | 13% | 0% | 22% |  |
| ARBUSDT | 17% | 13% | 0% | 24% |  |
| OPUSDT | 17% | 16% | 0% | 26% |  |
| UNIUSDT | 16% | 18% | 0% | 26% |  |
| AVAXUSDT | 16% | 17% | 0% | 28% |  |
| AAVEUSDT | 16% | 16% | 0% | 26% |  |
| TIAUSDT | 16% | 13% | 0% | 25% |  |
| WIFUSDT | 16% | 14% | 0% | 24% |  |
| SOLUSDT | 16% | 16% | 0% | 27% |  |
| ADAUSDT | 16% | 15% | 0% | 24% |  |
| XRPUSDT | 16% | 14% | 28% | 0% |  |
| SUIUSDT | 15% | 15% | 0% | 24% |  |
| DOTUSDT | 15% | 13% | 0% | 23% |  |
| BNBUSDT | 14% | 18% | 0% | 31% |  |
| ETHUSDT | 14% | 17% | 21% | 0% |  |
| BCHUSDT | 13% | 14% | 0% | 23% |  |
| NEARUSDT | 13% | 13% | 0% | 24% |  |
| INJUSDT | 13% | 15% | 0% | 28% |  |
| HBARUSDT | 13% | 12% | 0% | 24% |  |
| BTCUSDT | 12% | 16% | 21% | 0% |  |
