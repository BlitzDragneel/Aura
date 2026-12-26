"""Month-end bond buying on paper, in a book of its own (books/month_end_bonds.json).

Rule, frozen 24 Dec 2026 (published idea, Hartley and Schwarz 2019: big funds must buy bonds as each month closes): buy US government bonds at the close 5 trading
days before the month's last trading day, sell at that last close. Four funds as one trade, a quarter each: IEF, TLT, IEI, TLH. Bought in cash, 0.03% costs.
Tested: 2007 to 2019 +0.31% a month (t 4.3), 2020 to 2026 +0.24% (t 2.0), 57% to 68% won. Plan and checks: trading-research/daily_book/plans/PLAN_WHEN_SHARES_FALL.md.
Looked at once, at 24 finished months. That is too few to prove it; it can show it broken. No stop, no size, no real money.
Both days are known long before, so an order placed ahead for the close gets the close: that is the judged result. Each trade also keeps the price of a buy made
late, for all four funds: traded once the close was final, within the hour, or else the next session's open (`reach_entries_from`). The sale is always at the month's
last close, in both scores: held one night longer, to the next open, the gain is gone (trading-research/causes/RESULTS_CAUSES.md). A buy seen more than 60 minutes late is missed, not counted.

OTHER, added 26 Dec 2026 after the unchanged rule passed on four bond funds it was never chosen on (trading-research/tonight/RESULTS_TONIGHT.md): LQD, MBB, TIP, MUB, in a book of its own
(books/month_end_other_bonds.json). 2007 to 2019 +0.19% a month (t 4.7), 2020 to 2026 +0.20% (t 2.6). It is the same bet on the same days as the first four, not a second edge.

  python -m edges.bots.month_end_bonds <state_dir>
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import pandas as pd

from edges.alerts import plans
from edges.bots.weak_close import REACH, SETTLE, get, had, next_open, said, score
from edges.siglab.turn import sessions

FUNDS, SPREAD, START, LOOK_AT = ("IEF", "TLT", "IEI", "TLH"), 3e-4, "2026-12-24", 24
RULE, TITLE, NAME = "month_end_bonds", "Month-end bonds", "US government bonds"
GOV = dict(rule=RULE, title=TITLE, name=NAME, funds=FUNDS, lead="TLT", what="US government bonds", start=START)
OTHER = dict(rule="month_end_other_bonds", title="Month-end bonds, other kinds", name="Other US bond funds", funds=("LQD", "MBB", "TIP", "MUB"), lead="LQD", what="US company, home loan, inflation and town bonds", start="2026-12-27")


def window(day):
    """(buy day, sell day) of the month `day` is in"""
    a = pd.Timestamp(day).replace(day=1)
    s = sessions(a, a + pd.offsets.MonthEnd(0))
    return f"{s[-6]:%Y-%m-%d}", f"{s[-1]:%Y-%m-%d}"


def prices(day, now, get, funds=FUNDS):
    """closes of `day` for all four funds, or None when one of them isn't final yet"""
    c = {}
    for f in funds:
        d, end, _ = get(f)
        if day not in d.index:
            return None
        if day == f"{end.tz_convert('America/New_York'):%Y-%m-%d}":
            if now < end + pd.Timedelta(minutes=SETTLE):
                return None
        else:
            end = pd.Timestamp(f"{day} 16:00", tz="America/New_York").tz_convert("UTC")
        c[f] = float(d.c[day])
    return c, end


def fill(J, now, get, funds=FUNDS):
    """put in the price of a buy made late, all four funds from the same source. Once written it is never changed. The sale needs none: it is at the last close"""
    for t in [t for t in J["open"] + J["closed"] if "reach_entries_from" in t and not t.get("reach_entries")]:
        day, got = t["day"], {f: get(f) for f in funds}
        end = {f: e if day == f"{e.tz_convert('America/New_York'):%Y-%m-%d}" else pd.Timestamp(f"{day} 16:00", tz="America/New_York").tz_convert("UTC") for f, (_, e, _) in got.items()}
        px, src = {f: had(q, end[f], now) for f, (_, _, q) in got.items()}, "after the close"
        if None in px.values():
            nxt, src = {f: next_open(d, day, now) if day in d.index else None for f, (d, _, _) in got.items()}, "next open"
            px = {f: v and v[0] for f, v in nxt.items()}
        if None not in px.values():
            t.update(reach_entries=px, reach_entries_from=src)
    for t in J["closed"]:
        if "reach_entries_from" in t and t.get("reach_entries") and t.get("reach_exits") and t.get("reach_result") is None:
            t["reach_result"] = net(t["reach_entries"], t["reach_exits"])


