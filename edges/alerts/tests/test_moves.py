import datetime as dt
import json

import numpy as np
import pandas as pd
import pytest

from edges.alerts import levels, moves
from edges.alerts import paper_trades as P
from edges.alerts.tests.test_paper_trades import T0, book, new, no_network, pos, shut  # noqa: F401

AFTER = P.when(P.QUIET["since"]) + dt.timedelta(hours=1)
iso = lambda t: t.isoformat()
QUIET_RULE = "panic5m_watch"


def later(**k):
    return dict(entry_time=iso(AFTER), exit_due=iso(AFTER + dt.timedelta(days=1)), **k)


def swings(n=1400, half=20, last=0):
    """a price that goes up 10 and down 10 again and again, candles one wide"""
    x = np.abs((np.arange(n) + last) % (2 * half) - half) * (10. / half) + 100
    return pd.DataFrame(dict(h=x + .5, l=x - .5, c=x), index=pd.date_range("2026-10-01", periods=n, freq="1h", tz="UTC"))


# ------------------------------------------------- quiet rules
def test_a_quiet_rule_is_recorded_but_not_sent(tmp_path):
    book(tmp_path, [], [])
    P.run(tmp_path, AFTER)
    book(tmp_path, [pos("q", strat=QUIET_RULE, **later()), pos("u", "ADAUSDT", **later())], [])
    m = P.run(tmp_path, AFTER + dt.timedelta(minutes=5))
    t = new(m)[-1]
    assert "ADA long" in t and "SOL" not in t and "trade opened" in t
    assert set(m["open"]) == {"q", "u"}                                             # known, so it is never told late as new
    assert {"q", "u"} <= set(json.loads((tmp_path / "alerts" / "levels.json").read_text())["trades"])
    book(tmp_path, [pos("u", "ADAUSDT", **later())], [shut("q", -3., iso(AFTER + dt.timedelta(minutes=10)), strat=QUIET_RULE, entry_time_=0) | later()])
    assert len(P.run(tmp_path, AFTER + dt.timedelta(minutes=20))["messages"]) == 2


def test_only_quiet_trades_means_no_message(tmp_path):
    book(tmp_path, [], [])
    P.run(tmp_path, AFTER)
    book(tmp_path, [pos("q", strat=QUIET_RULE, **later())], [])
    assert len(P.run(tmp_path, AFTER + dt.timedelta(minutes=5))["messages"]) == 1


def test_a_trade_told_before_it_went_quiet_still_gets_its_close(tmp_path):
    early = AFTER - dt.timedelta(hours=5)
    k = dict(entry_time=iso(early), exit_due=iso(early + dt.timedelta(days=1)))
    book(tmp_path, [pos("q", strat=QUIET_RULE, **k)], [])
    P.run(tmp_path, early)
    end = AFTER + dt.timedelta(minutes=30)
    book(tmp_path, [], [shut("q", 2., iso(end), strat=QUIET_RULE) | k])
    assert "SOL long +2.00%" in new(P.run(tmp_path, end + dt.timedelta(minutes=1)))[-1]


def test_the_evening_says_what_was_kept_quiet(tmp_path):
    day = dt.datetime(2026, 12, 29, 15, tzinfo=P.UTC)
    k = dict(entry_time=iso(day), exit_due=iso(day + dt.timedelta(days=1)))
    s = [shut("q", -4., iso(day + dt.timedelta(hours=2)), strat=QUIET_RULE) | k, shut("u", 2., iso(day + dt.timedelta(hours=2))) | k, shut("old", -1., strat=QUIET_RULE)]
    book(tmp_path, [pos("o", strat=QUIET_RULE, **k)], s)
    P.run(tmp_path, day)
    t = new(P.run(tmp_path, day.replace(day=30, hour=0, minute=2)))[-1]
    assert "1 opened, 1 closed" in t and "Today's closed trades: +2.00%" in t and "Open now: 0" in t
    assert "Kept quiet, still recorded:" in t and "Before they went quiet: 1 trade, -1.00%" in t and "Since then: 1 trade, -4.00% average (1 closed today, 1 open)" in t
    assert "• Panic bounce, 5-minute" not in t


