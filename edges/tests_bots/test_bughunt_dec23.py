"""Each test makes one bug found on 23 Dec 2026 happen. All fail on the code before the fixes and pass after them."""
import datetime as dt
import json
import os
import sys
import time

import numpy as np
import pandas as pd
import pytest

from edges.alerts import notify
from edges.observer import weekly
from edges.siglab import lab
from edges.watch import oi_move

M5, M15 = 300_000, 900_000


class R:
    def __init__(self, x): self.x = x
    def json(self): return self.x
    def raise_for_status(self): pass


class Venues:
    """OKX open interest near 34,000 and never moving much; Binance near 100,000 (gold's real sizes in Dec 2026)."""
    def __init__(self, end, binance): self.end, self.binance = end, binance

    def get(self, url, params=None):
        if "binance" in url:
            if not self.binance:
                raise oi_move.httpx.ConnectError("refused")
            t = np.arange(params["startTime"] // M5 * M5 + M5, self.end, M5)[:500]
            return R([dict(timestamp=int(x), sumOpenInterest=str(100_000 + x // M5 % 7)) for x in t])
        if "open-interest" in url:
            e = min(int(params.get("end", self.end)), self.end) // M5 * M5
            return R(dict(data=[[str(e - i * M5), "0", str(34_000 + 100 * np.sin((e - i * M5 - self.end) / 86_400_000 * 2 * np.pi))] for i in range(100)]))
        t0 = self.end // M15 * M15 - M15                       # candles: +2% over the last 4 hours, nothing special before
        px = lambda i: 4000 + (max(0, 16 - i) * 5)
        return R(dict(data=[[str(t0 - i * M15), str(px(i)), str(px(i) + 2), str(px(i) - 2), str(px(i)), "0", "0", "0", "1"] for i in range(300)]))


def test_changing_venue_is_not_an_open_interest_jump(tmp_path, monkeypatch):
    now = time.time() * 1000
    monkeypatch.setattr(oi_move.time, "sleep", lambda s: None)
    monkeypatch.setattr(oi_move.time, "time", lambda: (now - 4 * 3600_000) / 1000)
    oi_move.step("XAU", tmp_path, Venues(int(now - 4 * 3600_000), False))     # OKX answers
    monkeypatch.setattr(oi_move.time, "time", lambda: now / 1000)
    msgs, st = oi_move.step("XAU", tmp_path, Venues(int(now), True))          # Binance answers this once
    assert st["open"] is None and not msgs, msgs


def test_old_watch_record_is_left_alone(tmp_path, monkeypatch):
    monkeypatch.setattr(oi_move.time, "sleep", lambda s: None)
    (tmp_path / "watch").mkdir()
    f = tmp_path / "watch" / "oi_move_XAU.json"
    f.write_text(json.dumps(dict(asset="XAU", open=None, closed=[dict(net_pct=1.0)], last_bar=0)))
    before = f.read_text()
    oi_move.step("XAU", tmp_path, Venues(int(time.time() * 1000), False))
    assert f.read_text() == before


def test_news_calendar_is_refetched_after_a_checkout(tmp_path):
    (tmp_path / "alerts").mkdir()
    f = tmp_path / "alerts" / "calendar.json"
    f.write_text(json.dumps([dict(title="old week")]))         # a git checkout gives this file today's time
    calls = []

    class C:
        def get(self, url): calls.append(url); return R([dict(title="this week")])
    assert notify.calendar(tmp_path, C())[0]["title"] == "this week"
    os.utime(f, (1, 1))
    assert notify.calendar(tmp_path, C())[0]["title"] == "this week" and len(calls) == 1      # still asked at most every 3 hours


def test_scouts_read_1000pepe_when_binance_is_out():
    if "edges.scouts.live" not in sys.modules:
        sys.argv = ["x"]
    from edges.scouts import live

    class Cx:
        def klines(self, sym, tf, n):
            if sym != "PEPEUSDT":
                raise live.ProviderError("no provider lists " + sym)
            return dict(source="okx-swap", candles=[dict(t=0, o=.01, h=.02, l=.005, c=.01, v=5000., qv=50., closed=True)])
    d, src = live.candles(Cx(), "1000PEPEUSDT")
    assert d.c.iloc[0] == pytest.approx(10) and d.v.iloc[0] == pytest.approx(5) and d.qv.iloc[0] == 50


def test_weekly_review_ignores_option_files(tmp_path):
    r = tmp_path / "recorder"; r.mkdir()
    now = pd.Timestamp.now(tz="UTC").floor("15min")
    for i in range(9):
        day = now - pd.Timedelta(days=i)
        t = pd.date_range(day - pd.Timedelta(hours=11), day, freq="15min").strftime("%Y-%m-%dT%H:%M:%SZ")
        pd.DataFrame(dict(utc=t, market="EURUSD", price=1.1)).to_csv(r / f"{day:%Y-%m-%d}.csv", index=False)
        pd.DataFrame(dict(utc=t, strike=1.0)).to_csv(r / f"options_{day:%Y-%m-%d}.csv", index=False)
    weekly.main(tmp_path, force=True)
    assert "EURUSD" in next((tmp_path / "journal").glob("weekly-*.md")).read_text()


def test_signal_lab_never_forgets(tmp_path, monkeypatch):
    H = 3_600_000
    (tmp_path / "siglab").mkdir()
    sigs = [dict(id=f"EURUSD-S1-{i}", symbol="EURUSD", setup="S1", side="buy", status="closed", outcome="TP2", R_ladder=1.0, day="d", review="",
                 state=dict(with_trend=True), logged_ms=i * H, ref_price=1, stop=1, targets=[1]) for i in range(5100)]
    f = tmp_path / "siglab" / "signals.json"
    f.write_text(json.dumps(dict(signals=sigs, sent_day={}, digest_day="")))

    class NoPrices:
        def bars(self, *a): raise RuntimeError("closed")
    monkeypatch.setattr(lab, "send", lambda *a, **k: {})
    for _ in range(3):
        lab.main(tmp_path, NoPrices(), now_ms=6000 * H)
        S = json.loads(f.read_text())
        assert S["record"]["all"]["n"] == 5100 and S["record_by_context"]["S1 | with trend"]["n"] == 5100
        a = [json.loads(x)["id"] for x in (tmp_path / "siglab" / "archive.jsonl").read_text().splitlines()]
        assert len(S["signals"]) == 5000 and len(set(a)) == len(a) == 100


def test_candle_history_never_joins_two_venues(tmp_path):
    from edges.bots.exchange_binance import MarketData
    from edges.bots.live import Runner
    now = pd.Timestamp("2026-12-22 12:00", tz="UTC")

    def rows(v, n, end):
        e = int(end.timestamp() * 1000) // 3_600_000 * 3_600_000
        return [(e - i * 3_600_000, 1., 1., 1., 1., v, v) for i in range(n, 0, -1)]

    class M(MarketData):
        up = False
        def _binance_rows(self, sym, tf, n, now_ms):
            if not self.up:
                raise __import__("edges.bots.exchange_binance", fromlist=["x"]).BinanceError("451")
            return rows(9000., n, self.t)

        def _alt_crypto(self):
            me = self
            class A:
                def _k_okx(self, s, tf, n):
                    return dict(source="okx-swap", candles=[dict(t=r[0], o=1., h=1., l=1., c=1., v=1000., qv=1000., closed=True) for r in rows(0, n, me.t)])
            return A()
    r = Runner.__new__(Runner)
    r.cfg, r.cache, r._short, r.market = dict(bar_cache=True), {}, {}, M()
    r._disk = lambda tf, s: str(tmp_path / f"{tf}_{s}.parquet")
    r.market.t = now
    d, _ = r._refresh_one("1h", "AAAUSDT", 100, now - pd.Timedelta(hours=1))
    r._save_disk("1h", "AAAUSDT", d); r.cache.clear()                        # the next run reads the saved candles
    r.market.up, r.market.t = True, now + pd.Timedelta(hours=7)
    d, _ = r._refresh_one("1h", "AAAUSDT", 100, now + pd.Timedelta(hours=6))
    assert d.v.nunique() == 1, sorted(d.v.unique())