def unpriced(closed):
    """said beside the score, so a trade without a price is seen and not quietly left out"""
    n = sum(t.get("reach_result") is None for t in closed)
    return f" ({n} of {len(closed)} finished trades still without a price, not in this score)" if n else ""


def net(a, b):
    return round(100 * (sum(b[f] / a[f] for f in a) / len(a) - 1 - SPREAD), 3)


def text(J, now, k=GOV):
    p = J["open"][0] if J["open"] else None
    buy, sell = window(now.tz_convert("America/New_York").strftime("%Y-%m-%d"))
    return "\n".join([f"# {k['title']}, on paper", "", f"Updated {now:%Y-%m-%d %H:%M} UTC. No real money. Buy {k['what']} ({', '.join(k['funds'])}) 5 trading days before the month's last trading day, sell at the last close.", "",
                      f"- This month: buy at the close of {buy}, sell at the close of {sell}", f"- Open: {'bought ' + p['day'] if p else 'nothing'}", f"- Finished: {said(score(J['closed']))}",
                      f"- The same when the buy is late (after the close or at the next open), sold at the last close: {said(score(J['closed'], 'reach_result'))}{unpriced(J['closed'])}", f"- Buys missed because the job ran late: {len(J['missed'])}", f"- Looked at once, at {LOOK_AT} finished months.", ""])


def main(state, now=None, get=get, k=GOV):
    now = now or pd.Timestamp.now(tz="UTC")
    root = Path(state) / "books"
    root.mkdir(parents=True, exist_ok=True)
    f = root / f"{k['rule']}.json"
    J = json.loads(f.read_text(encoding="utf-8")) if f.exists() else dict(rule=k["rule"], title=k["title"], open=[], closed=[], missed=[])
    was, ny = json.dumps(J), now.tz_convert("America/New_York")
    today = f"{ny:%Y-%m-%d}"
    buy, sell = window(today)
    try:
        p = J["open"][0] if J["open"] else None
        if p and today >= p["sell_day"]:
            got = prices(p["sell_day"], now, get, k["funds"])
            if got:
                c, end = got
                J["closed"].append(dict(p, exits=c, exit=c[k["lead"]], exit_day=p["sell_day"], closed=end.isoformat(), why="month end", result=net(p["entries"], c), reach_exits=c, reach_exits_from="the last close, ordered ahead",
                                        reach_result=None))
                J["open"] = []
        seen = {x["day"] for x in J["open"] + J["closed"] + J["missed"]}
        if buy >= k["start"] and buy <= today < sell and buy not in seen:
            got = prices(buy, now, get, k["funds"])
            if got:
                c, end = got
                late = (now - end) / pd.Timedelta("1min")
                if late > REACH:
                    J["missed"].append(dict(day=buy, late_min=round(late)))
                else:
                    plan = plans.make(now.isoformat(), "at the close, 5 trading days before the month's last", f"big funds have to buy {k['what']} as each month closes", "no stop: sells at the month's last close whatever the price",
                                      f"at the close of {sell}", "the whole move of one pretend position, no size set", [x["result"] for x in J["closed"]], "price should be higher at the month's last close")
                    J["open"] = [dict(plan=plan, id=f"{'monthend' if k is GOV else 'monthend-other'}-{buy}", market=k["name"], side="long", day=buy, sell_day=sell, opened=end.isoformat(), entry=c[k["lead"]], entries=c, reach_entries=None, reach_entries_from=None, stop=None, target=None,
                                      due=pd.Timestamp(f"{sell} 16:00", tz="America/New_York").tz_convert("UTC").isoformat(), seen_min_after=round(late))]
        fill(J, now, get, k["funds"])
    except Exception as e:                                              # no price: try again at the next run, never guess
        print("month-end bonds, no prices:", type(e).__name__)
    if json.dumps(J) != was or not f.exists():
        t = f.with_name(f.name + ".tmp")
        t.write_text(json.dumps(J, indent=1), encoding="utf-8")
        os.replace(t, f)
        (root / f"{k['rule'].upper()}.md").write_text(text(J, now, k), encoding="utf-8")
    return J


if __name__ == "__main__":
    for k in (GOV, OTHER):
        main(sys.argv[1], k=k)
