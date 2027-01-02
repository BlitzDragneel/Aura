import datetime as dt
import unittest
import ast
import json
from pathlib import Path
from tempfile import TemporaryDirectory
from types import SimpleNamespace
from unittest.mock import patch

import httpx
from fastapi import FastAPI
from fastapi.testclient import TestClient
from omega_live.alerts import router
from omega_live.alerts import PAPER_MARK, paper_delivery


class PaperClock(unittest.TestCase):
    def setUp(self):
        self.now = dt.datetime(2026, 12, 27, 20, tzinfo=dt.timezone.utc)
        self.stamp = self.now.isoformat()
        self.bar = (self.now - dt.timedelta(hours=1)).isoformat()
        self.entry = dict(id="fixture-A", rule="fixture", instrument="SYNTHUSDT",
                          source="okx-swap", paper=True, closed=False,
                          fill_at=self.stamp, detected_at=self.stamp, bar_at=self.bar,
                          tf="1h", late_min=0, entry_kind="market", paper_price=100, quote_price=100,
                          quote_source="okx-swap", quote_received_at=self.stamp)
        self.msg = dict(text=PAPER_MARK + " trade opened", at=self.stamp, timing_version=3,
                        entry_clocks=[self.entry], first_open=self.stamp, last_open=self.stamp,
                        recovered=True)  # deliberately historical on legacy consumer

    def check(self, seconds=0, entry=None, **patch):
        m = {**self.msg, **patch}
        if entry is not None:
            m["entry_clocks"] = [{**self.entry, **entry}]
        return paper_delivery(m, self.now + dt.timedelta(seconds=seconds))

    def assertHistory(self, result, quiet=True):
        self.assertIn("history", result[0])
        self.assertEqual(result[1], quiet)

    def test_original_boundary(self):
        self.assertIn("14s old", self.check(14.99)[0])
        self.assertIn("not a live entry", self.check()[0])
        self.assertIn("observation", self.check(60)[0])
        self.assertHistory(self.check(60.001))  # quote-receipt window, not fill window
        self.assertHistory(self.check(-1))
        at = (self.now + dt.timedelta(seconds=270)).isoformat()
        e = dict(detected_at=at, quote_received_at=at, late_min=4.5)
        self.assertIn("300s old", self.check(300, entry=e, at=at)[0])
        self.assertHistory(self.check(300.001, entry=e, at=at))

    def test_missing_or_contradictory_original_clock(self):
        for p in ({"fill_at":None},{"detected_at":None},{"bar_at":None},{"tf":None},
                  {"fill_at":self.stamp[:-6]},{"detected_at":self.stamp[:-6]},
                  {"fill_at":"bad"},{"bar_at":self.stamp},{"fill_at":"2026-12-26T23:59:00+00:00"},
                  {"fill_at":"2026-12-27T20:01:00+00:00"}):
            with self.subTest(p=p):
                self.assertHistory(self.check(entry=p))

    def test_missing_lateness_and_false_zero(self):
        for late in (None,False,"0",float("nan"),float("inf"),1,-1):
            with self.subTest(late=late):
                self.assertHistory(self.check(entry={"late_min":late}))
        later = (self.now + dt.timedelta(seconds=4)).isoformat()
        self.assertHistory(self.check(5, entry={"detected_at":later,"quote_received_at":later}, at=later))

    def test_absent_identity_or_record_proof(self):
        for p in ({"source":None},{"source":"other"},{"paper":False},{"paper":None},
                  {"paper":1},{"instrument":""},{"rule":""},{"id":""},{"closed":True},{"closed":None}):
            with self.subTest(p=p):
                self.assertHistory(self.check(entry=p))

    def test_price_and_quote_clock(self):
        self.assertIn("0.250%", self.check(entry={"quote_price":100.25})[0])
        self.assertIn("provider quote time unverified", self.check()[0])
        for patch in ({"quote_price":100.251},{"quote_price":99.749},{"quote_price":True},
                      {"quote_price":float("inf")},{"paper_price":0},{"paper_price":None},
                      {"quote_price":None},{"quote_source":"gate-futures"},{"quote_source":None},
                      {"quote_received_at":None},{"quote_received_at":self.stamp[:-6]},
                      {"quote_received_at":(self.now+dt.timedelta(seconds=1)).isoformat()}):
            with self.subTest(patch=patch):
                self.assertHistory(self.check(entry=patch))
        before=(self.now-dt.timedelta(hours=1,seconds=1)).isoformat()
        self.assertIn("observation", self.check(entry={"entry_kind":"limit","order_written_at":before})[0])
        for order in (None,self.stamp,(self.now-dt.timedelta(minutes=59)).isoformat()):
            self.assertHistory(self.check(entry={"entry_kind":"limit","order_written_at":order}))

    def test_batch_count_duplicate_stale_and_mixed(self):
        head = PAPER_MARK + " trades: 2 opened"
        fresh2={**self.entry,"id":"fixture-B"}
        self.assertIn("observation", self.check(text=head,entry_clocks=[self.entry,fresh2])[0])
        self.assertIn("observation", self.check(text=head+" (more)",entry_clocks=[self.entry,fresh2])[0])
        self.assertHistory(self.check(text=head,entry_clocks=[self.entry]))
        self.assertHistory(self.check(text=head,entry_clocks=[self.entry,self.entry]))
        self.assertHistory(self.check(text=head,entry_clocks=[self.entry,{**fresh2,"fill_at":None}]))
        self.assertHistory(self.check(61,text=head+", 1 closed",entry_clocks=[self.entry,fresh2],has_close=True),False)
        self.assertHistory(self.check(61,text=head+", 1 closed",entry_clocks=[self.entry,fresh2],has_close=True,quiet=True),True)

    def test_legacy_and_nonentry(self):
        self.assertHistory(paper_delivery({"text":self.msg["text"],"at":self.stamp,"first_open":self.stamp,
                                         "last_open":self.stamp,"recovered":False},self.now))
        self.assertHistory(paper_delivery({"text":self.msg["text"]},self.now))
        self.assertHistory(self.check(at="bad"))
        self.assertHistory(self.check(timing_version=True))
        self.assertHistory(self.check(timing_version=2))
        close = PAPER_MARK + " trade closed"
        self.assertEqual(paper_delivery({"text":close},self.now),(close,False))
        status = PAPER_MARK + " day: 1 opened, 1 closed"
        self.assertEqual(paper_delivery({"text":status},self.now),(status,False))

