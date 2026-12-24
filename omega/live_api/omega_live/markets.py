"""Forex, metals, US index and US stock prices for OMEGA: one address per question, one shape for every market.

    /market/list                                  the markets, and what each source's price really is
    /market/price?symbol=USDJPY,XAUUSD            latest price (up to 25 markets)
    /market/candles?symbol=USDJPY&tf=1m&limit=200 candles: 1m 5m 15m 1h 4h 1d
    /market/health                                sources, allowance left, what is open (no prices)

Price data only: no trade calls. Every answer names its source, the time of the price and a `state`:
    live       the market is open and the price is current
    closed     the market is shut: this is its last price
    off_hours  the market is shut: this is a contract that keeps trading, not the market's own price
    stale      the market should be open but the price is old or has stopped moving
    daily      a once-a-day reference rate
`fresh` is true for `live` only. When nothing answers the reply is an error; an old price is only ever shown inside
that error, under `last_known`, with its age.

Sources (terms read 24 Dec 2026, see the notes): Hyperliquid's xyz contracts and Bybit contracts (no key), Twelve Data
(free key, the owner's own use only: 8 questions a minute, 800 a day), European Central Bank (once a day, no key).
Yahoo, Swissquote and Binance are not used here because of their terms.

Only the standard library is needed. `python -m omega_live.markets` checks every market once from this computer.
"""
from __future__ import annotations

import datetime as dt
import json
import os
import re
import sys
import threading
import time
import urllib.error
import urllib.parse
import urllib.request
from zoneinfo import ZoneInfo

NY = ZoneInfo("America/New_York")
UTC = dt.timezone.utc
TF_S = {"1m": 60, "5m": 300, "15m": 900, "1h": 3600, "4h": 14400, "1d": 86400}
MAX_SYMBOLS = 25


def _m(name, kind, hl=None, by=None, td=None, ecb=None):
    return dict(name=name, kind=kind, hyperliquid=hl, bybit=by, twelvedata=td, ecb=ecb)


MARKETS = {
    "EURUSD": _m("Euro / US dollar", "forex", "xyz:EUR", "EURUSDUSDT", "EUR/USD", ("EUR", "USD")),
    "GBPUSD": _m("British pound / US dollar", "forex", "xyz:GBP", "GBPUSDUSDT", "GBP/USD", ("GBP", "USD")),
    "USDJPY": _m("US dollar / Japanese yen", "forex", "xyz:JPY", "USDJPYUSDT", "USD/JPY", ("USD", "JPY")),
    "AUDUSD": _m("Australian dollar / US dollar", "forex", None, None, "AUD/USD", ("AUD", "USD")),
    "USDCAD": _m("US dollar / Canadian dollar", "forex", None, None, "USD/CAD", ("USD", "CAD")),
    "USDCHF": _m("US dollar / Swiss franc", "forex", None, None, "USD/CHF", ("USD", "CHF")),
    "XAUUSD": _m("Gold", "metal", "xyz:GOLD", "XAUUSDT"),
    "XAGUSD": _m("Silver", "metal", "xyz:SILVER", "XAGUSDT"),
    "US500": _m("S&P 500", "index", "xyz:SP500"),
    "US100": _m("Nasdaq 100", "index", "xyz:XYZ100"),
    "SPY": _m("S&P 500 fund", "stock", None, "SPYUSDT", "SPY"),
    "QQQ": _m("Nasdaq 100 fund", "stock", None, "QQQUSDT", "QQQ"),
    "DIA": _m("Dow 30 fund", "stock", None, None, "DIA"),
    "AAPL": _m("Apple", "stock", "xyz:AAPL", "AAPLUSDT", "AAPL"),
    "MSFT": _m("Microsoft", "stock", "xyz:MSFT", "MSFTUSDT", "MSFT"),
    "NVDA": _m("Nvidia", "stock", "xyz:NVDA", "NVDAUSDT", "NVDA"),
    "AMZN": _m("Amazon", "stock", "xyz:AMZN", "AMZNUSDT", "AMZN"),
    "GOOGL": _m("Alphabet (Google)", "stock", "xyz:GOOGL", "GOOGLUSDT", "GOOGL"),
    "META": _m("Meta", "stock", "xyz:META", None, "META"),   # no confirmed Bybit name, so none is guessed
    "TSLA": _m("Tesla", "stock", "xyz:TSLA", "TSLAUSDT", "TSLA"),
}
ALIASES = {"GOLD": "XAUUSD", "XAU": "XAUUSD", "SILVER": "XAGUSD", "XAG": "XAGUSD", "SPX": "US500", "SP500": "US500",
           "SPX500": "US500", "NDX": "US100", "NAS100": "US100", "USTEC": "US100"}
