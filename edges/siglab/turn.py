"""Turn-of-the-month paper record (plan edges/plans/E198_turn_paper.md). Paper only: it never sends a message. The rule is a calendar rule, so each run rebuilds
the trades from daily closes and keeps the time each was first logged. Booked at the closes, as tested; the opens that followed are kept beside them
(`next_open`, `exit_next_open`, `net_open_pct`), to show what a late order would have made. The days are known ahead, so an order placed ahead for the close gets the close. Writes siglab/turn.json and siglab/TURN.md. Usage: python -m edges.siglab.turn <state_dir>"""
import json
import sys
from pathlib import Path

import pandas as pd
from pandas.tseries.holiday import (AbstractHolidayCalendar, GoodFriday, Holiday, USLaborDay, USMartinLutherKingJr, USMemorialDay, USPresidentsDay, USThanksgivingDay,
                                    nearest_workday, sunday_to_monday)

from edges.lead.e193_index_dip_daily import COST, FIN
from edges.siglab.dip import MK, after, fetch

START = "2026-12-24"


class NYSE(AbstractHolidayCalendar):
    rules = [Holiday("New Year", month=1, day=1, observance=sunday_to_monday), USMartinLutherKingJr, USPresidentsDay, GoodFriday, USMemorialDay, Holiday("Juneteenth", month=6, day=19, start_date="2022-01-01", observance=nearest_workday),
             Holiday("July 4", month=7, day=4, observance=nearest_workday), USLaborDay, USThanksgivingDay, Holiday("Christmas", month=12, day=25, observance=nearest_workday)]


def sessions(a, b):
    d = pd.bdate_range(a, b); return d.difference(NYSE().holidays(a, b))


def windows(start, today):
    """(entry day, exit day) for each month end with an entry from `start` to `today`"""
    d = sessions(pd.Timestamp(start).replace(day=1), pd.Timestamp(today) + pd.Timedelta(days=70)); out = []; per = d.to_period("M")
    for m in per.unique()[:-1]:
        cur, nxt = d[per == m], d[per == m + 1]
        if len(cur) > 4 and len(nxt) > 2 and pd.Timestamp(start) <= cur[-5] <= pd.Timestamp(today):
            out.append((f"{cur[-5]:%Y-%m-%d}", f"{nxt[2]:%Y-%m-%d}"))
    return out


def main(state, now=None, get=fetch):
    now = now or pd.Timestamp.now(tz="UTC"); root = Path(state) / "siglab"; root.mkdir(parents=True, exist_ok=True); f = root / "turn.json"
    J = json.loads(f.read_text()) if f.exists() else {}; ny = now.tz_convert("America/New_York"); today = f"{ny:%Y-%m-%d}"
    if ny.weekday() > 4 or not 13 <= ny.hour <= 16:
        return J
    for m, (sym, _) in MK.items():
        s = J.setdefault(m, dict(last=None, trades=[]))
        if s["last"] == today:
            continue
        try:
            x, end = get(sym)
        except Exception as ex:
            print("turn", m, type(ex).__name__); continue
        if not len(x) or x.index[-1] != today or (now - end) < pd.Timedelta("15min"):
            continue
        old = {t["day"]: t for t in s["trades"]}; T = []
        for a, b in windows(START, today):
            if a not in x.index and a not in old:                         # a trade once logged stays, also when its first bar is missing or has aged out
                continue
            t = old.get(a) or dict(day=a, exit_day=b, entry=round(float(x.c[a]), 1), logged=str(now)[:16])
            if "net_pct" not in t and b in x.index:
                g = float(x.c[b]) / t["entry"] - 1; n = (pd.Timestamp(b) - pd.Timestamp(a)).days; t.update(exit=round(float(x.c[b]), 1), net_pct=round((g - COST - FIN * n) * 100, 2))
            for day, k in ((a, "next_open"), (b, "exit_next_open")):
                if k not in t and after(x, day):
                    t[k + "_day"], t[k] = after(x, day)
            if "net_open_pct" not in t and "next_open" in t and "exit_next_open" in t:
                n = (pd.Timestamp(t["exit_next_open_day"]) - pd.Timestamp(t["next_open_day"])).days
                t["net_open_pct"] = round((t["exit_next_open"] / t["next_open"] - 1 - COST - FIN * n) * 100, 2)
            T.append(t)
        s.update(last=today, trades=T)
    tmp = f.with_suffix(".tmp"); tmp.write_text(json.dumps(J, indent=1)); tmp.replace(f)
    L = ["# Turn of the month (paper only)", "", "Buy 4 trading days before month end, sell on the 3rd trading day of the new month.", ""]
    for m, s in J.items():
        C = [t["net_pct"] for t in s["trades"] if "net_pct" in t]
        L += [f"- **{m}**: {len(C)} closed" + (f", {sum(v > 0 for v in C)} won, {sum(C):+.1f}% in total" if C else "") + "".join(f"; open since {t['day']} at {t['entry']:,}, out on {t['exit_day']}" for t in s["trades"] if "net_pct" not in t)]
    (root / "TURN.md").write_text("\n".join(L) + "\n"); return J


if __name__ == "__main__":
    main(sys.argv[1])
