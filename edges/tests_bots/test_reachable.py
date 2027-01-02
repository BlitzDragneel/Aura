"""Paper honesty fields: a run that wakes up late must say so and note the price it could really have got."""
import pandas as pd
import pytest

from edges.bots import live
from edges.bots.core import Signal
from edges.tests_bots import fakes as F
from edges.tests_bots.test_runner_tf import Clock, config, rule

H = pd.Timedelta(hours=1)


@pytest.mark.parametrize("source",["synthetic",None])
def test_late_run_records_when_it_acted_and_the_reachable_price(monkeypatch, bots_home,source):
    fr = F.bars("1h")
    if source: fr.attrs["source"] = source
    at = fr.index[300]
    fr.loc[fr.index[300], "c"] = 100.0
    fr.loc[fr.index[306], "c"] = 104.0                      # what the coin costs when the run finally wakes, 6 hours on
    fr.loc[fr.index[324], "c"] = 110.0                      # planned exit bar
    fr.loc[fr.index[329], "c"] = 101.0                      # what it is worth when the next run wakes, 5 hours after that
    st = F.EveryBar("1h", [at], Signal(sym="ETHUSDT", entry="market", hold_bars=24, ref_close=100.0))
    monkeypatch.setattr(live.S, "load", lambda rid: st)
    config(bots_home, [rule()])
    clock = Clock(fr.index[299] + H + pd.Timedelta(seconds=30))
    r = live.Runner(mode="paper", market=F.TFMarket({"1h": {"ETHUSDT": fr}}, clock), now_fn=clock)
    r.cycle()
    clock.at_close(fr.index[306], H)
    r.cycle()
    (p,) = r.state.positions.values()
    assert p["entry"] == 100.0                              # the old record is untouched
    assert p["entry_reach_price"] == 104.0 and 360 <= p["entry_late_min"] < 361
    clock.at_close(fr.index[329], H)
    r.cycle()
    c = r.state.d["closed"][-1]
    assert c["exit"] == 110.0 and c["exit_reach_price"] == 101.0 and 300 <= c["exit_late_min"] < 301
    assert c["pnl_usdt"] > 0
    if source:
        assert c["pnl_reach_usdt"] < 0
    else:
        assert "pnl_reach_usdt" not in c  # unverified cross-source or unknown-source comparisons cannot be scored
