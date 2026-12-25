import importlib.util
from pathlib import Path
import numpy as np, pandas as pd
from edges.siglab import dip


def world(tail):
    c = np.r_[np.linspace(20000, 25000, 260), tail]; d = pd.bdate_range(end="2026-06-26", periods=len(c)).strftime("%Y-%m-%d")
    return pd.DataFrame(dict(o=c, h=c + 60, l=c - 60, c=c), index=d)


def go(tmp, x, k, box, hhmm="16:16", end="16:00"):
    y = x.iloc[:k]; at = lambda t: pd.Timestamp(f"{y.index[-1]} {t}", tz="America/New_York").tz_convert("UTC")
    return dip.main(tmp, at(hhmm), lambda s: (y, at(end)), box.append)


def test_buy_hold_sell_once_and_reaches_signal_channel(tmp_path):
    x = world([24900, 24800, 24700, 24650, 25100]); n = len(x); box = []
    J = go(tmp_path, x, n - 3, box); assert not box and J["NAS100"]["open"] is None      # only two lower closes
    J = go(tmp_path, x, n - 2, box); go(tmp_path, x, n - 2, box, "16:31"); assert len(box) == 1 and "NAS100 BUY" in box[0] and "check this first" in box[0] and "gap past the stop" in box[0] and "skip this one" in box[0] and "After 3am New York" in box[0] and J["US30"]["open"]["sent"] is False
    go(tmp_path, x, n - 1, box); assert len(box) == 1
    J = go(tmp_path, x, n, box); assert len(box) == 2 and "closed: SELL NOW" in box[1] and J["NAS100"]["closed"][0]["net_pct"] > 0
    p = Path(__file__).resolve().parents[2] / "omega/live_api/omega_live/alerts.py"; src = p.read_text(); a = src.index("def kind"); ns = {}
    exec(src[a:src.index("\ndef ", a + 5)], ns); assert [ns["kind"](b) for b in box] == ["signal", "signal"]


def want_friday(tmp, x, n):
    box = []; d = tmp / "fri"; d.mkdir(); go(d, x, n, box); return box[0]                     # world() ends on a Friday


def test_timing_half_day_and_trend_filter(tmp_path):
    x = world([24900, 24800, 24700]); n = len(x)
    for k, (t, e, want) in enumerate([("16:01", "16:00", 0), ("16:55", "16:00", 1), ("19:45", "16:00", 1), ("20:05", "16:00", 0), ("17:20", "13:00", 0), ("13:16", "13:00", 1), ("13:16", "16:00", 0)]):
        box = []; d = tmp_path / str(k); d.mkdir(); go(d, x, n, box, t, e); assert len(box) == want, (t, e)
    y = world([]); y["c"] = y.c.values[::-1]; y["l"] = y.c - 60; y["h"] = y.c + 60; box = []; go(tmp_path, y, len(y), box); assert not box       # downtrend: no buy
    f = world([24900, 24800, 24700]); f.index = pd.bdate_range(end="2026-06-24", periods=n).strftime("%Y-%m-%d"); b2 = []; d = tmp_path / "wed"; d.mkdir(); go(d, f, n, b2); assert "later this evening" in b2[0] and "Sunday" in want_friday(tmp_path, x, n)
    assert "OFF" in (tmp_path / "siglab/DIP.md").read_text()


def test_safety_stop(tmp_path):
    x = world([24900, 24800, 24700, 20000]); n = len(x); box = []
    go(tmp_path, x, n - 1, box); J = go(tmp_path, x, n, box); assert "safety stop" in box[1] and "SELL NOW" not in box[1] and " closed: " in box[1] and J["NAS100"]["closed"][0]["net_pct"] < -1


def test_matches_research_signals():
    from edges.lead.e193_index_dip_daily import prep, rules
    g = np.random.default_rng(3); c = 20000 * np.exp(np.cumsum(g.normal(.0006, .01, 420))); x = pd.DataFrame(dict(o=c, h=c * 1.003, l=c * .997, c=c), index=pd.bdate_range("2025-01-02", periods=420).strftime("%Y-%m-%d"))
    want = rules(prep(x.copy()))["D3"][0].values
    for k in range(300, 420):
        s = dict(open=None, closed=[]); dip.step("NAS100", s, x.iloc[:k + 1], x.index[k], pd.Timestamp.now(tz="UTC"), True); assert bool(s["open"]) == bool(want[k])
