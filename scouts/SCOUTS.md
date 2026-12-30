# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-30 14:01 UTC. Predictions so far: 8149; scored (horizon passed): 7428. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.566 | 61 | 13.1% | 6.8% | -1 bp/trade |
| DownScout | 0.669 | 94 | 9.6% | 16.7% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 8.4% | 4579 |
| UpScout | 20% to 30% | 7.3% | 935 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.6% | 4425 |
| DownScout | 20% to 30% | 31.7% | 583 |

## Latest call (2026-12-30T13:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 30% | 16% | 0% | 24% | UP |
| ETCUSDT | 23% | 16% | 0% | 23% |  |
| LINKUSDT | 23% | 16% | 0% | 23% |  |
| APTUSDT | 22% | 17% | 0% | 23% |  |
| LTCUSDT | 22% | 17% | 0% | 24% |  |
| SEIUSDT | 21% | 16% | 0% | 25% |  |
| OPUSDT | 21% | 18% | 0% | 28% |  |
| ARBUSDT | 21% | 15% | 0% | 25% |  |
| ADAUSDT | 21% | 17% | 0% | 24% |  |
| BCHUSDT | 20% | 18% | 0% | 26% |  |
| TRXUSDT | 20% | 18% | 32% | 0% |  |
| TIAUSDT | 20% | 16% | 0% | 25% |  |
| NEARUSDT | 20% | 16% | 0% | 26% |  |
| SUIUSDT | 19% | 17% | 0% | 24% |  |
| AAVEUSDT | 19% | 17% | 0% | 25% |  |
| XRPUSDT | 19% | 14% | 0% | 25% |  |
| DOTUSDT | 18% | 14% | 0% | 22% |  |
| 1000PEPEUSDT | 18% | 17% | 0% | 27% |  |
| FILUSDT | 18% | 16% | 0% | 27% |  |
| WIFUSDT | 17% | 16% | 0% | 26% |  |
| XLMUSDT | 16% | 16% | 0% | 26% |  |
| INJUSDT | 16% | 15% | 0% | 24% |  |
| ATOMUSDT | 16% | 15% | 0% | 24% |  |
| BNBUSDT | 16% | 17% | 0% | 27% |  |
| AVAXUSDT | 16% | 15% | 0% | 24% |  |
| UNIUSDT | 15% | 18% | 0% | 27% |  |
| HBARUSDT | 15% | 18% | 0% | 26% |  |
| SOLUSDT | 14% | 17% | 0% | 28% |  |
| ETHUSDT | 13% | 17% | 0% | 28% |  |
| BTCUSDT | 13% | 17% | 0% | 30% |  |
