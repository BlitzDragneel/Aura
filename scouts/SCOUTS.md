# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 10:01 UTC. Predictions so far: 8749; scored (horizon passed): 8028. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.625 | 76 | 28.9% | 9.7% | +62 bp/trade |
| DownScout | 0.651 | 94 | 9.6% | 15.4% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.2% | 4975 |
| UpScout | 20% to 30% | 13.8% | 1130 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.4% | 4990 |
| DownScout | 20% to 30% | 29.9% | 618 |

## Latest call (2026-12-31T09:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 41% | 19% | 0% | 27% | UP |
| SEIUSDT | 25% | 15% | 0% | 29% |  |
| DOGEUSDT | 25% | 12% | 0% | 24% |  |
| LTCUSDT | 25% | 12% | 0% | 23% |  |
| NEARUSDT | 25% | 13% | 0% | 22% |  |
| ADAUSDT | 24% | 13% | 0% | 25% |  |
| TRXUSDT | 23% | 15% | 33% | 0% |  |
| ETCUSDT | 23% | 13% | 0% | 24% |  |
| SUIUSDT | 23% | 15% | 0% | 27% |  |
| BNBUSDT | 22% | 15% | 0% | 27% |  |
| BCHUSDT | 22% | 15% | 0% | 28% |  |
| APTUSDT | 21% | 13% | 0% | 24% |  |
| AVAXUSDT | 21% | 16% | 0% | 26% |  |
| BTCUSDT | 21% | 15% | 0% | 25% |  |
| LINKUSDT | 21% | 13% | 0% | 24% |  |
| ARBUSDT | 21% | 16% | 0% | 28% |  |
| ETHUSDT | 20% | 15% | 0% | 24% |  |
| XRPUSDT | 20% | 14% | 0% | 23% |  |
| SOLUSDT | 20% | 15% | 0% | 25% |  |
| TIAUSDT | 20% | 14% | 0% | 28% |  |
| XLMUSDT | 20% | 19% | 0% | 34% |  |
| 1000PEPEUSDT | 19% | 15% | 0% | 27% |  |
| FILUSDT | 18% | 13% | 0% | 26% |  |
| INJUSDT | 18% | 13% | 0% | 25% |  |
| OPUSDT | 18% | 13% | 0% | 25% |  |
| HBARUSDT | 17% | 13% | 0% | 25% |  |
| AAVEUSDT | 17% | 13% | 0% | 24% |  |
| DOTUSDT | 17% | 14% | 0% | 26% |  |
| UNIUSDT | 16% | 14% | 0% | 23% |  |
| WIFUSDT | 15% | 13% | 0% | 29% |  |