NOT_FREE = {k: "the Dow index itself has no free source here; ask for DIA, the fund that follows it"
            for k in ("US30", "DJI", "DOW", "DJ30")}
WHAT = {
    "hyperliquid": "the price of a contract that follows this market and trades day and night; close to the real price, not the same",
    "bybit": "the price of a contract that follows this market and trades day and night; close to the real price, not the same",
    "twelvedata": "Twelve Data's price for the market itself, to the minute",
    "ecb": "the European Central Bank's reference rate, set once each working day; pairs without the euro are worked out from two euro rates",
}
ORDER = {"forex": ["hyperliquid", "bybit", "twelvedata", "ecb"], "metal": ["hyperliquid", "bybit"],
         "index": ["hyperliquid"], "stock": ["twelvedata", "hyperliquid", "bybit"]}
CONTRACT = {"hyperliquid", "bybit"}
MAX_AGE = {"hyperliquid": 60, "bybit": 60, "twelvedata": 240}       # seconds before an open market's price is "stale"
DAY = re.compile(r"\b(day|daily)\b", re.I)                          # Twelve Data says which allowance ran out
FROZEN_S, FROZEN_LOOKS = 900, 5                                     # same bid and ask this long, seen this often = stopped


class Bad(ValueError):
    """The question itself is wrong."""


class Silent(Exception):
    """A source gave no usable answer."""


