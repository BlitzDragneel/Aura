import numpy as np, pandas as pd
from edges.siglab import btctrend as b


def series(v, end): return pd.Series(np.array(v, float), index=pd.date_range(end=end, periods=len(v)).strftime("%Y-%m-%d"))


def test_same_rule_as_research():
    from edges.lead.e200_btc_trend import breakout
    g = np.random.default_rng(1); c = series(1e4 * np.exp(np.cumsum(g.normal(0, .03, 600))), "2026-12-01"); assert (b.position(c).values == breakout(c, 20, 10).astype(bool)).all()


def test_trade_logged_once_and_outage_caught_up(tmp_path):
    c = series([100] * 60 + [99, 105, 110, 108, 90, 91], "2026-12-30")           # breakout on the 26th, exit on the 29th
    at = lambda d, t="00:20": pd.Timestamp(f"{d} {t}", tz="UTC")
    assert b.main(tmp_path, at("2026-12-27", "00:05"), lambda: c)["last"] is None      # too soon after midnight
    J = b.main(tmp_path, at("2026-12-27"), lambda: c); assert J["open"]["day"] == "2026-12-26" and J["open"]["entry"] == 105
    J = b.main(tmp_path, at("2026-12-31"), lambda: c); assert J["open"] is None and len(J["closed"]) == 1 and J["closed"][0]["exit"] == 90 and J["closed"][0]["net_pct"] < -14
    assert b.main(tmp_path, at("2026-12-31", "05:00"), lambda: 1 / 0) == J              # nothing more to do that day


def test_position_open_before_start_is_not_counted(tmp_path):
    c = series(list(range(100, 160)), "2026-12-26"); J = b.main(tmp_path, pd.Timestamp("2026-12-27 01:00", tz="UTC"), lambda: c); assert J["open"] is None
