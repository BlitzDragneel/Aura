# Weekly review 2026-W53 (made 2026-12-28 00:32 UTC)

## Signal Lab, last 7 days (all markets; 'moments' = separate hours = real sample size)

| setup | signals | moments | avg R | t | won | five markets avg R | backtest avg R (BTC / gold) |
|---|---|---|---|---|---|---|---|
| S1 with | 95 | 40 | 0.178 | 1.46 | 0.68 | 0.203 | -0.064/-0.147 |
| S2 against | 42 | 19 | -0.392 | -2.23 | 0.62 | -0.522 | 0.01/0.117 |
| S2 with | 52 | 27 | -0.027 | -0.21 | 0.79 | 0.156 | -0.028/0.001 |
| S3 against | 45 | 26 | -0.067 | -0.46 | 0.58 | 0.257 | -0.067/0.111 |
| S3 with | 42 | 19 | -0.064 | -0.36 | 0.57 | 0.047 | -0.029/0.073 |
| S4 against | 43 | 20 | -0.276 | -1.69 | 0.58 | -0.219 | -0.034/0.06 |
| S4 with | 54 | 25 | 0.157 | 1.24 | 0.81 | 0.574 | -0.012/-0.002 |
| S5 against | 31 | 7 | -0.292 | -1.02 | 0.26 | -0.686 | -0.033/-0.033 |
| S5 with | 27 | 6 | -0.083 | -0.3 | 0.78 | 0.046 | 0.026/0.322 |
| S6 against | 24 | 3 | -0.317 | -0.9 | 0.42 | 0.134 | 0.072/-0.142 |
| S6 with | 42 | 5 | -0.168 | -0.47 | 0.62 | -0.087 | 0.09/0.007 |
| S7 against | 16 | 9 | -0.403 | -1.66 | 0.62 | -0.608 | 0.009/-0.213 |
| S7 with | 25 | 9 | -0.416 | -1.53 | 0.28 | -0.425 | 0.076/-0.104 |
**Learning changes this week:** [{'ms': 1797851762831, 'cell': 'S1 with', 'frm': 'muted', 'to': None}, {'ms': 1797907560565, 'cell': 'S1 with', 'frm': None, 'to': 'muted', 'n': 204, 'avg_R': -0.077, 't': -1.5}, {'ms': 1797918361257, 'cell': 'S1 with', 'frm': 'muted', 'to': None}, {'ms': 1798046164078, 'cell': 'S7 against', 'frm': None, 'to': 'muted', 'n': 41, 'avg_R': -0.18, 't': -1.59}, {'ms': 1798279744912, 'cell': 'S4 against', 'frm': None, 'to': 'muted', 'n': 105, 'avg_R': -0.098, 't': -1.55}]

## Recorder (data nobody archives), last 7 days

Coverage: 87 runs per day on average (96 = every 15 minutes).
- BTCUSD: {'rows': 701, 'imbalance_vs_next_hour_corr': -0.001, 'liq_bursts': 45, 'after_burst_same_direction_bp': 38.1, 'spread_bp_widest_hour_utc': 0, 'spread_bp_median': 0.02}
- NAS100: {'rows': 701}
- US30: {'rows': 701}
- XAGUSD: {'rows': 701, 'imbalance_vs_next_hour_corr': 0.073, 'liq_bursts': 11, 'after_burst_same_direction_bp': -29.3, 'spread_bp_widest_hour_utc': 0, 'spread_bp_median': 12.45}
- XAUUSD: {'rows': 701, 'imbalance_vs_next_hour_corr': 0.064, 'liq_bursts': 14, 'after_burst_same_direction_bp': -6.3, 'spread_bp_widest_hour_utc': 0, 'spread_bp_median': 1.82}

## Weekly overall-play calls (live)

BTCUSD weekly call: 4/6 right, +23.5% total if followed; BTCUSD this week (2026-12-28): DOWN from 49,106.15; XAUUSD weekly call: 4/6 right, +3.8% total if followed; XAUUSD this week (2026-12-28): DOWN from 3,637.50

