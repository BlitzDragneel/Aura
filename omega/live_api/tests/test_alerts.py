import datetime as dt
from fastapi import FastAPI
from fastapi.testclient import TestClient
from omega_live.alerts import router, parse


class Fake:
    def __init__(self, md): self.md, self.posts = md, []
    def get(self, url, **k):
        class R: status_code = 200
        R.text = self.md; return R
    def post(self, url, json=None, **k):
        self.posts.append(json["text"])
        class R: status_code = 200
        return R


def test_pump(monkeypatch):
    now = dt.datetime.now(dt.timezone.utc)
    md = f"\n## {now - dt.timedelta(hours=3):%Y-%m-%d %H:%M:%S} UTC\nold\n\n## {now - dt.timedelta(minutes=2):%Y-%m-%d %H:%M:%S} UTC\nfresh one\nline2\n"
    assert len(parse(md)) == 2
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "x"); monkeypatch.setenv("TELEGRAM_CHAT_ID", "1")
    f = Fake(md); app = FastAPI(); app.include_router(router(f)); c = TestClient(app)
    assert c.get("/alerts/pump", params=dict(sha="a" * 40)).json()["forwarded"] == 1 and f.posts == ["fresh one\nline2"]
    assert c.get("/alerts/pump", params=dict(sha="a" * 40)).json()["forwarded"] == 0      # not sent twice
    assert c.get("/alerts/pump", params=dict(sha="zz")).status_code == 422


def test_kind():
    from omega_live.alerts import kind
    assert kind("⚡ Gold: BREAKOUT\n🧪 PAPER\nGold SELL now ~1\nSL 2\nTP1 0") == "signal"
    assert kind("❌ Silver SELL (fib pullback) closed: SL, -1.11R") == "signal"
    assert kind("🔁 Learning: breakout with the trend is now MUTED") == "signal"
    assert kind("⏰ US news in 30 min: CPI") == "info"
    assert kind("🌅 OMEGA morning read") == "info"
    assert kind("⚡ Silver: PULLBACK\nℹ️ No trade plan: on past data ...") == "info"


def test_info_off(monkeypatch):
    import datetime as dt
    now = dt.datetime.now(dt.timezone.utc)
    md = f"\n## {now:%Y-%m-%d %H:%M:%S} UTC\n⏰ US news in 30 min: CPI\n\n## {now:%Y-%m-%d %H:%M:%S} UTC\nGold SELL now ~1\nSL 2\n"
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "x"); monkeypatch.setenv("TELEGRAM_CHAT_ID", "-100"); monkeypatch.setenv("TELEGRAM_INFO_CHAT_ID", "off")
    f = Fake(md); app = FastAPI(); app.include_router(router(f)); c = TestClient(app)
    c.get("/alerts/pump", params=dict(sha="b" * 40))
    assert f.posts == ["Gold SELL now ~1\nSL 2"]


def _app(f):
    app = FastAPI(); app.include_router(router(f)); return TestClient(app)


def _md(*mins):
    now = dt.datetime.now(dt.timezone.utc)
    return "".join(f"\n## {now - dt.timedelta(minutes=m):%Y-%m-%d %H:%M:%S} UTC\nGold SELL now ~{m}\nSL 2\n" for m in mins)


def test_restart_does_not_send_twice(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "x"); monkeypatch.setenv("TELEGRAM_CHAT_ID", "1"); monkeypatch.delenv("TELEGRAM_INFO_CHAT_ID", raising=False)
    f = Fake(_md(16)); c = _app(f)                                   # just woken up; that alert's own call was 15 minutes ago
    assert c.get("/alerts/pump", params=dict(sha="a" * 40)).json()["forwarded"] == 0 and f.posts == []
    f.md = _md(16, 1)
    assert c.get("/alerts/pump", params=dict(sha="b" * 40)).json()["forwarded"] == 1 and len(f.posts) == 1
    f.md = _md(16, 1, 20)                                            # awake: a late one within 45 minutes still goes out
    assert c.get("/alerts/pump", params=dict(sha="c" * 40)).json()["forwarded"] == 1


def test_refused_message_is_sent_again(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "x"); monkeypatch.setenv("TELEGRAM_CHAT_ID", "1"); monkeypatch.delenv("TELEGRAM_INFO_CHAT_ID", raising=False)
    f = Fake(_md(1)); good = f.post; codes = [429]

    def post(url, json=None, **k):
        if codes:
            class R: status_code = codes.pop()
            return R
        return good(url, json=json)
    f.post = post; c = _app(f)
    assert c.get("/alerts/pump", params=dict(sha="a" * 40)).status_code == 502 and f.posts == []
    assert c.get("/alerts/pump", params=dict(sha="a" * 40)).json()["forwarded"] == 1 and len(f.posts) == 1
    assert c.get("/alerts/pump", params=dict(sha="a" * 40)).json()["forwarded"] == 0
