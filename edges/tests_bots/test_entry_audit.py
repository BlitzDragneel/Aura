"""The price in the alert and the price in the book are two things: both are kept, and an old trade is never rewritten."""
import json

import pandas as pd
import pytest

from edges.bots import config as C, entry_audit as A, live
from edges.bots.core import Signal
from edges.bots.exchange_binance import MarketData
from edges.tests_bots import fakes as F
from edges.tests_bots.test_runner_tf import Clock, config, rule

H, MIN = pd.Timedelta(hours=1), pd.Timedelta(minutes=1)


class Quoted(F.TFMarket):
    ask, bid = 103.0, 102.9

    def quote(self, sym):
        if self.ask is None:
            raise RuntimeError("no quote")
        return dict(bid=self.bid, ask=self.ask, source="okx-swap")


def limit_run(monkeypatch, home, quote=True):
    """a buy order at 98 set at the first close; the third candle after it dips to 97 and closes at 101"""
    fr = F.bars("1h")
    at = fr.index[300]
    fr.loc[at, "c"] = 100.0
    for k, low, close in ((301, 99.0, 100.0), (302, 99.0, 100.0), (303, 97.0, 101.0)):
        fr.loc[fr.index[k], ["o", "h", "l", "c"]] = [100.0, 102.0, low, close]
    st = F.EveryBar("1h", [at], Signal(sym="ETHUSDT", entry="limit", price=98.0, valid_for_bars=3, hold_bars=24, ref_close=100.0))
    monkeypatch.setattr(live.S, "load", lambda rid: st)
    config(home, [rule()])
    clock = Clock(fr.index[299] + H + pd.Timedelta(seconds=30))
    m = Quoted({"1h": {"ETHUSDT": fr}}, clock)
    if not quote:
        m.ask = None
    r = live.Runner(mode="paper", market=m, now_fn=clock)
    r.cycle()
    return fr, clock, r


def test_a_waiting_order_says_when_it_was_set_and_what_could_be_had(monkeypatch, bots_home):
    fr, clock, r = limit_run(monkeypatch, bots_home)
    clock.at_close(fr.index[300], H); r.cycle()
    (o,) = r.state.orders.values()
    assert pd.Timestamp(o["written_at"]) == clock()
    for k in (301, 302, 303):
        clock.at_close(fr.index[k], H); r.cycle()
    (p,) = r.state.positions.values()
    assert p["entry"] == 98.0 and p["entry_bar"] == fr.index[303].isoformat()      # the record itself is as before
    assert p["entry_now_price"] == 103.0 and p["entry_now_source"] == "okx-swap" and p["entry_reach_price"] == 101.0
    assert p["order_written"] == "before" and p["order_written_at"] == o["written_at"] and pd.Timestamp(p["fill_until"]) == fr.index[304]
    r.market.bid = 105.0
    clock.at_close(fr.index[328], H); r.cycle()
    c = r.state.d["closed"][-1]
    assert c["exit_now_price"] == 105.0
    assert c["pnl_now_usdt"] == pytest.approx((105 / 103 - 1 - .001) * c["qty"] * 98, abs=1e-6)


def test_an_order_written_after_its_candle_ended_is_called_that(monkeypatch, bots_home):
    fr, clock, r = limit_run(monkeypatch, bots_home)
    clock.at_close(fr.index[307], H); r.cycle()                                    # the run comes 7 hours late: order and fill are both in the past
    (p,) = r.state.positions.values()
    assert p["entry"] == 98.0 and p["order_written"] == "after"


def test_no_quote_never_stops_a_trade(monkeypatch, bots_home):
    fr, clock, r = limit_run(monkeypatch, bots_home, quote=False)
    for k in (300, 303):
        clock.at_close(fr.index[k], H); r.cycle()
    (p,) = r.state.positions.values()
    assert p["entry"] == 98.0 and p["entry_now_price"] is None
    clock.at_close(fr.index[328], H); r.cycle()
    assert r.state.d["closed"][-1]["pnl_usdt"] is not None and "pnl_now_usdt" not in r.state.d["closed"][-1]


def test_the_quote_comes_from_okx_when_binance_is_blocked_and_keeps_the_multiplier():
    import httpx
    m = MarketData(client=httpx.Client(transport=httpx.MockTransport(lambda q: httpx.Response(451))))

    class Alt:
        def _t_okx(self, syms):
            assert syms == ["PEPEUSDT"]
            return [dict(bid=.002, ask=.0021, source="okx-swap")]
    m._alt = Alt()
    assert m.quote("1000PEPEUSDT") == dict(bid=2.0, ask=2.1, source="okx-swap")


