# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 21:01 UTC. Predictions so far: 7639; scored (horizon passed): 6918. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 53 | 15.1% | 6.6% | +3 bp/trade |
| DownScout | 0.674 | 94 | 9.6% | 17.4% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.0% | 4191 |
| UpScout | 20% to 30% | 8.1% | 815 |
| DownScout | up to 10% | 7.8% | 2350 |
| DownScout | 10% to 20% | 21.2% | 3920 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T20:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 24% | 19% | 0% | 28% |  |
| WIFUSDT | 22% | 17% | 0% | 26% |  |
| ETCUSDT | 21% | 14% | 32% | 0% |  |
| SEIUSDT | 20% | 13% | 38% | 0% |  |
| DOGEUSDT | 20% | 13% | 33% | 0% |  |
| LTCUSDT | 19% | 13% | 0% | 24% |  |
| XLMUSDT | 19% | 14% | 29% | 0% |  |
| APTUSDT | 19% | 14% | 34% | 0% |  |
| FILUSDT | 19% | 14% | 0% | 27% |  |
| AVAXUSDT | 18% | 14% | 29% | 0% |  |
| ADAUSDT | 17% | 14% | 33% | 0% |  |
| NEARUSDT | 17% | 14% | 0% | 25% |  |
| LINKUSDT | 16% | 14% | 28% | 0% |  |
| ATOMUSDT | 16% | 13% | 30% | 0% |  |
| SUIUSDT | 16% | 14% | 31% | 0% |  |
| 1000PEPEUSDT | 16% | 14% | 36% | 0% |  |
| TIAUSDT | 15% | 13% | 33% | 0% |  |
| ARBUSDT | 15% | 14% | 26% | 0% |  |
| OPUSDT | 14% | 15% | 34% | 0% |  |
| BNBUSDT | 14% | 15% | 29% | 0% |  |
| DOTUSDT | 14% | 13% | 28% | 0% |  |
| XRPUSDT | 14% | 15% | 28% | 0% |  |
| SOLUSDT | 13% | 17% | 26% | 0% |  |
| INJUSDT | 13% | 13% | 30% | 0% |  |
| HBARUSDT | 13% | 14% | 30% | 0% |  |
| ETHUSDT | 13% | 15% | 28% | 0% |  |
| BTCUSDT | 12% | 15% | 26% | 0% |  |
| UNIUSDT | 12% | 16% | 25% | 0% |  |
| AAVEUSDT | 12% | 14% | 23% | 0% |  |
| BCHUSDT | 11% | 14% | 24% | 0% |  |
