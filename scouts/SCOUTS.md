# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 02:01 UTC. Predictions so far: 7069; scored (horizon passed): 6348. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.584 | 53 | 15.1% | 6.0% | +3 bp/trade |
| DownScout | 0.693 | 94 | 9.6% | 18.8% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.4% | 3682 |
| UpScout | 20% to 30% | 7.3% | 754 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 24.4% | 3379 |
| DownScout | 20% to 30% | 33.2% | 554 |

## Latest call (2026-12-29T01:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 26% | 16% | 0% | 22% |  |
| LTCUSDT | 25% | 15% | 34% | 0% |  |
| XLMUSDT | 23% | 14% | 0% | 25% |  |
| DOTUSDT | 21% | 12% | 0% | 17% |  |
| APTUSDT | 21% | 13% | 0% | 23% |  |
| BCHUSDT | 21% | 15% | 0% | 28% |  |
| AAVEUSDT | 20% | 14% | 0% | 26% |  |
| UNIUSDT | 20% | 15% | 0% | 27% |  |
| HBARUSDT | 20% | 13% | 0% | 25% |  |
| ATOMUSDT | 20% | 14% | 27% | 0% |  |
| FILUSDT | 19% | 13% | 0% | 27% |  |
| LINKUSDT | 19% | 14% | 0% | 24% |  |
| SEIUSDT | 19% | 14% | 0% | 25% |  |
| ARBUSDT | 19% | 13% | 0% | 23% |  |
| AVAXUSDT | 19% | 15% | 0% | 24% |  |
| 1000PEPEUSDT | 19% | 15% | 0% | 24% |  |
| ETHUSDT | 19% | 15% | 0% | 28% |  |
| ETCUSDT | 18% | 16% | 25% | 27% |  |
| ADAUSDT | 18% | 13% | 0% | 24% |  |
| BNBUSDT | 18% | 16% | 0% | 27% |  |
| SOLUSDT | 18% | 14% | 0% | 28% |  |
| SUIUSDT | 18% | 15% | 0% | 26% |  |
| WIFUSDT | 17% | 13% | 27% | 0% |  |
| XRPUSDT | 17% | 13% | 0% | 22% |  |
| OPUSDT | 17% | 12% | 0% | 29% |  |
| BTCUSDT | 17% | 17% | 0% | 26% |  |
| TIAUSDT | 17% | 12% | 0% | 26% |  |
| DOGEUSDT | 17% | 14% | 0% | 23% |  |
| NEARUSDT | 15% | 12% | 0% | 25% |  |
| INJUSDT | 14% | 12% | 0% | 27% |  |
