"""The alarm look: finds real jolts and not bad prints, trusts nothing in the feed, never touches the regular book, and
never counts one trade twice."""
import json

import numpy as np
import pandas as pd
import pytest

from edges.bots import alarm as A
from edges.bots import live
from edges.bots.core import Signal
from edges.tests_bots import fakes as F
from edges.tests_bots.test_runner_tf import Clock, rule

M5, H = pd.Timedelta(minutes=5), pd.Timedelta(hours=1)


def quiet(days=25, seed=1, start="2026-11-02"):
    """Calm 5-minute candles: each move about 0.05%, a day's range near 2%."""
    n = days * 288
    g = np.random.default_rng(seed)
    c = 100 * np.exp(np.cumsum(g.normal(0, .0005, n)) * .3)
    idx = pd.date_range(start, periods=n, freq="5min", tz="UTC")
    o = np.r_[c[0], c[:-1]]
    return pd.DataFrame(dict(o=o, h=np.maximum(o, c) * 1.006, l=np.minimum(o, c) * .994, c=c, v=1000., qv=1e5), index=idx)


def bump(d, i, size, stays=True):
    d = d.copy()
    j = d.index[i:] if stays else d.index[i:i + 1]
    d.loc[j, ["o", "h", "l", "c"]] *= 1 + size
    d.loc[d.index[i], "o"] = d.c.iloc[i - 1]
    return d


def test_a_real_jolt_is_found_one_candle_later_and_a_bad_print_is_not():
    d = quiet()
    i = len(d) - 40
    assert A.jolts(d) == []
    (j,) = A.jolts(bump(d, i, -.02))
    assert j["t"] == d.index[i + 1] + M5 and j["move"] < -1.8 and j["times"] > A.STRONG
    assert d.index[i + 1] + M5 not in [x["t"] for x in A.jolts(bump(d, i, -.02, stays=False))]


def test_later_prices_never_change_an_alarm():
    d = bump(quiet(), 6900, .02)
    full = [x for x in A.jolts(d) if x["t"] <= d.index[6920]]
    cut = A.jolts(d.iloc[:6921])
    assert full and full == cut


def test_coins_that_jolt_together_are_one_alarm_and_a_bigger_jolt_breaks_the_quiet():
    base = {s: quiet(seed=k) for k, s in enumerate(("BTCUSDT", "ETHUSDT", "SOLUSDT", "XRPUSDT"))}
    i = len(base["BTCUSDT"]) - 60
    fr = {s: bump(d, i, -.02) if s != "XRPUSDT" else d for s, d in base.items()}
    fr["BTCUSDT"] = bump(bump(fr["BTCUSDT"], i + 6, -.02), i + 14, -.05)     # same size: quiet. Twice as big: sounds
    now = fr["BTCUSDT"].index[-1] + M5
    book = dict(scanned={s: A.iso(now - pd.Timedelta(hours=10)) for s in fr})
    ev = [e for e in A.own_events(fr, book, now) if e["cause"] != "big_day"]
    assert len(ev) == 2
    assert ev[0]["market"] == "BTC" and set(ev[0]["markets"]) == {"BTC", "ETH", "SOL"} and ev[0]["cause"] == "everything"
    assert ev[1]["markets"] == ["BTC"]
    assert [e for e in A.own_events(fr, book, now) if e["cause"] != "big_day"] == []


def test_slow_big_day_is_noticed_once():
    d = quiet()
    d = d.iloc[:-88]                                           # ends at 16:40
    k = d.index >= d.index[-1].floor("D")
    d.loc[k, ["o", "h", "l", "c"]] = d.loc[k, ["o", "h", "l", "c"]].mul(np.linspace(1, 1.05, k.sum()), axis=0)
    now = d.index[-1] + M5
    book = {}
    ev = [e for e in A.own_events({"SOLUSDT": d}, book, now) if e["cause"] == "big_day"]
    assert len(ev) == 1 and ev[0]["markets"] == ["SOL"]
    assert [e for e in A.own_events({"SOLUSDT": d}, book, now) if e["cause"] == "big_day"] == []


NOW = pd.Timestamp("2026-12-24T04:10:00Z")
GOOD = dict(id="20261224T0407Z-BTC", utc="2026-12-24T04:07:00Z", market="BTC", markets=["BTC", "XAU"], cause="everything",
            size="strong", times_usual=11.4)


@pytest.mark.parametrize("bad", [dict(id="../../x"), dict(id="a b; rm"), dict(market="btc'"), dict(size="huge"), dict(cause="buy now"),
                                 dict(utc="2026-12-25T00:00:00Z"), dict(utc="soon")])
def test_odd_feed_rows_are_refused(bad):
    A.clean_event(GOOD, NOW)
    with pytest.raises(ValueError):
        A.clean_event(dict(GOOD, **bad), NOW)


