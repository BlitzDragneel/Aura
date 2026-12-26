# UpScout / DownScout (hourly candles, 24-hour horizon) — forward record

Updated 2026-12-26 10:00 UTC. Predictions so far: 5129; scored (horizon passed): 4408. Current models trained to 2026-12-01; historical rows may use earlier models. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.600 | 51 | 15.7% | 8.6% | +15 bp/trade |
| DownScout | 0.633 | 92 | 7.6% | 16.4% | -148 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-26T09:00 UTC)

| coin | P(up move 24h) | P(down move 24h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| INJUSDT | 15% | 6% | 32% | 0% |  |
| AAVEUSDT | 13% | 5% | 33% | 0% |  |
| UNIUSDT | 12% | 4% | 34% | 0% |  |
| TIAUSDT | 12% | 5% | 35% | 0% |  |
| WIFUSDT | 11% | 5% | 32% | 0% |  |
| HBARUSDT | 10% | 5% | 34% | 0% |  |
| SUIUSDT | 10% | 4% | 32% | 0% |  |
| 1000PEPEUSDT | 9% | 5% | 28% | 0% |  |
| XLMUSDT | 9% | 5% | 33% | 0% |  |
| SEIUSDT | 8% | 5% | 31% | 0% |  |
