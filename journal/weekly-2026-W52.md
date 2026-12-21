# Weekly review 2026-W52 (made 2026-12-21 00:31 UTC)

## Signal Lab, last 7 days (all markets; 'moments' = separate hours = real sample size)

| setup | signals | moments | avg R | t | won | five markets avg R | backtest avg R (BTC / gold) |
|---|---|---|---|---|---|---|---|
| S1 with | 94 | 46 | -0.317 | -2.98 | 0.49 | -0.253 | -0.064/-0.147 |
| S2 against | 46 | 22 | 0.032 | 0.22 | 0.78 | -0.239 | 0.01/0.117 |
| S2 with | 49 | 22 | 0.132 | 0.85 | 0.67 | 0.092 | -0.028/0.001 |
| S3 against | 44 | 21 | -0.178 | -1.2 | 0.68 | -0.202 | -0.067/0.111 |
| S3 with | 52 | 24 | 0.051 | 0.32 | 0.65 | 0.105 | -0.029/0.073 |
| S4 against | 35 | 18 | 0.151 | 1.01 | 0.8 | 0.236 | -0.034/0.06 |
| S4 with | 60 | 30 | 0.032 | 0.21 | 0.63 | 0.072 | -0.012/-0.002 |
| S5 against | 30 | 8 | 0.06 | 0.23 | 0.77 | -0.056 | -0.033/-0.033 |
| S5 with | 26 | 7 | 0.639 | 3.82 | 0.92 | 0.513 | 0.026/0.322 |
| S6 against | 17 | 4 | 0.088 | 0.21 | 0.47 | -0.202 | 0.072/-0.142 |
| S6 with | 54 | 5 | -0.577 | -2.31 | 0.37 | -0.245 | 0.09/0.007 |
| S7 against | 9 | 4 | -0.175 | -0.63 | 0.67 | -0.502 | 0.009/-0.213 |
| S7 with | 34 | 12 | 0.236 | 1.18 | 0.79 | 0.147 | 0.076/-0.104 |
**Learning changes this week:** [{'ms': 1797482761646, 'cell': 'S4 against', 'frm': 'muted', 'to': None}, {'ms': 1797557474064, 'cell': 'S4 against', 'frm': None, 'to': 'muted', 'n': 81, 'avg_R': -0.108, 't': -1.52}, {'ms': 1797561956929, 'cell': 'S4 against', 'frm': 'muted', 'to': None}, {'ms': 1797701484797, 'cell': 'S1 with', 'frm': None, 'to': 'muted', 'n': 189, 'avg_R': -0.082, 't': -1.53}]

## Recorder (data nobody archives), last 7 days

Coverage: 86 runs per day on average (96 = every 15 minutes).
- BTCUSD: {'rows': 695, 'imbalance_vs_next_hour_corr': -0.064, 'liq_bursts': 52, 'after_burst_same_direction_bp': -0.9, 'spread_bp_widest_hour_utc': 0, 'spread_bp_median': 0.02}
- NAS100: {'rows': 695}
- US30: {'rows': 695}
- XAGUSD: {'rows': 695, 'imbalance_vs_next_hour_corr': 0.023, 'liq_bursts': 16, 'after_burst_same_direction_bp': 5.5, 'spread_bp_widest_hour_utc': 0, 'spread_bp_median': 12.15}
- XAUUSD: {'rows': 695, 'imbalance_vs_next_hour_corr': -0.012, 'liq_bursts': 18, 'after_burst_same_direction_bp': -2.0, 'spread_bp_widest_hour_utc': 11, 'spread_bp_median': 1.8}

## Weekly overall-play calls (live)

BTCUSD weekly call: 4/5 right, +29.7% total if followed; BTCUSD this week (2026-12-21): DOWN from 46,242.77; XAUUSD weekly call: 3/5 right, +2.2% total if followed; XAUUSD this week (2026-12-21): DOWN from 3,696.70

