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


# Astra's review of 25 Dec 2026: missed runs, the next open, and the fall from the best point
def old_exit(p, x):
    """the exit as it was, looking at the newest day only"""
    c = float(x.c.iloc[-1]); held = len(x) - 1 - x.index.get_loc(p["day"]); stop = p["entry"] - p["stop_pts"]; hit = x[(x.index > p["day"]) & (x.l <= stop)]
    if len(hit):
        return x.index[-1], min(stop, float(hit.o.iloc[0])), "the safety stop was reached"
    if c > x.s5.iloc[-1] or held >= 10:
        return x.index[-1], c, "it closed back above its 5-day average" if c > x.s5.iloc[-1] else "10 days are up"


def walk(seed, n=520):
    g = np.random.default_rng(seed); c = 20000 * np.exp(np.cumsum(g.normal(.0004, .013, n))); o = np.r_[c[0], c[:-1]] * (1 + g.normal(0, .004, n))
    return pd.DataFrame(dict(o=o, h=np.maximum(o, c) * 1.003, l=np.minimum(o, c) * .997, c=c), index=pd.bdate_range("2025-01-02", periods=n).strftime("%Y-%m-%d"))


def test_same_exits_as_before_when_no_run_is_missed_and_right_ones_when_some_are():
    from edges.lead.e193_index_dip_daily import prep
    n = stops = 0
    for seed in range(12):
        x = prep(walk(seed))
        for i in range(210, len(x) - 12, 9):
            p = dict(day=x.index[i], entry=float(x.c.iloc[i]), stop_pts=1.2 * float(x.atr.iloc[i])); want = None
            for k in range(i + 1, i + 12):
                want = old_exit(p, x.iloc[:k + 1]); assert dip.leave(p, x.iloc[:k + 1]) == want
                if want:
                    break
            assert dip.leave(p, x.iloc[:i + 12]) == want                 # every run in between missed: same day, price and reason
            n += 1; stops += "stop" in want[2]
    assert n > 300 and stops > 30


def test_a_missed_stop_keeps_its_own_day_and_nights(tmp_path):
    x = world([24900, 24800, 24700, 20000, 19900, 19800]); n = len(x); box = []
    go(tmp_path, x, n - 3, box); t = go(tmp_path, x, n, box)["NAS100"]["closed"][0]                   # the two runs in between never came
    assert (t["exit_day"], t["seen_day"]) == (x.index[-3], x.index[-1]) and "I missed that day" in box[1]
    nights = (pd.Timestamp(x.index[-3]) - pd.Timestamp(t["day"])).days
    assert t["net_pct"] == round((min(t["entry"] - t["stop_pts"], 20000) / t["entry"] - 1 - dip.COST - dip.FIN * nights) * 100, 2)


def test_a_missed_close_above_the_average_still_sells_that_day(tmp_path):
    x = world([24900, 24800, 24700, 25100, 24600]); n = len(x); box = []
    go(tmp_path, x, n - 2, box); t = go(tmp_path, x, n, box)["NAS100"]["closed"][0]
    assert t["exit_day"] == x.index[-2] and t["exit"] == 25100 and "message is late" in box[1]


def test_the_next_opens_are_kept_beside_the_closes(tmp_path):
    x = world([24900, 24800, 24700, 25100, 25200]); x["o"] = x.c.shift(1).fillna(x.c.iloc[0]) + 40; n = len(x); box = []
    assert go(tmp_path, x, n - 2, box)["NAS100"]["open"]["next_open"] is None
    t = go(tmp_path, x, n - 1, box)["NAS100"]["closed"][0]; assert t["next_open"] == 24740 and t["exit_next_open"] is None and "net_open_pct" not in t
    J = go(tmp_path, x, n, box); t = J["NAS100"]["closed"][0]; d = (pd.Timestamp(x.index[-1]) - pd.Timestamp(x.index[-2])).days
    assert t["exit_next_open"] == 25140 and t["net_open_pct"] == round((25140 / 24740 - 1 - dip.COST - dip.FIN * d) * 100, 2)
    assert t["entry"] == 24700 and t["exit"] == 25100 and "next open: 1" in (tmp_path / "siglab/DIP.md").read_text()