class ReceiptClock(unittest.TestCase):
    def test_existing_quote_receipt_clock(self):
        import pandas as pd
        root = Path(__file__).resolve().parents[3]
        tree = ast.parse((root / "edges/bots/live.py").read_text())
        runner = next(n for n in tree.body if isinstance(n, ast.ClassDef) and n.name == "Runner")
        reach = next(n for n in runner.body if isinstance(n, ast.FunctionDef) and n.name == "_reach")
        funcs = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in {"iso", "ts"}]
        env = dict(pd=pd, C=SimpleNamespace(log=lambda *args, **kwargs: None))
        exec(compile(ast.Module(body=funcs+[reach],type_ignores=[]),"<actual receipt method>","exec"),env)
        a = pd.Timestamp("2026-12-28T12:00:00Z")
        b = a + pd.Timedelta(seconds=2)
        clocks = iter([a,b])
        calls = []
        def received(symbol):
            calls.append(symbol)
            return dict(ask=100.2,bid=99.9,source="okx-swap")
        mock = SimpleNamespace(now_fn=lambda:next(clocks),broker=SimpleNamespace(price=lambda _:100),
                               cache={},market=SimpleNamespace(quote=received))
        result=env["_reach"](mock,"TOY",a,"entry","long","1h")
        self.assertEqual(calls,["TOY"])
        self.assertEqual(result["entry_acted_at"],a.isoformat())
        self.assertEqual(result["entry_quote_received_at"],b.isoformat())
        self.assertEqual(result["entry_now_price"],100.2)
        mock.now_fn=lambda:a
        def failed(_):
            raise RuntimeError("fixture")
        mock.market.quote=failed
        bad=env["_reach"](mock,"TOY",a,"entry","long","1h")
        self.assertNotIn("entry_quote_received_at",bad)
        self.assertIsNone(bad["entry_now_price"])

