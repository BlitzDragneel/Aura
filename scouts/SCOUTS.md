# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 01:01 UTC. Predictions so far: 8479; scored (horizon passed): 7758. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.578 | 63 | 15.9% | 7.5% | +11 bp/trade |
| DownScout | 0.664 | 94 | 9.6% | 16.0% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 9.1% | 4841 |
| UpScout | 20% to 30% | 8.4% | 1002 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.3% | 4747 |
| DownScout | 20% to 30% | 31.3% | 591 |

## Latest call (2026-12-31T00:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| 1000PEPEUSDT | 28% | 19% | 0% | 28% | UP |
| ADAUSDT | 28% | 21% | 0% | 29% |  |
| OPUSDT | 27% | 18% | 0% | 29% |  |
| LTCUSDT | 27% | 17% | 23% | 0% |  |
| BCHUSDT | 27% | 20% | 0% | 31% |  |
| LINKUSDT | 26% | 19% | 0% | 30% |  |
| ETCUSDT | 26% | 19% | 0% | 29% |  |
| NEARUSDT | 26% | 16% | 0% | 26% |  |
| BNBUSDT | 26% | 20% | 0% | 31% |  |
| ARBUSDT | 25% | 16% | 25% | 0% |  |
| SEIUSDT | 24% | 20% | 22% | 0% |  |
| AAVEUSDT | 24% | 17% | 0% | 29% |  |
| DOGEUSDT | 24% | 18% | 24% | 0% |  |
| AVAXUSDT | 24% | 21% | 25% | 0% |  |
| DOTUSDT | 23% | 17% | 29% | 0% |  |
| BTCUSDT | 23% | 20% | 0% | 31% |  |
| XRPUSDT | 22% | 17% | 31% | 0% |  |
| INJUSDT | 22% | 17% | 20% | 0% |  |
| SUIUSDT | 22% | 18% | 29% | 0% |  |
| SOLUSDT | 22% | 21% | 21% | 0% |  |
| HBARUSDT | 22% | 17% | 32% | 0% |  |
| ETHUSDT | 22% | 21% | 0% | 31% |  |
| APTUSDT | 22% | 16% | 29% | 0% |  |
| XLMUSDT | 22% | 18% | 29% | 0% |  |
| FILUSDT | 21% | 18% | 28% | 0% |  |
| TRXUSDT | 21% | 18% | 0% | 31% |  |
| UNIUSDT | 21% | 17% | 0% | 29% |  |
| ATOMUSDT | 20% | 16% | 28% | 0% |  |
| TIAUSDT | 20% | 18% | 28% | 0% |  |
| WIFUSDT | 17% | 14% | 28% | 0% |  |