def test_fall_is_measured_from_the_best_point():
    C = [dict(net_pct=v, sent=True) for v in (10., -9., -9., 2.)] + [dict(net_pct=-50., sent=False)]
    assert dip.worst_fall(C) == -18. and dip.worst_fall([]) == 0.          # the running total is -6%, so the pause as planned stays off


# Astra's second review of 25 Dec 2026
def test_an_older_trade_still_gets_its_open_and_a_wrong_open_is_never_taken():
    x = world([24900, 24800, 24700, 25100, 25200, 25000]); x["o"] = x.c + 7.; D = list(x.index)
    T = lambda a, b: dict(day=D[a], entry=24700., stop_pts=900, sent=True, exit=25100., exit_day=D[b], net_pct=1.5, why="10 days are up", next_open=None, exit_next_open=None)
    s = dict(open=None, closed=[T(-6, -5), T(-4, -3)]); y = x.copy(); y.loc[D[-5], "o"] = np.nan
    dip.opens(s, y); assert s["closed"][0]["next_open"] is None and "net_open_pct" not in s["closed"][0] and s["closed"][1]["net_open_pct"]      # its open is missing: not the day after instead
    dip.opens(s, x); assert s["closed"][0]["next_open"] == x.o[D[-5]] and s["closed"][0]["net_open_pct"]
    s = dict(open=None, closed=[T(-6, -5)]); dip.opens(s, x.iloc[-3:]); assert s["closed"][0]["next_open"] is None                               # bars that start later can't tell


def test_an_open_below_the_stop_is_not_bought(tmp_path):
    x = world([24900, 24800, 24700, 23000, 23100]); x["o"] = x.c; n = len(x); box = []
    go(tmp_path, x, n - 2, box); J = go(tmp_path, x, n - 1, box); go(tmp_path, x, n, box); t = J["NAS100"]["closed"][0]
    assert t["entry"] - t["stop_pts"] > 23000 and "not bought" in t["open_note"] and "net_open_pct" not in t and t["net_pct"] < -1      # the judged result still takes the loss
    assert "1 not bought, opened below the stop" in (tmp_path / "siglab/DIP.md").read_text() and "still without" not in (tmp_path / "siglab/DIP.md").read_text()


def test_the_buy_message_shows_entry_stop_and_three_guides_and_changes_no_trade(tmp_path, monkeypatch):
    x = world([24900, 24800, 24700, 24650, 25100]); n = len(x); box = []
    J = go(tmp_path, x, n - 2, box); p = J["NAS100"]["open"]; m = box[0]
    tp = [float(l.split("about ")[1].split(" ")[0].replace(",", "")) for l in m.split("\n") if l.startswith("TP")]
    a = float(dip.prep(x.iloc[:n - 2].copy()).atr.iloc[-1])
    assert len(tp) == 3 and all(abs(v - (p["entry"] + .75 * a * k)) <= .51 for k, v in zip((1, 2, 3), tp)) and m.count("(guide)") == 3
    assert f"\nSL {p['stop_pts']:,} points" in m and "the rule's own" in m and "Time out: the 10th" in m and "What really closes it: the first day that closes above its 5-day average" in m and "TP: none" not in m
    assert not any("tp" in k.lower() for k in p)                                  # nothing of it is kept in the book
    a, b = tmp_path / "a", tmp_path / "b"; a.mkdir(); b.mkdir()                   # another step gives other words and the same trades
    for d, s in ((a, .75), (b, 5.)):
        monkeypatch.setattr(dip, "STEP", s)
        for k in range(n - 4, n + 1):
            go(d, x, k, [])
    assert (a / "siglab/dip.json").read_text() == (b / "siglab/dip.json").read_text() and '"exit"' in (a / "siglab/dip.json").read_text()
