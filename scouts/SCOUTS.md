# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 08:01 UTC. Predictions so far: 7249; scored (horizon passed): 6528. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.582 | 53 | 15.1% | 6.1% | +3 bp/trade |
| DownScout | 0.683 | 94 | 9.6% | 18.4% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.5% | 3843 |
| UpScout | 20% to 30% | 7.1% | 773 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 23.5% | 3535 |
| DownScout | 20% to 30% | 31.8% | 578 |

## Latest call (2026-12-29T07:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LTCUSDT | 30% | 15% | 36% | 0% | UP |
| TRXUSDT | 27% | 17% | 0% | 23% |  |
| AVAXUSDT | 24% | 15% | 0% | 24% |  |
| APTUSDT | 24% | 13% | 0% | 23% |  |
| ETCUSDT | 23% | 15% | 0% | 27% |  |
| DOTUSDT | 23% | 13% | 0% | 24% |  |
| ADAUSDT | 22% | 15% | 0% | 23% |  |
| XLMUSDT | 22% | 14% | 0% | 24% |  |
| SEIUSDT | 20% | 13% | 0% | 22% |  |
| XRPUSDT | 19% | 14% | 0% | 26% |  |
| DOGEUSDT | 19% | 15% | 0% | 29% |  |
| ATOMUSDT | 19% | 13% | 0% | 21% |  |
| SUIUSDT | 19% | 14% | 0% | 24% |  |
| 1000PEPEUSDT | 19% | 16% | 0% | 27% |  |
| LINKUSDT | 18% | 14% | 0% | 22% |  |
| SOLUSDT | 18% | 18% | 0% | 27% |  |
| UNIUSDT | 18% | 14% | 0% | 25% |  |
| AAVEUSDT | 18% | 14% | 0% | 26% |  |
| ETHUSDT | 17% | 17% | 0% | 25% |  |
| WIFUSDT | 17% | 12% | 0% | 24% |  |
| BCHUSDT | 17% | 16% | 0% | 27% |  |
| FILUSDT | 17% | 13% | 0% | 24% |  |
| ARBUSDT | 16% | 13% | 0% | 22% |  |
| TIAUSDT | 16% | 12% | 0% | 22% |  |
| HBARUSDT | 16% | 13% | 0% | 22% |  |
| BNBUSDT | 15% | 16% | 0% | 28% |  |
| OPUSDT | 15% | 13% | 0% | 25% |  |
| BTCUSDT | 14% | 16% | 0% | 31% |  |
| INJUSDT | 14% | 13% | 0% | 28% |  |
| NEARUSDT | 14% | 11% | 0% | 23% |  |
