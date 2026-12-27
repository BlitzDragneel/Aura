import datetime as dt
import unittest
from omega_live.alerts import PAPER_MARK, paper_delivery


class PaperClock(unittest.TestCase):
    def test_clock(self):
        now = dt.datetime(2026, 12, 27, tzinfo=dt.timezone.utc)
        stamp = now.isoformat()
        msg = dict(text=PAPER_MARK + " trade opened", at=stamp, first_open=stamp,
                   last_open=stamp, recovered=False)
        def check(seconds=0, **patch):
            return paper_delivery({**msg, **patch}, now + dt.timedelta(seconds=seconds))
        self.assertIn("14s old", check(14.99)[0])
        self.assertTrue(check(15)[1])
        self.assertTrue(check(-1)[1])
        self.assertTrue(check(first_open="bad")[1])
        self.assertTrue(check(first_open="2026-12-26T23:59:00+00:00")[1])
        self.assertTrue(check(recovered=True)[1])
        self.assertTrue(check(quiet=True)[1])
        self.assertFalse(check(60, has_close=True)[1])
        self.assertTrue(paper_delivery({"text": msg["text"]}, now)[1])
        close = PAPER_MARK + " trade closed"
        self.assertEqual(paper_delivery({"text": close}, now), (close, False))
