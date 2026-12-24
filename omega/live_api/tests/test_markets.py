"""/market/...: pretend sources and a pretend clock, no network. Needs only the standard library, pytest and Starlette."""
import datetime as dt
import json
import urllib.parse

import pytest

from omega_live.markets import (MARKETS, Markets, Silent, session, std_fetch, us_early_close, us_holidays)


def utc(*a):
    return dt.datetime(*a, tzinfo=dt.timezone.utc).timestamp()


WED = utc(2026, 12, 23, 16, 0)          # 11 AM New York on an ordinary Wednesday
SAT = utc(2026, 12, 19, 16, 0)
HL = {"xyz:EUR": 1.0679, "xyz:GBP": 1.2746, "xyz:JPY": 161.8, "xyz:GOLD": 3576.5, "xyz:SILVER": 41.0, "xyz:SP500": 7300,
      "xyz:XYZ100": 26000, "xyz:AAPL": 342.0, "xyz:MSFT": 500, "xyz:NVDA": 150, "xyz:AMZN": 200, "xyz:GOOGL": 300, "xyz:META": 700,
      "xyz:TSLA": 400}
ECB = """<Cube><Cube time='2026-12-22'>""" + "".join(f"<Cube currency='{c}' rate='{r}'/>" for c, r in dict(
    USD=1.0678, JPY=172.73, GBP=.8367, CHF=.9249, AUD=1.6437, CAD=1.5356, SEK=11, NOK=12, DKK=7.46, PLN=4.2).items()) + "</Cube></Cube>"