def test_a_silent_feed_is_never_a_quiet_market(tmp_path):
    f = tmp_path / "alarms.json"
    say = lambda **k: f.write_text(json.dumps(dict(dict(v=1, now=NOW.isoformat(), feeds_ok=True, silent=[], alarms=[GOOD, "junk"]), **k)))
    say()
    ev, h = A.feed_events(f, NOW)
    assert len(ev) == 1 and h["feed"] == "ok" and h["bad_rows"] == 1
    say(feeds_ok=False, silent=["OKX"])
    assert "silent" in A.feed_events(f, NOW)[1]["feed"]
    say(now="2026-12-24T03:00:00Z")
    assert A.feed_events(f, NOW)[1]["feed"] == "STALE"
    assert A.feed_events(tmp_path / "none.json", NOW)[1]["feed"] == "NOT ANSWERING"
    assert A.feed_events("http://example.com/x", NOW)[1]["feed"] == "NOT ANSWERING"


class World:
    """One coin at 5m and 1h, a rule that fires on one candle, a regular bot and the alarm look beside it."""
    def __init__(self, tmp_path, monkeypatch, sig, tf="5m", at=None):
        self.fr = quiet()
        self.i = len(self.fr) - 330
        self.at = at or self.fr.index[self.i]
        self.main, self.alarm = tmp_path / "main", tmp_path / "alarm"
        self.main.mkdir()
        st = F.EveryBar(tf, [self.at], sig)
        monkeypatch.setattr(live.S, "load", lambda rid: st)
        monkeypatch.setattr(A, "COINS", ["ETHUSDT"])
        json.dump([rule()], open(tmp_path / "approved.json", "w"))
        json.dump(dict(approved_file=str(tmp_path / "approved.json"), universe=["ETHUSDT"], fetch_workers=1), open(self.main / "config.json", "w"))
        self.mp, self.clock = monkeypatch, Clock(self.at + M5 + pd.Timedelta(seconds=40))
        self.feed = tmp_path / "alarms.json"
        self.say([])

    def market(self):
        return F.TFMarket({"5m": {"ETHUSDT": self.fr}, "1h": {"ETHUSDT": self.fr.resample("1h").agg(dict(o="first", h="max", l="min", c="last", v="sum", qv="sum"))}}, self.clock)

    def say(self, rows):
        self.feed.write_text(json.dumps(dict(v=1, now=self.clock().isoformat(), feeds_ok=True, silent=[], alarms=rows)))

    def regular(self):
        self.mp.setenv("OMEGA_BOTS_HOME", str(self.main))
        r = live.Runner(mode="paper", market=self.market(), now_fn=self.clock)
        r.cycle()
        return r

    def look(self):
        return A.run(self.alarm, str(self.feed), str(self.main / "state.json"), market=self.market(), now_fn=self.clock, own=False)

    def rows(self):
        return [r for f in sorted((self.alarm / "looks").glob("*.json")) for r in json.load(open(f))]


def alarm_row(t, eid="a-1-ETH"):
    return dict(id=eid, utc=t.isoformat(), market="ETH", markets=["ETH"], cause="one_market", size="strong", times_usual=12)


def test_alarm_first_then_the_regular_run_is_one_trade_and_the_regular_book_is_untouched(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch, Signal(sym="ETHUSDT", entry="market", hold_bars=12, ref_close=100.0))
    now = w.clock.t
    w.clock.t = w.at - pd.Timedelta(minutes=10)
    w.regular()                                                # the regular bot ran before the candle
    w.clock.t = now
    before = (w.main / "state.json").read_bytes()
    w.say([alarm_row(now - pd.Timedelta(minutes=1))])
    out = w.look()
    assert (w.main / "state.json").read_bytes() == before       # nothing the look does reaches the regular book
    (t,) = w.rows()[0]["look"]["trades"]
    assert out["new"][0]["did"] == "fake_rule fired on ETH" and t["regular"] == "not there yet" and not t["counted"]
    assert w.look()["new"] == [] and len(w.rows()) == 1         # the same alarm is never looked at twice
    w.clock.t = now + pd.Timedelta(minutes=12)
    r = w.regular()
    assert len(r.state.positions) == 1                         # the regular run opens its own trade as always, once
    w.look()
    (t,) = w.rows()[0]["look"]["trades"]
    assert t["regular"] == "same trade as the regular run" and t["regular_id"] in r.state.positions and not t["counted"]
    w.clock.t = now + pd.Timedelta(hours=25)
    w.regular(); w.look()
    row = w.rows()[0]
    t = row["look"]["trades"][0]
    seen = w.fr.c[w.fr.index + M5 <= now].iloc[-1]
    out_ = w.fr.c[w.fr.index + M5 <= pd.Timestamp(t["exit_due"])].iloc[-1]
    assert t["result_pct"] == round(100 * (out_ / seen - 1) - .10, 2) and row["closed"] and set(row["look"]["after"]) == set(A.AFTER)
    assert "| ETH: one market" in (w.alarm / "ALARMS.md").read_text()


