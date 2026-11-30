# Weekly review 2026-W49 (made 2026-11-30 00:31 UTC)

## Signal Lab, last 7 days (all markets; 'moments' = separate hours = real sample size)

| setup | signals | moments | avg R | t | won | five markets avg R | backtest avg R (BTC / gold) |
|---|---|---|---|---|---|---|---|
| S1 with | 93 | 33 | -0.002 | -0.02 | 0.77 | 0.038 | -0.064/-0.147 |
| S2 against | 33 | 18 | -0.249 | -1.39 | 0.52 | -0.587 | 0.01/0.117 |
| S2 with | 60 | 22 | 0.181 | 1.35 | 0.83 | 0.017 | -0.028/0.001 |
| S3 against | 55 | 21 | 0.103 | 0.87 | 0.65 | 0.26 | -0.067/0.111 |
| S3 with | 32 | 18 | 0.109 | 0.65 | 0.81 | 0.314 | -0.029/0.073 |
| S4 against | 59 | 17 | -0.262 | -1.66 | 0.46 | -0.204 | -0.034/0.06 |
| S4 with | 36 | 16 | -0.304 | -1.69 | 0.56 | 0.063 | -0.012/-0.002 |
| S5 against | 13 | 3 | 0.347 | 0.8 | 0.92 | -0.023 | -0.033/-0.033 |
| S5 with | 39 | 9 | -0.18 | -0.89 | 0.67 | -0.147 | 0.026/0.322 |
| S6 against | 28 | 5 | -0.532 | -2.07 | 0.29 | -0.498 | 0.072/-0.142 |
| S6 with | 39 | 5 | 0.079 | 0.3 | 0.72 | -0.01 | 0.09/0.007 |
| S7 against | 30 | 10 | 0.206 | 0.82 | 0.73 | 0.382 | 0.009/-0.213 |
| S7 with | 31 | 6 | 0.1 | 0.38 | 0.87 | -0.198 | 0.076/-0.104 |

**Signals sent with a trade plan this week:** {'signals': 4, 'moments': 3, 'avg_R': -1.061, 't': -24.34, 'won': 0.0}
**Learning changes this week:** [{'ms': 1795396559059, 'cell': 'S4 with', 'frm': None, 'to': 'muted', 'n': 28, 'avg_R': -0.225, 't': -1.6}, {'ms': 1795409159458, 'cell': 'S4 with', 'frm': 'muted', 'to': None}, {'ms': 1795481153863, 'cell': 'S4 against', 'frm': None, 'to': 'muted', 'n': 20, 'avg_R': -0.224, 't': -1.51}, {'ms': 1795486561616, 'cell': 'S4 against', 'frm': 'muted', 'to': None}, {'ms': 1795608071047, 'cell': 'S1 with', 'frm': None, 'to': 'earned', 'n': 45, 'avg_R': 0.177, 't': 1.71}, {'ms': 1795653062180, 'cell': 'S4 against', 'frm': None, 'to': 'muted', 'n': 25, 'avg_R': -0.222, 't': -1.7}, {'ms': 1795660261357, 'cell': 'S1 with', 'frm': 'earned', 'to': None}, {'ms': 1795660261357, 'cell': 'S4 against', 'frm': 'muted', 'to': None}, {'ms': 1795660888900, 'cell': 'S4 with', 'frm': None, 'to': 'muted', 'n': 36, 'avg_R': -0.182, 't': -1.51}, {'ms': 1795672874699, 'cell': 'S4 with', 'frm': 'muted', 'to': None}, {'ms': 1795745767038, 'cell': 'S4 against', 'frm': None, 'to': 'muted', 'n': 28, 'avg_R': -0.218, 't': -1.79}, {'ms': 1795835764004, 'cell': 'S4 with', 'frm': None, 'to': 'muted', 'n': 38, 'avg_R': -0.195, 't': -1.67}, {'ms': 1795845671641, 'cell': 'S1 with', 'frm': None, 'to': 'earned', 'n': 60, 'avg_R': 0.148, 't': 1.6}, {'ms': 1795873566361, 'cell': 'S1 with', 'frm': 'earned', 'to': None}]

## Recorder (data nobody archives), last 7 days