def test_a_quiet_rule_can_earn_its_way_back():
    row = lambda i, r: dict(rule=QUIET_RULE, opened=iso(AFTER + dt.timedelta(days=i)), result=r)
    assert P.earned_back([row(i % 25, 1. + .3 * (i % 3)) for i in range(100)], QUIET_RULE)
    assert not P.earned_back([row(i % 25, 1.) for i in range(99)], QUIET_RULE)
    assert not P.earned_back([row(i % 25, -1.) for i in range(200)], QUIET_RULE)
    assert not P.earned_back([row(i % 25, 60. if i == 0 else -.2) for i in range(200)], QUIET_RULE)       # one lucky day is not enough
    assert "Worth a new look" in P.quiet_text([row(i % 25, 1. + .3 * (i % 3)) for i in range(100)], [], [], [])


# ------------------------------------------------- where in the move
def test_share_of_a_usual_move():
    b = swings()                                                                    # turns 11 apart, an average range of 1 or a little over
    up = b[: next(i for i in range(1300, 1399) if b.c.iloc[i] == 104. and b.c.iloc[i - 1] < 104.) + 1]
    m = moves.reading(up, 104., 1)
    assert m["with_us"] and .3 < m["share"] < .55 and m["moves"] == 50
    top = b[: next(i for i in range(1300, 1399) if b.c.iloc[i] == 110.) + 1]
    assert moves.reading(top, 110., 1)["share"] > .85
    assert not moves.reading(top, 110., -1)["with_us"]                              # a sale at the top: price was still rising
    assert moves.reading(b[:60], 104., 1) is None                                   # too few finished moves to know what is usual


def test_the_words():
    assert "about 40% of a usual rise had already run, middle (guide)" in moves.words(dict(share=.41, with_us=True))
    assert "past a usual one" in moves.words(dict(share=1.6, with_us=True)) and "late" in moves.words(dict(share=.8, with_us=True))
    assert "price was still falling" in moves.words(dict(share=.1, with_us=False)) and "still rising" in moves.words(dict(share=.1, with_us=False), "short")
    assert moves.words(None) is None


def test_only_candles_that_had_ended_before_the_entry():
    b, at = swings(), pd.Timestamp("2026-11-20", tz="UTC")
    t = dict(rule="upscout_watch", side="long", entry=float(b.c[b.index < at].iloc[-1]), opened=at)
    broken = b.copy()
    broken.loc[broken.index >= at, ["h", "l", "c"]] = 9999.
    assert moves.measure(t, lambda *a: b, at) == moves.measure(t, lambda *a: broken, at)
    assert moves.measure(dict(t, rule="btc_gold_invvol"), None, at) is None


def test_the_line_is_on_the_message_and_an_error_never_stops_it(tmp_path, monkeypatch):
    book(tmp_path, [], [])
    P.run(tmp_path, T0)
    monkeypatch.setattr(moves, "measure", lambda *a: dict(share=.41, with_us=True, moves=50, chart="1h"))
    book(tmp_path, [pos("a")], [])
    t = new(P.run(tmp_path, T0 + dt.timedelta(minutes=15)))[-1]
    assert "  Where in the move: about 40% of a usual rise had already run, middle (guide)\n" in t and "TP3" in t and "not a signal" in t

    def boom(*a):
        raise ValueError("x")
    monkeypatch.setattr(moves, "measure", boom)
    book(tmp_path, [pos("a"), pos("b", "ADAUSDT", entry_time="2026-12-24T15:20:00+00:00")], [])
    t = new(P.run(tmp_path, T0 + dt.timedelta(minutes=30)))[-1]
    assert "ADA long" in t and "TP3" in t and "Where in the move" not in t


