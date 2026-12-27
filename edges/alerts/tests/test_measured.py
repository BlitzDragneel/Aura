"""The measured rate stands in place of the stated chance, always with its count, and never on too few readings."""
import json

from edges.alerts import measured, notify, plans


def rows(n, said, came, days=30):
    return [(f"2026-12-{i % days:02d}", said, i % 100 < came * 100) for i in range(n)]


def test_uses_readings_like_it_then_all_then_none():
    r = rows(200, .6, .5) + rows(200, .3, .1)
    m = measured.rate(r, .6)
    assert m["like"] and m["n"] == 200 and m["rate"] == .5 and m["all"] == .3
    m = measured.rate(r, .9)
    assert not m["like"] and m["n"] == 400 and m["rate"] == .3
    assert measured.rate(rows(99, .6, .5), .6)["rate"] is None                    # one short of 100
    assert measured.rate(rows(500, .6, .5, days=19), .6)["rate"] is None          # many readings, too few days
    assert measured.rate([], .6) == dict(rate=None, n=0, like=False, all=None, all_n=0)


def test_too_few_says_only_the_count():
    t = measured.big_move(measured.rate(rows(40, .3, .5), .3), "4 h")
    assert "40" in t and "%" not in t
    assert "%" not in measured.watch(dict(watch_readings=99, big_move_rate_when_watch=.4, big_move_rate_otherwise=.1))
    assert "%" not in measured.watch(None)


def test_watch_and_morning_read_show_what_came(tmp_path):
    f = open(tmp_path / "scores-2026-12.jsonl", "w")
    for d, p, big in rows(300, .58, .08):
        f.write(json.dumps(dict(t=d + "T00:00", horizon="day", watch=True, p=p, big=big)) + "\n")
    f.write("broken line\n" + json.dumps(dict(t="2026-12-01T00:00", horizon="hold", p=None, big=True)) + "\n"); f.close()
    m = measured.rate(measured.desk_rows(tmp_path, "day"), .58)
    s = dict(asset="XAG", name="Silver", read=dict(price=42.7, scouts=dict(day=dict(horizon="4 h", p_big_move=.58, measured=m))),
             horizons=dict(day=dict(state="WATCH", reasons=[""])), forward=dict(day=dict(watch_readings=250, big_move_rate_when_watch=.084, big_move_rate_otherwise=.148)))
    t = notify.changes(s, {})[0]
    assert "8% of 250" in t and "15% at other times" in t and "likely" not in t and "58%" not in t
    s["horizons"]["day"]["reasons"] = [f"scout: top of its range, direction unknown; {measured.big_move(m, '4 h')}"]
    t = notify.changes(s, {})[0]
    assert "8% of 300" in t and "other times" not in t and t.count("irection unknown") == 1                                 # one rate a message
    t = notify.summary([s])
    assert "8% of 300" in t and "58%" not in t and "chance" not in t


def test_upscout_plan(tmp_path, monkeypatch):
    monkeypatch.setenv("OMEGA_BOTS_HOME", str(tmp_path / "home"))
    note = "p_up_move 0.311 >= top-2% threshold 0.284"
    assert plans.order_why("upscout_watch", note).endswith("24 hours")            # no record there: the plan still stands, without a rate
    (tmp_path / "scouts").mkdir()

    def write(n):
        with open(tmp_path / "scouts" / "predictions.csv", "w") as g:
            g.write("time,sym,p_up_move,flag_up_move,y_up_move\n")
            for d, p, came in rows(n, .31, .15):
                g.write(f"{d}T00:00,BTCUSDT,{p},1,{float(came)}\n")
            g.write("2026-12-27T00:00,BTCUSDT,0.3,1,\n2026-12-27T00:00,ETHUSDT,0.1,0,1.0\n")      # not over yet; not a pick
    write(53)
    t = plans.order_why("upscout_watch", note)
    assert "Only 53" in t and "31%" not in t and "chance" not in t
    write(300)
    t = plans.order_why("upscout_watch", note)
    assert "15% of its 300" in t and "31%" not in t


def test_scoreboard_says_what_came(tmp_path):
    import pandas as pd

    from edges.scouts import live
    d = pd.DataFrame([dict(time=t + "T00:00:00+00:00", sym="BTCUSDT", close=1., sig24=.02, source="okx-swap", p_up_move=p, flag_up_move=0, p_down_move=.05, flag_down_move=0,
                           p_turn_up=0., flag_turn_up=0, p_turn_down=0., flag_turn_down=0, fwd=.0, y_up_move=float(c), y_down_move=0.) for t, p, c in rows(300, .25, .08) + rows(50, .4, .5)])
    live.board(d, dict(trained_to="2026-12-01"), str(tmp_path))
    t = (tmp_path / "SCOUTS.md").read_text()
    assert "| UpScout | 20% to 30% | 8.0% | 300 |" in t and "over 30%" not in t
