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


# ---------------------------------------------------------------- paper trades: the owner's private chat only
import json as _json


class Tg:
    """A pretend GitHub file and a pretend Telegram."""
    def __init__(self, msgs, admins=None, chat_type="private", started=True):
        self.msgs, self.admins, self.chat_type, self.started = msgs, admins, chat_type, started
        self.sent, self.refuse = [], []

    def get(self, url, **k):
        class R: status_code = 200 if url.endswith("/alerts/paper.json") else 404
        R.text = _json.dumps(dict(v=1, messages=self.msgs)); return R

    def post(self, url, json=None, **k):
        code, body = 200, None
        if url.endswith("getChatAdministrators"):
            code, body = (200, self.admins) if self.admins is not None else (400, None)
        elif url.endswith("getChat"):
            code, body = (200, dict(id=json["chat_id"], type=self.chat_type)) if self.started else (400, None)
        elif self.refuse:
            code = self.refuse.pop()
        else:
            self.sent.append((json["chat_id"], json["text"], json["disable_notification"]))
        class R: status_code = code
        R.json = staticmethod(lambda: dict(result=body)); return R


def _msg(i="a", mins=1, state="new", text="\U0001F4C4 Paper trade opened\nSOL"):
    return dict(id=i, at=(dt.datetime.now(dt.timezone.utc) - dt.timedelta(minutes=mins)).isoformat(), state=state, text=text, quiet=True)


def _paper(monkeypatch, tg, chat="-1001", own=None):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "x"); monkeypatch.setenv("TELEGRAM_CHAT_ID", chat); monkeypatch.setenv("TELEGRAM_INFO_CHAT_ID", "off")
    monkeypatch.delenv("TELEGRAM_PRIVATE_CHAT_ID", raising=False)
    if own: monkeypatch.setenv("TELEGRAM_PRIVATE_CHAT_ID", own)
    c = _app(tg)
    return lambda: c.get("/alerts/paper", params=dict(sha="a" * 40)).json()


OWNER = [dict(status="administrator", user=dict(id=9, is_bot=True)), dict(status="administrator", user=dict(id=8, is_bot=False)),
         dict(status="creator", user=dict(id=77, is_bot=False))]


def test_paper_goes_to_the_channel_owners_private_chat_once(monkeypatch):
    tg = Tg([_msg("a"), _msg("b", state="sent"), _msg("c", mins=500), _msg("d", text="Gold SELL now\nSL 2")], OWNER)
    ask = _paper(monkeypatch, tg)
    assert ask()["sent"] == ["a"] and [s[0] for s in tg.sent] == [77] and tg.sent[0][2] is True
    assert ask()["sent"] == ["a"] and len(tg.sent) == 1                      # asked again: says so, sends nothing


def test_paper_never_reaches_a_group_or_channel(monkeypatch):
    for tg, chat, own in ((Tg([_msg()], OWNER), "-1001", "-1001"), (Tg([_msg()], OWNER), "@mychannel", "@mychannel"),
                          (Tg([_msg()], None), "-1001", None), (Tg([_msg()], OWNER[:2]), "-1001", None),
                          (Tg([_msg()], OWNER, chat_type="group"), "-1001", None), (Tg([_msg()], OWNER, started=False), "-1001", None)):
        r = _paper(monkeypatch, tg, chat, own)()
        assert tg.sent == [] and r["sent"] == [] and r["refused"] == ["a"] and r["chat"]


def test_paper_uses_a_private_main_chat_and_retries_a_refusal(monkeypatch):
    tg = Tg([_msg()]); tg.refuse = [429]
    ask = _paper(monkeypatch, tg, chat="55")
    assert ask()["refused"] == ["a"] and tg.sent == []
    assert ask()["sent"] == ["a"] and [s[0] for s in tg.sent] == [55]


def test_the_old_address_ignores_paper_messages(monkeypatch):
    monkeypatch.setenv("TELEGRAM_BOT_TOKEN", "x"); monkeypatch.setenv("TELEGRAM_CHAT_ID", "-1001")
    assert _app(Tg([_msg()], OWNER)).get("/alerts/pump", params=dict(sha="a" * 40)).status_code == 404

def test_paper_ambiguous_send_is_never_retried_while_awake(monkeypatch):
    import httpx
    for code in (408, 502, 503, 504):
        tg = Tg([_msg("a")])
        tg.refuse = [code]
        ask = _paper(monkeypatch, tg, chat="55")
        assert ask()["unknown"] == ["a"]
        assert ask()["unknown"] == ["a"] and tg.sent == []

    tg = Tg([_msg("a")])
    good = tg.post

    def post(url, json=None, **kw):
        result = good(url, json=json, **kw)
        if url.endswith("sendMessage"):
            # Telegram accepted it but the client never received the response.
            raise httpx.ReadTimeout("lost response")
        return result

    tg.post = post
    ask = _paper(monkeypatch, tg, chat="55")
    assert ask()["unknown"] == ["a"] and len(tg.sent) == 1
    assert ask()["unknown"] == ["a"] and len(tg.sent) == 1


def test_paper_explicit_refusal_keeps_unsent_tail_retryable(monkeypatch):
    tg = Tg([_msg("a"), _msg("b")])
    tg.refuse = [403]
    ask = _paper(monkeypatch, tg, chat="55")
    assert ask()["refused"] == ["a", "b"] and tg.sent == []
    assert ask()["sent"] == ["a", "b"] and len(tg.sent) == 2
