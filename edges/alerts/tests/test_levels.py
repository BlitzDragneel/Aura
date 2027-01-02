import json

import numpy as np
import pandas as pd
import pytest

from edges.alerts import levels as V
from edges.alerts import paper_trades as T
from edges.bots import fifty as F

NOW = pd.Timestamp("2026-12-25 15:01", tz="UTC")
CLOCK = lambda t: f"{t:%H:%M}"


def flat(r=.01, at=100., freq="1h", n=400, end=NOW):
    i = pd.date_range(end=end.floor(freq) - pd.Timedelta(freq), periods=n, freq=freq)
    return pd.DataFrame(dict(h=at * (1 + r / 2), l=at * (1 - r / 2), c=at), index=i)


def trade(**k):
    return dict(dict(id="a", rule="upscout_watch", market="SOL", sym="SOLUSDT", side="long", entry=100., stop=50., stop_far=True, target=None, opened="2026-12-25T15:00:00+00:00", due="2026-12-26T15:00:00+00:00", plan=None), **k)


def test_a_coin_trade_of_a_day_gets_half_its_normal_move_as_a_step():
    L = V.measure(trade(), lambda *a: flat())
    step = .5 * .01 * 24 ** .5 * 100
    assert L["stop"] == pytest.approx(100 - step) and L["tp"] == pytest.approx([100 + step * k for k in (1, 2, 3)]) and L["emergency"] == 50 and not L["goal_own"]
    x = V.lines(trade(), L, CLOCK)
    assert "Paper long, entry: 100.00" in x and "Stop loss: 50.00 (the rule's own, for emergencies only). Guide stop: 97.55" in x and "TP1: 102.45 (guide)" in x and "TP3: 107.35 (guide)" in x and "Time out: 15:00" in x


def test_only_prices_from_before_the_entry_are_used():
    b = flat()
    wild = pd.concat([b, pd.DataFrame(dict(h=200., l=10., c=100.), index=[NOW.floor("1h"), NOW.floor("1h") + pd.Timedelta("1h")])])
    assert V.measure(trade(), lambda *a: wild) == V.measure(trade(), lambda *a: b)


def test_a_sale_is_the_mirror_and_own_stop_and_target_stay_as_they_are():
    t = trade(side="short", stop=103., stop_far=False, target=94., rule="oi_move", market="Gold")
    L = V.measure(t, lambda *a: 1 / 0)                                               # needs no prices at all
    assert (L["stop"], L["tp"]) == (103., [98., 96., 94.]) and L["stop_own"] and L["goal_own"]
    x = V.lines(t, L, CLOCK)
    assert x.count("(the rule's own") == 2 and "Paper short, entry" in x and "the stop loss, TP3 or the time out" in x


def days(c, spread=.02):
    c = np.array(c, float)
    return pd.DataFrame(dict(o=c, h=c * (1 + spread / 2), l=c * (1 - spread / 2), c=c, qv=1.), index=pd.date_range(end="2026-12-24", periods=len(c), freq="D", tz="UTC"))


def test_the_pretend_accounts_own_lines_are_read_from_their_real_plans():
    """if the words of a plan change, this fails before a message goes out wrong"""
    up = days(np.r_[np.full(30, 1000.), np.linspace(1001, 1100, 12)])
    for rule, why, want in (("fifty_trend", F.why_trend, pd.Series(up.c.values).rolling(10).min().iloc[-1]), ("fifty_boom", F.why_boom, up.l.iloc[-1])):
        y = why(up, 1)
        t = trade(rule=rule, entry=1100., stop=None, stop_far=False, due=None, plan=y)
        L = V.measure(t, lambda *a: flat())
        assert L["stop"] == pytest.approx(want, rel=1e-3) and L["stop_own"] and L["tp"][1] - 1100 == pytest.approx(2 * (1100 - L["stop"]))
        assert "a day closing below the stop loss" in V.lines(t, L, CLOCK)
    y = F.why_dip(up, 1)
    t = trade(rule="fifty_dip", entry=1050., stop=None, stop_far=False, due=None, plan=y)
    L = V.measure(t, lambda *a: flat(at=1050.))
    assert L["tp"][2] == pytest.approx(y["level"]) and L["goal_own"] and not L["stop_own"] and "after 7 days at most" in V.lines(t, L, CLOCK)


def test_funds_use_their_own_daily_bars_and_a_crash_its_last_hour():
    asked = []

    def get(t, tf, n):
        asked.append(tf)
        return flat(.01, freq={"1d": "1D", "5m": "5min"}[tf], n=60)
    t = trade(rule="weak_close", market="US500", sym=None, entry=6000., fund_entry=600., stop=None, stop_far=False, due=None, plan=dict(level=6060.))
    L = V.measure(t, get)
    assert L["tp"][2] == 6060 and L["stop"] == pytest.approx(6000 - .5 * .01 * 10 ** .5 * 6000)
    c = trade(rule="fifty_crash", stop=None, stop_far=False, opened="2026-12-25T15:01:00+00:00", due="2026-12-25T19:01:00+00:00")
    assert V.measure(c, get)["risk"] == pytest.approx(100 * .01 / 3) and asked == ["1d", "5m"]


