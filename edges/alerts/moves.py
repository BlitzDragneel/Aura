"""Where in the move a paper trade got in, and whether an open one has stalled. INFORMATION ONLY: no rule enters, sizes or leaves by anything here.

Both were tested as rules on 26 Dec 2026 (edges/RESULTS.md, "Too late in, too long in") and failed: getting in only in the middle of a move, and getting out when it stalls, did not earn more.

Move so far  the last turning point against the trade is known once price has come back 3 average ranges (20 candles) from it. From there to the entry is the move so far. A usual move is the
             median of the last 50 finished ones on the same chart (at least 20). Hourly candles for trades of up to a few days, daily ones for the slow rules. Only candles that had ended before the entry.
             Early is under a third of a usual move, middle a third to two thirds, late up to a whole one, past usual more than that.
Stalled      a quarter of the time the trade may last has passed without a new best close (5 days for trend riding), after it had been at least one step (TP1) ahead. Told once a trade.
"""
from __future__ import annotations

import numpy as np
import pandas as pd

TURN, WINDOW, LAST, FEWEST = 3., 20, 50, 20
DAILY = {"fifty_trend", "fifty_boom", "fifty_dip", "weak_close", "month_end_bonds", "month_end_other_bonds"}
NONE = {"btc_gold_invvol"}                                                          # a monthly mix has no move of its own
BARS = {"1h": 1400, "1d": 900}


def frame(t):
    return None if t["rule"] in NONE else "1d" if t["rule"] in DAILY else "1h"


def ranges(h, l, c):
    pc = np.r_[c[0], c[:-1]]
    return pd.Series(np.maximum(h, pc) - np.minimum(l, pc)).rolling(WINDOW, min_periods=WINDOW).mean().values


def turns(h, l, c, k=TURN):
    """what is known at the last close: (way of the present swing, its start, its furthest price, the average range, sizes of the finished moves in ranges).
    The same walk as the study's (late_exit/scripts/late.py, zig)"""
    A, n, sizes = ranges(h, l, c), len(c), []
    i = next((j for j in range(n) if A[j] > 0), None)
    if i is None:
        return None
    d, start, far = 1, l[i], h[i]
    for j in range(i + 1, n):
        if not A[j] > 0:
            continue
        up, dn = (h[j], l[j]) if d > 0 else (l[j], h[j])                            # the good and the bad end of this candle for the present swing
        if (far - dn) * d >= k * A[j]:
            sizes.append(abs(far - start) / A[j])
            start, far, d = far, dn, -d
        elif (up - far) * d > 0:
            far = up
    return d, start, far, A[-1], sizes


def reading(bars, entry, side):
    """how much of a usual move had run our way when the trade got in at `entry`. None when there are too few finished moves"""
    x = turns(*(bars[k].values.astype(float) for k in "hlc")) if len(bars) > WINDOW + 5 else None
    if x is None or len(x[4]) < FEWEST or not x[3] > 0:
        return None
    d, start, far, a, sizes = x
    usual = float(np.median(sizes[-LAST:]))
    run = max(0., (entry - (start if d == side else far)) * side / a)               # while price still goes against us, from the furthest point so far
    return dict(share=round(run / usual, 3), with_us=d == side, moves=len(sizes[-LAST:]))


def zone(s):
    return "early" if s < 1 / 3 else "middle" if s < 2 / 3 else "late" if s <= 1 else "past a usual one"


def words(m, side="long"):
    if not m:
        return None
    way, s = "rise" if side == "long" else "fall", m["share"]
    if not m["with_us"]:
        now = "falling" if side == "long" else "rising"
        return f"Where in the move: price was still {now}, so no {way} had started yet (guide)"
    return f"Where in the move: about {round(20 * s) * 5}% of a usual {way} had already run, {zone(s)} (guide)"


def measure(t, get, opened):
    tf = frame(t)
    if tf is None:
        return None
    step = pd.Timedelta({"1h": "1h", "1d": "1D"}[tf])
    b = get(t, tf, BARS[tf])
    m = reading(b[b.index + step <= opened], t.get("fund_entry") or t["entry"], 1 if t.get("side", "long") == "long" else -1)
    return m and dict(m, chart=tf)


def patience(t, days):
    """how long without a new best close counts as stalled"""
    if t["rule"] == "fifty_trend":
        return pd.Timedelta("5D")
    if t["rule"] in NONE:
        return None
    return pd.Timedelta(days=days / 4) if days else None