# ------------------------------------------------------------------ when each market is open
def easter(y: int) -> dt.date:
    a, b, c = y % 19, y // 100, y % 100
    d = (19 * a + b - b // 4 - ((b - (b + 8) // 25 + 1) // 3) + 15) % 30
    e = (32 + 2 * (b % 4) + 2 * (c // 4) - d - c % 4) % 7
    f = d + e - 7 * ((a + 11 * d + 22 * e) // 451) + 114
    return dt.date(y, f // 31, f % 31 + 1)


def _nth(y, m, weekday, n):
    first = dt.date(y, m, 1)
    return first + dt.timedelta((weekday - first.weekday()) % 7 + 7 * (n - 1))


def us_holidays(y: int) -> dict[dt.date, str]:
    """New York Stock Exchange full-day holidays, by the exchange's own rules."""
    def seen(d):
        return d + dt.timedelta({5: -1, 6: 1}.get(d.weekday(), 0))
    memorial = dt.date(y, 5, 31)
    memorial -= dt.timedelta(memorial.weekday())
    h = {_nth(y, 1, 0, 3): "Martin Luther King Day", _nth(y, 2, 0, 3): "Washington's Birthday",
         easter(y) - dt.timedelta(2): "Good Friday", memorial: "Memorial Day", seen(dt.date(y, 6, 19)): "Juneteenth",
         seen(dt.date(y, 7, 4)): "Independence Day", _nth(y, 9, 0, 1): "Labor Day",
         _nth(y, 11, 3, 4): "Thanksgiving", seen(dt.date(y, 12, 25)): "Christmas"}
    ny = dt.date(y, 1, 1)
    if ny.weekday() != 5:            # a Saturday New Year's Day is not made up on the Friday
        h[seen(ny)] = "New Year's Day"
    return h


def us_early_close(d: dt.date) -> bool:
    """1 PM New York close: the day after Thanksgiving, and Dec 24 / July 3 when they are ordinary trading days."""
    if d.weekday() > 4 or d in us_holidays(d.year):
        return False
    return d == _nth(d.year, 11, 3, 4) + dt.timedelta(1) or (d.month, d.day) == (12, 24) or \
        ((d.month, d.day) == (7, 3) and d.weekday() < 4)


def session(kind: str, now: float) -> tuple[bool, str]:
    """(open?, why) for the real market, in New York time. Hours are the usual published ones."""
    t = dt.datetime.fromtimestamp(now, NY)
    d, hm, wd = t.date(), t.hour * 60 + t.minute, t.weekday()
    hol = us_holidays(d.year)
    if kind == "stock":
        if wd > 4:
            return False, "weekend"
        if d in hol:
            return False, hol[d]
        end = 780 if us_early_close(d) else 960
        if hm < 570:
            return False, "before the 9:30 AM New York open"
        if hm >= end:
            return False, "after the early 1 PM New York close" if end == 780 else "after the 4 PM New York close"
        return True, "early close at 1 PM New York" if end == 780 else "New York hours"
    if kind == "forex":
        if wd == 5 or (wd == 4 and hm >= 1020) or (wd == 6 and hm < 1020):
            return False, "weekend"
        for m, day, nm in ((12, 25, "Christmas"), (1, 1, "New Year's Day")):
            nxt = d + dt.timedelta(1)
            if (hm < 1020 and (d.month, d.day) == (m, day)) or (hm >= 1020 and (nxt.month, nxt.day) == (m, day)):
                return False, nm
        return True, "open day and night, Sunday 5 PM to Friday 5 PM New York"
    # metals and index futures: Sunday 6 PM to Friday 5 PM, with an hour's break at 5 PM
    if wd == 5 or (wd == 4 and hm >= 1020) or (wd == 6 and hm < 1080):
        return False, "weekend"
    full = {"Christmas", "New Year's Day", "Good Friday"}
    if hol.get(d) in full and hm < 1080:
        return False, hol[d]
    nx = d + dt.timedelta(1)
    eve = us_holidays(nx.year).get(nx)
    if eve in full and hm >= (1080 if (d.month, d.day) != (12, 24) else 825 if kind == "metal" else 795):
        return False, eve
    if 1020 <= hm < 1080:
        return False, "daily break, 5 to 6 PM New York"
    if d in hol and hol[d] not in full and 780 <= hm < 1080:
        return False, hol[d] + " early stop"
    return True, "open, Sunday 6 PM to Friday 5 PM New York"


# ------------------------------------------------------------------ asking the sources
def std_fetch(method: str, url: str, body=None, headers=None, timeout: float = 8.0):
    """(status, text). Redirects are refused, so a key can't be carried to another site."""
    class Stay(urllib.request.HTTPRedirectHandler):
        def redirect_request(self, *a, **k):
            return None
    req = urllib.request.Request(url, method=method, data=json.dumps(body).encode() if body is not None else None,
                                 headers={"User-Agent": "omega-live/1.0", "Accept": "*/*",
                                          **({"Content-Type": "application/json"} if body is not None else {}), **(headers or {})})
    try:
        with urllib.request.build_opener(Stay).open(req, timeout=timeout) as r:
            return r.status, r.read(5_000_000).decode("utf-8", "replace")
    except urllib.error.HTTPError as e:
        return e.code, e.read(20_000).decode("utf-8", "replace")


def httpx_fetch(client):
    """The same, through the Live API's shared httpx client."""
    def f(method, url, body=None, headers=None, timeout=8.0):
        r = client.request(method, url, json=body, headers=headers, timeout=timeout, follow_redirects=False)
        return r.status_code, r.text
    return f


class Allowance:
    """How many questions a source may still be asked. The day turns at midnight UTC, as Twelve Data's does."""

    def __init__(self, per_min: int, per_day: int | None, clock):
        self.per_min, self.per_day, self.clock = per_min, per_day, clock
        self.recent: list[tuple[float, int]] = []
        self.day, self.used, self.blocked, self.why = -1, 0, 0.0, ""
        self.lock = threading.Lock()

    def _roll(self):
        now = self.clock()
        if int(now // 86400) != self.day:
            self.day, self.used = int(now // 86400), 0
        self.recent = [x for x in self.recent if now - x[0] < 60]
        return now

    def take(self, cost: int = 1):
        with self.lock:
            now = self._roll()
            if now < self.blocked:
                raise Silent(self.why)
            if self.per_day is not None and self.used + cost > self.per_day:
                raise Silent("today's free allowance is used up; it returns at midnight UTC")
            if sum(c for _, c in self.recent) + cost > self.per_min:
                raise Silent("this minute's free allowance is used up")
            self.recent.append((now, cost))
            self.used += cost

    def block(self, until: float, why: str):
        self.blocked, self.why = until, why

    def left(self):
        with self.lock:
            now = self._roll()
            if self.per_day is None:
                return None
            return 0 if now < self.blocked and "midnight" in self.why else max(0, self.per_day - self.used)


class Markets:
    HL = "https://api.hyperliquid.xyz/info"
    BY = "https://api.bybit.com/v5/market"
    TD = "https://api.twelvedata.com"
    ECB = "https://www.ecb.europa.eu/stats/eurofxref/eurofxref-daily.xml"

    def __init__(self, fetch=std_fetch, key: str | None = None, clock=time.time):
        self.fetch, self.clock = fetch, clock
        self.key = (os.environ.get("TWELVEDATA_API_KEY", "") if key is None else key).strip()
        # Below the published limits, because OMEGA may use the same Twelve Data key and the same address elsewhere.
        self.allow = {"hyperliquid": Allowance(400, None, clock), "bybit": Allowance(120, None, clock),
                      "ecb": Allowance(4, None, clock),
                      "twelvedata": Allowance(7, max(1, min(800, int(os.environ.get("MARKET_TD_DAY", "700")))), clock)}
        self.src = {s: dict(last_ok=None, last_error=None, error_at=None, until=0.0) for s in self.allow}
        self.saved: dict = {}
        self.known: dict[str, dict] = {}       # last good price per market, shown only inside an error
        self.still: dict = {}
        self.locks: dict = {}
        self.guard = threading.Lock()
        self.asked: dict = {}
        self.wrong: dict = {}                  # (source, market) whose price turned out to be something else

    # one request, with the source's allowance and pauses ---------------------------------
    def _ask(self, src: str, method: str, url: str, body=None, headers=None, cost=1) -> str:
        s, now = self.src[src], self.clock()
        if s["until"] > now:
            raise Silent(f"paused for {round(s['until'] - now)} s after: {s['last_error']}")
        self.allow[src].take(cost)

        def fail(msg, pause):
            s.update(last_error=msg, error_at=int(now * 1000), until=now + pause)
            raise Silent(msg)
        try:
            status, text = self.fetch(method, url, body, headers)
        except Exception as e:                      # never the message: a library could put the address in it
            fail(f"no connection ({type(e).__name__})", 20)
        if status == 429:
            if src == "twelvedata":
                day = bool(DAY.search(text))
                why = "today's free allowance is used up; it returns at midnight UTC" if day else "this minute's free allowance is used up"
                self.allow[src].block((now // 86400 + 1) * 86400 if day else (now // 60 + 1) * 60, why)
                raise Silent(why)
            fail("asked too often", 60)
        if status in (400, 404):                    # this one market, not the source
            raise Silent(f"does not know this market (HTTP {status})")
        if status in (401, 403, 418, 451):
            fail("the key was refused" if src == "twelvedata" else f"refused this server (HTTP {status})", 900)
        if status != 200:
            fail(f"HTTP {status}", 60)
        return text

    def _json(self, src, *a, **k):
        text = self._ask(src, *a, **k)
        try:
            return json.loads(text)
        except ValueError:
            raise Silent("answer was not readable") from None

    def _good(self, src):
        self.src[src].update(last_ok=int(self.clock() * 1000), last_error=None, error_at=None)

    # latest price per source: (price, bid, ask, time in seconds, extra) ------------------
    def _price(self, src: str, m: dict) -> dict:
        name = m[src]
        if src == "hyperliquid":
            d = self._json(src, "POST", self.HL, {"type": "l2Book", "coin": name}, cost=2)
            try:
                bid, ask, t = float(d["levels"][0][0]["px"]), float(d["levels"][1][0]["px"]), float(d["time"]) / 1000
            except (KeyError, IndexError, TypeError, ValueError):
                raise Silent("no order book for this market") from None
        elif src == "bybit":
            d = self._json(src, "GET", f"{self.BY}/tickers?" + urllib.parse.urlencode(dict(category="linear", symbol=name)))
            try:
                if d["retCode"] != 0:
                    raise Silent("asked too often" if d["retCode"] == 10006 else "does not know this market")
                x = d["result"]["list"][0]
                if x["symbol"] != name:
                    raise Silent("answered for another market")
                bid, ask, t = float(x["bid1Price"]), float(x["ask1Price"]), float(d["time"]) / 1000
            except (KeyError, IndexError, TypeError, ValueError):
                raise Silent("no price for this market") from None
        elif src == "twelvedata":
            d = self._json(src, "GET", f"{self.TD}/quote?" + urllib.parse.urlencode(dict(symbol=name)), headers=self._auth())
            self._td_error(d)
            try:
                if d["symbol"] != name:
                    raise Silent("answered for another market")
                p, t = float(d["close"]), float(d["last_quote_at"])
            except (KeyError, TypeError, ValueError):
                raise Silent("no price for this market") from None
            if not (0 < p < 1e7) or t <= 0:
                raise Silent("no usable price")
            self._good(src)
            return dict(price=p, bid=None, ask=None, t=t, open=d.get("is_market_open"))
        else:
            rates, t = self._ecb()
            a, b = m["ecb"]
            if a not in rates or b not in rates:
                raise Silent("no rate for this pair")
            return dict(price=round(rates[b] / rates[a], 6), bid=None, ask=None, t=t, open=None)
        if not (0 < bid <= ask < 1e7) or t <= 0:
            raise Silent("no usable price")
        mid = (bid + ask) / 2
        if (ask - bid) / mid > 0.02:
            raise Silent("almost nobody is trading it now (buy and sell prices are over 2% apart)")
        self._good(src)
        return dict(price=float(f"{mid:.8g}"), bid=bid, ask=ask, t=t, open=None)

    def _auth(self):
        return {"Authorization": f"apikey {self.key}"}

    def _td_error(self, d):
        if not isinstance(d, dict):
            raise Silent("answer was not readable")
        if d.get("status") == "error" or ("code" in d and "message" in d):
            code = d.get("code")
            if code == 429:
                now, day = self.clock(), bool(DAY.search(str(d.get("message", ""))))
                why = "today's free allowance is used up; it returns at midnight UTC" if day else "this minute's free allowance is used up"
                self.allow["twelvedata"].block((now // 86400 + 1) * 86400 if day else (now // 60 + 1) * 60, why)
                raise Silent(why)
            if code in (401, 403):
                msg = "the key was refused" if code == 401 else "not in the free plan"
                if code == 401:
                    self.src["twelvedata"].update(last_error=msg, error_at=int(self.clock() * 1000), until=self.clock() + 900)
                raise Silent(msg)
            raise Silent("does not know this market")

    def _ecb(self):
        def ask():
            x = self._ask("ecb", "GET", self.ECB)
            day = re.search(r"""time=['"](\d{4}-\d\d-\d\d)['"]""", x)
            rates = {c: float(r) for c, r in re.findall(r"""currency=['"]([A-Z]{3})['"]\s+rate=['"]([\d.]+)['"]""", x)}
            if not day or len(rates) < 10 or min(rates.values()) <= 0:
                raise Silent("answer was not readable")
            self._good("ecb")
            at = dt.datetime.fromisoformat(day[1]).replace(hour=14, minute=10, tzinfo=ZoneInfo("Europe/Berlin"))
            return dict(rates, EUR=1.0), at.timestamp()
        return self._keep(("ecb",), 1800, ask)[0]

    # candles per source ------------------------------------------------------------------
    def _bars(self, src: str, m: dict, tf: str, limit: int) -> list[dict]:
        name, step, now = m[src], TF_S[tf], self.clock()
        if src == "hyperliquid":
            limit = min(limit, 5000)
            d = self._json(src, "POST", self.HL, {"type": "candleSnapshot", "req": {
                "coin": name, "interval": tf, "startTime": int((now // step - limit + 1) * step * 1000), "endTime": int(now * 1000)}},
                cost=20 + limit // 60)
            rows = [(x["t"], x["o"], x["h"], x["l"], x["c"], x["v"]) for x in d] if isinstance(d, list) else []
        elif src == "bybit":
            q = dict(category="linear", symbol=name, limit=min(limit, 1000),
                     interval={"1m": "1", "5m": "5", "15m": "15", "1h": "60", "4h": "240", "1d": "D"}[tf])
            d = self._json(src, "GET", f"{self.BY}/kline?" + urllib.parse.urlencode(q))
            if not isinstance(d, dict) or d.get("retCode") != 0 or (d.get("result") or {}).get("symbol") != name:
                raise Silent("does not know this market")
            rows = [x[:6] for x in d["result"].get("list") or []]
        elif src == "twelvedata":
            q = dict(symbol=name, outputsize=min(limit, 5000), timezone="UTC",
                     interval={"1m": "1min", "5m": "5min", "15m": "15min", "1h": "1h", "4h": "4h", "1d": "1day"}[tf])
            d = self._json(src, "GET", f"{self.TD}/time_series?" + urllib.parse.urlencode(q), headers=self._auth())
            self._td_error(d)
            rows = [(dt.datetime.fromisoformat(x["datetime"]).replace(tzinfo=UTC).timestamp() * 1000,
                     x["open"], x["high"], x["low"], x["close"], x.get("volume")) for x in d.get("values") or []]
        else:
            raise Silent("has no candles")
        out = {}
        try:
            for t, o, h, l, c, v in rows:
                t, o, h, l, c = int(t), float(o), float(h), float(l), float(c)
                if not (0 < l <= min(o, c) and max(o, c) <= h < 1e7) or t > now * 1000:
                    continue                          # a broken candle is left out, never repaired
                out[t] = dict(t=t, o=o, h=h, l=l, c=c, v=None if v is None else float(v), closed=t + step * 1000 <= now * 1000)
        except (TypeError, ValueError):
            raise Silent("answer was not readable") from None
        if not out:
            raise Silent("no candles for this market")
        self._good(src)
        return [out[k] for k in sorted(out)][-limit:]

    # saved answers -----------------------------------------------------------------------
    def _keep(self, key, ttl, fn):
        """(value, when it was fetched). One caller asks; the others wait for the same answer."""
        with self.guard:
            lock = self.locks.setdefault(key, threading.Lock())
        with lock:
            hit = self.saved.get(key)
            if hit and self.clock() - hit[1] < ttl:
                return hit
            val = (fn(), self.clock())
            with self.guard:
                self.saved[key] = val
                if len(self.saved) > 400:            # old candle questions; locks stay, they are tiny and bounded by MARKETS
                    for k in sorted(self.saved, key=lambda k: self.saved[k][1])[:100]:
                        del self.saved[k]
            return val

    def _ttl(self, src, key, floor, kind):
        """Twelve Data's day has to last: the fewer questions are left, the longer an answer is kept. The rest of the
        time the age rules in _head decide whether a kept price still counts as current."""
        if src != "twelvedata":
            return floor
        now = self.clock()
        if not session(kind, now)[0]:
            return 1800                                # a shut market's last price does not change
        with self.guard:
            self.asked[key] = now
            self.asked = {k: t for k, t in self.asked.items() if now - t < 900}
            n = len(self.asked)
        a = self.allow[src]
        left = max(1, a.left() or 0)
        return min(3600, max(floor, n * 60 / a.per_min, ((now // 86400 + 1) * 86400 - now) * n / left))

    def _sources(self, m, want):
        if want and want not in self.allow:
            raise Bad(f"source must be one of {', '.join(self.allow)}")
        out, tried = [], []
        for s in [want] if want else ORDER[m["kind"]]:
            if not m[s]:
                if want:
                    raise Bad(f"{want} does not have this market")
            elif (s, m["name"]) in self.wrong:
                tried.append(f"{s}: {self.wrong[(s, m['name'])]}")
            elif s == "twelvedata" and not self.key:
                tried.append("twelvedata: no key set")
            else:
                out.append(s)
        return out, tried

    @staticmethod
    def symbol(s: str) -> str:
        k = re.sub(r"[^A-Z0-9]", "", (s or "").upper())
        k = ALIASES.get(k, k)
        if k in NOT_FREE:
            raise Bad(NOT_FREE[k])
        if k not in MARKETS:
            raise Bad(f"unknown market; the list is {', '.join(MARKETS)}")
        return k

    def _head(self, sym, src, t, note=None, open_hint=None, step=0):
        """What every answer starts with. Worked out when it is served, so a saved price ages honestly."""
        m, now = MARKETS[sym], self.clock()
        is_open, why = session(m["kind"], now)
        if open_hint is False and is_open:
            is_open, why = False, "Twelve Data says the exchange is closed"
        age = max(0.0, now - t)
        if src == "ecb":
            state = "daily"
        elif not is_open:
            state = "off_hours" if src in CONTRACT else "closed"
        else:
            state = "live" if age <= MAX_AGE[src] + step and t <= now + 60 else "stale"
        return dict(symbol=sym, name=m["name"], kind=m["kind"], state=state, fresh=state == "live",
                    delayed=state in ("stale", "daily"), source=src, what=WHAT[src],
                    market_open=is_open, hours=why, time=int(t * 1000),
                    time_utc=dt.datetime.fromtimestamp(t, UTC).strftime("%Y-%m-%dT%H:%M:%SZ"), age_s=round(age), note=note)

    def _moving(self, src, sym, bid, ask, is_open):
        now, k = self.clock(), (src, sym)
        was = self.still.get(k)
        if not is_open or was is None or was[0] != (bid, ask) or now - was[3] > 1800:
            self.still[k] = [(bid, ask), now, 1, now]
            return None
        was[2] += 1
        was[3] = now
        return f"the price has not moved for {round((now - was[1]) / 60)} minutes" \
            if now - was[1] >= FROZEN_S and was[2] >= FROZEN_LOOKS else None

    # the two questions -------------------------------------------------------------------
    def price(self, sym: str, want: str | None = None) -> dict:
        sym = self.symbol(sym)
        m = MARKETS[sym]
        srcs, tried = self._sources(m, want)
        best = None
        for s in srcs:
            key = ("p", s, sym)

            def ask(s=s):
                q = self._price(s, m)
                if q["bid"]:
                    q["note"] = self._moving(s, sym, q["bid"], q["ask"], session(m["kind"], self.clock())[0])
                return q
            try:
                q, got = self._keep(key, self._ttl(s, key, 60 if s == "twelvedata" else 2, m["kind"]), ask)
            except Silent as e:
                tried.append(f"{s}: {e}")
                continue
            a = self._head(sym, s, q["t"], q.get("note"), q["open"])
            if q.get("note") and a["state"] == "live":
                a.update(state="stale", fresh=False, delayed=True)
            a.update(price=q["price"], bid=q["bid"], ask=q["ask"], saved_s=round(self.clock() - got))
            if a["state"] in ("live", "closed", "off_hours"):
                best = a
                break
            tried.append(f"{s}: {a['state']}, {a['age_s']} s old")
            if best is None or a["time"] > best["time"]:
                best = a
        if best is None:
            raise self._none(sym, tried)
        best.update(backup=best["source"] != ORDER[m["kind"]][0] and not want, tried=tried)
        if best["state"] != "daily":
            self.known[sym] = {k: best[k] for k in ("price", "time", "time_utc", "source", "state")}
        return best

    def candles(self, sym: str, tf: str = "1h", limit: int = 200, want: str | None = None) -> dict:
        sym = self.symbol(sym)
        if tf not in TF_S:
            raise Bad(f"tf must be one of {', '.join(TF_S)}")
        m = MARKETS[sym]
        srcs, tried = self._sources(m, want)
        step, best = TF_S[tf], None
        size = next(n for n in (200, 1000, 5000) if limit <= n)      # few sizes, so answers are shared
        for s in srcs:
            if s == "ecb":
                continue
            key = ("k", s, sym, tf, size)
            try:
                rows, got = self._keep(key, self._ttl(s, key, 60 if s == "twelvedata" else min(60, step // 6), m["kind"]),
                                       lambda s=s: self._bars(s, m, tf, size))
            except Silent as e:
                tried.append(f"{s}: {e}")
                continue
            now = self.clock()
            rows = [dict(r, closed=r["closed"] or None) for r in rows][-limit:]
            for r in rows:                            # still forming when fetched, over since: its last seconds are missing
                if r["closed"] is None:
                    r["closed"] = False
                    if r["t"] + step * 1000 <= now * 1000:
                        r["cut_short"] = True
            a = self._head(sym, s, min(rows[-1]["t"] / 1000 + step, got), step=step)
            a.update(tf=tf, count=len(rows), gaps=sum(b["t"] - x["t"] > step * 1000 for x, b in zip(rows, rows[1:])),
                     saved_s=round(now - got), candles=rows)
            if a["state"] in ("live", "closed", "off_hours"):
                best = a
                break
            tried.append(f"{s}: {a['state']}")
            if best is None or a["time"] > best["time"]:
                best = a
        if best is None:
            raise self._none(sym, tried)
        best.update(backup=best["source"] != ORDER[m["kind"]][0] and not want, tried=tried)
        return best

    def _none(self, sym, tried):
        e = Silent("no source has a price now")
        k = self.known.get(sym)
        e.detail = dict(symbol=sym, error=str(e), tried=tried,
                        last_known=dict(k, age_s=round(self.clock() - k["time"] / 1000), warning="old price, not current") if k else None)
        return e

    def check(self, say=print) -> int:
        """Once after a start: asks every contract source for every market it should have and writes one line each to the
        server's own log, so names can be checked without the owner's token. A backup that is over 3% away from the first
        source is following something else and is not used until the next start. Twelve Data is asked twice only."""
        bad = 0
        for sym, m in MARKETS.items():
            seen = {}
            for s in ("hyperliquid", "bybit") + (("twelvedata",) if self.key and sym in ("AUDUSD", "SPY") else ()) + (("ecb",) if sym == "AUDUSD" else ()):
                if not m[s]:
                    continue
                try:
                    a = self.price(sym, s)
                    seen[s] = a["price"]
                    say(f"market check {sym} {s} {a['price']} {a['state']} {a['age_s']}s old")
                except (Silent, Bad) as e:
                    bad += 1
                    say(f"market check {sym} {s} NO: {'; '.join(getattr(e, 'detail', {}).get('tried', [str(e)]))}")
            ref = seen.get("hyperliquid") or seen.get("twelvedata")
            if ref and seen.get("bybit") and abs(seen["bybit"] / ref - 1) > 0.03:
                bad += 1
                self.wrong[("bybit", m["name"])] = "its price is over 3% away from the other source, so it is not used"
                say(f"market check {sym} bybit NOT USED: {seen['bybit']} against {ref}")
        say(f"market check done, {bad} problems")
        return bad

    # addresses ---------------------------------------------------------------------------
    def listing(self):
        return dict(markets=[dict(symbol=s, name=m["name"], kind=m["kind"], open=session(m["kind"], self.clock())[0],
                                  sources=[x for x in ORDER[m["kind"]] if m[x] and (x != "twelvedata" or self.key)],
                                  needs_key=not (m["hyperliquid"] or m["bybit"]) and not self.key) for s, m in MARKETS.items()],
                    sources=WHAT, candles=list(TF_S), not_free=NOT_FREE)

    def health(self):
        now = self.clock()
        out = {s: dict(set_up=s != "twelvedata" or bool(self.key), last_ok=v["last_ok"], last_error=v["last_error"],
                       paused_s=max(0, round(v["until"] - now)), left_today=self.allow[s].left()) for s, v in self.src.items()}
        return dict(ok=True, time=int(now * 1000), sources=out,
                    open={k: dict(zip(("open", "why"), session(k, now))) for k in ORDER})

    def handle(self, what: str, q: dict) -> tuple[int, dict]:
        """(HTTP status, answer) for /market/<what>. `q` is the query as plain text values."""
        try:
            if what == "list":
                return 200, self.listing()
            if what == "health":
                return 200, self.health()
            want = (q.get("source") or "").lower() or None
            if what == "price":
                names = [s for s in (q.get("symbol") or q.get("symbols") or "").split(",") if s.strip()]
                if not names or len(names) > MAX_SYMBOLS:
                    raise Bad(f"give 1 to {MAX_SYMBOLS} markets, like symbol=USDJPY,XAUUSD")
                if len(names) == 1:
                    return 200, self.price(names[0], want)
                rows, missing = [], []
                for s in names:
                    try:
                        rows.append(self.price(s, want))
                    except Silent as e:
                        missing.append(getattr(e, "detail", dict(symbol=s, error=str(e))))
                return (200 if rows else 503), dict(time=int(self.clock() * 1000), prices=rows, missing=missing)
            if what == "candles":
                try:
                    limit = int(q.get("limit") or 200)
                except ValueError:
                    raise Bad("limit must be a number") from None
                if not 1 <= limit <= 5000:
                    raise Bad("limit must be 1 to 5000")
                return 200, self.candles(q.get("symbol") or "", q.get("tf") or "1h", limit, want)
            return 404, dict(error="ask for list, price, candles or health")
        except Bad as e:
            return 400, dict(error=str(e))
        except Silent as e:
            return 503, getattr(e, "detail", dict(error=str(e)))


def mount(app, auth, client=None, markets: Markets | None = None, check: bool = False) -> Markets:
    """Adds /market/... to the Live API behind the same token as its other addresses."""
    from starlette.responses import JSONResponse
    mk = markets or Markets(httpx_fetch(client) if client is not None else std_fetch)

    def answer(request):                              # not async: Starlette runs it off the main loop
        auth(request)
        status, body = mk.handle(request.path_params["what"], dict(request.query_params))
        return JSONResponse(body, status, headers={"Cache-Control": "no-store"})
    app.add_route("/market/{what}", answer, methods=["GET"])
    if check:
        t = threading.Timer(15, mk.check, kwargs=dict(say=lambda x: print(x, flush=True)))
        t.daemon = True
        t.start()
    return mk


def main() -> int:
    return 1 if Markets().check() else 0


if __name__ == "__main__":
    sys.exit(main())