def test_the_first_touch_is_kept_and_a_bar_with_both_counts_the_stop_first():
    L = dict(entry=100., side=1, risk=2., stop=98., stop_own=True, stop_kind="stop", tp=[102., 104., 106.])
    row = lambda: dict(levels=L, seen="2026-12-25T10:00:00+00:00", bar="5min", best=0., worst=0., touched={}, order=[], complete=True)
    i = pd.date_range("2026-12-25 09:55", periods=4, freq="5min", tz="UTC")
    b = pd.DataFrame(dict(h=[110, 101, 104.5, 101], l=[90, 99, 100, 97], c=100.), index=i)
    r = V.walk(row(), b, NOW)                                                         # the bar before the entry touched everything and counts for nothing
    assert r["order"] == ["tp1", "tp2", "stop"] and (r["best"], r["worst"]) == (2.25, -1.5) and V.reached(r) == "On the way it touched guide TP1 first, then guide TP2, the stop loss."
    again = V.walk(json.loads(json.dumps(r)), b, NOW)
    assert again == r                                                                 # the same bars twice change nothing
    r = V.walk(row(), pd.DataFrame(dict(h=[103.], l=[97.], c=100.), index=i[1:2]), NOW)
    assert r["order"] == ["stop", "tp1"] and r["unclear"] and "the stop is counted first" in V.reached(r)


def test_levels_never_change_and_no_book_is_touched(tmp_path):
    (tmp_path / "books").mkdir()
    o = trade(rule="x", stop=None, stop_far=False)
    f = tmp_path / "books" / "x.json"
    f.write_text(json.dumps(dict(rule="x", title="X", open=[o], closed=[])))
    was = f.read_text()

    def get(r, h=100.5):
        return lambda t, tf, n: flat(r, freq="5min", n=60, end=NOW + pd.Timedelta("2h")).assign(h=h) if tf == "5m" else flat(r)
    V.update(tmp_path, [], [], NOW, get(.01))
    a = V.update(tmp_path, [o], [], NOW, get(.01), new={"a"})["a"]
    b = V.update(tmp_path, [o], [], NOW + pd.Timedelta("20min"), get(.02))["a"]
    assert a["levels"] == b["levels"] and "set_later" not in b and b["order"] == [] and f.read_text() == was
    done = dict(o, closed="2026-12-25T15:30:00+00:00", result=1., why="time")
    c = V.update(tmp_path, [], [done], NOW + pd.Timedelta("2h"), get(.01, 103.))["a"]
    assert c["complete"] and c["order"] == ["tp1"] and V.update(tmp_path, [], [done], NOW + pd.Timedelta("9h"), lambda *a: 1 / 0)["a"] == c


def test_without_prices_the_message_still_goes_out_and_says_so(tmp_path):
    def none(*a):
        raise OSError("no prices")
    (tmp_path / "books").mkdir()
    f = tmp_path / "books" / "x.json"
    f.write_text(json.dumps(dict(rule="x", title="X", open=[], closed=[])))
    T.run(tmp_path, NOW.to_pydatetime(), none)
    f.write_text(json.dumps(dict(rule="x", title="X", open=[trade(rule="x", stop=None, stop_far=False)], closed=[])))
    t = T.run(tmp_path, (NOW + pd.Timedelta("15min")).to_pydatetime(), none)["messages"][-1]["text"]
    assert "entry: 100.00" in t and "no guide this time" in t
    r = json.loads((tmp_path / "alerts" / "levels.json").read_text())["trades"]["a"]
    assert r["levels"] is None
    V.update(tmp_path, [trade(rule="x", stop=None, stop_far=False)], [], NOW + pd.Timedelta("30min"), lambda t, tf, n: flat(freq={"5m": "5min"}.get(tf, tf)))
    r = json.loads((tmp_path / "alerts" / "levels.json").read_text())["trades"]["a"]
    assert r["levels"] and r["set_later"]                                             # kept apart: she never saw these


def test_a_broken_levels_file_cannot_stop_a_message(tmp_path):
    (tmp_path / "books").mkdir(); (tmp_path / "alerts").mkdir()
    f = tmp_path / "books" / "x.json"
    f.write_text(json.dumps(dict(rule="x", title="X", open=[], closed=[])))
    T.run(tmp_path, NOW.to_pydatetime(), lambda *a: flat())
    (tmp_path / "alerts" / "levels.json").write_text("{broken")
    f.write_text(json.dumps(dict(rule="x", title="X", open=[trade(rule="x")], closed=[])))
    assert "entry: 100.00" in T.run(tmp_path, (NOW + pd.Timedelta("15min")).to_pydatetime(), lambda *a: flat())["messages"][-1]["text"]