T0 = pd.Timestamp("2026-12-01T10:00:00+00:00")


def trade(i, **k):
    d = dict(id=i, strategy="panic_h1", sym="BTWUSDT", side="long", entry=100.0, entry_kind="limit", entry_bar=T0.isoformat(), tf="1h", exit_due=(T0 + 24 * H).isoformat(),
             exit=110.0, exit_time=(T0 + 24 * H).isoformat(), pnl_usdt=1.0, stop_price=50.0, qty=1)
    d.update(k)
    return d


def line(ev, p, t):
    return json.dumps(dict(t=t.strftime("%Y-%m-%dT%H:%M:%SZ"), event=ev, strategy=p["strategy"], sym=p["sym"], price=p["entry"] if ev == "filled" else p["exit"], exit_due=p["exit_due"], pnl_usdt=p["pnl_usdt"]))


class Px:
    calls = 0

    def minutes(self, sym, start, end):
        Px.calls += 1
        if end - start > 5 * A.M1:                                                 # the candle that filled it: dips to 99 in its 31st minute only
            return [(start + i * A.M1, 99.0 if i == 30 else 101.0, 101.0, 101.0, 102.0, 5000.0) for i in range(60)]
        return [(start, 104.0, 105.0, 104.0, 106.0, 1e6)]

    def second(self, sym, start, tf):
        return 100.5, 103.0


def test_the_audit_goes_beside_the_book_once(bots_home):
    a, b = trade("a"), trade("b", sym="XUSDT", exit_time=(T0 + 2 * H).isoformat(), exit=50.0)
    state = dict(closed=[a, b, trade("c", entry_now_price=101.0)], positions={})
    was = json.dumps(state)
    with open(C.path("bots_log.jsonl"), "w") as f:
        f.write("\n".join([line("filled", a, T0 + 4 * H + 30 * pd.Timedelta(seconds=1)), line("closed", a, T0 + 26 * H), line("filled", b, T0 + 5 * H), line("closed", b, T0 + 5 * H)]) + "\n")
    Px.calls = 0
    assert A.run(state, None, px=Px()) == 2 and json.dumps(state) == was           # the book is never touched
    J = json.load(open(C.path("entry_audit.json")))["trades"]
    assert set(J) == {"a", "b"} and J["a"]["price"] == 104.0 and J["a"]["late_min"] == 180.5
    assert J["a"]["touch"]["through"] == 1 and J["a"]["touch"]["first"] == A.ms(T0 + 30 * MIN) and J["a"]["touch"]["second"] == 100.5
    assert A.follow(a, J["a"]) == pytest.approx(100 * (110 / 104 - 1 - .001), abs=1e-3)
    assert A.follow(b, J["b"]) is None                                             # it was over before it was found
    n = Px.calls
    assert A.run(state, None, px=Px()) == 0 and Px.calls == n


def test_the_audit_stops_on_time_and_gives_up_on_a_coin_that_is_gone(bots_home):
    state = dict(closed=[trade("a")], positions={})
    open(C.path("bots_log.jsonl"), "w").write(line("filled", trade("a"), T0 + 4 * H) + "\n")

    class Gone(Px):
        def minutes(self, *a):
            raise ValueError("no such coin")
    t = iter([0.0, 999.0])
    assert A.run(state, None, px=Gone(), clock=lambda: next(t)) == 0               # out of time: nothing written down as failed
    assert [A.run(state, None, px=Gone()) for _ in range(3)] == [1, 1, 0]


def test_a_second_exchange_that_did_not_answer_is_asked_again_alone(bots_home):
    state = dict(closed=[trade("a")], positions={})
    open(C.path("bots_log.jsonl"), "w").write(line("filled", trade("a"), T0 + 4 * H) + "\n")
    json.dump(dict(trades=dict(a=dict(found="x", price=104.0, touch=dict(minutes=60, second=None)))), open(C.path("entry_audit.json"), "w"))
    Px.calls = 0
    A.run(state, None, px=Px())
    a = json.load(open(C.path("entry_audit.json")))["trades"]["a"]
    assert a["touch"]["second"] == 100.5 and a["price"] == 104.0 and Px.calls == 0