| week of | market | call | move | right |
|---|---|---|---|---|
| 2026-11-17 | BTCUSD | DOWN | -4.7 | True |
| 2026-11-17 | XAUUSD | DOWN | -5.74 | True |
| 2026-11-23 | BTCUSD | DOWN | -2.18 | True |
| 2026-11-23 | XAUUSD | DOWN | 3.9 | False |
| 2026-11-30 | BTCUSD | DOWN | -22.45 | True |
| 2026-11-30 | XAUUSD | DOWN | 3.4 | False |
| 2026-12-07 | BTCUSD | DOWN | 2.88 | False |
| 2026-12-07 | XAUUSD | DOWN | -1.91 | True |
| 2026-12-14 | BTCUSD | DOWN | -3.24 | True |
| 2026-12-14 | XAUUSD | DOWN | -1.83 | True |
| 2026-12-21 | BTCUSD | DOWN | open | - |
| 2026-12-21 | XAUUSD | DOWN | open | - |

## Big move in pips alerts (E168; tested 78% BTC / 67% gold vs 21% base)

- BTCUSD: 0 sent, 0/0 came
- XAUUSD: 0 sent, 0/0 came

## Candle memory forward record (all time; 50% = coin flip, backtest: 52-55% overall, 55-56% on its calls)

| market | scored | right (all) | CALLS right (n) | big-move calls came / base rate |
|---|---|---|---|---|
| XAUUSD | 3220 | 0.511 | 0.533 (651) | 0.751 / 0.523 |
| XAGUSD | 3220 | 0.521 | 0.543 (1428) | 0.707 / 0.478 |
| BTCUSD | 3220 | 0.5 | 0.516 (887) | 0.688 / 0.522 |
| NAS100 | 1976 | 0.516 | 0.527 (960) | 0.662 / 0.47 |
| US30 | 1979 | 0.492 | 0.477 (281) | 0.707 / 0.497 |

Self-reviews this week (what it changed in itself and why):

  worst situations: session Asia 45.3% (n 516), close vote 50.8% (n 1108), unfamiliar 51.9% (n 360)