| week of | market | call | move | right |
|---|---|---|---|---|
| 2026-11-23 | BTCUSD | DOWN | -2.18 | True |
| 2026-11-23 | XAUUSD | DOWN | 3.9 | False |
| 2026-11-30 | BTCUSD | DOWN | -22.45 | True |
| 2026-11-30 | XAUUSD | DOWN | 3.4 | False |
| 2026-12-07 | BTCUSD | DOWN | 2.88 | False |
| 2026-12-07 | XAUUSD | DOWN | -1.91 | True |
| 2026-12-14 | BTCUSD | DOWN | -3.24 | True |
| 2026-12-14 | XAUUSD | DOWN | -1.83 | True |
| 2026-12-21 | BTCUSD | DOWN | 6.19 | False |
| 2026-12-21 | XAUUSD | DOWN | -1.6 | True |
| 2026-12-28 | BTCUSD | DOWN | open | - |
| 2026-12-28 | XAUUSD | DOWN | open | - |

## Big move in pips alerts (Bitcoin; clean re-test E173: 71-72% vs 21% base)

- BTCUSD: 0 sent, 0/0 came

## Candle memory forward record (all time; 50% = coin flip, backtest: 52-55% overall, 55-56% on its calls)

| market | scored | right (all) | CALLS right (n) | big-move calls came / base rate |
|---|---|---|---|---|
| XAUUSD | 3892 | 0.512 | 0.535 (825) | 0.748 / 0.536 |
| XAGUSD | 3892 | 0.524 | 0.541 (1792) | 0.701 / 0.479 |
| BTCUSD | 3892 | 0.503 | 0.524 (1050) | 0.673 / 0.52 |
| NAS100 | 2284 | 0.503 | 0.518 (1028) | 0.655 / 0.48 |
| US30 | 2287 | 0.495 | 0.478 (314) | 0.711 / 0.501 |

Self-reviews this week (what it changed in itself and why):

  worst situations: session Asia 43.5% (n 646), against 24h move 48.5% (n 1087), weekend 50.0% (n 20)
