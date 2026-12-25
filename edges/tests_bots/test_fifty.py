"""The pretend 50: the same units as the study, sums that add up, a forced close-out, smallest orders, late runs and nothing guessed."""
import json

import numpy as np
import pandas as pd

from edges.alerts import plans
from edges.bots import fifty as F

TREND = ["fifty_trend"]


def study(d, cost=.0018, fund=.0003):
    """the study's own loop (fifty/scripts/styles.py), kept here word for word in its logic"""
    o, h, l, cl = (d[k].values for k in "ohlc")
    atr, hi, lo = pd.Series(h - l).rolling(14).mean().values, pd.Series(cl).shift(1).rolling(20).max().values, pd.Series(cl).shift(1).rolling(10).min().values
    out, i = [], 21
    while i < len(d) - 2:
        if not cl[i] > hi[i]:
            i += 1
            continue
        E, step, ref, x = [i + 1], atr[i], o[i + 1], i + 1
        while x < len(d) - 2:
            if cl[x] < lo[x]:
                break
            if len(E) < 4 and cl[x] >= ref + step:
                ref = cl[x]
                E.append(x + 1)
            x += 1
        out += [(k, x + 1, n + 1) for n, k in enumerate(E)]
        i = x + 1
    return out


def coin(seed, days=400, drift=.002, vol=.04):
    g = np.random.default_rng(seed)
    t = pd.date_range("2026-01-01", periods=days * 24, freq="h", tz="UTC")
    c = 100 * np.exp(np.cumsum(g.normal(drift / 24, vol / 24 ** .5, len(t))))
    o = np.r_[100, c[:-1]]
    return pd.DataFrame(dict(o=o, h=np.maximum(o, c) * 1.002, l=np.minimum(o, c) * .998, c=c, qv=np.exp(g.normal(0, 1.2, len(t)).cumsum() * .1)), index=t)


def daily(x):
    return x.groupby(x.index.floor("D")).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), qv=("qv", "sum"))


def feed(H, now):
    def get(c, tf, n):
        x = H[c][:now - pd.Timedelta("1h")]
        if tf == "1m":
            p = H[c].o.asof(now.floor("h"))
            return pd.DataFrame(dict(o=[p], h=[p], l=[p], c=[p]), index=[now.floor("min")])
        if tf == "1d":
            d = daily(x)
            return d[d.index < now.floor("D")].iloc[-n:]
        return x.iloc[-n:]
    return get


def test_same_units_as_the_study():
    n = 0
    for s in range(25):
        d = daily(coin(s, 500))
        a, b = study(d), F.trend(d)
        a = [x for x in a if x[1] < len(d) - 2]
        b = [x for x in b if x[1] is not None and x[1] < len(d) - 2]
        assert a == b
        n += len(a)
    assert n > 300


def run(tmp_path, H, a, b, every="1h", minute=5, only=TREND):
    J = None
    for now in pd.date_range(a, b, freq=every, tz="UTC") + pd.Timedelta(minutes=minute):
        J = F.main(tmp_path, now=now, get=feed(H, now), only=only)[only[0]]
    return J


def test_sums_add_up_and_match_the_study(tmp_path, monkeypatch):
    names = ["AAA", "BBB", "CCC"]
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "coins", names)
    monkeypatch.setattr(F, "START", "2026-06-01")
    H = {c: coin(s) for s, c in enumerate(names)}
    J = run(tmp_path, H, "2026-06-01", "2026-09-15")
    assert len(J["closed"]) > 10
    t0 = pd.Timestamp("2026-06-01", tz="UTC")
    want = set()
    for c in names:
        d = daily(H[c])
        want |= {(c, d.index[a].isoformat(), k, d.index[b].isoformat()) for a, b, k in study(d) if d.index[a] >= t0 and d.index[b] <= pd.Timestamp("2026-09-15", tz="UTC")}
    got = {(x["market"], x["day"], x["unit"], pd.Timestamp(x["closed"]).floor("D").isoformat()) for x in J["closed"]}
    assert got == want
    for x in J["closed"]:                                                            # each unit's own result, by hand
        p, q = H[x["market"]].o[pd.Timestamp(x["day"])], H[x["market"]].o[pd.Timestamp(x["closed"]).floor("D")]
        held = (pd.Timestamp(x["closed"]).floor("D") - pd.Timestamp(x["day"])) / pd.Timedelta("1h")
        assert abs(x["result"] / 100 - (q / p - 1 - .0018 - held * .0001 / 8)) < 1e-4
    open_ = sum(p["usd"] * (p["mark"] / p["entry"] - 1 - .0009) - p["funding"] for p in J["open"])
    assert abs(F.equity(J) - (50 + sum(x["gained_usd"] for x in J["closed"]) + open_)) < 1e-2
    assert "HIGH RISK" in (tmp_path / "books" / "FIFTY_TREND.md").read_text()


