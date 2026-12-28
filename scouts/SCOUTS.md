# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-28 03:01 UTC. Predictions so far: 6379; scored (horizon passed): 5658. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.605 | 53 | 15.1% | 6.8% | +3 bp/trade |
| DownScout | 0.649 | 92 | 7.6% | 14.1% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.8% | 1808 |
| UpScout | 10% to 20% | 8.6% | 3171 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 7.8% | 2346 |
| DownScout | 10% to 20% | 17.7% | 2781 |
| DownScout | 20% to 30% | 25.9% | 463 |

## Latest call (2026-12-28T02:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOTUSDT | 24% | 18% | 28% | 0% |  |
| AVAXUSDT | 22% | 19% | 29% | 0% |  |
| 1000PEPEUSDT | 21% | 18% | 28% | 0% |  |
| ADAUSDT | 21% | 15% | 30% | 0% |  |
| APTUSDT | 21% | 20% | 28% | 0% |  |
| ATOMUSDT | 21% | 20% | 29% | 0% |  |
| XLMUSDT | 20% | 24% | 28% | 0% |  |
| SEIUSDT | 19% | 17% | 28% | 0% |  |
| DOGEUSDT | 18% | 18% | 27% | 0% |  |
| ARBUSDT | 17% | 17% | 26% | 0% |  |
| UNIUSDT | 17% | 15% | 30% | 0% |  |
| SUIUSDT | 17% | 21% | 26% | 0% |  |
| ETCUSDT | 17% | 27% | 24% | 0% |  |
| AAVEUSDT | 16% | 18% | 23% | 0% |  |
| HBARUSDT | 16% | 16% | 27% | 0% |  |
| NEARUSDT | 16% | 14% | 26% | 0% |  |
| XRPUSDT | 15% | 17% | 26% | 0% |  |
| TRXUSDT | 15% | 24% | 24% | 0% |  |
| LTCUSDT | 15% | 15% | 28% | 0% |  |
| ETHUSDT | 15% | 17% | 21% | 0% |  |
| LINKUSDT | 15% | 20% | 27% | 0% |  |
| WIFUSDT | 15% | 21% | 24% | 0% |  |
| FILUSDT | 15% | 17% | 28% | 0% |  |
| OPUSDT | 14% | 21% | 27% | 0% |  |
| BNBUSDT | 14% | 18% | 21% | 0% |  |
| BCHUSDT | 14% | 17% | 21% | 0% |  |
| SOLUSDT | 14% | 18% | 24% | 0% |  |
| BTCUSDT | 14% | 19% | 19% | 0% |  |
| TIAUSDT | 13% | 22% | 25% | 0% |  |
| INJUSDT | 13% | 17% | 20% | 0% |  |
