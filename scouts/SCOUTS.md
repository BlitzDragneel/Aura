# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 09:37 UTC. Predictions so far: 7279; scored (horizon passed): 6558. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.581 | 53 | 15.1% | 6.2% | +3 bp/trade |
| DownScout | 0.681 | 94 | 9.6% | 18.3% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.6% | 3870 |
| UpScout | 20% to 30% | 7.1% | 776 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 23.3% | 3564 |
| DownScout | 20% to 30% | 31.8% | 579 |

## Latest call (2026-12-29T08:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| LTCUSDT | 30% | 15% | 0% | 20% | UP |
| TRXUSDT | 28% | 19% | 0% | 24% |  |
| APTUSDT | 25% | 15% | 0% | 24% |  |
| ETCUSDT | 22% | 16% | 0% | 25% |  |
| XLMUSDT | 22% | 15% | 0% | 23% |  |
| SEIUSDT | 21% | 14% | 0% | 24% |  |
| AVAXUSDT | 21% | 16% | 0% | 25% |  |
| 1000PEPEUSDT | 20% | 17% | 0% | 27% |  |
| XRPUSDT | 20% | 15% | 0% | 27% |  |
| DOGEUSDT | 20% | 16% | 0% | 27% |  |
| LINKUSDT | 19% | 15% | 0% | 23% |  |
| SUIUSDT | 19% | 15% | 0% | 24% |  |
| ADAUSDT | 19% | 15% | 0% | 23% |  |
| ATOMUSDT | 19% | 15% | 0% | 23% |  |
| SOLUSDT | 19% | 20% | 0% | 30% |  |
| DOTUSDT | 18% | 14% | 0% | 22% |  |
| BCHUSDT | 18% | 19% | 0% | 28% |  |
| FILUSDT | 18% | 14% | 0% | 24% |  |
| ETHUSDT | 17% | 19% | 0% | 26% |  |
| HBARUSDT | 17% | 14% | 0% | 24% |  |
| ARBUSDT | 17% | 14% | 0% | 24% |  |
| AAVEUSDT | 17% | 17% | 0% | 26% |  |
| UNIUSDT | 17% | 19% | 0% | 26% |  |
| TIAUSDT | 17% | 14% | 0% | 24% |  |
| OPUSDT | 17% | 17% | 0% | 27% |  |
| BNBUSDT | 16% | 20% | 0% | 29% |  |
| WIFUSDT | 16% | 15% | 0% | 23% |  |
| INJUSDT | 14% | 17% | 0% | 29% |  |
| BTCUSDT | 14% | 20% | 0% | 28% |  |
| NEARUSDT | 14% | 13% | 0% | 24% |  |