def test_forced_close_out(tmp_path, monkeypatch):
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "coins", ["AAA"])
    monkeypatch.setattr(F, "START", "2026-06-01")
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "size", 60.)                                             # three times the account in one unit
    x = coin(1, drift=.01, vol=.005)
    x.loc["2026-06-10 07:00":, ["o", "h", "l", "c"]] *= .6
    H = {"AAA": x}
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "units", lambda d: [(d.index.get_loc(pd.Timestamp("2026-06-04", tz="UTC")) + 1, None, 1)] if pd.Timestamp("2026-06-04", tz="UTC") in d.index else [])
    J = run(tmp_path, H, "2026-06-01", "2026-06-12")
    assert J["finished"] == "gone" and F.equity(J) == 0 and not J["open"]
    assert J["closed"][-1]["why"] == "the exchange would have closed everything" and J["closed"][-1]["closed"].startswith("2026-06-10T08")
    before = (tmp_path / "books" / "fifty_trend.json").read_text()
    run(tmp_path, H, "2026-06-13", "2026-06-14")
    assert (tmp_path / "books" / "fifty_trend.json").read_text() == before                 # nothing starts again by itself


def test_smallest_orders_and_late_runs(tmp_path, monkeypatch):
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "coins", ["BTC"])
    monkeypatch.setattr(F, "START", "2026-06-01")
    H = {"BTC": coin(3)}
    J = run(tmp_path, H, "2026-06-01", "2026-09-15", every="1D")
    assert not J["open"] and not J["closed"] and J["left_out"]                      # 12.50 is under bitcoin's 100
    monkeypatch.setattr(F, "SMALLEST", {})
    monkeypatch.setattr(F, "BEGIN", 50.)
    J = run(tmp_path / "late", H, "2026-06-01", "2026-09-15", every="1D", minute=9 * 60)
    assert not J["open"] and not J["closed"] and J["late"] > 50


def test_missing_prices_wait(tmp_path, monkeypatch):
    names = ["AAA", "BBB", "CCC"]
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "coins", names)
    monkeypatch.setattr(F, "START", "2026-06-01")
    H = {c: coin(s, drift=.01) for s, c in enumerate(names)}
    now = pd.Timestamp("2026-06-01 00:05", tz="UTC")
    g = feed(H, now)

    def broken(c, tf, n):
        if c == "BBB":
            raise RuntimeError("down")
        return g(c, tf, n)
    J = F.main(tmp_path, now=now, get=broken, only=TREND)["fifty_trend"]
    assert J["day"] is None and not J["open"]
    for k in range(3):
        J = F.main(tmp_path, now=now + pd.Timedelta(minutes=15 * (k + 1)), get=broken, only=TREND)["fifty_trend"]
    assert J["day"] == "2026-06-01"


def test_not_before_the_start(tmp_path):
    assert F.main(tmp_path, now=pd.Timestamp("2026-12-24 12:00", tz="UTC"), get=lambda *a: 1 / 0) == {}


def test_the_messages_can_read_it(tmp_path, monkeypatch):
    from edges.alerts import paper_trades as P
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "coins", ["AAA"])
    monkeypatch.setattr(F, "START", "2026-06-01")
    run(tmp_path, {"AAA": coin(1, drift=.01)}, "2026-06-01", "2026-07-15")
    out, shut = P.extra_books(tmp_path)
    assert out or shut
    now = pd.Timestamp("2026-07-15", tz="UTC").to_pydatetime()
    for t in out:
        assert "HIGH RISK" in P.opened_line(t, now)
    for t in shut:
        assert "HIGH RISK" in P.closed_line(t, shut)


