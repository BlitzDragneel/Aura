import datetime as dt
import json

import pandas as pd
import pytest

from edges.alerts import levels
from edges.alerts import paper_trades as P


@pytest.fixture(autouse=True)
def no_network(monkeypatch):
    """every market moves 1% an hour (or a day, for funds) around 100, forever"""
    def bars(self, t, tf, n):
        step = pd.Timedelta({"5m": "5min", "1h": "1h", "1d": "1D"}[tf])
        i = pd.date_range(end=self.now.floor(step) - step, periods=n, freq=step)
        return pd.DataFrame(dict(h=100.5, l=99.5, c=100.), index=i)
    monkeypatch.setattr(levels.Prices, "_get", bars)

U = dt.timezone.utc
T0 = dt.datetime(2026, 12, 24, 15, 1, tzinfo=U)                 # 11:01 AM in Trinidad


def pos(i, sym="SOLUSDT", strat="upscout_watch", **k):
    return dict(dict(id=i, strategy=strat, sym=sym, side="long", qty=1.0, entry=100.0, stop_price=50.0, target_price=None,
                     exit_due="2026-12-25T15:00:00+00:00", entry_time="2026-12-24T15:00:00+00:00"), **k)


def shut(i, pct, t="2026-12-24T15:00:00+00:00", **k):
    return pos(i, exit=100 + pct, exit_time=t, exit_reason="time", pnl_usdt=pct, **k)


def book(root, open_, closed):
    (root / "home").mkdir(exist_ok=True)
    (root / "home" / "state.json").write_text(json.dumps(dict(positions={p["id"]: p for p in open_}, closed=closed)))


def new(m):
    return [x["text"] for x in m["messages"] if x["state"] == "new"]


def test_first_run_sends_only_a_test_and_no_old_trades(tmp_path):
    book(tmp_path, [pos("a")], [shut(f"o{i}", 1) for i in range(30)])
    m = P.run(tmp_path, T0)
    assert len(new(m)) == 1 and "TEST" in new(m)[0] and "no trade was made" in new(m)[0]


def test_each_trade_is_told_once_and_one_run_is_one_message(tmp_path):
    book(tmp_path, [pos("a")], [shut("o", 2.0)])
    P.run(tmp_path, T0)
    book(tmp_path, [pos("b"), pos("c", "1000PEPEUSDT", entry=.0039, stop_price=.00195)], [shut("o", 2.0), shut("a", -4.0)])
    m = P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    assert len(m["messages"]) == 2
    t = m["messages"][-1]["text"]
    assert t.startswith(P.MARK) and "2 opened, 1 closed" in t and "Recorded symbol: SOLUSDT" in t and "Raw ledger entry 0.0039" in t and "Paper long, entry: 0.000003900" in t
    assert "SOL long -4.00% (time was up)" in t and "2 trades, -1.00% average, 50% won" in t and "No real money" in t
    assert len(P.run(tmp_path, T0 + dt.timedelta(minutes=30))["messages"]) == 2


def test_opened_and_closed_between_two_runs_is_told_as_both(tmp_path):
    book(tmp_path, [], [])
    P.run(tmp_path, T0)
    book(tmp_path, [], [shut("q", 1.0)])
    assert "1 opened, 1 closed" in P.run(tmp_path, T0 + dt.timedelta(minutes=15))["messages"][-1]["text"]


def test_an_unreadable_book_does_not_repeat_everything_later(tmp_path):
    book(tmp_path, [pos("a")], [shut(f"o{i}", 1) for i in range(5)])
    P.run(tmp_path, T0)
    good = (tmp_path / "home" / "state.json").read_text()
    (tmp_path / "home" / "state.json").write_text("{broken")
    P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    (tmp_path / "home" / "state.json").write_text(good)
    assert len(P.run(tmp_path, T0 + dt.timedelta(minutes=30))["messages"]) == 1


