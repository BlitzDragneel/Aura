# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-31 08:01 UTC. Predictions so far: 8689; scored (horizon passed): 7968. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.618 | 70 | 24.3% | 9.4% | +47 bp/trade |
| DownScout | 0.653 | 94 | 9.6% | 15.5% | -136 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.7% | 1879 |
| UpScout | 10% to 20% | 11.0% | 4959 |
| UpScout | 20% to 30% | 13.2% | 1090 |
| DownScout | up to 10% | 7.8% | 2352 |
| DownScout | 10% to 20% | 17.6% | 4930 |
| DownScout | 20% to 30% | 29.9% | 618 |

## Latest call (2026-12-31T07:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| ATOMUSDT | 39% | 22% | 0% | 27% | UP |
| SEIUSDT | 27% | 17% | 0% | 29% |  |
| BCHUSDT | 26% | 17% | 0% | 27% |  |
| BNBUSDT | 26% | 17% | 0% | 28% |  |
| LTCUSDT | 25% | 14% | 0% | 25% |  |
| NEARUSDT | 24% | 13% | 0% | 23% |  |
| DOGEUSDT | 24% | 14% | 0% | 26% |  |
| ADAUSDT | 23% | 15% | 0% | 27% |  |
| ARBUSDT | 22% | 14% | 0% | 28% |  |
| ETCUSDT | 21% | 15% | 0% | 26% |  |
| LINKUSDT | 21% | 14% | 0% | 25% |  |
| APTUSDT | 21% | 14% | 0% | 26% |  |
| SUIUSDT | 21% | 15% | 0% | 27% |  |
| SOLUSDT | 20% | 16% | 0% | 26% |  |
| BTCUSDT | 20% | 18% | 0% | 27% |  |
| ETHUSDT | 19% | 16% | 0% | 24% |  |
| TRXUSDT | 19% | 16% | 0% | 25% |  |
| XLMUSDT | 19% | 17% | 0% | 30% |  |
| 1000PEPEUSDT | 18% | 16% | 0% | 28% |  |
| XRPUSDT | 18% | 15% | 0% | 27% |  |
| AVAXUSDT | 18% | 15% | 0% | 26% |  |
| AAVEUSDT | 17% | 14% | 0% | 24% |  |
| HBARUSDT | 17% | 13% | 0% | 27% |  |
| INJUSDT | 17% | 14% | 0% | 25% |  |
| FILUSDT | 17% | 15% | 0% | 28% |  |
| OPUSDT | 17% | 14% | 0% | 27% |  |
| DOTUSDT | 16% | 14% | 0% | 26% |  |
| TIAUSDT | 16% | 15% | 0% | 27% |  |
| UNIUSDT | 15% | 13% | 0% | 23% |  |
| WIFUSDT | 15% | 15% | 0% | 28% |  |
