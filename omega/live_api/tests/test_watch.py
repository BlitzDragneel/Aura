"""The door the site uses to wake the paper bot, and the alarm's own way to the owner's private chat."""
import json
import os
import textwrap

import pytest
from fastapi import FastAPI
from fastapi.testclient import TestClient

from omega_live import watch
from test_alerts import OWNER, Tg, _app

ID1, ID2 = "20261224T0407Z-BTC", "20261224T0410Z-USDJPY"
FEED = dict(v=1, alarms=[dict(id=ID1, market="BTC"), dict(id=ID2, market="USDJPY")])


def _bot(root, body):
    d = root / "edges" / "bots"; d.mkdir(parents=True)
    (root / "edges" / "__init__.py").write_text(""); (d / "__init__.py").write_text("")
    (d / "alarm.py").write_text("import sys, os, json, time\nhome, feed = sys.argv[sys.argv.index('--home')+1], json.load(open(sys.argv[sys.argv.index('--feed')+1]))\nos.makedirs(home+'/looks', exist_ok=True)\n" + textwrap.dedent(body))
    return str(root)


def test_a_look_comes_back_by_id_and_gets_no_secrets(tmp_path, monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "secret-x"); monkeypatch.setenv("SITE_PASSWORD", "secret-y")
    root = _bot(tmp_path / "r", """
        rows = [dict(id=a['id'], did='looked, no rule fired', env=sorted(os.environ)) for a in feed['alarms']] + [dict(id='20200101T0000Z-OLD', did='x')]
        json.dump(rows, open(home+'/looks/2026-12.json', 'w'))""")
    out, note = watch.run_look(FEED, str(tmp_path / "h"), 20, root)
    assert note == "" and set(out) == {ID1, ID2}
    env = out[ID1]["env"]
    assert "HOME" in env and not [k for k in env if "TELEGRAM" in k or "PASSWORD" in k or "TOKEN" in k or "RAILWAY" in k]


@pytest.mark.parametrize("form", ["dict(looks=rows)", "{r['id']: r for r in rows}", "dict(looks={r['id']: r for r in rows})"])
def test_the_file_may_be_a_list_or_named_rows(tmp_path, form):
    root = _bot(tmp_path / "r", f"rows = [dict(id=a['id'], did='ok') for a in feed['alarms']]\njson.dump({form}, open(home+'/looks/2026-12.json', 'w'))")
    assert set(watch.run_look(FEED, str(tmp_path / "h"), 20, root)[0]) == {ID1, ID2}


def test_a_look_without_candles_does_not_read_as_a_quiet_one(tmp_path):
    row = "dict(id=a['id'], market='BTC', look=dict(did='looked, no rule fired', saw=SAW, candle_errors=ERR))"
    for n, (saw, err, did) in enumerate((("dict(BTC='no candles here for this market')", 128, "failed"), ("dict(BTC=dict(m5=1.2), XAU='no candles here for this market')", 3, "looked, no rule fired"))):
        root = _bot(tmp_path / f"r{n}", f"SAW, ERR = {saw}, {err}\njson.dump([{row} for a in feed['alarms']], open(home+'/looks/2026-12.json','w'))")
        out, _ = watch.run_look(FEED, str(tmp_path / f"h{n}"), 20, root); assert out[ID1]["did"] == did and "market" not in out[ID1]


def test_a_failed_or_slow_or_silent_look_is_said(tmp_path):
    out, note = watch.run_look(FEED, str(tmp_path / "h1"), 20, _bot(tmp_path / "a", "raise ValueError('no candles')"))
    assert out == {} and note == "the look stopped: ValueError: no candles"
    out, note = watch.run_look(FEED, str(tmp_path / "h2"), 1, _bot(tmp_path / "b", "json.dump([dict(id=feed['alarms'][0]['id'], did='ok')], open(home+'/looks/2026-12.json','w'))\ntime.sleep(30)"))
    assert set(out) == {ID1} and "longer than 1 second" in note                # what was finished is kept
    out, note = watch.run_look(FEED, str(tmp_path / "h3"), 20, _bot(tmp_path / "c", "open(home+'/looks/2026-12.json','w').write('{half')"))
    assert out == {}
    out, _ = watch.run_look(FEED, str(tmp_path / "h4"), 20, _bot(tmp_path / "d", "json.dump([dict(id=feed['alarms'][0]['id'], x='y'*70000)], open(home+'/looks/2026-12.json','w'))"))
    assert out[ID1]["did"] == "failed"


