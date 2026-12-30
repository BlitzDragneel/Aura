# Gold edge exit audit, 30 December 2026

Paper only. No order routes or changes to entries or exit decisions. Run from omega/railway_site with Bun.

    bun tests/test_gold.ts
    bun tests/exit_replay.ts /path/to/XAUUSDT-1m-2026-*.zip

Use only Jan, Mar–Jul, Sep–Oct 2026 from https://data.binance.vision/?prefix=data/futures/um/monthly/klines/XAUUSDT/1m/ . The input list matters. No bridging long context gaps. 113 eligible days with 20 recent complete sessions, 102 no-entry days, 11 simulated edge signals. Entries use the next minute open one minute after signal, with the partial entry minute excluded as in the watcher. The 5m break logic is shared with the paper engine. This approximates prompt delivery. Other alerts, duplicate suppression, quote depth, funding and account constraints are not simulated. Price costs use the paper engine model. Trade bars cannot verify broker fills.

Exit on the next bar open after a trigger. Stop has priority on ambiguous bars. After a completed close reaches 20% of initial risk in profit, compare a 50% closing-peak trail, two consecutive opposing candles with adverse close changes, lost three-minute momentum, or half out with half held. The time-scaled alternative exits at risk times the square root of remaining minutes divided by 1440. Half exits assume divisible exposure.

|Exit|Wins|Net USD/oz|Closed drawdown|Better/worse vs hold|
|---|---:|---:|---:|---:|
|Hold|6|191.36|61.08|–|
|Trail|8|83.18|41.42|4/4|
|Two candles|9|55.61|41.42|4/5|
|Momentum|8|25.86|41.42|4/5|
|Half|8|119.97|41.42|3/6|
|Time scaled|7|106.91|61.08|3/4|

Dec 30 was a separate example that prompted the study. Replay https://fapi.binance.com/fapi/v1/klines?symbol=XAUUSDT&interval=1m&startTime=1798633860000&limit=565 from 12:31 UTC until 21:55 UTC with sell 3534.17 and risk 46.50. Recorded low 3520.15, gross peak 14.02, gross at exit 0.82, estimated costs 0.32. Compare hold 0.50 with trail 6.03, two candles 10.25, momentum 9.64, half 5.62 and time scaled 6.69. No rule qualifies for adoption. Results are exploratory, with no independent validation.
