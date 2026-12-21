# E176 Range fade only when the E168 size model expects a QUIET 4h (owner's markets; IDEAS.md item)
Question: when the big-move model (E168/E173: same features, LightGBM params, gap-free rows, 4h15m purge) says the next
4h will be quiet, do 15m closes beyond the last 4h range snap back? (Fakeouts are what the owner says we keep calling.)
Data: candle memory 15m frame (seed + bot-state memory). Markets: BTCUSD, XAUUSD, XAGUSD. NAS100/US30 have only ~60
days of 15m memory -> reported as "too little data", not tested.
Periods: as E173 (first 50% train / next 25% validation / last 25% final); final model retrained on rows before the
second split minus purge, exactly as E173.
Signal at a bar's close t (row must pass E173 contiguous()):
- breakout up: close > highest high of bars t-16..t-1 -> SHORT; breakout down: close < lowest low of t-16..t-1 -> LONG.
- QUIET: model probability at t <= 20th percentile of the model's predictions on its own training rows (locked).
Trade: enter at close of t; stop 1.0 x ATR14(15m) away, target 1.0 x ATR14; if both touched in one bar -> stop;
time exit at close of t+16. One open trade per market at a time.
Costs: owner broker spread per round trip (BTC USD 10, XAU 0.20, XAG 0.03) subtracted. Result in R (stop = 1R).
Baselines in the same period: F_all = the same fade on every breakout (no quiet filter); FOLLOW = the quiet set traded
the other way.
Pass (per market): in BOTH validation and final: >= 30 trades, mean net R > 0, day-clustered t >= 2, and mean net R
> F_all mean net R. A pass is a paper-only candidate (no channel signal without the owner).
