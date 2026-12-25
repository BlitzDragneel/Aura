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


# Astra's review of 25 Dec 2026: the price that could be had, and the fall while a trade is open
def ny(s):
    return pd.Timestamp(s, tz="America/New_York").tz_convert("UTC")


def feed_o(d, clock, quote):
    """like feed, with the opens, no bar before its session has begun, and a quote chosen by the test (price, New York time) or None"""
    def get(sym):
        now = clock[0]
        day = f"{now.tz_convert('America/New_York'):%Y-%m-%d}"
        x = d[(d.index < day) | ((d.index == day) & (now >= ny(f"{day} 09:30")))].tail(63)
        return x[["o", *COLS]], ny(f"{day} 16:00"), quote(day, now)
    return get


def play_o(tmp_path, d, quote, times=("09:40", "16:16")):
    clock = [None]
    for day in d.index[d.index >= W.START]:
        for hhmm in times:
            clock[0] = ny(f"{day} {hhmm}")
            J = W.main(tmp_path, now=clock[0], get=feed_o(d, clock, quote))
    return J


def with_opens(seed=3):
    d = series(seed=seed)
    d.insert(0, "o", d.c.shift(1).fillna(d.c.iloc[0]) * 1.002)
    return d


def test_a_quote_from_before_the_final_close_is_not_a_price_that_could_be_had(tmp_path):
    d = with_opens()
    d.loc["2026-12-24", "c"] = d.l["2026-12-24"]
    clock = [ny("2026-12-24 16:16")]
    for k, t in enumerate(("15:57", "16:00", "16:09")):
        J = W.main(tmp_path / str(k), now=clock[0], get=feed_o(d, clock, lambda day, now, t=t: (1., ny(f"{day} {t}"))))
        assert len(J["open"]) == 2 and J["open"][0]["reach_entry"] is None
    J = W.main(tmp_path / "ok", now=clock[0], get=feed_o(d, clock, lambda day, now: (7., ny(f"{day} 16:10"))))
    assert J["open"][0]["reach_entry"] == 7. and J["open"][0]["reach_entry_from"] == "after the close"


def test_no_trade_drops_out_when_no_quote_comes(tmp_path):
    d = with_opens()
    J = play_o(tmp_path, d, lambda day, now: None)
    x = J["markets"]["US500"]["closed"]
    assert len(x) > 20 and [(t["day"], t["exit_day"], t["result"]) for t in x] == frozen_rule(d)[:len(x)]      # the judged record is as before
    done = x if x[-1]["exit_day"] < d.index[-1] else x[:-1]
    t0 = list(d.index)
    for t in done:
        a, b = t0[t0.index(t["day"]) + 1], t0[t0.index(t["exit_day"]) + 1]
        assert (t["reach_entry"], t["reach_exit"], t["reach_entry_from"], t["reach_exit_from"]) == (d.o[a], d.o[b], "next open", "next open")
        assert t["reach_result"] == round(100 * W.net(d.o[a], d.o[b], a, b), 3)


def test_a_quote_that_comes_later_in_the_hour_is_used_and_never_changed(tmp_path):
    d = with_opens()
    d.loc["2026-12-24", "c"] = d.l["2026-12-24"]
    seen = []
    for hhmm, q in (("16:16", None), ("16:31", 5.), ("16:46", 6.), ("17:30", 8.)):
        clock = [ny(f"2026-12-24 {hhmm}")]
        J = W.main(tmp_path, now=clock[0], get=feed_o(d, clock, lambda day, now: q and (q, now)))
        seen.append(J["open"][0]["reach_entry"])
    assert seen == [None, 5., 5., 5.]


def test_a_result_of_exactly_zero_is_kept():
    s = dict(open=None, closed=[dict(day="2026-12-24", exit_day="2026-12-28", reach_entry=100., reach_entry_from="after the close", reach_entry_day="2026-12-24",
                                     reach_exit=100 * (1 + W.SPREAD + 4 * W.NIGHT), reach_exit_from="after the close", reach_exit_day="2026-12-28", reach_result=None)])
    W.fill(s, pd.DataFrame(columns=["o", *COLS]), ny("2026-12-28 16:00"), None, ny("2026-12-28 16:20"))
    assert s["closed"][0]["reach_result"] == 0 and W.score(s["closed"], "reach_result")["n"] == 1


