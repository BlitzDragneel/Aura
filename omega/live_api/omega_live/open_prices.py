"""Open prices: what OMEGA's own pages show with no key and no token. Read-only, a fixed list of markets.

    /open/board?group=majors                    latest price of every pair in a group
    /open/quote?symbol=EURUSD                   one price
    /open/candles?symbol=EURUSD&tf=1h&limit=300 candles, for the markets that have them

Only sources whose terms, read on 24 Dec 2026, leave room for showing prices on an open page:
    Hyperliquid  contracts that follow the euro, pound, yen, gold, silver, platinum and palladium, day and night.
                 Their documents set request limits and say nothing against display.
    Frankfurter  reference rates of over 100 central banks, once or a few times a day. Free, no key, commercial use allowed.
Swissquote, Yahoo, Twelve Data, Bybit and Binance stay behind the owner's token (their terms are for the user's own use).
A pair with only a daily rate has no candles here, and says so: nothing is made up.
"""
from __future__ import annotations

import datetime as dt
import json
import math
import threading
import time
from array import array

from .markets import MARKETS, TF_S, Bad, Markets, Silent, _m, httpx_fetch, session, std_fetch
from .providers import FX_EXOTICS, FX_MAJORS, FX_MINORS, METALS

FR = "https://api.frankfurter.dev/v2/rates"
CODES = "EUR,GBP,JPY,AUD,CAD,CHF,NZD,MXN,ZAR,TRY,SGD,HKD,NOK,SEK,DKK,PLN,HUF,CZK,CNH,THB,TTD"
LIVE = {"EURUSD": "xyz:EUR", "GBPUSD": "xyz:GBP", "USDJPY": "xyz:JPY", "XAUUSD": "xyz:GOLD", "XAGUSD": "xyz:SILVER",
        "XPTUSD": "xyz:PLATINUM", "XPDUSD": "xyz:PALLADIUM"}
CROSS = {"EURGBP": ("EURUSD", "GBPUSD", "/"), "EURJPY": ("EURUSD", "USDJPY", "*"), "GBPJPY": ("GBPUSD", "USDJPY", "*")}
GROUPS = {"majors": FX_MAJORS, "minors": FX_MINORS, "exotics": FX_EXOTICS, "metals": METALS}
KNOWN = {s for g in GROUPS.values() for s in g}
EXTRA = {"XPTUSD": _m("Platinum", "metal", "xyz:PLATINUM"), "XPDUSD": _m("Palladium", "metal", "xyz:PALLADIUM")}
KEEP = {"1m": 15, "5m": 30, "15m": 60, "1h": 120, "4h": 300, "1d": 600}          # seconds a candle answer is shared
NO_CANDLES = ("no free source may show candles for this pair here: the Forex page has its daily rate, and the TradingView "
              "chart on Charts shows it live")


