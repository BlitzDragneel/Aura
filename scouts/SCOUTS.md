# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 00:15 UTC. Predictions so far: 9169; scored (horizon passed): 8448. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.625 | 102 | 25.5% | 10.0% | +61 bp/trade |
| DownScout | 0.640 | 94 | 9.6% | 14.9% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.3% | 5189 |
| UpScout | 20% to 30% | 14.6% | 1319 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 16.4% | 5396 |
| DownScout | 20% to 30% | 29.6% | 632 |

## Latest call (2026-12-31T23:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 19% | 0% | 30% |  |
| FILUSDT | 19% | 23% | 28% | 0% |  |
| ETHUSDT | 19% | 19% | 28% | 0% |  |
| AAVEUSDT | 17% | 16% | 24% | 0% |  |
| ATOMUSDT | 17% | 21% | 27% | 0% |  |
| SOLUSDT | 16% | 19% | 26% | 0% |  |
| XLMUSDT | 16% | 23% | 25% | 0% |  |
| XRPUSDT | 16% | 20% | 25% | 0% |  |
| SUIUSDT | 15% | 19% | 26% | 0% |  |
| WIFUSDT | 15% | 18% | 22% | 0% |  |
| BCHUSDT | 15% | 18% | 29% | 0% |  |
| BNBUSDT | 15% | 17% | 29% | 0% |  |
| BTCUSDT | 15% | 17% | 27% | 0% |  |
| ADAUSDT | 14% | 20% | 25% | 0% |  |
| DOGEUSDT | 14% | 19% | 25% | 0% |  |
| SEIUSDT | 14% | 19% | 26% | 0% |  |
| NEARUSDT | 14% | 17% | 24% | 0% |  |
| LTCUSDT | 14% | 19% | 27% | 0% |  |
| UNIUSDT | 13% | 16% | 24% | 0% |  |
| LINKUSDT | 13% | 20% | 22% | 0% |  |
| ETCUSDT | 13% | 20% | 24% | 0% |  |
| TIAUSDT | 13% | 17% | 22% | 0% |  |
| INJUSDT | 12% | 17% | 20% | 0% |  |
| HBARUSDT | 12% | 23% | 23% | 0% |  |
| AVAXUSDT | 12% | 22% | 22% | 0% |  |
| ARBUSDT | 11% | 23% | 22% | 0% |  |
| 1000PEPEUSDT | 11% | 19% | 19% | 0% |  |
| DOTUSDT | 11% | 20% | 19% | 0% |  |
| APTUSDT | 10% | 20% | 20% | 0% |  |
| OPUSDT | 10% | 18% | 18% | 0% |  |
