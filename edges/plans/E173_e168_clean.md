# E173 Clean re-test of E168 (big move in PIPS), with Astra's review fixes (GitHub issue #3, 21 Dec)
Same target, features, model and alert rule as E168 (plans/E168_abs_bigmove.md), with these changes fixed before
running:
1. Gaps: a row counts only if its past 4h AND its next 4h are 16 contiguous 15m bars (no missing bar, no weekend or
   daily close inside). Rows with gapped horizons are dropped from training, thresholds and scoring.
2. Purge: training rows whose 4h outcome window reaches into the next period are removed (16 bars before each split).
3. Locked threshold: cut = 95th percentile of the model's predictions on its own training rows (as live), fixed before
   validation/final are scored. No same-count re-ranking for the verdict (shown as diagnostic only).
4. Alerts de-clustered as live: at most one per 4h per market.
5. Independent days: verdict uses unique alert UTC days; day-clustered t of (hit - same-period base rate).
6. Baselines at the SAME number of alerts in each period: volatility-now (past-4h range rank) and hour-of-week rate.
Markets: BTCUSD, XAUUSD (live alert markets), XAGUSD reported. Periods as E168 (first 50% / next 25% / last 25%).
Pass (per market): in BOTH validation and final: >= 30 unique alert days, precision >= 2x base, precision >= best
same-count baseline + 5 points (Astra's M01 gate), day-clustered t >= 2. A market that fails loses its live alert.
