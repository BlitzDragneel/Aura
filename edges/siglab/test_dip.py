import importlib.util
from pathlib import Path
import numpy as np, pandas as pd
from edges.siglab import dip


def world(tail):
    c = np.r_[np.linspace(20000, 25000, 260), tail]; d = pd.bdate_range(end="2026-06-26", periods=len(c)).strftime("%Y-%m-%d")
    return pd.DataFrame(dict(o=c, h=c + 60, l=c - 60, c=c), index=d)


def go(tmp, x, k, box, hhmm="16:16", end="16:00", bars=lambda: 1 / 0):
    y = x.iloc[:k]; at = lambda t: pd.Timestamp(f"{y.index[-1]} {t}", tz="America/New_York").tz_convert("UTC")
    return dip.main(tmp, at(hhmm), lambda s: (y, at(end)), box.append, bars)


def test_buy_hold_sell_once_and_reaches_signal_channel(tmp_path):
    x = world([24900, 24800, 24700, 24650, 25100]); n = len(x); box = []
    J = go(tmp_path, x, n - 3, box); assert not box and J["NAS100"]["open"] is None      # only two lower closes
    J = go(tmp_path, x, n - 2, box); go(tmp_path, x, n - 2, box, "16:31"); assert len(box) == 1 and "NAS100 BUY" in box[0] and "check this first" in box[0] and "gap past the stop" in box[0] and "skip this one" in box[0] and "before 5pm New York" in box[0] and "evening" not in box[0] and J["US30"]["open"]["sent"] is False
    go(tmp_path, x, n - 1, box); assert len(box) == 1
    J = go(tmp_path, x, n, box); assert len(box) == 2 and "closed: SELL NOW" in box[1] and J["NAS100"]["closed"][0]["net_pct"] > 0
    p = Path(__file__).resolve().parents[2] / "omega/live_api/omega_live/alerts.py"; src = p.read_text(); a = src.index("def kind"); ns = {}
    exec(src[a:src.index("\ndef ", a + 5)], ns); assert [ns["kind"](b) for b in box] == ["signal", "signal"]


def test_timing_half_day_and_trend_filter(tmp_path):
    x = world([24900, 24800, 24700]); n = len(x)
    for k, (t, e, want) in enumerate([("16:01", "16:00", 0), ("16:16", "16:00", 1), ("16:50", "16:00", 1), ("16:51", "16:00", 0), ("16:55", "16:00", 0), ("17:20", "16:00", 0), ("19:45", "16:00", 0), ("13:51", "13:00", 0), ("17:20", "13:00", 0), ("13:16", "13:00", 1), ("13:16", "16:00", 0)]):
        box = []; d = tmp_path / str(k); d.mkdir(); go(d, x, n, box, t, e); assert len(box) == want, (t, e)
    y = world([]); y["c"] = y.c.values[::-1]; y["l"] = y.c - 60; y["h"] = y.c + 60; box = []; go(tmp_path, y, len(y), box); assert not box       # downtrend: no buy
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


# 25 Dec 2026: the price at the minute each message goes out, beside the close
def future(day, start="09:30", end="16:59", base=25000., step=1., drop=()):
    """one-minute bars of a future that gains `step` a minute; it trades 300 points over the index"""
    i = pd.date_range(f"{day} {start}", f"{day} {end}", freq="1min", tz="America/New_York").tz_convert("UTC"); o = base + 300 + step * np.arange(len(i))
    b = pd.DataFrame(dict(o=o, c=o + step), index=i); return b.drop([pd.Timestamp(f"{day} {d}", tz="America/New_York").tz_convert("UTC") for d in drop])


def trade_with(tmp, bars_buy, bars_sell, sell_at="16:20"):
    x = world([24900, 24800, 24700, 24650, 25100]); n = len(x); box = []
    go(tmp, x, n - 2, box, bars=lambda: 1 / 0); go(tmp, x, n - 2, box, "16:46", bars=bars_buy)
    J = go(tmp, x, n, box, sell_at); J = go(tmp, x, n, box, "16:50", bars=bars_sell); return x, box, J["NAS100"]["closed"][0], J