def test_delivered_refused_and_no_answer(tmp_path):
    book(tmp_path, [], [])
    m = P.run(tmp_path, T0)
    i, r = m["messages"][0]["id"], tmp_path / "answer.json"
    state = lambda: json.loads((tmp_path / "alerts" / "paper.json").read_text())["messages"][0]["state"]
    r.write_text(json.dumps(dict(sent=[], refused=[i], chat="x"))); P.answer(tmp_path, r); assert state() == "new"
    r.write_text(json.dumps(dict(detail="no paper messages at that commit"))); P.answer(tmp_path, r); assert state() == "new"
    r.write_text(json.dumps(dict(sent=[i], refused=[], chat="x"))); P.answer(tmp_path, r); assert state() == "sent"
    book(tmp_path, [pos("a")], []); m = P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    r.write_text(""); P.answer(tmp_path, r)
    assert json.loads((tmp_path / "alerts" / "paper.json").read_text())["messages"][-1]["state"] == "unknown"      # maybe sent: never twice


def test_evening_summary_once_after_8pm_and_night_is_silent(tmp_path):
    book(tmp_path, [pos("a")], [])
    P.run(tmp_path, T0)
    book(tmp_path, [], [shut("a", 3.0, "2026-12-24T20:00:00+00:00")])
    P.run(tmp_path, dt.datetime(2026, 12, 24, 20, 1, tzinfo=U))
    n = lambda t: [x for x in P.run(tmp_path, t)["messages"] if x["id"].startswith("evening")]
    assert n(dt.datetime(2026, 12, 24, 23, 46, tzinfo=U)) == []
    (e,) = n(dt.datetime(2026, 12, 25, 0, 1, tzinfo=U))
    assert "Thu Dec 24: 1 opened, 1 closed" in e["text"] and "+3.00% average, 1 of 1 won" in e["text"] and not e["quiet"]
    assert len(n(dt.datetime(2026, 12, 25, 0, 16, tzinfo=U))) == 1 and len(n(dt.datetime(2026, 12, 25, 3, 1, tzinfo=U))) == 1
    book(tmp_path, [pos("z", entry_time="2026-12-25T05:00:00+00:00")], [shut("a", 3.0, "2026-12-24T20:00:00+00:00")])
    assert P.run(tmp_path, dt.datetime(2026, 12, 25, 5, 1, tzinfo=U))["messages"][-1]["quiet"]


def test_a_long_list_is_split_and_nothing_is_dropped(tmp_path):
    book(tmp_path, [], []); P.run(tmp_path, T0)
    book(tmp_path, [pos(f"p{i}", f"C{i:03d}USDT") for i in range(90)], [])
    x = [t for t in new(P.run(tmp_path, T0 + dt.timedelta(minutes=15))) if "TEST" not in t]
    assert len(x) > 1 and all(len(t) < 4000 and t.startswith(P.MARK) and t.endswith("No real money.") for t in x) and all(f"• C{i:03d} Paper long" in "".join(x) for i in range(90))


def test_metal_trades_are_told_too(tmp_path):
    book(tmp_path, [], []); P.run(tmp_path, T0)
    (tmp_path / "watch").mkdir()
    o = dict(bar=1, dir=-1, entry=3640.0, entry_t=int(T0.timestamp() * 1000), stop=3650.0, target=3620.0)
    (tmp_path / "watch" / "oi_move_okx_XAU.json").write_text(json.dumps(dict(open=o, closed=[])))
    t = P.run(tmp_path, T0 + dt.timedelta(minutes=15))["messages"][-1]["text"]
    assert "Paper short, entry: 3,640\n  Stop loss: 3,650 (the rule's own)" in t and "TP3: 3,620 (the rule's own target)" in t and "TP1: 3,633 (guide)" in t


def test_the_test_message_waits_and_old_trades_do_not(tmp_path):
    book(tmp_path, [], []); P.run(tmp_path, T0)
    book(tmp_path, [pos("a")], []); P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    m = P.run(tmp_path, T0 + dt.timedelta(hours=4))
    assert [x["state"] for x in m["messages"]] == ["new", "too old"] and P.when(m["messages"][0]["at"]) == T0 + dt.timedelta(hours=4)


def extra(root, name, open_=(), closed=()):
    (root / "books").mkdir(exist_ok=True)
    (root / "books" / f"{name}.json").write_text(json.dumps(dict(rule=name, title=name.title(), open=list(open_), closed=list(closed))))


def row(i, **k):
    return dict(dict(id=i, market="SOL", side="long", entry=100., opened="2026-12-24T15:00:00+00:00"), **k)


