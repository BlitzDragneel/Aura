# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 11:01 UTC. Predictions so far: 8059; scored (horizon passed): 7338. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 61 | 13.1% | 6.7% | -1 bp/trade |
| DownScout | 0.671 | 94 | 9.6% | 16.9% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.2% | 4506 |
| UpScout | 20% to 30% | 7.4% | 918 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 20.0% | 4335 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T10:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 36% | 16% | 0% | 24% | UP |
| ETCUSDT | 28% | 16% | 0% | 24% |  |
| LTCUSDT | 27% | 17% | 0% | 23% |  |
| APTUSDT | 26% | 15% | 0% | 24% |  |
| ARBUSDT | 25% | 15% | 0% | 24% |  |
| LINKUSDT | 25% | 16% | 0% | 23% |  |
| SEIUSDT | 25% | 16% | 0% | 24% |  |
| OPUSDT | 24% | 18% | 0% | 27% |  |
| TIAUSDT | 22% | 16% | 0% | 26% |  |
| DOTUSDT | 22% | 15% | 0% | 23% |  |
| TRXUSDT | 22% | 16% | 33% | 0% |  |
| ADAUSDT | 21% | 15% | 0% | 24% |  |
| NEARUSDT | 21% | 18% | 0% | 25% |  |
| BCHUSDT | 21% | 17% | 0% | 24% |  |
| 1000PEPEUSDT | 21% | 16% | 0% | 26% |  |
| SUIUSDT | 20% | 15% | 0% | 23% |  |
| XRPUSDT | 20% | 13% | 0% | 22% |  |
| XLMUSDT | 20% | 17% | 0% | 17% |  |
| ATOMUSDT | 20% | 15% | 0% | 24% |  |
| AVAXUSDT | 20% | 14% | 0% | 23% |  |
| FILUSDT | 19% | 15% | 0% | 26% |  |
| AAVEUSDT | 19% | 14% | 0% | 22% |  |
| INJUSDT | 18% | 14% | 0% | 27% |  |
| WIFUSDT | 18% | 16% | 0% | 26% |  |
| SOLUSDT | 18% | 17% | 0% | 28% |  |
| BNBUSDT | 16% | 16% | 0% | 26% |  |
| HBARUSDT | 16% | 16% | 31% | 0% |  |
| UNIUSDT | 16% | 17% | 0% | 26% |  |
| ETHUSDT | 15% | 17% | 0% | 28% |  |
| BTCUSDT | 13% | 16% | 0% | 29% |  |
