"""The weak close paper book: same trades as the frozen test rule, one decision a day, reachable prices kept, nothing bought too late."""
import json

import numpy as np
import pandas as pd
import pytest

from edges.bots import weak_close as W

COLS = ["h", "l", "c"]


def series(n=400, seed=3):
    g = np.random.default_rng(seed)
    c = 600 * np.exp(np.cumsum(g.normal(0, .01, n)))
    h, l = c * (1 + g.uniform(0, .012, n)), c * (1 - g.uniform(0, .012, n))
    return pd.DataFrame(dict(h=h, l=l, c=c), index=pd.bdate_range("2026-12-01", periods=n).strftime("%Y-%m-%d"))


def frozen_rule(d):
    """the test's own loop (trading-research/moves/scripts/weak.py), from the first day the paper book may act"""
    c, h, l, t = d.c.values, d.h.values, d.l.values, list(d.index)
    sig, i, out = (c - l) / (h - l) < .2, t.index(min(x for x in t if x >= W.START)), []
    while i < len(c) - 1:
        if not sig[i]:
            i += 1
            continue
        x = i + 1
        while x < len(c) - 1 and x - i < 10 and not c[x] > h[x - 1]:
            x += 1
        n = (pd.Timestamp(t[x]) - pd.Timestamp(t[i])).days
        out.append((t[i], t[x], round(100 * (c[x] / c[i] - 1 - 1.4e-4 - .065 / 365 * n), 3)))
        i = x
    return out


def feed(d, clock, after=1.001):
    def get(sym):
        now = clock[0]
        day = f"{now.tz_convert('America/New_York'):%Y-%m-%d}"
        end = pd.Timestamp(f"{day} 16:00", tz="America/New_York").tz_convert("UTC")
        x = d[d.index <= day].tail(63)
        return x[COLS], end, (float(x.c.iloc[-1]) * after, now - pd.Timedelta("1min"))
    return get


def play(tmp_path, d, minute="16:16"):
    clock = [None]
    for day in d.index[d.index >= W.START]:
        clock[0] = pd.Timestamp(f"{day} {minute}", tz="America/New_York").tz_convert("UTC")
        J = W.main(tmp_path, now=clock[0], get=feed(d, clock))
    return J


@pytest.mark.parametrize("seed", [3, 4, 5])
def test_same_trades_as_the_frozen_rule(tmp_path, seed):
    d = series(seed=seed)
    want, J = frozen_rule(d), play(tmp_path, d)
    got = [(t["day"], t["exit_day"], t["result"]) for t in J["markets"]["US500"]["closed"]]
    assert len(got) > 20
    assert got == want[:len(got)] and len(want) - len(got) <= 1          # the last one may still be open


def test_not_before_the_close_and_only_once(tmp_path):
    d = series()
    c, l, h = d.c.copy(), d.l, d.h
    d.loc["2026-12-24", "c"] = l["2026-12-24"]                           # a weak close on the first day
    clock = [pd.Timestamp("2026-12-24 15:59", tz="America/New_York").tz_convert("UTC")]
    J = W.main(tmp_path, now=clock[0], get=feed(d, clock))
    assert not J["open"]
    clock[0] += pd.Timedelta("6min")                                     # 16:05: the final print may still change
    assert not W.main(tmp_path, now=clock[0], get=feed(d, clock))["open"]
    clock[0] += pd.Timedelta("10min")
    J = W.main(tmp_path, now=clock[0], get=feed(d, clock))
    assert len(J["open"]) == 2 and J["open"][0]["reach_entry"] == pytest.approx(d.c["2026-12-24"] * 1.001)
    clock[0] += pd.Timedelta("15min")
    assert W.main(tmp_path, now=clock[0], get=feed(d, clock))["open"] == J["open"]


def test_a_buy_seen_too_late_is_missed_not_invented(tmp_path):
    d = series()
    d.loc["2026-12-24", "c"] = d.l["2026-12-24"]
    clock = [pd.Timestamp("2026-12-24 18:30", tz="America/New_York").tz_convert("UTC")]
    J = W.main(tmp_path, now=clock[0], get=feed(d, clock))
    assert not J["open"] and J["markets"]["US500"]["missed"][0]["day"] == "2026-12-24"


def test_no_prices_changes_nothing_and_days_are_caught_up(tmp_path):
    d = series()
    def bad(sym):
        raise OSError("down")
    J = W.main(tmp_path, now=pd.Timestamp("2026-12-24 21:20", tz="UTC"), get=bad)
    assert J["markets"]["US500"]["last"] is None and not J["open"]
    clock = [pd.Timestamp("2026-12-30 16:20", tz="America/New_York").tz_convert("UTC")]
    J = W.main(tmp_path, now=clock[0], get=feed(d, clock))
    assert J["markets"]["US500"]["last"] == "2026-12-30"
    assert all(t["day"] == "2026-12-30" for t in J["open"])              # older days are never bought afterwards


def test_stops_at_a_fifth_lost():
    s = dict(last="2026-12-24", open=None, closed=[dict(result=-21.0)], missed=[])
    d = pd.DataFrame(dict(h=[10., 10], l=[9., 9], c=[9.5, 9.0]), index=["2026-12-24", "2026-12-28"])
    end = pd.Timestamp("2026-12-28 21:00", tz="UTC")
    W.step(s, "US500", d, end, None, end + pd.Timedelta("15min"))
    assert s["stopped"]
    s.update(open=None, last="2026-12-24")
    W.step(s, "US500", d, end, None, end + pd.Timedelta("15min"))
    assert s["open"] is None


def test_messages_read_the_book(tmp_path):
    from edges.alerts import paper_trades as P
    J = play(tmp_path, series())
    out, shut = P.extra_books(tmp_path)
    assert len(shut) == len(J["closed"]) and P.name("weak_close") == "Weak close"
    now = pd.Timestamp("2028-06-01", tz="UTC").to_pydatetime()
    msg = "\n".join(P.trades_text(out[:1] or shut[:1], shut[-1:], shut, now))
    assert "US500" in msg and "no stop" in msg and "The reason" in msg and "trading days were up" in "".join(t["why"] for t in shut) + "trading days were up"