# ------------------------------------------------- stalled
def path(prices):
    """5-minute closes from T0 on"""
    c = np.array(prices, float)
    return lambda self, t, tf, n: pd.DataFrame(dict(h=100.5, l=99.5, c=100.), index=pd.date_range(end=self.now.floor("1h") - pd.Timedelta("1h"), periods=n, freq="1h")) if tf != "5m" else (
        lambda d: d[d.index + pd.Timedelta("5min") <= self.now])(pd.DataFrame(dict(h=c + .1, l=c - .1, c=c), index=pd.date_range("2026-12-24T15:00", periods=len(c), freq="5min", tz="UTC")))


@pytest.mark.parametrize("top,told", [(106., 1), (100.4, 0)])
def test_a_stall_is_told_once_and_only_after_the_trade_was_ahead(tmp_path, monkeypatch, top, told):
    monkeypatch.setattr(levels.Prices, "_get", path([100, 101, top] + [100.2] * 250))
    book(tmp_path, [], [])
    P.run(tmp_path, T0)
    book(tmp_path, [pos("a")], [])
    P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    P.run(tmp_path, T0 + dt.timedelta(hours=5))
    s = lambda m: [x for x in m["messages"] if x["id"].startswith("stalled")]
    assert not s(P.run(tmp_path, T0 + dt.timedelta(hours=6)))
    m = s(P.run(tmp_path, T0 + dt.timedelta(hours=7)))
    assert len(m) == told
    if told:
        x = m[0]["text"]
        assert "SOL long: no new best close for 6 hours" in x and "best price 106.10 (+6.10%), recorded comparison 100.20 (+0.20%)" in x and "TP1" in x and "Actual emergency stop" in x and "Information only" in x
    assert len(s(P.run(tmp_path, T0 + dt.timedelta(hours=8)))) == told


def test_a_quiet_rules_stall_is_recorded_not_told(tmp_path, monkeypatch):
    monkeypatch.setitem(P.QUIET, "since", "2026-12-24T00:00:00+00:00")
    monkeypatch.setattr(levels.Prices, "_get", path([100, 101, 106] + [100.2] * 250))
    book(tmp_path, [], [])
    P.run(tmp_path, T0)
    book(tmp_path, [pos("a", strat=QUIET_RULE)], [])
    P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    m = P.run(tmp_path, T0 + dt.timedelta(hours=7))
    assert len(m["messages"]) == 1 and json.loads((tmp_path / "alerts" / "levels.json").read_text())["trades"]["a"]["stall"]


def test_patience():
    assert moves.patience(dict(rule="fifty_trend"), None) == pd.Timedelta("5D") and moves.patience(dict(rule="upscout_watch"), 1.) == pd.Timedelta("6h")
    assert moves.patience(dict(rule="x"), None) is None and moves.patience(dict(rule="btc_gold_invvol"), 30.) is None


# ------------------------------------------------- crash buys in thirds, beside the real exit
def test_thirds():
    t = dict(rule="fifty_crash", entry=100., exit=101., result=.5)                  # +1% less 0.5% costs
    r = dict(levels=dict(tp=[102., 104., 106.]), touched=dict(tp1="x", tp2="y", stop="z"))
    assert levels.thirds(t, r) == pytest.approx((2 + 4 + 1) / 3 - .5, abs=1e-3)
    assert levels.thirds(t, dict(r, touched={})) == pytest.approx(.5) and levels.thirds(dict(t, rule="upscout_watch"), r) is None
    assert levels.thirds(t, dict(r, no_prices=True)) is None
    line = P.closed_line(dict(t, market="SOL", side="long", why="time", opened=T0), [], lv=dict(thirds=1.83))
    assert "Sold in thirds at TP1, TP2 and TP3 it would have made +1.83% (a side record, not the rule)" in line
