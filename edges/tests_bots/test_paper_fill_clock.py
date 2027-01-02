"""Paper-only chronology regression checks; no exchange or current prices."""
import unittest

import pandas as pd

from edges.bots.live import PaperBroker

T0 = pd.Timestamp("2027-01-02T00:00:00Z")
FIVE = pd.Timedelta(minutes=5)


class PaperFillClock(unittest.TestCase):
    def setUp(self):
        self.broker = PaperBroker()
        self.broker.bars = {"5m": {"TEST": pd.DataFrame(
            {"l": [99, 97, 99, 97, 97], "h": [101, 103, 101, 103, 103]},
            index=pd.date_range(T0, periods=5, freq=FIVE))}}
        self.order = {"tf": "5m", "sym": "TEST", "side": "long",
                      "signal_bar": T0.isoformat(), "valid_for_bars": 3,
                      "price": 98, "qty": 1,
                      "placed_at": (T0 + FIVE).isoformat(),
                      "written_at": (T0 + FIVE).isoformat(),
                      "expires_at": (T0 + 4 * FIVE).isoformat()}

    def result(self, now=T0 + 4 * FIVE, **kw):
        return self.broker.entry_status(dict(self.order, **kw), now)

    def test_resting_at_boundary_can_fill(self):
        hit = self.result()
        self.assertEqual(hit["state"], "filled")
        self.assertEqual(pd.Timestamp(hit["fill_bar"]), T0 + FIVE)

    def test_during_bar_skips_ambiguous_crossing(self):
        hit = self.result(written_at=(T0 + FIVE + pd.Timedelta(seconds=1)).isoformat())
        self.assertEqual(pd.Timestamp(hit["fill_bar"]), T0 + 3 * FIVE)

    def test_after_bar_skips_impossible_crossing(self):
        hit = self.result(written_at=(T0 + 2 * FIVE + pd.Timedelta(seconds=1)).isoformat())
        self.assertEqual(pd.Timestamp(hit["fill_bar"]), T0 + 3 * FIVE)

    def test_catchup_does_not_fill_order_written_after_window(self):
        self.assertEqual(self.result(written_at=(T0 + 4 * FIVE + pd.Timedelta(seconds=1)).isoformat()),
                         {"state": "expired", "reason":"order_written_at_or_after_expiry"})

    def test_no_crossing_after_expiry_even_on_late_wakeup(self):
        self.order["expires_at"] = (T0 + 3 * FIVE).isoformat()
        self.order["written_at"] = (T0 + 2 * FIVE).isoformat()
        self.assertEqual(self.result(T0 + 5 * FIVE), {"state": "expired"})

    def test_preexisting_fill_survives_late_wakeup(self):
        hit = self.result(T0 + 5 * FIVE)
        self.assertEqual(pd.Timestamp(hit["fill_bar"]), T0 + FIVE)

    def test_incomplete_candle_not_used(self):
        self.assertEqual(self.result(T0 + FIVE + pd.Timedelta(seconds=30)), {"state": "open"})

    def test_unknown_or_naive_clock_never_fills(self):
        for wrote in (None, "", "not-a-time", "2027-01-02T00:05:00"):
            with self.subTest(wrote=wrote):
                self.assertEqual(self.result(written_at=wrote), {"state": "expired", "reason":"unknown_order_write_clock"})
                self.assertEqual(self.result(T0 + 2 * FIVE, written_at=wrote), {"state": "open", "reason":"unknown_order_write_clock"})

    def test_future_order_not_filled_in_simulated_past(self):
        self.assertEqual(self.result(T0 + 2 * FIVE, written_at=(T0 + 3 * FIVE).isoformat()),
                         {"state": "open", "reason":"not_yet_written"})

    def test_short_same_guard(self):
        hit = self.result(side="short", price=102,
                          written_at=(T0 + FIVE + pd.Timedelta(seconds=1)).isoformat())
        self.assertEqual(pd.Timestamp(hit["fill_bar"]), T0 + 3 * FIVE)

    def test_exact_limit_touch_still_not_a_fill(self):
        self.broker.bars["5m"]["TEST"]["l"] = 98
        self.assertEqual(self.result(), {"state": "expired"})

    def test_three_actual_bad_records_replayed(self):
        # In each case a bar closed before written_at; a strict crossing in
        # that bar is the sole hit. Use actual recorded times; synthetic OHLC.
        for end, wrote in (
                ("2027-01-01T22:45:00Z", "2027-01-01T22:46:05.974590Z"),
                ("2027-01-02T00:15:00Z", "2027-01-02T00:16:13.933074Z"),
                ("2027-01-02T00:25:00Z", "2027-01-02T00:31:03.045634Z")):
            with self.subTest(end=end, wrote=wrote):
                end = pd.Timestamp(end)
                bar = end - FIVE
                self.broker.bars["5m"]["TEST"] = pd.DataFrame({"l": [97], "h": [103]}, index=[bar])
                # Leave a synthetic window open after the real written clock:
                # not claiming these were the original deadlines.
                expires = end + 3 * FIVE
                o = dict(self.order, signal_bar=(bar - FIVE).isoformat(),
                         valid_for_bars=4, expires_at=expires.isoformat(), written_at=wrote)
                self.assertEqual(self.broker.entry_status(o, pd.Timestamp(wrote)), {"state": "open"})
                self.assertEqual(self.broker.entry_status(o, expires)["state"], "expired")


if __name__ == "__main__":
    unittest.main()