def study_boom(d):
    o, h, l, cl, v = (d[k].values for k in ("o", "h", "l", "c", "qv"))
    mv, out, i = pd.Series(v).shift(1).rolling(20).mean().values, [], 21
    while i < len(d) - 2:
        if not (cl[i] / cl[i - 1] - 1 >= .15 and h[i] > l[i] and (cl[i] - l[i]) / (h[i] - l[i]) >= .8 and v[i] >= 3 * mv[i]):
            i += 1
            continue
        x = i + 1
        while x < len(d) - 2 and x - i < 10 and not cl[x] < l[x - 1]:
            x += 1
        out.append((i + 1, x + 1, 1))
        i = x + 1
    return out


def study_dip(d):
    l, cl = d.l.values, d.c.values
    s = pd.Series(cl)
    up, top, out, i = (s / s.shift(7) - 1 >= .6).astype(float).rolling(5, min_periods=1).max().values, s.rolling(15).max().values, [], 21
    while i < len(d) - 2:
        if not (up[i] > 0 and cl[i] < l[i - 1]):
            i += 1
            continue
        x = i + 1
        while x < len(d) - 2 and x - i < 7 and not cl[x] > top[i]:
            x += 1
        out.append((i + 1, x + 1, 1))
        i = x + 1
    return out


def test_the_other_two_rules_equal_the_study():
    for mine, theirs in ((F.boom, study_boom), (F.dip, study_dip)):
        n = 0
        for s in range(20):
            d = daily(coin(s, 500, vol=.13))
            g = np.random.default_rng(s)
            d["qv"] = np.exp(g.normal(0, 1.5, len(d)))
            a, b = [x for x in theirs(d) if x[1] < len(d) - 2], [x for x in mine(d) if x[1] is not None and x[1] < len(d) - 2]
            assert a == b
            n += len(a)
        assert n > 20


def test_every_trade_has_a_plan_that_never_changes(tmp_path, monkeypatch):
    names = ["AAA", "BBB", "CCC"]
    monkeypatch.setattr(F, "START", "2026-06-01")
    for a in F.ACCOUNTS.values():
        monkeypatch.setitem(a, "coins", names)
    H = {c: coin(s, vol=.12) for s, c in enumerate(names)}
    first, kinds = {}, set()
    for now in pd.date_range("2026-06-01", "2026-12-20", freq="6h", tz="UTC") + pd.Timedelta(minutes=3):
        for J in F.main(tmp_path, now=now, get=feed(H, now)).values():
            for p in J["open"] + J["closed"]:
                assert set(p["plan"]) == set(plans.KEYS) and pd.Timestamp(p["plan"]["written"]) <= pd.Timestamp(p["opened"])
                assert first.setdefault(p["id"], p["plan"]) == p["plan"]
                kinds.add(J["rule"])
            for t in J["closed"]:
                assert t["verdict"].startswith("The reason ")
    assert kinds == set(F.ACCOUNTS)
    assert "HIGH RISK" in " ".join(__import__("edges.alerts.paper_trades", fromlist=["x"]).waiting_for(tmp_path, now.to_pydatetime()))


def test_a_coin_that_is_gone_is_waited_for_once(tmp_path, monkeypatch):
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "coins", ["AAA", "BBB", "GONE"])
    monkeypatch.setattr(F, "START", "2026-06-01")
    H = {c: coin(s) for s, c in enumerate(["AAA", "BBB"])}
    for k in range(4):
        now = pd.Timestamp("2026-06-01 00:01", tz="UTC") + pd.Timedelta(minutes=15 * k)
        J = F.main(tmp_path, now=now, get=feed(H, now), only=TREND)["fifty_trend"]
        assert (J["day"] == "2026-06-01") == (k == 3)
    now = pd.Timestamp("2026-06-02 00:01", tz="UTC")
    assert F.main(tmp_path, now=now, get=feed(H, now), only=TREND)["fifty_trend"]["day"] == "2026-06-02"