Coverage: 86 runs per day on average (96 = every 15 minutes).
- BTCUSD: {'rows': 691, 'imbalance_vs_next_hour_corr': 0.03, 'liq_bursts': 42, 'after_burst_same_direction_bp': 2.7, 'spread_bp_widest_hour_utc': 0, 'spread_bp_median': 0.02}
- NAS100: {'rows': 691}
- US30: {'rows': 691}
- XAGUSD: {'rows': 691, 'imbalance_vs_next_hour_corr': -0.031, 'liq_bursts': 24, 'after_burst_same_direction_bp': 17.1, 'spread_bp_widest_hour_utc': 22, 'spread_bp_median': 12.97}
- XAUUSD: {'rows': 691, 'imbalance_vs_next_hour_corr': -0.051, 'liq_bursts': 24, 'after_burst_same_direction_bp': 10.3, 'spread_bp_widest_hour_utc': 19, 'spread_bp_median': 1.82}

## Candle memory forward record (all time; 50% = coin flip, backtest: 52-55% overall, 55-56% on its calls)

| market | scored | right (all) | CALLS right (n) | big-move calls came / base rate |
|---|---|---|---|---|
| XAUUSD | 1206 | 0.51 | 0.524 (233) | 0.0 / 0.0 |
| XAGUSD | 1206 | 0.549 | 0.544 (590) | 0.0 / 0.0 |
| BTCUSD | 1206 | 0.49 | 0.503 (336) | 0.0 / 0.0 |
| NAS100 | 627 | 0.52 | 0.545 (189) | 0.0 / 0.0 |
| US30 | 628 | 0.489 | 0.523 (88) | 0.0 / 0.0 |

Self-reviews this week (what it changed in itself and why):

  worst situations: session Asia 40.1% (n 157), against 24h move 49.7% (n 308), close vote 50.7% (n 361)