def test_a_trade_open_for_weeks_is_measured_from_the_days_before_its_entry():
    class Get:
        now, asked = NOW, []

        def __call__(self, t, tf, n):
            self.asked.append(n)
            return flat(n=n)
    g = Get()
    L = V.measure(trade(rule="btc_gold_invvol", opened="2026-12-02T00:00:00+00:00", due="2027-01-02T00:00:00+00:00"), g)
    assert g.asked == [15 * 24 + 23 * 24 + 15] and L["risk"] == pytest.approx(.5 * .01 * (31 * 24) ** .5 * 100)


def coin(times, high, low=99.5):
    i = pd.DatetimeIndex([pd.Timestamp("2026-12-25 " + x, tz="UTC") for x in times])
    return pd.DataFrame(dict(h=np.broadcast_to(np.asarray(high, float), len(i)), l=low, c=100.), index=i)


def follow(tmp_path, t, now, bars, new=("a",)):
    get = lambda t_, tf, n: flat() if tf == "1h" and not isinstance(bars, tuple) else (bars[0] if isinstance(bars, tuple) else bars)
    return V.update(tmp_path, [], [t], pd.Timestamp("2026-12-25 " + now, tz="UTC") if len(now) < 6 else pd.Timestamp(now, tz="UTC"), get, new=set(new))["a"]


SHUT = dict(stop=98., stop_far=False, target=106.)


def test_what_a_candle_shows_after_the_close_does_not_count(tmp_path):
    t = trade(**SHUT, closed="2026-12-25T15:12:00+00:00", result=0., why="time")
    r = follow(tmp_path, t, "15:30", coin(["15:00", "15:05", "15:10", "15:15"], [101, 101, 103, 110]))
    assert r["complete"] and r["order"] == [] and "holes" not in r                  # 15:10 to 15:15 ends after the close


def test_a_missing_candle_is_waited_for_and_never_called_untouched(tmp_path):
    t = trade(**SHUT, closed="2026-12-25T15:20:00+00:00", result=0., why="time")
    r = follow(tmp_path, t, "15:21", coin(["15:00", "15:05", "15:15"], 101))
    assert not r.get("complete") and r["seen"].startswith("2026-12-25T15:10") and V.reached(r) is None
    r = follow(tmp_path, t, "15:36", coin(["15:00", "15:05", "15:10", "15:15"], [101, 101, 103, 101]), new=())
    assert r["complete"] and r["order"] == ["tp1"] and "missing" not in V.reached(r)


def test_a_candle_that_never_comes_is_said_after_two_days(tmp_path):
    t, b = trade(**SHUT, closed="2026-12-25T15:20:00+00:00", result=0., why="time"), coin(["15:00", "15:05", "15:15"], [101, 101, 103])
    follow(tmp_path, t, "15:21", b)
    r = follow(tmp_path, t, "2026-12-27 16:00", b, new=())
    assert r["complete"] and r["order"] == ["tp1"] and r["holes"] == 1 and "Some prices were missing" in V.reached(r)


def test_an_empty_answer_is_unknown_and_not_untouched(tmp_path):
    t, b = trade(**SHUT, closed="2026-12-25T15:20:00+00:00", result=0., why="time"), coin([], 101)
    assert V.reached(follow(tmp_path, t, "15:21", b)) is None
    r = follow(tmp_path, t, "2026-12-27 16:00", b, new=())
    assert r["complete"] and r["no_prices"] and V.reached(r) is None
    f = dict(t, id="f", market="US500", sym=None)
    assert V.reached(V.update(tmp_path, [], [f], NOW + pd.Timedelta("30min"), lambda *a: b, new={"f"})["f"]) is None


def test_words_name_the_guide_and_the_length_of_the_candle():
    L = V.make(trade(), .04)                                                          # the rule's own stop at 50 is for emergencies, the guide stands at 98
    row = lambda bar: dict(levels=L, seen="2026-12-25T15:00:00+00:00", bar=bar, best=0., worst=0., touched={}, order=[], complete=True)
    assert V.reached(V.walk(row("5min"), coin(["15:00"], 101, 97), NOW + pd.Timedelta("1h"))) == "On the way it touched the guide stop."
    r = V.reached(V.walk(row("1h"), coin(["15:00"], 103, 97), NOW + pd.Timedelta("1h")))
    assert "within an hour" in r and "the guide stop first" in r


def test_nights_and_weekends_of_a_fund_are_no_holes():
    r = dict(levels=V.make(trade(**SHUT), None), seen="2026-12-25T15:00:00+00:00", bar="5min", best=0., worst=0., touched={}, order=[], complete=True)
    V.walk(r, coin(["15:00", "20:00"], [101, 103]), NOW + pd.Timedelta("9h"), NOW + pd.Timedelta("9h"))
    assert r["order"] == ["tp1"] and "holes" not in r
