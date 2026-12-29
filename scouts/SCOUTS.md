# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-29 15:01 UTC. Predictions so far: 7459; scored (horizon passed): 6738. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.577 | 53 | 15.1% | 6.4% | +3 bp/trade |
| DownScout | 0.675 | 94 | 9.6% | 17.8% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 7.9% | 4041 |
| UpScout | 20% to 30% | 7.5% | 785 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 22.2% | 3743 |
| DownScout | 20% to 30% | 31.7% | 580 |

## Latest call (2026-12-29T14:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| XLMUSDT | 26% | 15% | 30% | 0% |  |
| TRXUSDT | 25% | 19% | 0% | 26% |  |
| ETCUSDT | 24% | 16% | 30% | 0% |  |
| FILUSDT | 23% | 17% | 0% | 25% |  |
| LTCUSDT | 23% | 15% | 0% | 25% |  |
| DOGEUSDT | 23% | 14% | 31% | 0% |  |
| SEIUSDT | 21% | 14% | 0% | 25% |  |
| 1000PEPEUSDT | 18% | 18% | 0% | 30% |  |
| APTUSDT | 18% | 14% | 27% | 0% |  |
| LINKUSDT | 18% | 14% | 0% | 23% |  |
| WIFUSDT | 18% | 15% | 0% | 26% |  |
| ATOMUSDT | 18% | 14% | 0% | 23% |  |
| ARBUSDT | 17% | 14% | 31% | 0% |  |
| XRPUSDT | 17% | 14% | 30% | 0% |  |
| SUIUSDT | 17% | 16% | 0% | 25% |  |
| UNIUSDT | 17% | 18% | 0% | 26% |  |
| AVAXUSDT | 17% | 17% | 28% | 0% |  |
| AAVEUSDT | 17% | 15% | 23% | 0% |  |
| SOLUSDT | 17% | 19% | 23% | 0% |  |
| OPUSDT | 17% | 16% | 0% | 24% |  |
| ADAUSDT | 16% | 15% | 26% | 0% |  |
| TIAUSDT | 16% | 14% | 0% | 25% |  |
| DOTUSDT | 15% | 13% | 22% | 0% |  |
| ETHUSDT | 15% | 17% | 25% | 0% |  |
| HBARUSDT | 15% | 14% | 27% | 0% |  |
| BNBUSDT | 14% | 18% | 23% | 0% |  |
| NEARUSDT | 14% | 14% | 0% | 24% |  |
| BCHUSDT | 13% | 15% | 24% | 0% |  |
| INJUSDT | 13% | 16% | 0% | 26% |  |
| BTCUSDT | 13% | 17% | 21% | 0% |  |