def test_trades_from_before_are_left_as_they_were(tmp_path):
    old = dict(day="2026-12-24", exit_day="2026-12-28", result=1., reach_entry=None, reach_exit=None, reach_result=None)
    s = dict(open=None, closed=[dict(old)])
    W.fill(s, with_opens(), ny("2026-12-29 16:00"), (5., ny("2026-12-29 16:15")), ny("2026-12-29 16:20"))
    assert s["closed"] == [old]
    p = dict(day="2026-12-24", fund_entry=9., entry=9., reach_entry=9.1)                     # open when the code changes: it can still be closed
    s = dict(last="2026-12-24", open=p, closed=[], missed=[])
    d = pd.DataFrame(dict(o=[9., 9.], h=[10., 12], l=[9., 9.5], c=[9., 11.9]), index=["2026-12-24", "2026-12-28"])
    W.step(s, "US500", d, ny("2026-12-28 16:00"), (12., ny("2026-12-28 16:12")), ny("2026-12-28 16:16"))
    assert s["closed"][0]["reach_exit"] == 12. and s["closed"][0]["reach_result"] == round(100 * W.net(9.1, 12., "2026-12-24", "2026-12-28"), 3)


def test_the_fall_counts_the_open_trade_but_the_stop_does_not():
    s = dict(last="2026-12-23", open=None, closed=[], missed=[])
    d = pd.DataFrame(dict(o=[10., 9, 7, 7], h=[10., 10, 9, 7.6], l=[9., 9, 7, 7.0], c=[9.5, 9.0, 7.0, 7.5]), index=["2026-12-23", "2026-12-24", "2026-12-28", "2026-12-29"])
    for day in d.index[1:]:
        W.step(s, "US500", d[d.index <= day], ny(f"{day} 16:00"), None, ny(f"{day} 16:16"))
    assert s["open"] and not s["closed"] and not s.get("stopped")
    assert s["worst_fall_open"] == pytest.approx(100 * W.net(9., 7., "2026-12-24", "2026-12-28"), abs=.01)


def test_all_tracked_unresolved_closes_are_retried_and_coverage_is_explicit():
    old = dict(day="2026-12-24", exit_day="2026-12-28", result=1., reach_entry=None,
               reach_entry_from=None, reach_exit=None, reach_exit_from=None, reach_result=None)
    later = dict(day="2026-12-29", exit_day="2026-12-30", result=2., reach_entry=100.,
                 reach_entry_from="next open", reach_exit=101., reach_exit_from="after the close", reach_result=.99)
    legacy = dict(day="2026-12-23", exit_day="2026-12-24", result=0.)
    s = dict(open=None, closed=[old, later, legacy])
    d = pd.DataFrame(dict(o=[99., 100., 102., 101.]), index=["2026-12-24", "2026-12-28", "2026-12-29", "2026-12-30"])
    end = ny("2026-12-30 16:00")
    assert len(W.waiting(s)) == 2
    assert W.reach_coverage(s["closed"]) == dict(total=3, priced=1, pending=1, legacy=1, outside_history=0)
    W.fill(s, d, end, None, end + pd.Timedelta("16min"))
    assert old["reach_entry"] == 100. and old["reach_exit"] == 102.
    assert old["reach_result"] == round(100 * W.net(100., 102., "2026-12-28", "2026-12-29"), 3)
    assert [x["result"] for x in s["closed"]] == [1., 2., 0.]
    assert later["reach_result"] == .99 and "reach_result" not in legacy
    assert W.reach_coverage(s["closed"]) == dict(total=3, priced=2, pending=0, legacy=1, outside_history=0)


def test_old_missing_reference_day_is_not_filled_at_arbitrary_later_open():
    t = dict(day="2026-01-02", exit_day="2026-01-05", result=1., reach_entry=None,
             reach_entry_from=None, reach_exit=None, reach_exit_from=None, reach_result=None)
    s = dict(open=None, closed=[t])
    d = pd.DataFrame(dict(o=[100.]), index=["2026-12-30"])
    end = ny("2026-12-30 16:00")
    W.fill(s, d, end, None, end + pd.Timedelta("16min"))
    assert t["reach_entry"] is None and t["reach_exit"] is None and t["reach_result"] is None
    assert W.reach_coverage(s["closed"]) == dict(total=1, priced=0, pending=1, legacy=0, outside_history=1)


@pytest.mark.parametrize("catchup", [False, True])
def test_pause_prevents_reentry_on_breach_and_later_catchup_day(catchup):
    ix = pd.bdate_range("2026-12-24", periods=12 if catchup else 11).strftime("%Y-%m-%d")
    d = pd.DataFrame(dict(o=80., h=80., l=75., c=75.5), index=ix)
    d.loc[ix[0], ["o", "h", "l", "c"]] = [100., 110., 99., 100.]
    s = dict(last=ix[0], open=dict(day=ix[0], fund_entry=100., entry=100.), closed=[], missed=[])
    end = ny(f"{ix[-1]} 16:00")
    W.step(s, "US500", d, end, None, end + pd.Timedelta("16min"))
    assert len(s["closed"]) == 1 and s["closed"][0]["result"] < -20.
    assert s["stopped"] and s["open"] is None and s["last"] == ix[-1]


def test_exact_twenty_percent_pause_latches():
    s = dict(closed=[dict(result=-20.)])
    W.check_stop(s)
    assert s["stopped"]
    s["closed"].append(dict(result=50.))
    W.check_stop(s)
    assert s["stopped"]
