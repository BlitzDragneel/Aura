# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-01 22:01 UTC. Predictions so far: 9829; scored (horizon passed): 9108. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.597 | 121 | 21.5% | 9.6% | -9 bp/trade |
| DownScout | 0.618 | 95 | 9.5% | 16.3% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.9% | 1888 |
| UpScout | 10% to 20% | 11.0% | 5574 |
| UpScout | 20% to 30% | 12.2% | 1573 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 18.5% | 5957 |
| DownScout | 20% to 30% | 26.8% | 731 |

## Latest call (2027-01-01T21:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| NEARUSDT | 17% | 16% | 0% | 26% |  |
| TRXUSDT | 16% | 17% | 0% | 17% |  |
| SOLUSDT | 11% | 15% | 0% | 24% |  |
| BNBUSDT | 11% | 15% | 23% | 0% |  |
| TIAUSDT | 11% | 18% | 0% | 16% |  |
| UNIUSDT | 11% | 12% | 21% | 0% |  |
| ETHUSDT | 10% | 15% | 0% | 20% |  |
| AAVEUSDT | 10% | 15% | 0% | 25% |  |
| XRPUSDT | 10% | 16% | 0% | 24% |  |
| ARBUSDT | 10% | 21% | 0% | 18% |  |
| SUIUSDT | 10% | 16% | 0% | 20% |  |
| BTCUSDT | 10% | 15% | 22% | 0% |  |
| LTCUSDT | 9% | 15% | 0% | 24% |  |
| ADAUSDT | 9% | 22% | 0% | 27% |  |
| ETCUSDT | 9% | 20% | 0% | 23% |  |
| OPUSDT | 9% | 16% | 0% | 24% |  |
| INJUSDT | 9% | 20% | 0% | 25% |  |
| HBARUSDT | 9% | 20% | 0% | 23% |  |
| AVAXUSDT | 9% | 19% | 0% | 29% |  |
| DOGEUSDT | 9% | 20% | 24% | 0% |  |
| XLMUSDT | 9% | 17% | 0% | 23% |  |
| DOTUSDT | 9% | 19% | 0% | 21% |  |
| WIFUSDT | 9% | 14% | 0% | 25% |  |
| BCHUSDT | 9% | 14% | 0% | 22% |  |
| FILUSDT | 8% | 13% | 22% | 0% |  |
| LINKUSDT | 8% | 19% | 0% | 26% |  |
| APTUSDT | 8% | 24% | 0% | 17% |  |
| 1000PEPEUSDT | 8% | 26% | 24% | 0% |  |
| SEIUSDT | 8% | 17% | 26% | 0% |  |
| ATOMUSDT | 8% | 13% | 22% | 0% |  |
