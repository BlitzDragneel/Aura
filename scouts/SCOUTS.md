# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 12:01 UTC. Predictions so far: 7369; scored (horizon passed): 6648. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.579 | 53 | 15.1% | 6.3% | +3 bp/trade |
| DownScout | 0.677 | 94 | 9.6% | 18.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.7% | 3956 |
| UpScout | 20% to 30% | 7.2% | 780 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 22.7% | 3653 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T11:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 28% | 19% | 0% | 26% |  |
| LTCUSDT | 26% | 15% | 0% | 20% |  |
| ETCUSDT | 25% | 16% | 0% | 25% |  |
| XLMUSDT | 24% | 15% | 29% | 0% |  |
| DOGEUSDT | 21% | 14% | 27% | 0% |  |
| SEIUSDT | 20% | 13% | 0% | 24% |  |
| APTUSDT | 20% | 15% | 0% | 24% |  |
| LINKUSDT | 19% | 14% | 0% | 23% |  |
| AVAXUSDT | 19% | 17% | 0% | 26% |  |
| ATOMUSDT | 19% | 13% | 0% | 22% |  |
| ADAUSDT | 18% | 16% | 0% | 26% |  |
| FILUSDT | 18% | 14% | 0% | 25% |  |
| XRPUSDT | 18% | 15% | 28% | 0% |  |
| SUIUSDT | 18% | 14% | 0% | 25% |  |
| 1000PEPEUSDT | 18% | 18% | 0% | 28% |  |
| SOLUSDT | 17% | 17% | 0% | 26% |  |
| ARBUSDT | 17% | 13% | 0% | 25% |  |
| DOTUSDT | 17% | 13% | 0% | 27% |  |
| TIAUSDT | 16% | 12% | 0% | 26% |  |
| OPUSDT | 16% | 15% | 0% | 26% |  |
| UNIUSDT | 16% | 18% | 0% | 25% |  |
| AAVEUSDT | 16% | 16% | 0% | 26% |  |
| WIFUSDT | 16% | 13% | 0% | 27% |  |
| BNBUSDT | 16% | 18% | 0% | 28% |  |
| ETHUSDT | 15% | 17% | 0% | 27% |  |
| HBARUSDT | 14% | 13% | 0% | 24% |  |
| INJUSDT | 13% | 17% | 0% | 28% |  |
| NEARUSDT | 13% | 12% | 0% | 23% |  |
| BTCUSDT | 13% | 16% | 22% | 0% |  |
| BCHUSDT | 13% | 15% | 0% | 28% |  |