def test_regular_run_first_then_the_alarm_sees_nothing_new(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch, Signal(sym="ETHUSDT", entry="market", hold_bars=12, ref_close=100.0))
    now = w.clock.t
    w.clock.t = w.at - pd.Timedelta(minutes=10); w.regular()
    w.clock.t = now; w.regular()
    w.say([alarm_row(now)])
    assert w.look()["new"][0]["did"] == "looked, no rule fired" and w.rows()[0]["look"]["trades"] == []


def test_two_alarms_at_once_save_the_trade_once(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch, Signal(sym="ETHUSDT", entry="market", hold_bars=12, ref_close=100.0))
    now = w.clock.t
    w.clock.t = w.at - pd.Timedelta(minutes=10); w.regular(); w.clock.t = now
    w.say([alarm_row(now, "a-1-ETH"), alarm_row(now, "a-2-ETH")])
    w.look()
    assert sorted(len(r["look"]["trades"]) for r in w.rows()) == [0, 1]


def test_a_limit_price_reached_before_the_look_does_not_fill(tmp_path, monkeypatch):
    px = 98.0
    w = World(tmp_path, monkeypatch, Signal(sym="ETHUSDT", entry="limit", price=px, valid_for_bars=6, hold_bars=12, ref_close=100.0))
    now = w.clock.t
    w.fr.loc[:, "l"] = w.fr.c * .999
    w.fr.loc[w.fr.index[w.i + 1], "l"] = 97.0                   # touched in the candle right after the signal...
    w.clock.t = w.at - pd.Timedelta(minutes=10); w.regular()
    w.clock.t = now + 2 * M5                                   # ...but the look only comes two candles later
    w.say([alarm_row(w.clock.t)]); w.look()
    w.clock.t = now + pd.Timedelta(hours=26); w.look()
    trades = [t for r in w.rows() for t in r["look"]["trades"]]
    assert [t.get("result") for t in trades] == ["never filled"]


def test_bot_switched_off_and_broken_rules_are_said_plainly(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch, Signal(sym="ETHUSDT", entry="market", hold_bars=12, ref_close=100.0))
    w.regular()
    w.say([alarm_row(w.clock.t)])
    monkeypatch.setattr(A, "run_rules", lambda *a, **k: (_ for _ in ()).throw(RuntimeError("no candles")))
    assert w.look()["new"][0]["did"].startswith("could not run the rules")


def test_a_late_alarm_is_logged_and_never_traded_and_a_failed_server_look_is_redone(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch, Signal(sym="ETHUSDT", entry="market", hold_bars=12, ref_close=100.0))
    now = w.clock.t
    w.clock.t = w.at - pd.Timedelta(minutes=10); w.regular(); w.clock.t = now
    w.say([dict(alarm_row(now, "a-1-ETH"), late=True), dict(alarm_row(now, "a-2-ETH"), look=dict(did="failed", note="time ran out"))])
    w.look()
    a, b = sorted(w.rows(), key=lambda r: r["id"])
    assert "look" not in a and "too late" in a["note"] and len(b["look"]["trades"]) == 1 and b["look"]["did"] == "fake_rule fired on ETH"


def test_a_look_the_server_already_ran_is_copied_not_repeated(tmp_path, monkeypatch):
    w = World(tmp_path, monkeypatch, Signal(sym="ETHUSDT", entry="market", hold_bars=12, ref_close=100.0))
    now = w.clock.t
    w.clock.t = w.at - pd.Timedelta(minutes=10); w.regular(); w.clock.t = now
    w.say([alarm_row(now)])
    w.look()
    done = w.rows()[0]["look"]
    w.alarm = tmp_path / "github"
    w.say([dict(alarm_row(now), look=done)])
    monkeypatch.setattr(A, "run_rules", lambda *a, **k: 1 / 0)
    w.look()
    assert w.rows()[0]["look"]["trades"] == done["trades"] and "follow_problem" not in w.rows()[0]


def test_the_page_never_shows_bitcoins_move_as_another_markets():
    r = dict(utc="2026-12-24T11:45:00+00:00", market="EURUSD", markets=["EURUSD"], cause="one_market", size="alarm", look=dict(minutes_after_alarm=2, did="looked", after={"1h": {"BTC": .37, "ETH": .2}}))
    q = dict(r, market="BNB", markets=["BNB", "BTC"], look=dict(r["look"], after={"1h": {"BNB": -.27, "BTC": 1.}}))
    t = A.page([r, q], dict(feed="ok", own="ok"), pd.Timestamp("2026-12-24 15:00", tz="UTC"))
    assert "| BTC +0.37% |" in t and "| -0.27% |" in t and "BNB, BTC: several coins together" in t and "EURUSD: one market" in t