def test_one_unreadable_book_hides_no_other_and_nothing_goes_out_twice(tmp_path):
    book(tmp_path, [], [])
    extra(tmp_path, "aa", [row("a1")], [row("a0", closed="2026-12-24T14:00:00+00:00", result=1., exit=101.)])
    extra(tmp_path, "zz", [row("z1")])
    P.run(tmp_path, T0)
    good = (tmp_path / "books" / "aa.json").read_text()
    (tmp_path / "books" / "aa.json").write_text("{broken")
    extra(tmp_path, "zz", [], [row("z1", closed="2026-12-24T15:10:00+00:00", result=2., exit=102.)])
    for k in range(1, 4):
        m = P.run(tmp_path, T0 + dt.timedelta(minutes=15 * k))
    assert len(m["messages"]) == 2 and "SOL long +2.00%" in m["messages"][-1]["text"]           # the readable book's trade, told once
    (tmp_path / "books" / "aa.json").write_text(good)
    assert len(P.run(tmp_path, T0 + dt.timedelta(minutes=75))["messages"]) == 2                 # and the other book's old trades aren't news again


def test_a_rules_record_is_said_once_a_message(tmp_path):
    book(tmp_path, [pos("a"), pos("b"), pos("c", strat="panic_h1")], [])
    P.run(tmp_path, T0)
    book(tmp_path, [], [shut("a", 1.), shut("c", 3., strat="panic_h1"), shut("b", -1.)])
    t = P.run(tmp_path, T0 + dt.timedelta(minutes=15))["messages"][-1]["text"]
    assert t.count("UpScout so far: 2 trades") == 1 and t.count("so far") == 2 and "3 closed" in t


def test_the_first_evening_lists_the_crash_account_before_its_own_job_has_saved(tmp_path):
    extra(tmp_path, "fifty_trend")
    assert any(x.startswith("Crash buy, HIGH RISK") for x in P.waiting_for(tmp_path, T0))
    extra(tmp_path, "fifty_crash")
    assert not any("7% or more" in x for x in P.waiting_for(tmp_path, T0))


def test_recovered_old_events_are_not_advertised_as_new(tmp_path):
    book(tmp_path, [], [])
    P.run(tmp_path, T0)
    old = "2026-12-24T08:00:00+00:00"
    book(tmp_path, [pos("stale", "BTCUSDT", entry_time=old),
                    pos("fresh", "ETHUSDT")],
         [shut("oldclosed", 1., t=old, sym="DOGEUSDT", entry_time=old),
          shut("onlyclose", 2., sym="XRPUSDT", entry_time=old)])
    m = P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    t = m["messages"][-1]["text"]
    assert "1 opened, 1 closed" in t and "ETH long" in t and "XRP long" in t
    assert "BTC long" not in t and "DOGE long" not in t
    assert "stale" in m["open"] and "oldclosed" in m["closed"]
    assert len(P.run(tmp_path, T0 + dt.timedelta(minutes=30))["messages"]) == len(m["messages"])


def test_evening_reports_missing_book_instead_of_false_coverage(tmp_path):
    book(tmp_path, [], [])
    P.run(tmp_path, T0)
    (tmp_path / "home" / "state.json").write_text("{broken")
    m = P.run(tmp_path, dt.datetime(2026, 12, 25, 0, 1, tzinfo=U))
    assert "Incomplete coverage" in m["messages"][-1]["text"]
    assert "bot_book" in m["messages"][-1]["text"]


def test_ambiguous_and_partial_delivery_are_not_retried(tmp_path):
    book(tmp_path, [], [])
    m = P.run(tmp_path, T0)
    book(tmp_path, [pos("a")], [])
    m = P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    first, second = [x["id"] for x in m["messages"]]
    reply = tmp_path / "answer.json"
    reply.write_text(json.dumps(dict(unknown=[first], refused=[second])))
    m = P.answer(tmp_path, reply)
    assert [x["state"] for x in m["messages"]] == ["unknown", "new"]
    reply.write_text(json.dumps(dict(detail="upstream proxy timeout")))
    m = P.answer(tmp_path, reply)
    assert [x["state"] for x in m["messages"]] == ["unknown", "unknown"]

def test_recovered_fill_with_an_old_recorded_price_is_not_new(tmp_path):
    book(tmp_path, [], [])
    P.run(tmp_path, T0)
    book(tmp_path, [pos("late", entry_acted_at=T0.isoformat(), entry_late_min=245)], [])
    m = P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    assert len(m["messages"]) == 1 and "late" in m["open"]