- US30: 2249 scored (last 90 days, 2249 live); right 49.3% overall, 46.6% on 305 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 45.0% (n 298), against 24h move 46.6% (n 888), session Asia 48.5% (n 650)
- wrong calls in the last 7 days: 1388; reasons: close vote (the look-alikes were split) 922, called against the 24h move 765, session Asia 427, session New York 423, shock move 374, session London 341, unfamiliar situation (few close look-alikes) 275, session late 197, high volatility 175
## Self-review 2026-12-25 00:32 UTC
- XAUUSD: 8307 scored (last 90 days, 3604 live); right 50.6% overall, 51.3% on 2484 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 47.7% (n 2432), close vote 49.9% (n 5438), unfamiliar 49.9% (n 1662)
- XAGUSD: 8307 scored (last 90 days, 3604 live); right 51.7% overall, 53.8% on 4193 calls at threshold 0.52. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.7% (n 5003), high volatility 50.9% (n 2894), session Asia 51.0% (n 2408)
- BTCUSD: 7251 scored (last 90 days, 3604 live); right 50.9% overall, 53.0% on 2188 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.5% (n 2124), session London 50.2% (n 1814), high volatility 50.3% (n 2569)
- NAS100: 2279 scored (last 90 days, 2279 live); right 50.3% overall, 53.8% on 446 calls at threshold 0.54. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 43.8% (n 666), against 24h move 48.2% (n 1095), weekend 50.0% (n 20)
- US30: 2282 scored (last 90 days, 2282 live); right 49.5% overall, 47.6% on 313 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 45.5% (n 301), against 24h move 46.4% (n 899), session Asia 48.8% (n 670)
- wrong calls in the last 7 days: 1333; reasons: close vote (the look-alikes were split) 892, called against the 24h move 744, session New York 419, session Asia 400, shock move 331, session London 325, unfamiliar situation (few close look-alikes) 270, session late 189, high volatility 151
## Self-review 2026-12-26 00:32 UTC
- XAUUSD: 8307 scored (last 90 days, 3700 live); right 50.6% overall, 51.2% on 2460 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 47.8% (n 2432), close vote 50.0% (n 5431), session Asia 50.0% (n 2408)
- XAGUSD: 8307 scored (last 90 days, 3700 live); right 51.6% overall, 53.7% on 4196 calls at threshold 0.52. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 50.7% (n 2432), close vote 50.8% (n 5008), high volatility 50.9% (n 2894)
- BTCUSD: 7251 scored (last 90 days, 3700 live); right 50.8% overall, 53.0% on 2168 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.3% (n 2124), session London 50.2% (n 1814), close vote 50.3% (n 4758)
- NAS100: 2279 scored (last 90 days, 2279 live); right 50.3% overall, 53.8% on 446 calls at threshold 0.54. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 43.8% (n 666), against 24h move 48.2% (n 1095), weekend 50.0% (n 20)
- US30: 2282 scored (last 90 days, 2282 live); right 49.5% overall, 47.6% on 313 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 45.5% (n 301), against 24h move 46.4% (n 899), session Asia 48.8% (n 670)
- wrong calls in the last 7 days: 1265; reasons: close vote (the look-alikes were split) 844, called against the 24h move 734, session New York 405, session Asia 370, session London 307, unfamiliar situation (few close look-alikes) 287, shock move 283, session late 183, high volatility 113
## Self-review 2026-12-27 00:32 UTC
- XAUUSD: 8307 scored (last 90 days, 3796 live); right 50.7% overall, 51.5% on 2487 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 48.1% (n 2432), close vote 50.1% (n 5415), session Asia 50.1% (n 2408)
- XAGUSD: 8307 scored (last 90 days, 3796 live); right 51.7% overall, 53.7% on 4237 calls at threshold 0.52. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.6% (n 4972), high volatility 50.9% (n 2894), session New York 51.0% (n 2432)
- BTCUSD: 7251 scored (last 90 days, 3796 live); right 50.8% overall, 53.2% on 2170 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.5% (n 2124), close vote 50.3% (n 4757), high volatility 50.4% (n 2564)
- NAS100: 2279 scored (last 90 days, 2279 live); right 50.3% overall, 53.8% on 446 calls at threshold 0.54. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 43.8% (n 666), against 24h move 48.2% (n 1095), weekend 50.0% (n 20)
- US30: 2282 scored (last 90 days, 2282 live); right 49.5% overall, 47.6% on 313 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 45.5% (n 301), against 24h move 46.4% (n 899), session Asia 48.8% (n 670)
- wrong calls in the last 7 days: 1266; reasons: close vote (the look-alikes were split) 847, called against the 24h move 740, session New York 398, session Asia 375, session London 308, shock move 284, unfamiliar situation (few close look-alikes) 281, session late 185, high volatility 110
## Self-review 2026-12-28 00:32 UTC
- XAUUSD: 8307 scored (last 90 days, 3892 live); right 50.9% overall, 51.5% on 2477 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 48.2% (n 2432), close vote 50.2% (n 5407), session Asia 50.5% (n 2408)
- XAGUSD: 8307 scored (last 90 days, 3892 live); right 51.7% overall, 53.9% on 4251 calls at threshold 0.52. No change (nothing beat the current settings on fresh data).
  worst situations: close vote 50.7% (n 4953), session New York 50.7% (n 2432), high volatility 50.9% (n 2835)
- BTCUSD: 7251 scored (last 90 days, 3892 live); right 50.8% overall, 53.2% on 2166 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session New York 49.3% (n 2124), high volatility 50.2% (n 2517), close vote 50.3% (n 4746)
- NAS100: 2284 scored (last 90 days, 2284 live); right 50.3% overall, 53.7% on 447 calls at threshold 0.54. No change (nothing beat the current settings on fresh data).
  worst situations: session Asia 43.8% (n 666), weekend 47.6% (n 21), against 24h move 48.3% (n 1096)
- US30: 2287 scored (last 90 days, 2287 live); right 49.5% overall, 47.8% on 314 calls at threshold 0.55. No change (nothing beat the current settings on fresh data).
  worst situations: session late 45.4% (n 302), against 24h move 46.4% (n 900), close vote 48.8% (n 1333)
- wrong calls in the last 7 days: 1266; reasons: close vote (the look-alikes were split) 851, called against the 24h move 749, session New York 408, session Asia 372, session London 302, shock move 276, unfamiliar situation (few close look-alikes) 261, session late 184, high volatility 109

## Questions for the research session

- S1 with: +0.178R over 40 moments live this week; backtest -0.064/-0.147. Worth a registered re-test on fresh data?
- S4 with: +0.157R over 25 moments live this week; backtest -0.012/-0.002. Worth a registered re-test on fresh data?
- Recorder effects are descriptive until 4+ weeks exist; then register a test (liquidation bursts, imbalance).
- Candle memory: are its CALLS above 54% with 500+ scored per market? Then register a test of it as a filter on lab signals.
