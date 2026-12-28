# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-28 08:01 UTC. Predictions so far: 6529; scored (horizon passed): 5808. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.605 | 53 | 15.1% | 6.6% | +3 bp/trade |
| DownScout | 0.652 | 92 | 7.6% | 14.5% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1855 |
| UpScout | 10% to 20% | 8.4% | 3268 |
| UpScout | 20% to 30% | 8.4% | 652 |
| DownScout | up to 10% | 7.8% | 2347 |
| DownScout | 10% to 20% | 18.2% | 2922 |
| DownScout | 20% to 30% | 26.5% | 471 |

## Latest call (2026-12-28T07:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOTUSDT | 20% | 19% | 26% | 0% |  |
| APTUSDT | 19% | 17% | 27% | 0% |  |
| AVAXUSDT | 18% | 19% | 27% | 0% |  |
| ARBUSDT | 18% | 17% | 23% | 0% |  |
| 1000PEPEUSDT | 17% | 20% | 27% | 0% |  |
| SEIUSDT | 17% | 18% | 25% | 0% |  |
| ADAUSDT | 16% | 19% | 24% | 0% |  |
| TRXUSDT | 16% | 21% | 24% | 0% |  |
| ATOMUSDT | 16% | 20% | 25% | 0% |  |
| HBARUSDT | 15% | 19% | 25% | 0% |  |
| NEARUSDT | 15% | 21% | 24% | 0% |  |
| SUIUSDT | 15% | 20% | 21% | 0% |  |
| LTCUSDT | 15% | 17% | 24% | 0% |  |
| LINKUSDT | 15% | 18% | 24% | 0% |  |
| XLMUSDT | 15% | 20% | 24% | 0% |  |
| TIAUSDT | 14% | 20% | 21% | 0% |  |
| ETCUSDT | 14% | 23% | 21% | 0% |  |
| UNIUSDT | 14% | 16% | 20% | 0% |  |
| DOGEUSDT | 14% | 18% | 23% | 0% |  |
| FILUSDT | 13% | 19% | 22% | 0% |  |
| AAVEUSDT | 13% | 19% | 21% | 0% |  |
| OPUSDT | 13% | 18% | 21% | 0% |  |
| SOLUSDT | 13% | 19% | 22% | 0% |  |
| WIFUSDT | 13% | 19% | 21% | 0% |  |
| ETHUSDT | 13% | 18% | 20% | 0% |  |
| XRPUSDT | 13% | 18% | 24% | 0% |  |
| BTCUSDT | 13% | 19% | 20% | 0% |  |
| BNBUSDT | 13% | 18% | 22% | 0% |  |
| INJUSDT | 12% | 19% | 21% | 0% |  |
| BCHUSDT | 12% | 18% | 20% | 0% |  |