def test_message_minute_prices_are_kept_and_scored_beside_the_close(tmp_path):
    x = world([24900, 24800, 24700, 24650, 25100]); n = len(x); d1, d2 = x.index[n - 3], x.index[n - 1]
    f1, f2 = future(d1), future(d2)
    x, box, t, J = trade_with(tmp_path, lambda: f1, lambda: f2)
    at = lambda f, d, h: f.index.get_loc(pd.Timestamp(f"{d} {h}", tz="America/New_York").tz_convert("UTC"))
    a = t["entry"] * f1.o.iloc[at(f1, d1, "16:16")] / f1.c.iloc[at(f1, d1, "15:59")]; b = t["exit"] * f2.o.iloc[at(f2, d2, "16:20")] / f2.c.iloc[at(f2, d2, "15:59")]
    assert t["entry"] == 24700. and abs(t["msg_price"] - a) < .06 and a > t["entry"] and abs(t["exit_msg_price"] - b) < .06 and t["exit"] == 25100.
    k = (pd.Timestamp(d2) - pd.Timestamp(d1)).days
    assert abs(t["net_msg_pct"] - (b / a - 1 - dip.COST - dip.FIN * k) * 100) < .011 and len(box) == 2
    assert "minute their message went out: 1," in (tmp_path / "siglab/DIP.md").read_text() and "msg_at" not in J["US30"]["closed"][0]          # US30 sends no message


def test_no_price_is_ever_put_in_and_the_messages_and_the_record_stay_the_same(tmp_path):
    x = world([24900, 24800, 24700, 24650, 25100]); n = len(x); d1, d2 = x.index[n - 3], x.index[n - 1]; R = {}
    odd = lambda: pd.concat([future(d1, end="16:15"), pd.DataFrame(dict(o=[1.], c=[1.]), index=[pd.Timestamp(f"{d1} 16:16:23", tz="America/New_York").tz_convert("UTC")])])
    ways = dict(good=(lambda: future(d1), lambda: future(d2)), dead=(lambda: 1 / 0, lambda: 1 / 0), empty=(lambda: pd.DataFrame(dict(o=[], c=[])),) * 2, hole=(lambda: future(d1, drop=["16:16"]), lambda: future(d2)),
                no_close=(lambda: future(d1, drop=["15:59"]), lambda: future(d2)), late=(odd, lambda: 1 / 0))
    for w, (a, b) in ways.items():
        (tmp_path / w).mkdir(); _, box, t, J = trade_with(tmp_path / w, a, b); R[w] = box, {k: v for k, v in t.items() if "msg" not in k}, t
    assert all(R[w][:2] == R["good"][:2] for w in ways)                          # same messages, same closes, same score
    assert all("msg_price" not in R[w][2] and "net_msg_pct" not in R[w][2] for w in ways if w != "good")
    assert "could not be read" in R["hole"][2]["msg_note"] and "could not be read" in R["no_close"][2]["msg_note"] and "exit_msg_price" in R["hole"][2]
    assert "msg_note" not in R["dead"][2] and "msg_note" not in R["late"][2]     # still asked for on later runs
    assert "1 could not be read" in (tmp_path / "hole/siglab/DIP.md").read_text() and "1 not read yet" in (tmp_path / "dead/siglab/DIP.md").read_text()
    J = dip.main(tmp_path / "dead", pd.Timestamp(f"{d2} 12:00", tz="UTC") + pd.Timedelta("9D"), bars=lambda: 1 / 0); assert "could not be read" in J["NAS100"]["closed"][0]["msg_note"] and "exit_msg_note" in J["NAS100"]["closed"][0]


def test_a_minute_missed_that_evening_is_read_on_a_later_run_and_a_stop_fills_at_the_stop(tmp_path):
    x = world([24900, 24800, 24700, 20000]); n = len(x); d = x.index[n - 2]; box = []
    go(tmp_path, x, n - 1, box, "16:50"); J = dip.main(tmp_path, pd.Timestamp(f"{d} 23:00", tz="America/New_York").tz_convert("UTC"), bars=lambda: future(d)); assert J["NAS100"]["open"]["msg_price"] > J["NAS100"]["open"]["entry"]
    t = go(tmp_path, x, n, box)["NAS100"]["closed"][0]; assert "safety stop" in t["why"] and t["exit_msg_price"] == t["exit"] and t["net_msg_pct"] < t["net_pct"]
    before = (tmp_path / "siglab/dip.json").read_text(); dip.main(tmp_path, pd.Timestamp(f"{x.index[n - 1]} 23:00", tz="America/New_York").tz_convert("UTC"), bars=lambda: 1 / 0); assert (tmp_path / "siglab/dip.json").read_text() == before


def test_old_trades_without_a_message_minute_are_left_alone(tmp_path):
    (tmp_path / "siglab").mkdir(); old = dict(NAS100=dict(open=None, closed=[dict(day="2026-01-05", entry=1., stop_pts=1, sent=True, exit=2., exit_day="2026-01-07", net_pct=1., why="x")], last="2026-01-07"))
    import json; f = tmp_path / "siglab/dip.json"; f.write_text(json.dumps(old)); dip.main(tmp_path, pd.Timestamp("2026-01-10 12:00", tz="UTC"), bars=lambda: 1 / 0); assert json.loads(f.read_text()) == old