def test_disappearing_book_keeps_open_id_for_dedup(tmp_path):
    book(tmp_path, [pos("a")], [])
    extra(tmp_path, "other", [row("b")])
    P.run(tmp_path, T0)
    (tmp_path / "home" / "state.json").unlink()
    P.run(tmp_path, T0 + dt.timedelta(minutes=15))
    book(tmp_path, [pos("a")], [])
    assert len(P.run(tmp_path, T0 + dt.timedelta(minutes=30))["messages"]) == 1


def test_a_waiting_orders_price_is_never_shown_as_one_you_can_get(tmp_path, monkeypatch):
    monkeypatch.setitem(P.QUIET, "rules", {})
    book(tmp_path, [], []); P.run(tmp_path, T0)
    now = T0 + dt.timedelta(minutes=15)
    a = dict(pos("a", "BTWUSDT"), entry=0.7983, entry_kind="limit", entry_acted_at=now.isoformat(), entry_late_min=1.9, entry_now_price=0.8203, entry_now_source="okx-swap",
             order_written_at=(now - dt.timedelta(hours=3)).isoformat(), fill_until=now.isoformat())
    book(tmp_path, [a], [])
    t = new(P.run(tmp_path, now))[-1]
    assert "That entry is a waiting order set" in t and "on OKX. Recorded comparison price (not live): 0.8203 (+2.8%)." in t


def test_a_closed_trade_and_its_rule_say_what_the_message_would_have_earned(tmp_path, monkeypatch):
    monkeypatch.setitem(P.QUIET, "rules", {})
    now = T0 + dt.timedelta(minutes=15)
    book(tmp_path, [pos("a"), pos("b", "XUSDT")], []); P.run(tmp_path, T0)
    c = dict(pos("a"), entry_kind="limit", exit=110., exit_time=now.isoformat(), exit_reason="time", qty=1., entry=100., pnl_usdt=9.93, pnl_now_usdt=4.2)
    d = dict(c, id="b", sym="XUSDT", pnl_now_usdt=None)
    book(tmp_path, [], [c, d])
    t = new(P.run(tmp_path, now))[-1]
    assert "Estimated from bot detection price: +4.20%.\n" in t and "Estimated from bot detection price: +4.20% (1 of 2 priced)." in t


def test_an_old_trade_takes_its_price_from_the_audit_beside_the_book(tmp_path):
    c = dict(pos("a"), entry_kind="limit", exit=110., exit_time="2026-12-02T10:00:00+00:00", qty=1., entry=100., pnl_usdt=9.93)
    book(tmp_path, [], [c])
    (tmp_path / "home" / "entry_audit.json").write_text(json.dumps(dict(trades={"a": dict(found="2026-12-01T14:00:00Z", price=108.)})))
    (_, (r,)) = P.bot_book(tmp_path)
    assert abs(r["follow"] - (100 * (110 / 108 - 1) - .1)) < 1e-3 and round(r["result"], 2) == 9.93


def test_an_order_is_told_when_it_is_set_and_only_once(tmp_path, monkeypatch):
    now = T0 + dt.timedelta(minutes=15)
    o = dict(id="o1", strategy="panic_h1", sym="BTWUSDT", side="long", kind="limit", price=0.7983, ref_price=0.8915, expires_at=(now + dt.timedelta(hours=3)).isoformat(), plan=dict(why="fell a lot"))

    def put(orders):
        book(tmp_path, [], [])
        f = tmp_path / "home" / "state.json"
        f.write_text(json.dumps(dict(json.loads(f.read_text()), orders={x["id"]: x for x in orders})))
    monkeypatch.setitem(P.QUIET, "rules", {})
    put([]); P.run(tmp_path, T0); P.run(tmp_path, T0 + dt.timedelta(minutes=1))
    put([o]); t = new(P.run(tmp_path, now))[-1]
    assert "waiting observation, not an order instruction" in t and "BTWUSDT paper reference 0.7983" in t and "Recorded reference 0.8915 (-10.5% to level)" in t
    n = len(P.run(tmp_path, now + dt.timedelta(minutes=1))["messages"])
    assert n == len(P.run(tmp_path, now + dt.timedelta(minutes=2))["messages"])
    monkeypatch.setitem(P.QUIET, "rules", {"panic_h1": "x"})
    put([dict(o, id="o2")])
    assert len(P.run(tmp_path, now + dt.timedelta(minutes=3))["messages"]) == n
