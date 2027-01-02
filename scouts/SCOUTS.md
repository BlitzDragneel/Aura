# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2027-01-02 02:01 UTC. Predictions so far: 9949; scored (horizon passed): 9228. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.600 | 121 | 21.5% | 9.5% | -9 bp/trade |
| DownScout | 0.621 | 95 | 9.5% | 16.8% | -138 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.8% | 1931 |
| UpScout | 10% to 20% | 10.9% | 5649 |
| UpScout | 20% to 30% | 12.2% | 1575 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 19.1% | 6052 |
| DownScout | 20% to 30% | 28.0% | 756 |

## Latest call (2027-01-02T01:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| DOGEUSDT | 18% | 19% | 39% | 0% |  |
| XRPUSDT | 17% | 21% | 36% | 0% |  |
| ETCUSDT | 17% | 21% | 36% | 0% |  |
| APTUSDT | 17% | 23% | 40% | 0% | TURN↑ |
| TRXUSDT | 17% | 17% | 35% | 0% |  |
| NEARUSDT | 17% | 12% | 29% | 0% |  |
| XLMUSDT | 16% | 23% | 35% | 0% |  |
| UNIUSDT | 15% | 11% | 28% | 0% |  |
| BCHUSDT | 15% | 16% | 29% | 0% |  |
| BTCUSDT | 15% | 17% | 30% | 0% |  |
| ATOMUSDT | 15% | 18% | 34% | 0% |  |
| ARBUSDT | 15% | 20% | 44% | 0% | TURN↑ |
| ETHUSDT | 14% | 14% | 30% | 0% |  |
| BNBUSDT | 14% | 17% | 29% | 0% |  |
| FILUSDT | 14% | 16% | 27% | 0% |  |
| ADAUSDT | 14% | 21% | 28% | 0% |  |
| 1000PEPEUSDT | 14% | 21% | 35% | 0% |  |
| LINKUSDT | 14% | 19% | 27% | 0% |  |
| AVAXUSDT | 13% | 20% | 37% | 0% |  |
| LTCUSDT | 13% | 20% | 30% | 0% |  |
| SOLUSDT | 13% | 18% | 30% | 0% |  |
| SUIUSDT | 13% | 21% | 32% | 0% |  |
| TIAUSDT | 13% | 14% | 32% | 0% |  |
| DOTUSDT | 13% | 19% | 32% | 0% |  |
| SEIUSDT | 12% | 19% | 30% | 0% |  |
| AAVEUSDT | 11% | 11% | 26% | 0% |  |
| HBARUSDT | 11% | 18% | 32% | 0% |  |
| OPUSDT | 11% | 18% | 28% | 0% |  |
| INJUSDT | 11% | 18% | 33% | 0% |  |
| WIFUSDT | 11% | 18% | 30% | 0% |  |
