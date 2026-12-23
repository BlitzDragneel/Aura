# E192 Signal Lab forward review (first full one; IDEAS.md top item)
Snapshot pinned: bot-state e5808f3888f4d580a1481663f2b139816d51437c (siglab/signals.json, signals 15 Nov - 23 Dec 2026). The rules were frozen and the results
written as they happened, so this is all forward data: no discovery/validation split. Already seen before this plan: the daily
journal's pooled averages per setup x trend side, and the weekly W52 table. NOT seen: any setup x side x market cell, or part B.
Usable: XAUUSD, XAGUSD, BTCUSD. NAS100/US30 signals without seen_ms are void as evidence (E182): only counted. Coins: supporting only.
R = R_ladder (after the scorer's spread). Clusters: UTC day.

A. Cells = setup (S1-S7) x with/against trend x market (3 markets, 42 cells), all closed signals.
 A1 Unmute rule from IDEAS.md: cell muted in priors.json (own market, or "everywhere") with >= 30 forward signals and avg > 0.
 A2 Evidence grade: PASS = n >= 30, avg > 0, day t >= 2 AND the cell's t above the 95th percentile of the best t over all cells
    with n >= 15 when whole days are sign-flipped (2,000 draws, the same flip for all cells of a day). A bare CONFIDENT/PROMISING label is
    reported but is not a pass.
 A3 Does the record repeat? Spearman between cell averages in 15 Nov - 3 Dec and 4 - 22 Dec (cells with >= 8 in both halves).
B. Honest fill. Gold, silver and BTC signals are scored from the candle close, but the bot publishes them only at its next commit
 of signals.json. Re-score each with edges/auditor/core.score, same stop and targets, on Binance perp 1m candles:
 B0 from the candle close (must match the recorded R: correlation >= 0.9, else part B is void);
 B1 from the first signals.json commit at least 1 minute after the close; if price is already beyond the stop or TP1, the trade is not taken.
 Report avg R of B0 and B1 on the same signals, day t of the paired difference. If B1 is lower than B0 with t <= -2, the lab must
 score these markets from the seen time too (as it does for indexes since 22 Dec).
 A2 is also run on B1; a PASS needs both.