- US30: 1800 scored (last 90 days, 1800 live); right 48.8% overall, 46.4% on 220 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 43.1% (n 239), session Asia 47.1% (n 520), against 24h move 47.7% (n 724)
- wrong calls in the last 7 days: 1392; reasons: close vote (the look-alikes were split) 896, called against the 24h move 782, shock move 507, session New York 416, session Asia 401, high volatility 370, session London 361, unfamiliar situation (few close look-alikes) 319, session late 214
## Self-review 2026-12-18 00:31 UTC
- XAUUSD: 8308 scored (last 90 days, 2933 live); right 51.1% overall, 51.5% on 2501 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 48.6% (n 2433), unfamiliar 49.8% (n 1662), session Asia 50.5% (n 2408)
- XAGUSD: 8308 scored (last 90 days, 2933 live); right 51.6% overall, 54.3% on 3701 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.7% (n 2408), close vote 50.8% (n 4931), session New York 50.8% (n 2433)
- BTCUSD: 7252 scored (last 90 days, 2933 live); right 50.9% overall, 53.2% on 2242 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.8% (n 2125), close vote 50.2% (n 4716), session London 50.5% (n 1814)
- NAS100: 1887 scored (last 90 days, 1887 live); right 51.3% overall, 50.2% on 1323 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 45.0% (n 542), close vote 50.9% (n 1169), against 24h move 51.4% (n 912)
- US30: 1890 scored (last 90 days, 1890 live); right 49.1% overall, 47.1% on 240 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 43.4% (n 251), session Asia 46.9% (n 546), against 24h move 47.3% (n 747)
- wrong calls in the last 7 days: 1398; reasons: close vote (the look-alikes were split) 919, called against the 24h move 790, shock move 488, session Asia 423, session New York 412, session London 349, high volatility 318, unfamiliar situation (few close look-alikes) 303, session late 214
## Self-review 2026-12-19 00:31 UTC
- XAUUSD: 8308 scored (last 90 days, 3029 live); right 51.1% overall, 51.3% on 2484 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 48.4% (n 2433), unfamiliar 49.5% (n 1662), close vote 50.6% (n 5471)
- XAGUSD: 8308 scored (last 90 days, 3029 live); right 51.7% overall, 54.2% on 3694 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.6% (n 2408), close vote 50.8% (n 4969), session New York 50.9% (n 2433)
- BTCUSD: 7252 scored (last 90 days, 3029 live); right 50.9% overall, 53.3% on 2203 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.1% (n 4735), session London 50.1% (n 1814), session New York 50.1% (n 2125)
- NAS100: 1971 scored (last 90 days, 1971 live); right 51.6% overall, 50.7% on 1386 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 44.9% (n 568), against 24h move 50.7% (n 954), close vote 51.1% (n 1227)
- US30: 1974 scored (last 90 days, 1974 live); right 49.1% overall, 47.3% on 279 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 42.8% (n 257), session Asia 46.7% (n 572), against 24h move 46.9% (n 753)
- wrong calls in the last 7 days: 1396; reasons: close vote (the look-alikes were split) 904, called against the 24h move 805, shock move 447, session Asia 433, session New York 404, session London 352, high volatility 293, unfamiliar situation (few close look-alikes) 289, session late 207
## Self-review 2026-12-20 00:31 UTC
- XAUUSD: 8308 scored (last 90 days, 3125 live); right 51.2% overall, 51.7% on 2481 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 48.5% (n 2433), unfamiliar 50.2% (n 1662), close vote 50.6% (n 5458)
- XAGUSD: 8308 scored (last 90 days, 3125 live); right 51.7% overall, 54.3% on 3736 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.7% (n 2408), close vote 50.8% (n 4961), session New York 51.2% (n 2433)
- BTCUSD: 7252 scored (last 90 days, 3125 live); right 50.8% overall, 53.5% on 2213 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 49.9% (n 4718), session London 49.9% (n 1814), session New York 50.1% (n 2125)
- NAS100: 1971 scored (last 90 days, 1971 live); right 51.6% overall, 50.7% on 1386 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 44.9% (n 568), against 24h move 50.7% (n 954), close vote 51.1% (n 1227)
- US30: 1974 scored (last 90 days, 1974 live); right 49.1% overall, 47.3% on 279 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 42.8% (n 257), session Asia 46.7% (n 572), against 24h move 46.9% (n 753)
- wrong calls in the last 7 days: 1365; reasons: close vote (the look-alikes were split) 891, called against the 24h move 771, shock move 453, session Asia 424, session New York 393, session London 345, high volatility 296, unfamiliar situation (few close look-alikes) 256, session late 203
## Self-review 2026-12-21 00:31 UTC
- XAUUSD: 8307 scored (last 90 days, 3220 live); right 50.9% overall, 51.6% on 2488 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 48.1% (n 2432), unfamiliar 49.7% (n 1662), close vote 50.3% (n 5448)
- XAGUSD: 8307 scored (last 90 days, 3220 live); right 51.8% overall, 54.5% on 3756 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.6% (n 4947), session Asia 51.0% (n 2408), session New York 51.1% (n 2432)
- BTCUSD: 7251 scored (last 90 days, 3220 live); right 50.9% overall, 53.2% on 2209 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.1% (n 4706), session London 50.3% (n 1814), session New York 50.3% (n 2124)
- NAS100: 1976 scored (last 90 days, 1976 live); right 51.6% overall, 50.8% on 1391 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 44.9% (n 568), against 24h move 50.7% (n 954), close vote 51.1% (n 1229)
- US30: 1979 scored (last 90 days, 1979 live); right 49.2% overall, 47.7% on 281 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 43.5% (n 262), session Asia 46.7% (n 572), against 24h move 46.9% (n 754)
- wrong calls in the last 7 days: 1360; reasons: close vote (the look-alikes were split) 881, called against the 24h move 752, shock move 455, session Asia 415, session New York 392, session London 353, high volatility 297, unfamiliar situation (few close look-alikes) 267, session late 200

## Questions for the research session

- S2 with: +0.132R over 22 moments live this week; backtest -0.028/0.001. Worth a registered re-test on fresh data?
- S4 against: +0.151R over 18 moments live this week; backtest -0.034/0.06. Worth a registered re-test on fresh data?
- S7 with: +0.236R over 12 moments live this week; backtest 0.076/-0.104. Worth a registered re-test on fresh data?
- Recorder effects are descriptive until 4+ weeks exist; then register a test (liquidation bursts, imbalance).
- Candle memory: are its CALLS above 54% with 500+ scored per market? Then register a test of it as a filter on lab signals.
