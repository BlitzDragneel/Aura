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


def test_a_price_that_could_be_had_for_all_four_or_the_next_open(tmp_path):
    B = {f: d.assign(o=d.c * .99) for f, d in book().items()}
    def get_at(now, minute, gone=()):
        day = f"{now.tz_convert('America/New_York'):%Y-%m-%d}"
        def get(f):
            x = B[f][(B[f].index < day) | ((B[f].index == day) & (now >= at(day + " 09:30")))]
            return x, at(day + " 16:00"), None if f in gone else (1., at(f"{day} {minute}"))
        return get
    now = at("2027-01-22 16:20")
    assert M.main(tmp_path / "early", now=now, get=get_at(now, "15:58"))["open"][0]["reach_entries"] is None      # traded before the close was final
    J = M.main(tmp_path, now=now, get=get_at(now, "16:15", gone=("TLH",)))
    assert J["open"][0]["reach_entries"] is None                                                                  # one fund missing: none is booked
    now = at("2027-01-25 09:20")
    assert M.main(tmp_path, now=now, get=get_at(now, "09:19"))["open"][0]["reach_entries"] is None
    now = at("2027-01-25 09:40")
    p = M.main(tmp_path, now=now, get=get_at(now, "09:39"))["open"][0]
    assert p["reach_entries"] == {f: B[f].o["2027-01-25"] for f in M.FUNDS} and p["reach_entries_from"] == "next open"


@pytest.mark.parametrize("seen", ["2027-01-29 16:20", "2027-02-01 09:40", "2027-02-01 16:20"])
def test_the_sale_is_at_the_months_last_close_never_a_night_later(tmp_path, seen):
    B = {f: d.assign(o=d.c * .99) for f, d in book().items()}
    for f in M.FUNDS:
        B[f].loc["2027-02-01", ["o", "c"]] = 1.                                                                   # a crash the night after must not touch either score
    def get_for(now):
        day = f"{now.tz_convert('America/New_York'):%Y-%m-%d}"
        return lambda f: (B[f][(B[f].index < day) | ((B[f].index == day) & (now >= at(day + " 09:30")))], at(day + " 16:00"), None)      # no quote after the close
    for now in (at("2027-01-22 16:20"), at("2027-01-25 09:40"), at(seen), at("2027-02-01 16:35")):
        J = M.main(tmp_path, now=now, get=get_for(now))
    t = J["closed"][0]
    last = {f: B[f].c["2027-01-29"] for f in M.FUNDS}
    assert len(J["closed"]) == 1 and t["exit_day"] == "2027-01-29" and t["exits"] == last == t["reach_exits"]
    assert t["result"] == M.net({f: B[f].c["2027-01-22"] for f in M.FUNDS}, last)
    assert t["reach_result"] == M.net({f: B[f].o["2027-01-25"] for f in M.FUNDS}, last)


def test_an_older_month_without_a_price_is_still_asked_for():
    B = {f: d.assign(o=d.c * .99) for f, d in book().items()}
    old = lambda a, b: dict(day=a, exit_day=b, result=1., entries={}, exits={}, reach_entries=None, reach_entries_from=None, reach_exits={f: B[f].c[b] for f in M.FUNDS}, reach_result=None)
    J = dict(open=[], closed=[old("2027-01-22", "2027-01-29"), old("2027-02-19", "2027-02-26")])
    now = at("2027-03-01 09:40")
    M.fill(J, now, lambda f: (B[f][B[f].index <= "2027-03-01"], at("2027-03-01 16:00"), None))
    assert [t["reach_result"] for t in J["closed"]] == [M.net({f: B[f].o[n] for f in M.FUNDS}, t["reach_exits"]) for n, t in zip(("2027-01-25", "2027-02-22"), J["closed"])]


def test_the_other_funds_have_a_book_of_their_own_and_the_first_is_untouched(tmp_path):
    from edges.alerts import paper_trades as P
    B = dict(book(), **{f: d * k for f, d, k in zip(M.OTHER["funds"], book(2).values(), (1, 2, 3, 4))})
    for now in (at("2027-01-22 16:20"), at("2027-01-29 16:20")):
        J = M.main(tmp_path / "a", now=now, get=feed(B, now))
        M.main(tmp_path / "b", now=now, get=feed(B, now))
        K = M.main(tmp_path / "b", now=now, get=feed(B, now), k=M.OTHER)
        if K["open"]:
            out, shut = P.extra_books(tmp_path / "b")
            msg = "\n".join(P.trades_text(out, [], shut, now.to_pydatetime()))
            assert "Other US bond funds long" in msg and "Month-end bonds, other kinds" in msg and "home loan" in msg and len({t["id"] for t in out}) == 2
    assert (tmp_path / "a/books/month_end_bonds.json").read_text() == (tmp_path / "b/books/month_end_bonds.json").read_text()
    want = np.mean([B[f].c["2027-01-29"] / B[f].c["2027-01-22"] for f in M.OTHER["funds"]]) - 1 - 3e-4
    assert K["closed"][0]["result"] == pytest.approx(100 * want, abs=.001) and set(K["closed"][0]["entries"]) == set(M.OTHER["funds"])
    assert J["closed"][0]["entry"] == B["TLT"].c["2027-01-22"] and K["closed"][0]["entry"] == B["LQD"].c["2027-01-22"]
