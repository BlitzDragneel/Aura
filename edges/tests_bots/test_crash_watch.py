"""The crash watch: buys only when many coins crash together, at the price of that minute, sells 4 hours later, stays awake only when it matters."""
import json

import numpy as np
import pandas as pd

from edges.bots import crash_watch as W
from edges.bots import fifty as F

T0 = pd.Timestamp("2026-12-28 00:00", tz="UTC")
HIT = pd.Timestamp("2027-02-01 10:03", tz="UTC")


def market(names, crash, size=.10):
    g = np.random.default_rng(0)
    t = pd.date_range(T0, periods=40 * 1440, freq="min", tz="UTC")
    out = {}
    for c in names:
        r = g.normal(0, .0005, len(t))
        if c in crash:
            i = t.get_loc(HIT)
            r[i:i + 12] -= size / 12
            r[i + 60:i + 160] += size / 2 / 100
        p = 100 * np.exp(np.cumsum(r))
        out[c] = pd.DataFrame(dict(o=p, h=p * 1.0002, l=p * .9998, c=p, qv=1.), index=t)
    return out


class Clock:
    def __init__(self, t):
        self.t, self.slept = pd.Timestamp(t), 0

    def __call__(self):
        return self.t

    def sleep(self, s):
        self.t += pd.Timedelta(seconds=s)
        self.slept += 1

    def feed(self, H):
        def get(c, tf, n):
            x = H[c][:self.t - pd.Timedelta("1min")]
            if tf == "1m":
                return x.iloc[-n:]
            k = {"5m": "5min", "1h": "1h"}[tf]
            x = x.iloc[-n * (5 if tf == "5m" else 60) - 60:]
            y = x.groupby(x.index.floor(k)).agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), qv=("qv", "sum"))
            return y[y.index + pd.Timedelta(k) <= self.t].iloc[-n:]
        return get


def go(tmp_path, H, a, b):
    looks = 0
    for t in pd.date_range(a, b, freq="15min", tz="UTC") + pd.Timedelta(seconds=70):
        k = Clock(t)
        J = W.main(tmp_path, clock=k, sleep=k.sleep, get=k.feed(H))
        looks += k.slept
    return J, looks


def test_a_market_crash_is_bought_within_minutes_and_sold_after_four_hours(tmp_path):
    H = market(F.COINS, F.COINS[:12])
    J, looks = go(tmp_path, H, "2027-02-01 09:30", "2027-02-01 14:45")
    assert len(J["closed"]) == 10 and not J["open"] and 3 <= looks <= 90                      # ten places, hardest hit first
    for t in J["closed"]:
        a, b = pd.Timestamp(t["opened"]), pd.Timestamp(t["closed"])
        assert HIT < a <= HIT + pd.Timedelta("20min")
        assert pd.Timedelta("4h") <= b - a <= pd.Timedelta("4h16min")
        assert abs(t["entry"] - H[t["market"]].c[a.floor("min") - pd.Timedelta("1min")]) < 1e-6      # the price of that minute, not the signal's
        assert abs(t["result"] - 100 * (t["exit"] / t["entry"] - 1 - .005)) < 1e-2
        assert pd.Timestamp(t["plan"]["written"]) <= a and "coins crashed" in t["plan"]["why"]
    assert sum(t["usd"] for t in J["closed"]) <= 50.01                                       # nothing borrowed
    assert abs(F.equity(J) - 50 - sum(t["gained_usd"] for t in J["closed"])) < 1e-3
    assert "HIGH RISK" in (tmp_path / "books" / "FIFTY_CRASH.md").read_text()


def test_one_coin_alone_or_a_calm_market_buys_nothing(tmp_path):
    H = market(F.COINS, F.COINS[:3])
    J, looks = go(tmp_path, H, "2027-02-01 09:30", "2027-02-01 11:00")
    assert not J["open"] and not J["closed"] and looks == 0
    assert "at least 6 of 29 coins" in J["waiting"]["list"][0]


def test_no_prices_means_no_trade(tmp_path):
    def broken(c, tf, n):
        raise RuntimeError("down")
    k = Clock("2027-02-01 10:16+00:00")
    J = W.main(tmp_path, clock=k, sleep=k.sleep, get=broken)
    assert not J["open"] and k.slept == 0 and json.loads((tmp_path / "books" / "fifty_crash.json").read_text())["cash"] == 50


def test_not_before_the_start(tmp_path):
    assert W.main(tmp_path, clock=Clock("2026-12-24 12:00+00:00")) is None


def test_after_a_loss_it_still_buys_the_next_crash_with_its_own_money(tmp_path):
    """found on 24 Dec: a tenth of 49 dollars is under the smallest order, so after one loss it would never have bought again"""
    H = market(F.COINS, F.COINS[:12])
    f = tmp_path / "books" / "fifty_crash.json"
    f.parent.mkdir()
    J = dict(F.fresh(W.NAME, W.TITLE, HIT - pd.Timedelta("2h")), days=[], cash=46.)
    f.write_text(json.dumps(J))
    J, _ = go(tmp_path, H, "2027-02-01 09:45", "2027-02-01 11:00")
    assert len(J["open"]) == 9 and all(p["usd"] == 5. for p in J["open"]) and sum(p["usd"] for p in J["open"]) <= 46
    seen = [(x["day"], x["market"]) for x in J["left_out"]]
    assert seen and len(seen) == len(set(seen))                                                # written down once a day, not every minute
