# E191 Grade each burst: "the move has started, will it be big?" (BTC)
E189: the E173 alert is right 73-75% but catches 36-38% of big-move episodes (24% of those starting quiet); raw bursts are right 39-40% only.
Two stages. Candidate = E189 burst (5-minute volume >= 8x and |move| >= 3 std), first in 4h. Read at the live bot's pace: the first quarter-hour
after it plus 1 minute. Only price and volume, because the live source (OKX minute candles) has no taker data.
Features: the 33+5 E173 features at the last closed 15m candle, last-4h range rank, burst volume ratio, burst move in std, move since the
origin, largest 15m volume ratio, burst side against the 24h move, distance beyond the 24h high/low.
Outcome: range of the 4h AFTER the reading >= the E168 bar. LightGBM 200 trees, 7 leaves, rate 0.03, min 40 per leaf.
Training before 2023-07-03 for validation (to 2025-03-28), before 2025-03-28 for final (to 2026-12-21), purged 4h15m.
Cut: fit on the first 75% of training bursts, lowest cut whose precision on the last 25% is >= 55% with at least 40 alerts; refit on all.
PASS: precision >= 2x base AND >= 5 points above the same number of bursts picked by hour-of-week alone, AND above it when picked by the E173 score
alone, day t >= 2, in both periods; and E173 + E191 together catch >= 10 points more episodes than E173 alone. These periods were looked at in
E189 in total, so a pass is graded "live test" with its own record. 22 Dec is an illustration, not evidence.
