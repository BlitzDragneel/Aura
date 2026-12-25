"""/open/...: the prices shown without a token. Real central bank rates of 21 to 24 Dec 2026, pretend contracts, no network."""
import datetime as dt
import json
import pathlib
import urllib.parse

import pytest
from fastapi.testclient import TestClient

import omega_live.app as appmod
from omega_live.markets import Markets
from omega_live.open_prices import GROUPS, LIVE, Open

RATES = json.loads((pathlib.Path(__file__).parent / "frankfurter_24dec2026.json").read_text())
utc = lambda *a: dt.datetime(*a, tzinfo=dt.timezone.utc).timestamp()   # noqa: E731
THU, SAT = utc(2026, 12, 24, 10, 0), utc(2026, 12, 19, 16, 0)
PX = {"xyz:EUR": (1.0690, 1.0684), "xyz:GBP": (1.27715, 1.2790), "xyz:JPY": (161.885, 161.75), "xyz:GOLD": (3646.55, 3611.2),
      "xyz:SILVER": (42.52, 41.9), "xyz:PLATINUM": (1450.5, 1460), "xyz:PALLADIUM": (1190, None), "xyz:TSLA": (400, 390)}


class World:
    def __init__(self, now=THU):
        self.now, self.down, self.calls, self.shift = now, set(), [], 0.0
        self.o = Open(Markets(self.fetch, key="", clock=lambda: self.now))

    def fetch(self, method, url, body=None, headers=None, timeout=8):
        host = urllib.parse.urlparse(url).hostname
        self.calls.append((host, body))
        if host in self.down:
            raise ConnectionError("x")
        if host == "api.frankfurter.dev":
            return 200, json.dumps(RATES)
        assert host == "api.hyperliquid.xyz", host          # nothing else may be asked
        if body["type"] == "metaAndAssetCtxs":
            assert body["dex"] == "xyz"
            return 200, json.dumps([{"universe": [{"name": n} for n in PX]},
                                    [{"midPx": str(p + self.shift), "prevDayPx": None if w is None else str(w)} for p, w in PX.values()]])
        r, step = body["req"], {"1m": 60, "5m": 300, "15m": 900, "1h": 3600, "4h": 14400, "1d": 86400}[body["req"]["interval"]] * 1000
        p = PX[r["coin"]][0]
        return 200, json.dumps([dict(t=t, o=str(p), h=str(p * 1.001), l=str(p * .999), c=str(p), v="5")
                                for t in range(r["startTime"], r["endTime"], step)])


def by(b):
    return {q["symbol"]: q for q in b["quotes"]}


def test_every_group_fills():
    w = World()
    for g, syms in GROUPS.items():
        b = by(w.o.board(g))
        assert set(b) == set(syms), g                        # no pair is left blank
    assert len(w.calls) == 2                                 # one question to each source, then shared


def test_live_daily_and_crosses():
    w = World()
    m = by(w.o.board("majors"))
    assert m["EURUSD"]["state"] == "live" and m["EURUSD"]["price"] == 1.069 and m["EURUSD"]["change_pct"] == 0.056
    a = m["AUDUSD"]
    assert a["state"] == "daily" and a["date"] == "2026-12-24" and abs(a["price"] - 1 / 1.5396) < 1e-5
    assert a["change_pct"] == round((1.5403 / 1.5396 - 1) * 100, 3) and not a["stale"]
    n = by(w.o.board("minors"))
    assert abs(n["EURJPY"]["price"] - 1.069 * 161.885) < 1e-2 and "two live" in n["EURJPY"]["source"]
    assert n["EURCHF"]["state"] == "daily" and abs(n["EURCHF"]["price"] - .86522 / .9357) < 1e-5
    x = by(w.o.board("exotics"))
    assert x["USDTTD"]["price"] == 6.7676 and x["USDTTD"]["date"] == "2026-12-23"     # its own last day, not today's
    assert w.o.quote("XPDUSD")["change_pct"] is None                                  # no price a day ago, so none is made up


def test_closed_and_stopped():
    w = World(SAT)
    assert w.o.quote("EUR/USD")["state"] == "off_hours"
    w = World()
    w.o.quote("EURUSD")
    w.now += 600; w.o.quote("EURUSD")
    w.now += 400
    assert w.o.quote("EURUSD")["state"] == "stale"
    w.shift = .001; w.now += 10
    assert w.o.quote("EURUSD")["state"] == "live"


def test_sources_down():
    w = World(); w.down = {"api.hyperliquid.xyz"}
    b = w.o.board("majors")
    assert by(b)["EURUSD"]["state"] == "daily" and "live prices" in b["missing"][0]
    assert w.o.handle("board", dict(group="metals"))[0] == 502
    w = World(); w.down = {"api.frankfurter.dev"}
    assert set(by(w.o.board("majors"))) == {"EURUSD", "GBPUSD", "USDJPY"}
    w.down = {"api.frankfurter.dev", "api.hyperliquid.xyz"}
    assert World.__name__ and w.o.handle("quote", dict(symbol="AUDUSD"))[0] == 502


