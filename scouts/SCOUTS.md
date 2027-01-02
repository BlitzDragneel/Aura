# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-02 09:01 UTC. Predictions so far: 10159; scored (horizon passed): 9438. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.605 | 121 | 21.5% | 9.3% | -9 bp/trade |
| DownScout | 0.614 | 95 | 9.5% | 18.5% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 2036 |
| UpScout | 10% to 20% | 10.7% | 5751 |
| UpScout | 20% to 30% | 12.2% | 1578 |
| DownScout | up to 10% | 8.0% | 2358 |
| DownScout | 10% to 20% | 21.3% | 6242 |
| DownScout | 20% to 30% | 29.1% | 770 |

## Latest call (2027-01-02T08:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ADAUSDT | 17% | 19% | 27% | 0% |  |
| TRXUSDT | 14% | 19% | 26% | 0% |  |
| NEARUSDT | 14% | 12% | 28% | 0% |  |
| 1000PEPEUSDT | 12% | 22% | 24% | 0% |  |
| ARBUSDT | 12% | 16% | 30% | 0% |  |
| AVAXUSDT | 11% | 18% | 26% | 0% |  |
| ETHUSDT | 10% | 13% | 23% | 0% |  |
| SUIUSDT | 10% | 17% | 21% | 0% |  |
| XRPUSDT | 9% | 14% | 29% | 0% |  |
| SEIUSDT | 9% | 15% | 21% | 0% |  |
| UNIUSDT | 9% | 12% | 21% | 0% |  |
| FILUSDT | 8% | 13% | 22% | 0% |  |
| ETCUSDT | 8% | 16% | 23% | 0% |  |
| DOTUSDT | 8% | 19% | 20% | 0% |  |
| LTCUSDT | 8% | 13% | 26% | 0% |  |
| APTUSDT | 8% | 20% | 22% | 0% |  |
| XLMUSDT | 8% | 13% | 27% | 0% |  |
| BCHUSDT | 8% | 15% | 22% | 0% |  |
| INJUSDT | 8% | 20% | 19% | 0% |  |
| LINKUSDT | 7% | 16% | 23% | 0% |  |
| BNBUSDT | 7% | 12% | 20% | 0% |  |
| SOLUSDT | 7% | 14% | 21% | 0% |  |
| AAVEUSDT | 7% | 12% | 17% | 0% |  |
| BTCUSDT | 7% | 12% | 19% | 0% |  |
| DOGEUSDT | 7% | 16% | 17% | 0% |  |
| ATOMUSDT | 7% | 16% | 12% | 0% |  |
| HBARUSDT | 7% | 13% | 24% | 0% |  |
| OPUSDT | 6% | 15% | 20% | 0% |  |
| TIAUSDT | 6% | 14% | 17% | 0% |  |
| WIFUSDT | 5% | 17% | 13% | 0% |  |