class Open:
    def __init__(self, mk: Markets):
        self.mk, self.still, self.lock = mk, None, threading.Lock()
        mk.allow["frankfurter"] = type(mk.allow["ecb"])(4, None, mk.clock)
        mk.src["frankfurter"] = dict(last_ok=None, last_error=None, error_at=None, until=0.0)
        mk.allow["hyperliquid"].per_min = 700                      # their limit is 1,200 a minute for one address
        self.spare = type(mk.allow["ecb"])(540, None, mk.clock)   # candles never use up what the price board needs
        self.no: dict = {}                                         # (pair, tf) -> (until, why): a market that has just failed isn't asked again at once
        self.long: dict = {}                                       # (pair, tf) -> six columns, asked once, then only topped up

    # every contract's price and its price a day ago, in one question
    def _contracts(self) -> dict:
        def ask():
            d = self.mk._json("hyperliquid", "POST", Markets.HL, {"type": "metaAndAssetCtxs", "dex": "xyz"}, cost=20)
            out = {}
            try:
                for u, c in zip(d[0]["universe"], d[1]):
                    p, was = float(c.get("midPx") or 0), float(c.get("prevDayPx") or 0)
                    if 0 < p < 1e7:
                        out[u["name"]] = (p, was if was > 0 else None)
            except (KeyError, IndexError, TypeError, ValueError):
                raise Silent("answer was not readable") from None
            if not out:
                raise Silent("no prices")
            self.mk._good("hyperliquid")
            return out
        val, got = self.mk._keep(("open", "hl"), 10, ask)
        with self.lock:                                   # the same prices for 15 minutes in an open market = stopped
            sig = json.dumps(sorted((n, val[n][0]) for n in LIVE.values() if n in val))
            if self.still is None or self.still[0] != sig:
                self.still = (sig, got)
            return dict(rows=val, at=got, frozen_s=got - self.still[1])

    def _rates(self) -> dict:
        def ask():
            day = dt.datetime.fromtimestamp(self.mk.clock(), dt.timezone.utc).date() - dt.timedelta(7)
            rows = self.mk._json("frankfurter", "GET", f"{FR}?base=USD&from={day}&quotes={CODES}")
            out: dict = {"USD": [("", 1.0)]}
            try:
                for r in rows:
                    if r["base"] == "USD" and 0 < float(r["rate"]) < 1e6:
                        out.setdefault(r["quote"], []).append((r["date"], float(r["rate"])))
            except (KeyError, TypeError, ValueError):
                raise Silent("answer was not readable") from None
            if len(out) < 5:
                raise Silent("no rates")
            self.mk._good("frankfurter")
            return {k: sorted(v) for k, v in out.items()}
        return self.mk._keep(("open", "fr"), 1800, ask)[0]

    @staticmethod
    def symbol(s: str) -> str:
        k = "".join(c for c in (s or "").upper() if c.isalnum())
        if k not in KNOWN:
            raise Bad("unknown pair")
        return k

    def _live(self, sym: str, C: dict) -> dict | None:
        if sym in CROSS:
            a, b, op = CROSS[sym]
            x, y = C["rows"].get(LIVE[a]), C["rows"].get(LIVE[b])
            if not x or not y:
                return None
            f = (lambda p, q: p / q) if op == "/" else (lambda p, q: p * q)
            p, was, src = f(x[0], y[0]), f(x[1], y[1]) if x[1] and y[1] else None, "worked out from two live contracts"
        else:
            x = C["rows"].get(LIVE.get(sym, ""))
            if not x:
                return None
            p, was, src = x[0], x[1], "Hyperliquid contract"
        is_open, why = session("metal" if sym[0] == "X" else "forex", self.mk.clock())
        state = "off_hours" if not is_open else "stale" if C["frozen_s"] > 900 else "live"
        return dict(symbol=sym, price=float(f"{p:.8g}"), change_pct=round((p / was - 1) * 100, 3) if was else None, state=state,
                    stale=state == "stale", market_open=is_open, hours=why, source=src, ts=int(C["at"] * 1000))

    def _daily(self, sym: str, R: dict) -> dict | None:
        a, b = R.get(sym[:3]), R.get(sym[3:])
        if sym[0] == "X" or not a or not b:
            return None
        legs = [dict(x) for x in (a, b)]                   # both rates of the same day, never one day's over another's
        days = sorted(set.intersection(*[set(x) for x, c in zip(legs, (sym[:3], sym[3:])) if c != "USD"]))
        val = [(d, legs[1].get(d, 1.0) / legs[0].get(d, 1.0)) for d in days[-2:]]
        if not val:
            return None
        old = (dt.datetime.fromtimestamp(self.mk.clock(), dt.timezone.utc).date() - dt.date.fromisoformat(val[-1][0])).days
        return dict(symbol=sym, price=float(f"{val[-1][1]:.6g}"), state="daily", stale=old > 5, date=val[-1][0], source="central bank rate",
                    change_pct=round((val[-1][1] / val[0][1] - 1) * 100, 3) if len(val) == 2 else None)

    def rows(self, syms: list[str]) -> tuple[list[dict], list[str]]:
        C = R = None
        errs, out = [], []
        if any(s in LIVE or s in CROSS for s in syms):
            try:
                C = self._contracts()
            except Silent as e:
                errs.append(f"live prices: {e}")
        if any(s[0] != "X" and (C is None or (s not in LIVE and s not in CROSS) or self._live(s, C) is None) for s in syms):
            try:
                R = self._rates()
            except Silent as e:
                errs.append(f"daily rates: {e}")
        for s in syms:
            q = (C and self._live(s, C)) or (R and self._daily(s, R))
            if q:
                out.append(q)
        return out, errs

    def board(self, group: str) -> dict:
        if group not in GROUPS:
            raise Bad(f"group must be one of {', '.join(GROUPS)}")
        got, errs = self.rows(GROUPS[group])
        if not got:
            raise Silent("; ".join(errs) or "no prices")
        return dict(group=group, quotes=got, missing=errs, time=int(self.mk.clock() * 1000), open=True)

    def quote(self, sym: str) -> dict:
        got, errs = self.rows([self.symbol(sym)])
        if not got:
            raise Silent("; ".join(errs) or "no price")
        return got[0]

    def candles(self, sym: str, tf: str, limit: int) -> dict:
        s = self.symbol(sym)
        if tf not in TF_S:
            raise Bad(f"tf must be one of {', '.join(TF_S)}")
        if s not in LIVE:
            raise Silent(NO_CANDLES)
        with self.mk.guard:
            lock = self.mk.locks.setdefault(("open", s, tf), threading.Lock())
        with lock:                                         # one asks, the others wait for the same answer
            h = self.long.get((s, tf))
            now = self.mk.clock()
            if not h or h["depth"] < limit or now - h["got"] >= KEEP[tf]:
                try:
                    if self.no.get((s, tf), (0, ""))[0] > now:
                        raise Silent(self.no[(s, tf)][1])
                    h = self._top_up(s, tf, limit, h)
                except Silent as e:                        # a short wait shows the last answer, with its time on it
                    if "allowance" not in str(e) and self.no.get((s, tf), (0, ""))[0] <= now:
                        self.no[(s, tf)] = (now + 45, str(e))
                    if not h or h["depth"] < limit or now - h["got"] > max(180, 2 * TF_S[tf]):
                        raise
            c, n = h["cols"], len(h["cols"][0])
            rows = [dict(t=int(c[0][i]), o=c[1][i], h=c[2][i], l=c[3][i], c=c[4][i], v=c[5][i]) for i in range(max(0, n - limit), n)]
            return dict(symbol=s, tf=tf, source="Hyperliquid contract, trades day and night", fetched=int(h["got"] * 1000), candles=rows)

    def _top_up(self, s: str, tf: str, limit: int, h: dict | None) -> dict:
        now, step = self.mk.clock(), TF_S[tf] * 1000
        ask = depth = next(n for n in (300, 1000, 3000, 5000) if limit <= n)
        if h and h["depth"] >= limit:                      # only what is missing since the last answer
            need = math.ceil((now * 1000 - h["cols"][0][-1]) / step) + 2
            if need < h["depth"] // 2:
                ask, depth = max(need, 5), h["depth"]
        self.spare.take(20 + ask // 60)
        m = MARKETS.get(s) or EXTRA[s]
        new = self.mk._bars("hyperliquid", m, tf, ask)
        old = []
        if h and ask < depth:
            c = h["cols"]
            old = [tuple(k[i] for k in c) for i in range(len(c[0])) if c[0][i] < new[0]["t"]]
        rows = (old + [tuple(float(r[k] or 0) for k in ("t", "o", "h", "l", "c", "v")) for r in new])[-depth:]
        if ask == depth and len(new) < ask * 0.9:          # that is all there is: a longer question would bring no more
            depth = 5000
        self.long[(s, tf)] = out = dict(depth=depth, got=now, cols=[array("d", (r[i] for r in rows)) for i in range(6)])
        return out

    def warm(self, stop=None, pause=13.0, sleep=time.sleep):
        """After a start, collect the usual candles slowly, so the first visitor doesn't have to wait for them."""
        for tf in ("1h", "15m", "4h", "1d", "5m"):
            for s in LIVE:
                if stop is not None and stop.is_set():
                    return
                if (s, tf) not in self.long:
                    try:
                        self.candles(s, tf, {"1h": 5000, "15m": 5000, "4h": 3000}.get(tf, 1000))
                    except (Silent, Bad):
                        pass
                    sleep(pause)

    def handle(self, what: str, q: dict) -> tuple[int, dict]:
        try:
            if what == "board":
                return 200, self.board(q.get("group", "majors"))
            if what == "quote":
                return 200, self.quote(q.get("symbol", ""))
            if what == "candles":
                n = q.get("limit", "300")
                if not n.isdigit() or not 1 <= int(n) <= 5000:
                    raise Bad("limit must be 1 to 5000")
                return 200, self.candles(q.get("symbol", ""), q.get("tf", "1h"), int(n))
            return 404, dict(detail="Not Found")
        except Bad as e:
            return 400, dict(detail=str(e))
        except Silent as e:
            why = "the free price source is busy, it is asked again within a minute" if "minute's free allowance" in str(e) else str(e)
            return (404 if str(e) == NO_CANDLES else 502), dict(detail=why)


def mount(app, client=None, op: Open | None = None) -> Open:
    from starlette.responses import JSONResponse
    if op is None:
        op = Open(Markets(httpx_fetch(client) if client is not None else std_fetch, key=""))

    def answer(request):                                    # not async: runs off the main loop
        status, body = op.handle(request.path_params["what"], dict(request.query_params))
        return JSONResponse(body, status, headers={"Cache-Control": "no-store"})
    app.add_route("/open/{what}", answer, methods=["GET"])
    return op
