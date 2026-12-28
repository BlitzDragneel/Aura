# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-28 00:01 UTC. Predictions so far: 6289; scored (horizon passed): 5568. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.603 | 53 | 15.1% | 6.9% | +3 bp/trade |
| DownScout | 0.652 | 92 | 7.6% | 14.3% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## What it said, and what came

| Scout | it said | it came | scored |
|---|---|---|---|
| UpScout | up to 10% | 2.9% | 1776 |
| UpScout | 10% to 20% | 8.8% | 3113 |
| UpScout | 20% to 30% | 8.5% | 646 |
| DownScout | up to 10% | 7.8% | 2346 |
| DownScout | 10% to 20% | 18.2% | 2692 |
| DownScout | 20% to 30% | 26.0% | 462 |

## Latest call (2026-12-27T23:00 UTC)

| coin | says up move 24h | says down move 24h | says trend turns up | says trend turns down | flags |
|---|---|---|---|---|---|
| TRXUSDT | 20% | 21% | 29% | 0% |  |
| XLMUSDT | 19% | 21% | 33% | 0% |  |
| BTCUSDT | 19% | 14% | 0% | 24% |  |
| ADAUSDT | 19% | 16% | 32% | 0% |  |
| UNIUSDT | 19% | 13% | 28% | 0% |  |
| APTUSDT | 18% | 16% | 31% | 0% |  |
| BNBUSDT | 18% | 14% | 30% | 0% |  |
| ATOMUSDT | 18% | 22% | 28% | 0% |  |
| ETHUSDT | 18% | 13% | 28% | 0% |  |
| 1000PEPEUSDT | 18% | 14% | 30% | 0% |  |
| DOTUSDT | 17% | 18% | 26% | 0% |  |
| LINKUSDT | 17% | 15% | 29% | 0% |  |
| XRPUSDT | 17% | 15% | 28% | 0% |  |
| SEIUSDT | 17% | 19% | 29% | 0% |  |
| LTCUSDT | 16% | 15% | 28% | 0% |  |
| OPUSDT | 16% | 19% | 26% | 0% |  |
| AAVEUSDT | 16% | 15% | 25% | 0% |  |
| AVAXUSDT | 16% | 16% | 32% | 0% |  |
| TIAUSDT | 16% | 14% | 27% | 0% |  |
| BCHUSDT | 16% | 14% | 0% | 29% |  |
| HBARUSDT | 16% | 16% | 0% | 30% |  |
| ARBUSDT | 15% | 15% | 27% | 0% |  |
| SUIUSDT | 15% | 15% | 29% | 0% |  |
| ETCUSDT | 15% | 19% | 26% | 0% |  |
| FILUSDT | 15% | 15% | 28% | 0% |  |
| SOLUSDT | 15% | 14% | 0% | 24% |  |
| DOGEUSDT | 14% | 15% | 28% | 0% |  |
| INJUSDT | 14% | 14% | 25% | 0% |  |
| WIFUSDT | 14% | 17% | 25% | 0% |  |
| NEARUSDT | 12% | 15% | 22% | 0% |  |
