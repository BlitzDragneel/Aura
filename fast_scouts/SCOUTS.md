# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-06 04:00 UTC. Predictions so far: 2523; scored (horizon passed): 2494. Models trained to 2026-11-03. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.723 | 54 | 68.5% | 11.6% | +224 bp/trade |
| DownScout | 0.635 | 33 | 33.3% | 18.6% | -146 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-06T03:45 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| HBARUSDT | 14% | 4% | 41% | 0% | TURN↑ |
| AAVEUSDT | 12% | 2% | 0% | 10% |  |
| XLMUSDT | 11% | 3% | 37% | 0% | TURN↑ |
| WIFUSDT | 11% | 2% | 0% | 9% |  |
| UNIUSDT | 9% | 2% | 0% | 10% |  |