class World:
    """Pretend sources. `down[src]` is a status to answer, or an exception to raise."""

    def __init__(self, now=WED, key=""):
        self.now, self.down, self.calls, self.lag = now, {}, [], {}
        self.wide = self.frozen = False
        self.m = Markets(self.fetch, key=key, clock=lambda: self.now)

    def fetch(self, method, url, body=None, headers=None, timeout=8):
        u = urllib.parse.urlparse(url)
        q = dict(urllib.parse.parse_qsl(u.query))
        src = {"api.hyperliquid.xyz": "hyperliquid", "api.bybit.com": "bybit", "api.twelvedata.com": "twelvedata",
               "www.ecb.europa.eu": "ecb"}[u.hostname]
        self.calls.append((src, u.path, body or q, headers))
        d = self.down.get(src)
        if isinstance(d, Exception):
            raise d
        if isinstance(d, tuple):
            return d
        if d:
            return d, "<html>no</html>"
        t = self.now - self.lag.get(src, 0)
        wob = 0 if self.frozen else (int(self.now) % 97) * 1e-6
        if src == "hyperliquid" and body["type"] == "l2Book":
            p = HL.get(body["coin"])
            if p is None:
                return 200, "null"
            p *= 1 + wob
            g = .05 if self.wide else .00005
            return 200, json.dumps(dict(coin=body["coin"], time=int(t * 1000), levels=[[dict(px=str(p * (1 - g)), sz="1", n=1)], [dict(px=str(p * (1 + g)), sz="1", n=1)]]))
        if src == "hyperliquid":
            r = body["req"]
            step = {"1m": 60, "1h": 3600, "1d": 86400}[r["interval"]] * 1000
            a = [dict(t=k, T=k + step - 1, o="1", h="2", l="0.5", c="1.5", v="3", n=1) for k in range(r["startTime"], r["endTime"] + 1, step)]
            return 200, json.dumps([x for i, x in enumerate(a) if i != 5] + [dict(t=1, o="9", h="1", l="1", c="1", v="1")])
        if src == "bybit" and u.path.endswith("tickers"):
            if q["symbol"] == "XAGUSDT":
                return 200, json.dumps(dict(retCode=10001, retMsg="symbol invalid", result={}, time=0))
            return 200, json.dumps(dict(retCode=0, time=int(t * 1000), result=dict(list=[dict(symbol=q["symbol"], bid1Price="10.0", ask1Price="10.01")])))
        if src == "bybit":
            k = int(self.now // 60 * 60000)
            return 200, json.dumps(dict(retCode=0, result=dict(symbol=q["symbol"], list=[[str(k), "1", "2", ".5", "1.5", "3", "4"], [str(k - 60000), "1", "2", ".5", "1.4", "3", "4"]])))
        if src == "twelvedata" and u.path == "/quote":
            return 200, json.dumps(dict(symbol=q["symbol"], close="342.43", last_quote_at=int(t // 60 * 60), is_market_open=session("stock" if "/" not in q["symbol"] else "forex", self.now)[0]))
        if src == "twelvedata":
            k = dt.datetime.fromtimestamp(self.now // 60 * 60, dt.timezone.utc)
            return 200, json.dumps(dict(status="ok", values=[dict(datetime=(k - dt.timedelta(minutes=i)).strftime("%Y-%m-%d %H:%M:%S"), open="1", high="2", low="0.5", close="1.5") for i in range(3)]))
        return 200, ECB

    def price(self, s, code=200, **q):
        c, a = self.m.handle("price", dict(symbol=s, **q))
        assert c == code, a
        return a

    def count(self, src):
        return sum(c[0] == src for c in self.calls)


# ---- the calendar against the exchange's own published dates --------------------------------------------------------
def test_holidays_match_the_exchange_list():
    official = """2026-01-01 2026-01-19 2026-02-16 2026-04-03 2026-05-25 2026-06-19 2026-07-03 2026-09-07 2026-11-26 2026-12-25
    2027-01-01 2027-01-18 2027-02-15 2027-03-26 2027-05-31 2027-06-18 2027-07-05 2027-09-06 2027-11-25 2027-12-24
    2028-01-17 2028-02-21 2028-04-14 2028-05-29 2028-06-19 2028-07-04 2028-09-04 2028-11-23 2028-12-25""".split()
    assert sorted(str(d) for y in (2026, 2027, 2028) for d in us_holidays(y)) == official
    days = [dt.date(2026, 1, 1) + dt.timedelta(i) for i in range(1096)]
    assert [str(d) for d in days if us_early_close(d)] == ["2026-11-27", "2026-12-24", "2027-11-26", "2028-07-03", "2028-11-24"]


@pytest.mark.parametrize("kind,when,is_open", [
    ("stock", utc(2026, 12, 24, 14, 29), False), ("stock", utc(2026, 12, 24, 14, 30), True),
    ("stock", utc(2026, 12, 24, 17, 59), True), ("stock", utc(2026, 12, 24, 18, 0), False),      # 1 PM New York close
    ("stock", utc(2026, 12, 25, 16, 0), False), ("stock", utc(2026, 7, 6, 19, 59), True), ("stock", utc(2026, 7, 6, 20, 0), False),
    ("forex", utc(2026, 12, 18, 21, 59), True), ("forex", utc(2026, 12, 18, 22, 0), False),      # Friday 5 PM
    ("forex", utc(2026, 12, 20, 21, 59), False), ("forex", utc(2026, 12, 20, 22, 0), True),      # Sunday 5 PM
    ("forex", utc(2026, 7, 5, 21, 0), True), ("forex", utc(2026, 12, 24, 21, 59), True), ("forex", utc(2026, 12, 24, 22, 0), False),
    ("forex", utc(2026, 12, 31, 22, 0), False), ("forex", utc(2027, 1, 1, 15, 0), False),
    ("metal", utc(2026, 12, 23, 22, 30), False), ("metal", utc(2026, 12, 23, 23, 0), True),      # the daily hour
    ("metal", utc(2026, 12, 24, 18, 44), True), ("metal", utc(2026, 12, 24, 18, 45), False), ("index", utc(2026, 12, 24, 18, 15), False),
    ("metal", utc(2026, 12, 25, 16, 0), False), ("metal", utc(2026, 12, 27, 23, 0), True), ("index", utc(2026, 11, 26, 19, 0), False)])
def test_open_hours(kind, when, is_open):
    assert session(kind, when)[0] is is_open


# ---- prices ---------------------------------------------------------------------------------------------------------
def test_every_market_has_one_shape():
    w = World(key="K")
    shapes = set()
    for s in MARKETS:
        a = w.price(s)
        shapes.add(tuple(sorted(a)))
        assert a["symbol"] == s and a["price"] > 0 and a["state"] in ("live", "daily") and a["source"] and a["time"] <= WED * 1000
    assert len(shapes) == 1


def test_yen_is_live_with_no_key():
    a = World().price("usd/jpy")
    assert (a["source"], a["state"], a["fresh"], a["delayed"], a["backup"]) == ("hyperliquid", "live", True, False, False)
    assert a["bid"] < a["price"] < a["ask"] and abs(a["price"] - 161.8) < .1


def test_backup_takes_over_and_says_so():
    for broken in (TimeoutError(), 500, 451, 429, (200, "not json"), (200, "null"), (200, '{"levels":[[],[]],"time":1}')):
        w = World()
        w.down["hyperliquid"] = broken
        a = w.price("USDJPY")
        assert a["source"] == "bybit" and a["backup"] and a["fresh"] and any(t.startswith("hyperliquid:") for t in a["tried"])


def test_old_first_source_loses_to_a_current_backup():
    w = World()
    w.lag["hyperliquid"] = 600
    a = w.price("XAUUSD")
    assert a["source"] == "bybit" and a["fresh"] and "stale, 600 s old" in a["tried"][0]
    w = World()
    w.lag = dict(hyperliquid=600, bybit=900)
    a = w.price("XAUUSD")
    assert a["source"] == "hyperliquid" and a["state"] == "stale" and not a["fresh"] and a["delayed"] and a["age_s"] == 600


def test_all_silent_is_an_error_and_the_old_price_is_labelled():
    w = World()
    good = w.price("XAUUSD")["price"]
    w.down = dict(hyperliquid=TimeoutError(), bybit=503)
    w.now += 3600
    a = w.price("XAUUSD", 503)
    assert "price" not in a and a["last_known"]["price"] == good and a["last_known"]["age_s"] == 3600 and "old" in a["last_known"]["warning"]
    assert len(a["tried"]) == 2


def test_a_saved_price_ages():
    w = World(key="K")
    a = w.price("AUDUSD")
    assert a["state"] == "live" and a["source"] == "twelvedata"
    w.down["twelvedata"] = 500
    w.now += 50
    b = w.price("AUDUSD")
    assert b["time"] == a["time"] and b["age_s"] == a["age_s"] + 50 and b["saved_s"] == 50 and w.count("twelvedata") == 1
    w.now += 600
    assert w.price("AUDUSD")["state"] == "daily"             # not the ten-minute-old one


def test_no_key_gives_the_daily_rate_marked_daily():
    w = World()
    for s, want in dict(AUDUSD=1.0678 / 1.6437, USDCAD=1.5356 / 1.0678, USDCHF=.9249 / 1.0678).items():
        a = w.price(s)
        assert abs(a["price"] - want) < 1e-6 and a["state"] == "daily" and not a["fresh"] and a["delayed"] and a["time_utc"] == "2026-12-22T13:10:00Z"
    assert w.count("ecb") == 1
    assert "no key" in w.price("DIA", 503)["tried"][0]


def test_weekend_contract_is_not_called_the_market():
    a = World(SAT).price("USDJPY")
    assert a["state"] == "off_hours" and not a["fresh"] and a["hours"] == "weekend" and not a["market_open"]
    w = World(SAT, key="K")
    w.lag["twelvedata"] = 19 * 3600
    a = w.price("AAPL")
    assert a["state"] == "closed" and a["source"] == "twelvedata" and not a["fresh"]
    assert w.price("AAPL", source="hyperliquid")["state"] == "off_hours"


def test_exchange_says_closed_on_a_day_the_calendar_missed():
    w = World(key="K")
    real = w.fetch
    def shut(*a, **k):
        s, t = real(*a, **k)
        return s, t.replace("true", "false")
    w.m.fetch = shut
    assert w.price("AAPL")["state"] == "closed"


def test_a_price_that_stops_moving_is_not_live():
    w = World()
    w.frozen = True
    w.down["bybit"] = 500
    w.lag["twelvedata"] = 0
    states = []
    for _ in range(20):
        states.append(w.price("XAUUSD")["state"])
        w.now += 60
    assert states[0] == "live" and states[-1] == "stale" and "not moved" in w.price("XAUUSD")["note"]
    w = World()
    for _ in range(20):
        assert w.price("XAUUSD")["state"] == "live"
        w.now += 61


def test_two_percent_apart_is_refused():
    w = World()
    w.wide = True
    assert w.price("US500", 503)["tried"][0].startswith("hyperliquid: almost nobody")


# ---- allowances -----------------------------------------------------------------------------------------------------
def test_polling_all_day_stays_inside_the_free_allowance():
    w = World(utc(2026, 12, 22, 0, 0), key="K")
    for _ in range(24 * 60):
        for s in ("AUDUSD", "USDCAD", "USDCHF", "SPY", "AAPL"):
            w.m.handle("price", dict(symbol=s))
        w.now += 60
    assert 300 < w.count("twelvedata") <= 700
    late = w.price("AUDUSD")
    assert late["state"] in ("live", "stale", "daily")


def test_used_up_minute_and_day():
    w = World(key="K")
    w.down["twelvedata"] = (429, '{"code":429,"message":"You have run out of API credits for the current minute.","status":"error"}')
    assert w.price("AAPL")["source"] == "hyperliquid"
    n = w.count("twelvedata")
    w.price("MSFT")
    assert w.count("twelvedata") == n                          # not asked again in the same minute
    w.down.clear()
    w.now += 60
    assert w.price("MSFT")["source"] == "twelvedata"
    w.down["twelvedata"] = (200, '{"code":429,"message":"You have run out of API credits for the day.","status":"error"}')
    w.now += 7200
    a = w.price("DIA", 503)
    assert "midnight" in a["tried"][0] and w.m.health()["sources"]["twelvedata"]["left_today"] == 0
    n = w.count("twelvedata")
    w.now += 3600
    w.price("DIA", 503)
    assert w.count("twelvedata") == n
    w.down.clear()
    w.now = utc(2026, 12, 24, 0, 1)
    assert w.price("DIA")["source"] == "twelvedata"


def test_a_refusing_source_is_left_alone():
    w = World()
    w.down["bybit"] = w.down["hyperliquid"] = 403
    for _ in range(10):
        w.price("XAUUSD", 503)
        w.now += 5
    assert w.count("hyperliquid") == 1 and w.count("bybit") == 1


def test_saved_answers_are_shared():
    w = World()
    for _ in range(50):
        w.price("XAUUSD")
    assert len(w.calls) == 1


# ---- the key --------------------------------------------------------------------------------------------------------
def test_the_key_never_comes_back_or_goes_elsewhere():
    w = World(key="SECRETKEY")
    out = [w.m.handle("price", dict(symbol=",".join(MARKETS))), w.m.handle("health", {}), w.m.handle("list", {})]
    w.down["twelvedata"] = RuntimeError("https://api.twelvedata.com/?apikey=SECRETKEY")
    w.now += 4000
    out += [w.m.handle("price", dict(symbol="DIA")), w.m.handle("candles", dict(symbol="DIA")), w.m.handle("health", {})]
    assert "SECRETKEY" not in json.dumps(out)
    for src, _, q, h in w.calls:
        assert "SECRETKEY" not in json.dumps(q) and (("SECRETKEY" in str(h)) == (src == "twelvedata"))


def test_refused_key():
    w = World(key="K")
    w.down["twelvedata"] = 401
    a = w.price("AAPL")
    assert a["source"] == "hyperliquid" and "key was refused" in a["tried"][0]


# ---- candles --------------------------------------------------------------------------------------------------------
def test_minute_candles():
    w = World(WED + 30)
    c, a = w.m.handle("candles", dict(symbol="USDJPY", tf="1m", limit="10"))
    k = a["candles"]
    assert c == 200 and len(k) == 10 and a["state"] == "live" and k[-1]["t"] == WED * 1000 and not k[-1]["closed"] and k[-2]["closed"]
    assert all(set(x) >= {"t", "o", "h", "l", "c", "v", "closed"} for x in k) and all(x["t"] > 1 for x in k)
    assert w.m.handle("candles", dict(symbol="USDJPY", tf="1m", limit="200"))[1]["gaps"] == 1 and len(w.calls) == 1


def test_a_candle_that_closed_after_it_was_saved_is_not_called_complete():
    w = World(WED + 57)
    w.m.handle("candles", dict(symbol="USDJPY", tf="1m"))
    w.now = WED + 63
    a = w.m.handle("candles", dict(symbol="USDJPY", tf="1m"))[1]
    assert len(w.calls) == 1 and a["candles"][-1]["cut_short"] and not a["candles"][-1]["closed"]


def test_candle_backup_and_key_source():
    w = World(WED + 30)
    w.down["hyperliquid"] = 500
    a = w.m.handle("candles", dict(symbol="USDJPY", tf="1m"))[1]
    assert a["source"] == "bybit" and a["backup"] and [x["t"] for x in a["candles"]] == [WED * 1000 - 60000, WED * 1000]
    w = World(WED + 30, key="K")
    a = w.m.handle("candles", dict(symbol="SPY", tf="1m"))[1]
    assert a["source"] == "twelvedata" and a["candles"][-1]["t"] == WED * 1000 and a["candles"][-1]["v"] is None and w.calls[0][2]["timezone"] == "UTC"
    assert World().m.handle("candles", dict(symbol="AUDUSD", tf="1m"))[0] == 503          # no daily rate dressed up as candles


# ---- the check after a start ------------------------------------------------------------------------------------------
def test_start_check_drops_a_backup_that_follows_something_else():
    w, lines = World(key="K"), []
    assert w.m.check(lines.append) > 0                       # the pretend Bybit answers 10 for everything
    assert any("USDJPY hyperliquid 161.8" in x for x in lines) and any("XAGUSD bybit NO" in x for x in lines) and lines[-1].startswith("market check done")
    assert w.count("twelvedata") == 2 and "K" not in w.m.wrong
    w.down["hyperliquid"] = 500
    w.now += 60
    a = w.price("XAUUSD", 503)
    assert any("over 3% away" in t for t in a["tried"])


# ---- bad questions --------------------------------------------------------------------------------------------------
@pytest.mark.parametrize("what,q,code,words", [
    ("price", dict(symbol="PEPE"), 400, "unknown market"), ("price", {}, 400, "give 1 to 25"), ("price", dict(symbol="US30"), 400, "DIA"),
    ("price", dict(symbol=",".join(["SPY"] * 26)), 400, "give 1 to 25"), ("price", dict(symbol="US500", source="bybit"), 400, "does not have"),
    ("price", dict(symbol="US500", source="yahoo"), 400, "source must be"), ("candles", dict(symbol="SPY", tf="2m"), 400, "tf must"),
    ("candles", dict(symbol="SPY", limit="x"), 400, "number"), ("candles", dict(symbol="SPY", limit="9999"), 400, "1 to 5000"), ("buy", {}, 404, "ask for")])
def test_bad_questions(what, q, code, words):
    c, a = World().m.handle(what, q)
    assert c == code and words in a["error"]


def test_many_at_once_keeps_the_good_ones():
    w = World()
    a = w.price("GOLD,DIA,USDJPY")
    assert [x["symbol"] for x in a["prices"]] == ["XAUUSD", "USDJPY"] and a["missing"][0]["symbol"] == "DIA"


# ---- over real HTTP, behind the token -------------------------------------------------------------------------------
def test_over_http_behind_the_token():
    import socket, threading, time as clock
    uvicorn = pytest.importorskip("uvicorn")
    from starlette.applications import Starlette
    from starlette.exceptions import HTTPException
    from omega_live.markets import mount
    app = Starlette()

    def auth(request):
        if request.headers.get("authorization") != "Bearer T":
            raise HTTPException(401, "missing or wrong token")
    w = World()
    mount(app, auth, markets=w.m)
    s = socket.socket()
    s.bind(("127.0.0.1", 0))
    srv = uvicorn.Server(uvicorn.Config(app, log_level="error"))
    threading.Thread(target=srv.run, kwargs=dict(sockets=[s]), daemon=True).start()
    base = f"http://127.0.0.1:{s.getsockname()[1]}/market/"
    for _ in range(100):
        if srv.started:
            break
        clock.sleep(.05)
    for path in ("price?symbol=USDJPY", "candles?symbol=USDJPY", "list", "health"):
        assert std_fetch("GET", base + path)[0] == 401
    assert not w.calls                                        # nothing is asked for a stranger
    code, text = std_fetch("GET", base + "price?symbol=USD/JPY", headers={"Authorization": "Bearer T"})
    assert code == 200 and json.loads(text)["fresh"]
    out = []
    ts = [threading.Thread(target=lambda: out.append(std_fetch("GET", base + "candles?symbol=EURUSD&tf=1m", headers={"Authorization": "Bearer T"})[0])) for _ in range(20)]
    [t.start() for t in ts], [t.join() for t in ts]
    assert out == [200] * 20 and len(w.calls) == 2            # twenty people, one question to the source
    srv.should_exit = True
