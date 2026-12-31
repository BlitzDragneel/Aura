# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 09:01 UTC. Predictions so far: 8719; scored (horizon passed): 7998. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.622 | 73 | 27.4% | 9.5% | +57 bp/trade |
| DownScout | 0.652 | 94 | 9.6% | 15.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.1% | 4967 |
| UpScout | 20% to 30% | 13.5% | 1110 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.5% | 4960 |
| DownScout | 20% to 30% | 29.9% | 618 |

## Latest call (2026-12-31T08:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 41% | 23% | 0% | 27% | UP |
| SEIUSDT | 29% | 16% | 0% | 29% | UP |
| ADAUSDT | 25% | 13% | 0% | 26% |  |
| LTCUSDT | 24% | 11% | 0% | 23% |  |
| DOGEUSDT | 24% | 12% | 0% | 24% |  |
| APTUSDT | 23% | 13% | 0% | 24% |  |
| NEARUSDT | 22% | 13% | 0% | 23% |  |
| SUIUSDT | 22% | 13% | 0% | 26% |  |
| BCHUSDT | 22% | 16% | 0% | 27% |  |
| BNBUSDT | 21% | 15% | 0% | 27% |  |
| XRPUSDT | 21% | 13% | 0% | 23% |  |
| TRXUSDT | 21% | 14% | 0% | 24% |  |
| LINKUSDT | 21% | 13% | 0% | 23% |  |
| ARBUSDT | 20% | 15% | 0% | 27% |  |
| ETCUSDT | 19% | 12% | 0% | 23% |  |
| ETHUSDT | 19% | 15% | 0% | 23% |  |
| SOLUSDT | 19% | 14% | 0% | 24% |  |
| INJUSDT | 19% | 15% | 0% | 25% |  |
| HBARUSDT | 18% | 13% | 0% | 23% |  |
| AVAXUSDT | 18% | 13% | 0% | 24% |  |
| BTCUSDT | 18% | 14% | 0% | 24% |  |
| XLMUSDT | 18% | 17% | 0% | 29% |  |
| FILUSDT | 18% | 14% | 0% | 26% |  |
| TIAUSDT | 18% | 14% | 0% | 27% |  |
| 1000PEPEUSDT | 17% | 15% | 0% | 26% |  |
| AAVEUSDT | 17% | 13% | 0% | 23% |  |
| OPUSDT | 17% | 13% | 0% | 27% |  |
| DOTUSDT | 17% | 14% | 0% | 23% |  |
| WIFUSDT | 16% | 14% | 0% | 29% |  |
| UNIUSDT | 15% | 13% | 0% | 22% |  |
