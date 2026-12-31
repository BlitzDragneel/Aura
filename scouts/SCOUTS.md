# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 02:43 UTC. Predictions so far: 8509; scored (horizon passed): 7788. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.587 | 63 | 15.9% | 7.8% | +11 bp/trade |
| DownScout | 0.663 | 94 | 9.6% | 15.9% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 9.4% | 4859 |
| UpScout | 20% to 30% | 9.3% | 1014 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.2% | 4776 |
| DownScout | 20% to 30% | 31.2% | 592 |

## Latest call (2026-12-31T01:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LTCUSDT | 28% | 14% | 0% | 28% |  |
| NEARUSDT | 28% | 14% | 0% | 26% |  |
| 1000PEPEUSDT | 27% | 14% | 0% | 31% |  |
| ADAUSDT | 25% | 16% | 0% | 32% |  |
| AVAXUSDT | 25% | 14% | 0% | 31% |  |
| OPUSDT | 24% | 12% | 0% | 29% |  |
| LINKUSDT | 24% | 14% | 0% | 30% |  |
| XLMUSDT | 24% | 16% | 30% | 0% |  |
| DOGEUSDT | 24% | 15% | 31% | 0% |  |
| BCHUSDT | 24% | 15% | 0% | 31% |  |
| SEIUSDT | 23% | 15% | 0% | 31% |  |
| ETCUSDT | 23% | 13% | 0% | 29% |  |
| ARBUSDT | 23% | 12% | 0% | 31% |  |
| TRXUSDT | 23% | 15% | 0% | 31% |  |
| BNBUSDT | 23% | 15% | 0% | 31% |  |
| AAVEUSDT | 23% | 13% | 0% | 31% |  |
| XRPUSDT | 22% | 14% | 27% | 0% |  |
| DOTUSDT | 22% | 12% | 31% | 0% |  |
| FILUSDT | 22% | 15% | 0% | 30% |  |
| HBARUSDT | 21% | 14% | 0% | 30% |  |
| APTUSDT | 21% | 11% | 29% | 0% |  |
| BTCUSDT | 21% | 17% | 0% | 32% |  |
| SUIUSDT | 20% | 14% | 32% | 0% |  |
| INJUSDT | 20% | 12% | 27% | 0% |  |
| ETHUSDT | 20% | 17% | 0% | 32% |  |
| ATOMUSDT | 20% | 14% | 0% | 31% |  |
| SOLUSDT | 20% | 15% | 26% | 0% |  |
| UNIUSDT | 19% | 13% | 0% | 27% |  |
| TIAUSDT | 18% | 13% | 31% | 0% |  |
| WIFUSDT | 17% | 12% | 29% | 0% |  |
