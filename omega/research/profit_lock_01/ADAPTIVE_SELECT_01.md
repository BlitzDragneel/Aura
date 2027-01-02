# ADAPTIVE-SELECT-01 — select strategy using only prior results

Frozen before reading August paths. Per year 2022–26, April warmup, May–July training, August held test. BTC/ETH/SOL spot, 75 archive checksum matches, all five common-universe folds valid. Nine prior entry families, same cost-aware break-even ladder; no training trades cross August boundary. No post-hoc parameter adjustment. Model chooses from pre-existing strategies, not from August data.

Strict gate: minimum 30 training trades across 20 dates, 100bp stress net positive and central 99.5% date-block lower bound positive. Among qualifiers choose largest lower bound. Otherwise do not trade. Comparator: pick largest modeled net20 training mean after sample gate only, regardless of statistical/economic qualification.

| Year | Training-mean pick (weak gate) | August n | August net20 |
| --- | --- | ---: | ---: |
| 2022 | Compression | 34 | +0.49251% |
| 2023 | Panic | 24 | −0.53207% |
| 2024 | RSI recovery | 24 | −0.93572% |
| 2025 | Volume breakout | 21 | +0.68339% |
| 2026 | Donchian24 | 38 | +1.08891% |

Weak-gate comparator 141 setups/80 dates, mean +0.26417% after modeled 20bp; time-exit comparator +0.07718%, 100bp net −0.53583%, date-cluster 99% interval [−0.61497,+1.40022]. 3/5 positive folds. Strict selector chose nothing in all five years, zero trades; mean is undefined, not a positive result. The economically robust gate cannot be weakened based on these outcomes. No actual OMEGA perpetual execution, not guaranteed return or a trade signal. Next replication must use untouched blocks and independently verified costs. Report sources and full training/test aggregate results committed; raw candles not committed. No deployment. Full-result SHA 9d8de7e471cb8d5ca8497c6dfc001515e94d392b44babb6ee032e2a7347d084c.
