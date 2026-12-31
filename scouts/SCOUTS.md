# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 22:01 UTC. Predictions so far: 9109; scored (horizon passed): 8388. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.628 | 100 | 26.0% | 10.1% | +63 bp/trade |
| DownScout | 0.641 | 94 | 9.6% | 14.9% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.3% | 5153 |
| UpScout | 20% to 30% | 14.8% | 1295 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 16.4% | 5342 |
| DownScout | 20% to 30% | 29.7% | 626 |

## Latest call (2026-12-31T21:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 17% | 0% | 26% |  |
| FILUSDT | 18% | 17% | 27% | 0% |  |
| XLMUSDT | 18% | 21% | 30% | 0% |  |
| XRPUSDT | 17% | 19% | 29% | 0% |  |
| ETHUSDT | 17% | 16% | 28% | 0% |  |
| SOLUSDT | 17% | 17% | 28% | 0% |  |
| ATOMUSDT | 16% | 18% | 27% | 0% |  |
| SUIUSDT | 15% | 18% | 28% | 0% |  |
| INJUSDT | 15% | 17% | 25% | 0% |  |
| BNBUSDT | 15% | 16% | 26% | 0% |  |
| BTCUSDT | 15% | 15% | 27% | 0% |  |
| WIFUSDT | 15% | 17% | 22% | 0% |  |
| DOGEUSDT | 15% | 18% | 25% | 0% |  |
| ETCUSDT | 15% | 19% | 28% | 0% |  |
| BCHUSDT | 14% | 16% | 27% | 0% |  |
| HBARUSDT | 14% | 19% | 25% | 0% |  |
| LINKUSDT | 14% | 19% | 24% | 0% |  |
| ADAUSDT | 14% | 20% | 24% | 0% |  |
| LTCUSDT | 14% | 17% | 29% | 0% |  |
| SEIUSDT | 14% | 18% | 26% | 0% |  |
| AAVEUSDT | 13% | 15% | 24% | 0% |  |
| DOTUSDT | 13% | 17% | 24% | 0% |  |
| NEARUSDT | 13% | 14% | 23% | 0% |  |
| APTUSDT | 13% | 18% | 22% | 0% |  |
| UNIUSDT | 13% | 16% | 22% | 0% |  |
| TIAUSDT | 12% | 16% | 22% | 0% |  |
| AVAXUSDT | 12% | 20% | 24% | 0% |  |
| ARBUSDT | 11% | 20% | 23% | 0% |  |
| 1000PEPEUSDT | 11% | 18% | 20% | 0% |  |
| OPUSDT | 11% | 16% | 22% | 0% |  |