- US30: 591 scored (last 90 days, 591 live); right 48.2% overall, 50.0% on 72 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: against 24h move 45.1% (n 233), session London 46.5% (n 159), session Asia 46.8% (n 158)
- wrong calls in the last 7 days: 1410; reasons: high volatility 903, close vote (the look-alikes were split) 899, called against the 24h move 772, shock move 620, session New York 422, session Asia 420, session London 356, unfamiliar situation (few close look-alikes) 298, session late 212
## Self-review 2026-11-27 00:31 UTC
- XAUUSD: 6679 scored (last 90 days, 918 live); right 51.4% overall, 51.8% on 2047 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: unfamiliar 49.2% (n 1336), session New York 49.4% (n 1958), session Asia 50.4% (n 1932)
- XAGUSD: 6679 scored (last 90 days, 918 live); right 52.1% overall, 54.6% on 3019 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.4% (n 1932), session New York 51.2% (n 1958), close vote 51.3% (n 3897)
- BTCUSD: 6583 scored (last 90 days, 918 live); right 51.6% overall, 53.8% on 2093 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.2% (n 4266), session New York 50.7% (n 1930), high volatility 51.4% (n 2272)
- NAS100: 608 scored (last 90 days, 608 live); right 51.8% overall, 51.0% on 408 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 43.6% (n 172), against 24h move 50.5% (n 315), close vote 51.2% (n 373)
- US30: 609 scored (last 90 days, 609 live); right 48.3% overall, 49.4% on 83 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: against 24h move 44.9% (n 234), session London 46.5% (n 159), session Asia 46.8% (n 173)
- wrong calls in the last 7 days: 1330; reasons: close vote (the look-alikes were split) 829, high volatility 811, called against the 24h move 742, shock move 562, session New York 404, session Asia 394, session London 331, unfamiliar situation (few close look-alikes) 275, session late 201
## Self-review 2026-11-28 00:31 UTC
- XAUUSD: 6775 scored (last 90 days, 1014 live); right 51.4% overall, 51.8% on 2072 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.3% (n 1986), unfamiliar 49.4% (n 1355), session Asia 50.3% (n 1960)
- XAGUSD: 6775 scored (last 90 days, 1014 live); right 52.0% overall, 54.5% on 3083 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.5% (n 1960), session New York 51.1% (n 1986), close vote 51.2% (n 3971)
- BTCUSD: 6679 scored (last 90 days, 1014 live); right 51.6% overall, 53.8% on 2110 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.2% (n 4336), session New York 50.5% (n 1958), high volatility 51.3% (n 2293)
- NAS100: 623 scored (last 90 days, 623 live); right 52.2% overall, 51.5% on 421 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 44.1% (n 177), against 24h move 50.5% (n 323), close vote 51.6% (n 382)
- US30: 624 scored (last 90 days, 624 live); right 48.6% overall, 50.6% on 85 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: against 24h move 44.1% (n 238), session London 46.5% (n 159), session Asia 47.8% (n 178)
- wrong calls in the last 7 days: 1278; reasons: close vote (the look-alikes were split) 797, called against the 24h move 719, high volatility 690, shock move 512, session New York 414, session Asia 363, session London 317, unfamiliar situation (few close look-alikes) 283, session late 184
## Self-review 2026-11-29 00:31 UTC
- XAUUSD: 6871 scored (last 90 days, 1110 live); right 51.5% overall, 52.0% on 2114 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.2% (n 2014), unfamiliar 49.5% (n 1375), session Asia 50.6% (n 1988)
- XAGUSD: 6871 scored (last 90 days, 1110 live); right 52.1% overall, 54.6% on 3140 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.6% (n 1988), session New York 51.2% (n 2014), close vote 51.3% (n 4020)
- BTCUSD: 6775 scored (last 90 days, 1110 live); right 51.5% overall, 53.7% on 2150 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.1% (n 4371), session New York 50.4% (n 1986), session London 51.0% (n 1694)
- NAS100: 623 scored (last 90 days, 623 live); right 52.2% overall, 51.5% on 421 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 44.1% (n 177), against 24h move 50.5% (n 323), close vote 51.6% (n 382)
- US30: 624 scored (last 90 days, 624 live); right 48.6% overall, 50.6% on 85 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: against 24h move 44.1% (n 238), session London 46.5% (n 159), session Asia 47.8% (n 178)
- wrong calls in the last 7 days: 1259; reasons: close vote (the look-alikes were split) 781, called against the 24h move 716, high volatility 658, shock move 481, session New York 413, session Asia 361, session London 305, unfamiliar situation (few close look-alikes) 261, session late 180
## Self-review 2026-11-30 00:31 UTC
- XAUUSD: 6967 scored (last 90 days, 1206 live); right 51.4% overall, 51.9% on 2146 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.2% (n 2042), unfamiliar 49.5% (n 1394), session Asia 50.6% (n 2016)
- XAGUSD: 6967 scored (last 90 days, 1206 live); right 52.1% overall, 54.3% on 3203 calls at threshold 0.53. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 50.4% (n 2016), session New York 51.0% (n 2042), close vote 51.4% (n 4060)
- BTCUSD: 6871 scored (last 90 days, 1206 live); right 51.4% overall, 53.5% on 2170 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 50.1% (n 2014), close vote 50.2% (n 4428), high volatility 51.3% (n 2311)
- NAS100: 627 scored (last 90 days, 627 live); right 52.0% overall, 51.3% on 425 calls at threshold 0.5. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 44.1% (n 177), against 24h move 50.0% (n 326), close vote 51.6% (n 382)
- US30: 628 scored (last 90 days, 628 live); right 48.9% overall, 52.3% on 88 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: against 24h move 44.1% (n 238), session London 46.5% (n 159), session Asia 47.8% (n 178)
- wrong calls in the last 7 days: 1270; reasons: close vote (the look-alikes were split) 776, called against the 24h move 713, high volatility 635, shock move 470, session New York 423, session Asia 365, session London 298, unfamiliar situation (few close look-alikes) 232, session late 184

## Questions for the research session

- S2 with: +0.181R over 22 moments live this week; backtest -0.028/0.001. Worth a registered re-test on fresh data?
- S3 against: +0.103R over 21 moments live this week; backtest -0.067/0.111. Worth a registered re-test on fresh data?
- S3 with: +0.109R over 18 moments live this week; backtest -0.029/0.073. Worth a registered re-test on fresh data?
- S7 against: +0.206R over 10 moments live this week; backtest 0.009/-0.213. Worth a registered re-test on fresh data?
- Recorder effects are descriptive until 4+ weeks exist; then register a test (liquidation bursts, imbalance).
- Candle memory: are its CALLS above 54% with 500+ scored per market? Then register a test of it as a filter on lab signals.