def test_candles_are_fetched_ahead_and_a_failure_is_tried_again():
    import threading as th
    seen, stop, done = [], th.Event(), th.Event()

    def run(feed, home, warm=False):
        seen.append((feed["alarms"], warm)); (len(seen) == 2) and done.set()
        if len(seen) == 1: raise OSError("no network")
        return {}, ""
    import omega_live.watch as w
    real = stop.wait; stop.wait = lambda t: real(min(t, 0.02))
    w.keep_warm("/tmp/none", run, first=0.01, every=0.01, stop=stop)
    assert done.wait(3); stop.set(); assert seen[:2] == [([], True), ([], True)]


def test_the_door_takes_only_an_alarm_feed():
    seen = []
    app = FastAPI(); app.include_router(watch.router("/tmp/none", lambda f, h: (seen.append(f) or {}, "")))
    c = TestClient(app)
    assert c.post("/watch/look", json=FEED).json() == dict(looks={}, note="") and len(seen) == 1
    for bad in (dict(v=2, alarms=FEED["alarms"]), dict(v=1, alarms=[]), dict(v=1), dict(v=1, alarms=[dict(id="../../x")]), dict(v=1, alarms=["x"]), dict(v=1, alarms=[dict(id=ID1)] * 201)):
        assert c.post("/watch/look", json=bad).status_code == 422
    assert len(seen) == 1


def test_the_door_is_shut_unless_asked_for(monkeypatch):
    monkeypatch.delenv("OMEGA_LOOK", raising=False); assert not watch.enabled()
    monkeypatch.setenv("OMEGA_LOOK", "1"); assert watch.enabled()


# ---------------------------------------------------------------- the alarm's messages
class Site(Tg):
    down = False

    def get(self, url, **k):
        class R: status_code = 200 if url.endswith("/watch/phone.json") and not self.down else 503
        R.text = json.dumps(dict(v=1, messages=self.msgs)); return R

    def post(self, url, json=None, **k):
        return super().post(url, dict(json, disable_notification=False))


def _m(i=1, text="\U0001F514 OMEGA alarm\nGold"): return dict(id=i, at="2026-12-24T04:07:00Z", text=text)


def _alarm(monkeypatch, tg, chat="-1001", own=None):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "x"); monkeypatch.setenv("TELEGRAM_CHAT_ID", chat); monkeypatch.delenv("TELEGRAM_PRIVATE_CHAT_ID", raising=False)
    if own: monkeypatch.setenv("TELEGRAM_PRIVATE_CHAT_ID", own)
    c = _app(tg); return lambda: c.get("/alerts/alarm")


def test_alarm_goes_once_to_the_private_chat_and_only_alarm_text(monkeypatch):
    tg = Site([_m(1), _m(2, "Gold SELL now\nSL 2"), _m(3)], OWNER); ask = _alarm(monkeypatch, tg)
    assert ask().json()["sent"] == [1, 3] and [s[0] for s in tg.sent] == [77, 77]
    assert ask().json()["sent"] == [1, 3] and len(tg.sent) == 2


def test_alarm_never_reaches_a_group_or_channel(monkeypatch):
    for tg, chat, own in ((Site([_m()], OWNER), "-1001", "-1001"), (Site([_m()], OWNER), "@c", "@c"), (Site([_m()], None), "-1001", None), (Site([_m()], OWNER[:2]), "-1001", None),
                          (Site([_m()], OWNER, chat_type="supergroup"), "-1001", None), (Site([_m()], OWNER, started=False), "-1001", None)):
        r = _alarm(monkeypatch, tg, chat, own)().json(); assert tg.sent == [] and r["sent"] == [] and r["refused"] == [1] and r["chat"]


def test_alarm_retries_a_refusal_and_says_when_it_cannot(monkeypatch):
    tg = Site([_m()], OWNER); tg.refuse = [429]; ask = _alarm(monkeypatch, tg)
    assert ask().json()["refused"] == [1] and ask().json()["sent"] == [1]
    tg = Site([_m()], OWNER); tg.refuse = [403]; ask = _alarm(monkeypatch, tg)
    r = ask().json(); assert r["refused"] == [1] and "press Start" in r["chat"] and ask().json()["sent"] == [1]
    tg = Site([_m()], OWNER); tg.down = True; assert _alarm(monkeypatch, tg)().status_code == 502
    ask = _alarm(monkeypatch, Site([_m()], OWNER)); monkeypatch.delenv("TELEGRAM_BOT_TOKEN"); assert ask().status_code == 503
