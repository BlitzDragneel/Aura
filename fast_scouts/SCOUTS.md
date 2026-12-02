# Fast scouts (15-minute candles, 4-hour horizon) — forward record

Updated 2026-12-02 11:15 UTC. Predictions so far: 2291; scored (horizon passed): 2262. Models trained to 2026-11-03. Every prediction is written before its outcome is known. Information only: no bot trades these.

| Scout | forward AUC | flagged calls | hit rate when flagged | base rate | paper P&L of flags after costs |
|---|---|---|---|---|---|
| UpScout | 0.704 | 36 | 77.8% | 11.4% | +235 bp/trade |
| DownScout | 0.639 | 32 | 34.4% | 19.7% | -159 bp/trade |

Skill is real only if forward AUC stays above 0.55 and flagged hit rates stay above the base rate over hundreds of scored calls (history: UpScout AUC 0.61, DownScout 0.57 in 2025–26).

## Latest call (2026-12-02T11:00 UTC)

| coin | P(up move 4h) | P(down move 4h) | P(trend turns up) | P(trend turns down) | flags |
|---|---|---|---|---|---|
| WIFUSDT | 26% | 8% | 36% | 0% | UP |
| UNIUSDT | 24% | 7% | 0% | 21% |  |
| AAVEUSDT | 23% | 8% | 38% | 0% | TURN↑ |
| HBARUSDT | 22% | 7% | 0% | 19% |  |
| XLMUSDT | 22% | 8% | 37% | 0% | TURN↑ |
| SUIUSDT | 21% | 10% | 39% | 0% | TURN↑ |
| SEIUSDT | 21% | 9% | 49% | 0% | TURN↑ |
| TIAUSDT | 21% | 7% | 0% | 17% |  |
| INJUSDT | 20% | 6% | 0% | 21% |  |