def test_verdicts():
    p = plans.make("t", "", "", "", "", "", [1, -2], "x", 110.)
    assert p["record"] == "1 won, 1 lost, -0.50% average"
    t = dict(plan=p, side="long", entry=100., exit=95., best=111., result=-5.2)
    assert plans.verdict(t) == "The reason held: it reached 110.00, but the trade still lost."
    assert plans.verdict(dict(t, best=105.)) == "The reason didn't hold: it never reached 110.00."
    q = dict(t, plan=dict(p, level=None))
    assert plans.verdict(q) == "The reason didn't hold: price went the other way."
    assert plans.verdict(dict(q, side="short", result=4.8)) == "The reason held: price went its way."
    assert plans.verdict(dict(entry=1, exit=2)) is None


def test_the_waiting_list_names_the_next_real_buy():
    """in a running trend a new high is no signal: the next buy is one more daily range above the last one"""
    lines = wrong = run = 0
    for s in range(12):
        d = daily(coin(s, 500, drift=.004))
        for e in range(320, len(d)):
            w = d.iloc[:e]
            lst = F.trend(w)
            q, bought = F.near_trend("AAA", w, lst), any(b == e + 1 for b, _, _ in F.trend(d.iloc[:e + 1]))
            if q is None:
                assert not bought
                continue
            lines, run = lines + 1, run + ("already running" in q[1])
            wrong += (d.c.iloc[e] >= (q[0] + 1) * w.c.iloc[-1] * (1 + 1e-12)) != bought
    assert lines > 500 and run > 50 and wrong <= 1


def test_joining_a_running_trend_is_said_and_a_full_account_waits_for_a_place(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "START", "2026-06-01")
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "coins", ["AAA", "BBB"])
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "slots", 1)
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "units", lambda d: [(len(d) - 3, None, 1), (len(d), None, 2)])
    now = pd.Timestamp("2026-06-01 00:01", tz="UTC")
    J = F.main(tmp_path, now=now, get=feed({"AAA": coin(1), "BBB": coin(2)}, now), only=TREND)["fifty_trend"]
    assert len(J["open"]) == 1 and "joins it at unit 2" in J["open"][0]["plan"]["why"] and "goes on the winner" not in J["open"][0]["plan"]["why"]
    assert J["waiting"]["list"] == [] and "places are taken" in J["waiting"]["none"]


def test_a_held_coin_that_stops_trading_does_not_freeze_the_account(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "START", "2026-06-01")
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "coins", ["AAA", "BBB", "CCC"])
    d0 = pd.Timestamp("2026-06-01", tz="UTC")
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "units", lambda d: [(d.index.get_loc(d0 - pd.Timedelta("1D")) + 1, None, 1)])
    H = {c: coin(s, vol=.01) for s, c in enumerate(["AAA", "BBB", "CCC"])}
    for now in pd.date_range("2026-06-01", "2026-06-05", freq="15min", tz="UTC") + pd.Timedelta(minutes=1):
        g = feed(H, now)

        def get(c, tf, n):
            if c == "BBB" and now > pd.Timestamp("2026-06-02 12:00", tz="UTC"):
                raise RuntimeError("not listed any more")
            return g(c, tf, n)
        J = F.main(tmp_path, now=now, get=get, only=TREND)["fifty_trend"]
    assert J["day"] == "2026-06-05" and len(J["open"]) == 3 and pd.Timestamp(J["hour"]) >= pd.Timestamp("2026-06-04 11:00", tz="UTC")


def test_an_old_price_is_never_bought(tmp_path, monkeypatch):
    monkeypatch.setattr(F, "START", "2026-06-01")
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "coins", ["AAA", "BBB"])
    monkeypatch.setitem(F.ACCOUNTS["fifty_trend"], "units", lambda d: [(len(d), None, 1)])
    now = pd.Timestamp("2026-06-01 00:01", tz="UTC")
    g = feed({"AAA": coin(1), "BBB": coin(2)}, now)

    def get(c, tf, n):
        x = g(c, tf, n)
        return x.set_axis(x.index - pd.Timedelta("2h")) if c == "AAA" and tf == "1m" else x
    J = F.main(tmp_path, now=now, get=get, only=TREND)["fifty_trend"]
    assert [p["market"] for p in J["open"]] == ["BBB"] and "no price" in J["left_out"][0]["why"]
