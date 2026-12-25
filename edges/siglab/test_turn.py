import pandas as pd
from edges.siglab import turn


def test_calendar_and_windows():
    d = turn.sessions("2026-12-20", "2027-01-10").strftime("%m-%d").tolist(); assert "12-25" not in d and "01-01" not in d and "12-24" in d
    assert turn.windows("2026-12-24", "2026-12-24") == [("2026-12-24", "2027-01-06")]
    assert turn.windows("2026-12-24", "2027-02-01")[1] == ("2027-01-25", "2027-02-03")


def test_opens_then_closes_once(tmp_path):
    days = turn.sessions("2026-12-01", "2027-01-08").strftime("%Y-%m-%d"); x = pd.DataFrame(dict(c=[100. + i for i in range(len(days))]), index=days)
    def go(day, t="16:20", e="16:00"):
        at = lambda h: pd.Timestamp(f"{day} {h}", tz="America/New_York").tz_convert("UTC"); return turn.main(tmp_path, at(t), lambda s: (x[:day], at(e)))
    assert go("2026-12-23")["NAS100"]["trades"] == []
    J = go("2026-12-24", "13:20", "13:00"); assert J["NAS100"]["trades"][0]["day"] == "2026-12-24" and "net_pct" not in J["NAS100"]["trades"][0]
    J = go("2027-01-07"); t = J["NAS100"]["trades"]; assert len(t) == 1 and t[0]["exit"] == x.c["2027-01-06"] and t[0]["logged"].startswith("2026-12-24")   # a missed day still closes at the right price
    assert "1 closed" in (tmp_path / "siglab/TURN.md").read_text()


def test_the_opens_that_followed_are_kept_beside_the_closes(tmp_path):
    days = turn.sessions("2026-12-01", "2027-01-08").strftime("%Y-%m-%d"); x = pd.DataFrame(dict(c=[100. + i for i in range(len(days))]), index=days); x["o"] = x.c - .5
    def go(day):
        at = lambda h: pd.Timestamp(f"{day} {h}", tz="America/New_York").tz_convert("UTC"); return turn.main(tmp_path, at("16:20"), lambda s: (x[:day], at("16:00")))["NAS100"]["trades"][0]
    assert "next_open" not in go("2026-12-24")
    assert go("2026-12-28")["next_open"] == x.o["2026-12-28"]
    t = go("2027-01-06"); assert "net_pct" in t and "net_open_pct" not in t
    t = go("2027-01-07"); assert t["net_open_pct"] == round((x.o["2027-01-07"] / x.o["2026-12-28"] - 1 - turn.COST - turn.FIN * 10) * 100, 2) and t["entry"] == x.c["2026-12-24"]


def test_a_logged_trade_stays_when_its_first_bar_is_missing(tmp_path):
    days = turn.sessions("2026-12-01", "2027-01-08").strftime("%Y-%m-%d"); x = pd.DataFrame(dict(o=1., c=[100. + i for i in range(len(days))]), index=days)
    def go(day, y):
        at = lambda h: pd.Timestamp(f"{day} {h}", tz="America/New_York").tz_convert("UTC"); return turn.main(tmp_path, at("16:20"), lambda s: (y[:day], at("16:00")))["NAS100"]["trades"]
    first = go("2026-12-24", x)[0]; gone = x.drop("2026-12-24")
    assert go("2026-12-29", gone)[0]["logged"] == first["logged"]
    t = go("2027-01-06", gone)[0]; assert t["entry"] == first["entry"] and t["exit"] == x.c["2027-01-06"]