def test_candles():
    w = World()
    s, j = w.o.handle("candles", dict(symbol="EUR/USD", tf="1h", limit="200"))
    assert s == 200 and len(j["candles"]) == 200 and j["candles"][-1]["t"] <= w.now * 1000
    assert w.o.handle("candles", dict(symbol="AUDUSD"))[0] == 404 and w.o.handle("candles", dict(symbol="EURJPY"))[0] == 404
    for q in (dict(symbol="TSLA"), dict(symbol="EURUSD", tf="2h"), dict(symbol="EURUSD", limit="9999"), dict(symbol="EURUSD", limit="x")):
        assert w.o.handle("candles", q)[0] == 400
    assert w.o.handle("board", dict(group="all"))[0] == 400 and w.o.handle("x", {})[0] == 404
    assert set(LIVE) >= {"XAUUSD", "XAGUSD", "XPTUSD", "XPDUSD"}


def test_open_without_token_private_stays_shut(monkeypatch):
    monkeypatch.setattr(appmod, "TOKEN", "s3cret")
    a = appmod.create_app(start_background=False)
    a.state.open.mk = World().o.mk
    c = TestClient(a)
    assert c.get("/open/board?group=majors").status_code == 200
    r = c.get("/open/quote?symbol=XAUUSD", headers={"Origin": "https://omega-board.onrender.com"})
    assert r.json()["price"] == 3646.55 and r.headers["access-control-allow-origin"] == "https://omega-board.onrender.com"
    for p in ("/fx/board", "/fx/klines", "/fx/quote", "/market/list", "/crypto/ticker", "/scouts", "/signals", "/auditor/signals", "/stream"):
        assert c.get(p).status_code in (401, 404, 405), p
    assert c.post("/open/board").status_code == 405


@pytest.mark.parametrize("p", ["/fx/board", "/market/list", "/scouts", "/signals"])
def test_needs_token(monkeypatch, p):
    monkeypatch.setattr(appmod, "TOKEN", "s3cret")
    assert TestClient(appmod.create_app(start_background=False)).get(p).status_code == 401


def test_long_history_is_asked_once_then_topped_up():
    w = World()
    a = w.o.candles("EURUSD", "15m", 3000)["candles"]
    n = len(w.calls)
    assert w.o.candles("EURUSD", "15m", 300)["candles"] == a[-300:] and len(w.calls) == n      # shorter: no new question
    w.now += 3600
    b = w.o.candles("EURUSD", "15m", 3000)["candles"]
    r = w.calls[-1][1]["req"]
    assert len(w.calls) == n + 1 and (r["endTime"] - r["startTime"]) / 900_000 < 20             # only the missing hour
    t = [c["t"] for c in b]
    assert t == list(range(t[0], t[0] + 900_000 * len(t), 900_000)) and t[-1] == a[-1]["t"] + 3_600_000   # no hole, no repeat


def test_candles_never_starve_the_board():
    w = World()
    refused = 0
    for s in LIVE:
        for tf in ("1m", "15m", "1h", "1d"):
            try:
                w.o.candles(s, tf, 5000)
            except Exception as e:                            # noqa: BLE001
                assert "allowance" in str(e)
                refused += 1
    assert refused and all(q["state"] == "live" for q in w.o.board("metals")["quotes"])


def test_a_short_wait_shows_the_last_answer_with_its_time():
    w = World()
    w.o.candles("XAUUSD", "1m", 300)
    w.down.add("api.hyperliquid.xyz")
    w.now += 100
    assert w.o.candles("XAUUSD", "1m", 300)["fetched"] == int((w.now - 100) * 1000)
    w.now += 100
    with pytest.raises(Exception):
        w.o.candles("XAUUSD", "1m", 300)


def test_warm_up_stays_inside_the_allowance():
    w = World()
    w.o.warm(sleep=lambda s: setattr(w, "now", w.now + s))
    assert len(w.o.long) == len(LIVE) * 5                     # every market and size collected, none refused
    assert w.now - THU < 600


def test_a_market_that_failed_is_not_asked_again_at_once():
    w = World()
    w.down.add("api.hyperliquid.xyz")
    for _ in range(20):
        with pytest.raises(Exception):
            w.o.candles("XAGUSD", "1h", 300)
    assert len(w.calls) <= 2                                  # the rest of the allowance is left for the other markets
    w.down.clear()
    w.now += 120
    assert len(w.o.candles("XAGUSD", "1h", 300)["candles"]) == 300
