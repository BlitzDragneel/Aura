# E189 Whale entries, stop hunts, distribution: minute order flow (owner's request, 22 Dec 2026)
Why: BTC rose 8% on 22 Dec after 20:25 UTC. The big-move alert (E173) scored 0.06-0.09 against a cut of 0.65 in the four hours before: it learns
from recent volatility and the market was quiet. 20:25 traded 78M USD in one minute against a normal 2M.
Data: Binance BTCUSDT perp 1m with taker-buy volume and trade count, 2020-01..2026-12-21. Gold and silver perps 1m from their start
(2025-12 / 2026-01) only as a frozen replication. Everything at minute t uses minutes <= t, entry at the open of minute t+1.
Medians/deviations = previous 24h (1,440 minutes), excluding the window being judged.
A. BURST ("a whale enters"): last 5 minutes traded >= 8x the median 5-minute volume AND |5m return| >= 3 x the 24h std of 5m returns; first
   one in 4h. Question 1: does the 4h AFTER the burst reach the big-move bar of E168 (top 20% of the past 20 days' 4h ranges)? vs all minutes, vs
   the hour-of-week schedule and vs the last 4h's range at the same count. Question 2 (recall): what share of all big-move episodes did (i) the E173 alert,
   (ii) the burst, (iii) either catch, and how much of the move was left. PASS as a timing alert: >= 2x base and >= best baseline + 5 points
   in validation AND final, day-clustered t >= 2.
B. DIRECTION rules, hold 1h and 4h, one position at a time per rule:
   W1 follow a burst with big average trade size (>= 1.5x median) and takers >= 60% on its side; stop = price before the burst
   W2 follow a burst with ordinary trade size (control: the crowd)
   W3 stop hunt: in the last 15 minutes price passed the prior 24h high/low by >= 0.05%, volume >= 3x, and is back inside: trade back inside,
      stop beyond the extreme
   W4 absorption: last 60 min taker imbalance beyond 2 std (past 20 days, hourly), volume >= 2x, price moved the other way or < 0.1 x hourly
      range: trade against the takers, stop 1.5 x mean hourly range
   W5 = W4 only within 25% of the 24h range from the high (selling into buyers = distribution) or the low (accumulation)
   W6 divergence: new 24h price high while the 24h sum of taker delta is below zero: short (mirror: long); stop 1.5 x mean hourly range
   Costs: 10 USD per round trip (owner's broker); stress 0.10%. 12 cells. Discovery 2020-22, validation 2023-24, final 2025-26.
   PASS: mean > 0 in all three, week-clustered t >= 2 in validation and final.
C. MODEL, every 15 minutes: flow features (return, taker imbalance, volume ratio, trade size ratio, price move per unit of flow, over 5/15/60/240 min;
   place in the 24h range; clock) -> next 1h and 4h direction. LightGBM (200 trees, 15 leaves, rate 0.05), walk-forward by calendar year
   2022..2026, purged 4h15m; confidence cuts = top 5% each side from the last 20% of each training set (model fitted on the first 80%).
   Control: the same with price features only. PASS as B with validation 2022-23, final 2024-26.
D. EARLY WARNING: E173 model + flow features, E173's protocol. Adopt only if precision does not fall and alerts-caught episodes rise in both periods.
A pass goes to Astra for replication and to the paper ledger first. Timing alerts (A, D) may go live in the existing alert once passed.