class ProducerDispatchIntegration(unittest.TestCase):
    def setUp(self):
        root = Path(__file__).resolve().parents[3]
        tree = ast.parse((root / "edges/alerts/paper_trades.py").read_text(encoding="utf-8"))
        names = {"when", "coin", "recent_event", "bot_book", "paper_entry_timing"}
        funcs = [n for n in tree.body if isinstance(n, ast.FunctionDef) and n.name in names]
        self.assertEqual(len(funcs),len(names))
        # Only pure production methods, not imported market providers or network setup.
        self.env=dict(dt=dt, UTC=dt.timezone.utc, MAX_AGE_H=3, Path=Path, json=json,
                      VENUE={"okx-swap":"OKX"}, entry_audit=SimpleNamespace(follow=lambda *a:None))
        exec(compile(ast.Module(body=funcs,type_ignores=[]),"<actual producer functions>","exec"),self.env)
        run = next(n for n in tree.body if isinstance(n,ast.FunctionDef) and n.name=="run")
        self.assertTrue(any(isinstance(n,ast.Call) and getattr(n.func,"id",None)=="paper_entry_timing" for n in ast.walk(run)))

    def fixture(self, **changes):
        now = dt.datetime.now(dt.timezone.utc).replace(microsecond=0)
        r=dict(id="synthetic-1",strategy="fixture",sym="SYNTHUSDT",side="long",
               qty=1,entry=100,entry_time=now.isoformat(),entry_acted_at=now.isoformat(),
               entry_bar=(now-dt.timedelta(hours=1)).isoformat(),tf="1h",entry_late_min=0,
               entry_source="okx-swap",exchange_ids={"paper":True},entry_kind="market",
               entry_now_price=100,entry_now_source="okx-swap",entry_quote_received_at=now.isoformat())
        r.update(changes)
        with TemporaryDirectory() as temp:
            root=Path(temp);(root/"home").mkdir()
            (root/"home/state.json").write_text(json.dumps({"positions":{"1":r},"closed":[]}))
            rows,_=self.env["bot_book"](root)
        return rows[0],now

    def endpoint(self, messages, private=True):
        sent=[]
        def handler(req):
            if req.url.host=="raw.githubusercontent.com":
                return httpx.Response(200,json={"messages":messages})
            if req.url.host=="api.telegram.org" and req.url.path.endswith("/getChat"):
                return httpx.Response(200,json={"result":{"type":"private" if private else "group","id":1234}})
            if req.url.host=="api.telegram.org" and req.url.path.endswith("/sendMessage"):
                sent.append(json.loads(req.content))
                return httpx.Response(200,json={"ok":True,"result":{"message_id":1}})
            raise AssertionError("unexpected mock transport request")
        with patch.dict("os.environ", {"TELEGRAM_BOT_TOKEN":"SYNTHETIC_TOKEN","TELEGRAM_PRIVATE_CHAT_ID":"1234"}):
            app=FastAPI()
            app.include_router(router(httpx.Client(transport=httpx.MockTransport(handler))))
            client=TestClient(app)
            r=client.get("/alerts/paper",params={"sha":"a"*40})
            self.assertEqual(r.status_code,200)
            second=client.get("/alerts/paper",params={"sha":"a"*40})
            self.assertEqual(second.status_code,200)
        return r.json(),sent

    def message(self,row,now,close=False):
        data=self.env["paper_entry_timing"]([row],[{}] if close else [])
        self.assertTrue(data["recovered"])  # old receiver is fail-closed
        self.assertEqual(data["entry_clocks"][0]["fill_at"],row.get("fill_at"))
        self.assertEqual(data["entry_clocks"][0]["detected_at"],row.get("detected_at"))
        return dict(id="synthetic-msg",state="new",at=now.isoformat(),quiet=False,
                    text=PAPER_MARK+(" trades: 1 opened, 1 closed" if close else " trade opened"),**data)

    def test_real_producer_to_mocked_endpoint_fresh(self):
        row,now=self.fixture()
        m=self.message(row,now)
        response,sent=self.endpoint([m])
        self.assertEqual(response["sent"],["synthetic-msg"])
        self.assertEqual(len(sent),1)  # second call cannot duplicate
        self.assertIn("paper only; not a live entry",sent[0]["text"])
        self.assertFalse(sent[0]["disable_notification"])

    def test_real_producer_to_mocked_endpoint_old_or_missing(self):
        for change in ({"entry_time":"2026-12-01T00:00:00+00:00"},{"entry_late_min":None},
                       {"entry_acted_at":None},{"tf":None},{"entry_quote_received_at":None},
                       {"entry_now_source":"gate-futures"},{"entry_now_price":101}):
            with self.subTest(change=change):
                row,now=self.fixture(**change)
                response,sent=self.endpoint([self.message(row,now)])
                self.assertEqual(response["sent"],["synthetic-msg"])
                self.assertEqual(len(sent),1)
                self.assertIn("history",sent[0]["text"])
                self.assertTrue(sent[0]["disable_notification"])

    def test_mixed_closure_not_silenced_and_nonprivate_refused(self):
        row,now=self.fixture(entry_late_min=None)
        m=self.message(row,now,close=True)
        response,sent=self.endpoint([m])
        self.assertEqual(response["sent"],["synthetic-msg"])
        self.assertIn("history",sent[0]["text"])
        self.assertFalse(sent[0]["disable_notification"])
        response,sent=self.endpoint([m],private=False)
        self.assertEqual(response["refused"],["synthetic-msg"])
        self.assertEqual(sent,[])


if __name__ == "__main__":
    unittest.main()

class MistakeFirstUnits(unittest.TestCase):
    def setUp(self):
        self.case=PaperClock()
        self.case.setUp()

    def test_raw_multiplier_is_required(self):
        c=self.case
        for update in ({"instrument":"1000PEPEUSDT"},
                       {"instrument":"1000PEPEUSDT","price_unit":"raw_recorded_quote","display_multiplier":1},
                       {"instrument":"1000PEPEUSDT","price_unit":"normalized","display_multiplier":1000}):
            c.assertHistory(c.check(entry=update))
        text,_=c.check(entry={"instrument":"1000PEPEUSDT","price_unit":"raw_recorded_quote","display_multiplier":1000,
                              "paper_price":.00369869,"quote_price":.00369870})
        self.assertIn("observation",text)
        self.assertIn("not a live entry",text)

    def test_prior_waiting_order_cannot_be_replayed_as_entry(self):
        text,quiet=paper_delivery({"text":PAPER_MARK+" order waiting, not bought yet\nPEPE: BUY at .003"},
                                  self.case.now)
        self.assertTrue(quiet)
        self.assertNotIn("BUY",text)
        self.assertIn("legacy waiting observation omitted",text)

    def test_legacy_direction_words_neutralized(self):
        m=dict(self.case.msg,text=PAPER_MARK+" trade opened\nBUY at 100")
        self.assertNotIn("BUY",paper_delivery(m,self.case.now)[0])
