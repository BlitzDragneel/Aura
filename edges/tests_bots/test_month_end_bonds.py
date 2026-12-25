"""Month-end bonds: the right days, the same result as the study's sum, nothing before the close, nothing invented when late."""
import numpy as np
import pandas as pd
import pytest

from edges.bots import month_end_bonds as M
from edges.siglab.turn import sessions


def book(seed=1):
    g = np.random.default_rng(seed)
    t = sessions("2026-12-01", "2027-12-31")
    return {f: pd.DataFrame(dict(h=0., l=0., c=100 * np.exp(np.cumsum(g.normal(0, .005, len(t))))), index=t.strftime("%Y-%m-%d")) for f in M.FUNDS}


def feed(B, now):
    day = f"{now.tz_convert('America/New_York'):%Y-%m-%d}"
    end = pd.Timestamp(f"{day} 16:00", tz="America/New_York").tz_convert("UTC")
    return lambda f: (B[f][B[f].index <= day], end, (float(B[f].c[B[f].index <= day].iloc[-1]) * 1.0005, now - pd.Timedelta("1min")))


def at(s):
    return pd.Timestamp(s, tz="America/New_York").tz_convert("UTC")


def test_days():
    assert M.window("2027-01-10") == ("2027-01-22", "2027-01-29")
    assert M.window("2026-12-24") == ("2026-12-23", "2026-12-31")          # before the start, so December is left out
    assert M.window("2027-05-03") == ("2027-05-21", "2027-05-28")          # last Monday is Memorial Day


def test_a_year_equals_the_study(tmp_path):
    B = book()
    for day in B["IEF"].index[B["IEF"].index >= "2026-12-24"]:
        J = M.main(tmp_path, now=at(day + " 16:20"), get=feed(B, at(day + " 16:20")))
    want = []
    t = pd.DatetimeIndex(B["IEF"].index)
    for q in t.to_period("M").unique()[1:]:
        a = B["IEF"].index[t.to_period("M") == q]
        want.append((a[-6], a[-1], np.mean([B[f].c[a[-1]] / B[f].c[a[-6]] for f in M.FUNDS]) - 1 - 3e-4))
    assert [(x["day"], x["exit_day"]) for x in J["closed"]] == [w[:2] for w in want]
    assert [x["result"] for x in J["closed"]] == pytest.approx([100 * w[2] for w in want], abs=.001)
    assert not J["missed"] and not J["open"]


def test_not_before_the_close_not_twice_and_missed_when_late(tmp_path):
    B = book()
    now = at("2027-01-22 16:05")
    assert not M.main(tmp_path / "a", now=now, get=feed(B, now))["open"]
    now = at("2027-01-22 16:20")
    J = M.main(tmp_path / "a", now=now, get=feed(B, now))
    assert len(J["open"]) == 1 and J["open"][0]["reach_entries"]["TLT"] == pytest.approx(B["TLT"].c["2027-01-22"] * 1.0005)
    now = at("2027-01-22 16:35")
    assert M.main(tmp_path / "a", now=now, get=feed(B, now)) == J
    now = at("2027-01-25 09:00")
    J = M.main(tmp_path / "b", now=now, get=feed(B, now))
    assert not J["open"] and J["missed"][0]["day"] == "2027-01-22"


def test_no_prices_never_breaks_it(tmp_path):
    def bad(f):
        raise OSError("down")
    assert not M.main(tmp_path, now=at("2027-01-22 16:20"), get=bad)["open"]


def test_message(tmp_path):
    from edges.alerts import paper_trades as P
    B = book()
    now = at("2027-01-22 16:20")
    M.main(tmp_path, now=now, get=feed(B, now))
    out, shut = P.extra_books(tmp_path)
    msg = P.trades_text(out, [], shut, now.to_pydatetime())[0]
    assert "US government bonds long" in msg and "Month-end bonds" in msg and "no stop" in msg and "big funds" in msg and "2027-01-29" in msg
