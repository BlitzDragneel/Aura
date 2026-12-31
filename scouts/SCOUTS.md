# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 16:01 UTC. Predictions so far: 8929; scored (horizon passed): 8208. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.633 | 85 | 30.6% | 10.2% | +76 bp/trade |
| DownScout | 0.646 | 94 | 9.6% | 15.1% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.5% | 5051 |
| UpScout | 20% to 30% | 15.1% | 1228 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 16.8% | 5165 |
| DownScout | 20% to 30% | 29.7% | 623 |

## Latest call (2026-12-31T15:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 22% | 20% | 34% | 0% |  |
| ATOMUSDT | 21% | 19% | 0% | 29% |  |
| DOGEUSDT | 20% | 20% | 0% | 24% |  |
| ETCUSDT | 20% | 20% | 0% | 31% |  |
| SOLUSDT | 19% | 22% | 0% | 29% |  |
| LTCUSDT | 18% | 20% | 0% | 29% |  |
| ETHUSDT | 18% | 21% | 0% | 31% |  |
| ADAUSDT | 18% | 20% | 0% | 29% |  |
| LINKUSDT | 18% | 19% | 27% | 0% |  |
| BNBUSDT | 18% | 19% | 0% | 30% |  |
| SUIUSDT | 18% | 20% | 26% | 0% |  |
| XLMUSDT | 18% | 23% | 26% | 0% |  |
| AAVEUSDT | 17% | 17% | 23% | 0% |  |
| BTCUSDT | 17% | 19% | 0% | 26% |  |
| BCHUSDT | 17% | 19% | 26% | 0% |  |
| XRPUSDT | 17% | 21% | 28% | 0% |  |
| ARBUSDT | 17% | 24% | 21% | 0% |  |
| FILUSDT | 16% | 21% | 24% | 0% |  |
| INJUSDT | 16% | 18% | 0% | 25% |  |
| APTUSDT | 16% | 23% | 22% | 0% |  |
| SEIUSDT | 16% | 22% | 0% | 22% |  |
| HBARUSDT | 16% | 23% | 25% | 0% |  |
| AVAXUSDT | 16% | 25% | 25% | 0% |  |
| 1000PEPEUSDT | 16% | 19% | 26% | 0% |  |
| OPUSDT | 16% | 22% | 24% | 0% |  |
| DOTUSDT | 15% | 21% | 24% | 0% |  |
| TIAUSDT | 15% | 18% | 0% | 23% |  |
| NEARUSDT | 15% | 16% | 0% | 23% |  |
| UNIUSDT | 15% | 18% | 23% | 0% |  |
| WIFUSDT | 15% | 20% | 21% | 0% |  |
