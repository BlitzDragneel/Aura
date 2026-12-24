"""HIGH RISK, ON PAPER ONLY: buys a market-wide coin crash in a pretend 50 dollar account of its own (books/fifty_crash.json). No keys, no orders.

Rule, frozen 24 Dec 2026: 29 coins. A coin crashes when its last 60 minutes fell 8 times its own usual hour (30 days). When at least a fifth of the coins (of 8 or more
that can be measured) have crashed within the last 30 minutes, buy each of them at the price of that moment, a tenth of the account each (5 dollars at least, the exchange's smallest order), hardest hit first, no borrowed money,
and sell 4 hours later. No stop. 0.5% costs a round trip, because spreads are wide in a crash.
On past prices this simple form made +2.0% a crash day after costs in 2023-26 (42 days) and +2.5% in 2018-22, if it buys within 5 minutes; half of that after 30 minutes.
Those years had been looked at before, so only new crashes count. About 10 crash days a year. Compared with the other accounts from 12 crash days.

Speed is most of the gain, and the job starts only every 15 minutes. So when the middle coin's last hour is down 2 of its usual hours or more, it stays awake and looks every
minute until the next start. In past crashes that saw 9 in 10 at once. In a calm market it looks once and ends.

  python -m edges.bots.crash_watch <state_dir> [minutes awake at most, 13]
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

import numpy as np
import pandas as pd

from edges.alerts import plans as P
from edges.bots import fifty as F

NAME, TITLE = "fifty_crash", "Crash buy, HIGH RISK pretend 50"
DROP, SHARE, ABLE, SLOTS, HOLD, COST, HOT = -8., .2, 8, 10, pd.Timedelta("4h"), .005, -2.
STUDY = "no borrowed money, so it can't reach 10,000 within three years. It runs to measure the rule: about 10 crash days a year. One buy in ten sank 8% or more first"


def usual(h1):
    """the coin's usual hour: root mean square of its hourly moves over 30 days, leaving out the last hour"""
    m = np.log(h1.c).diff().dropna().iloc[-721:-1]
    return float((m ** 2).mean() ** .5) if len(m) >= 600 else None


def look(five, use):
    """one look. five: {coin: closes of the finished 5-minute bars}, use: {coin: its usual hour}. -> (coins that crashed with how hard, share, the middle coin's hour)"""
    z = {}
    for c, s in five.items():
        if use.get(c) and len(s) >= 18:
            x = np.log(s.values[-18:])
            z[c] = (x[12:] - x[:6]) / use[c]                                         # the last hour as seen at each of the last six bars
    if len(z) < ABLE:
        return {}, 0., 0.
    hit = {c: float(v.min()) for c, v in z.items() if v.min() <= DROP}
    return hit, len(hit) / len(z), float(np.median([v[-1] for v in z.values()]))


def sell_due(J, now, price):
    for p in list(J["open"]):
        if now >= pd.Timestamp(p["due"]):
            x, late = price(p["market"]), round((now - pd.Timestamp(p["due"])) / pd.Timedelta("1min"))
            p["best"], p["worst"] = max(p["best"], x), min(p["worst"], x)
            F.shut(J, p, x, now, "4 hours were up" + (f", sold {late} min late" if late > 5 else ""), COST)


def buy_crash(J, hit, share, n, use, now, price):
    held, e, res = {p["market"] for p in J["open"]}, F.equity(J), [t["result"] for t in J["closed"]]
    usd = max(e / SLOTS, F.MIN)                                                      # a tenth of 49 dollars is under the smallest order: then the smallest order, while it has the money
    for c in sorted(hit, key=hit.get):
        if c in held or len(J["open"]) >= SLOTS:
            continue
        if usd > F.equity(J) - sum(p["usd"] for p in J["open"]) + .15:               # nothing borrowed (15 cents for what the costs of this same crash took)
            x = dict(day=f"{now:%Y-%m-%d}", market=c, usd=round(usd, 2), why="no money left for the exchange's smallest order")
            if x not in J["left_out"]:
                J["left_out"].append(x)
            continue
        plan = P.make(now.isoformat(), "at once: the price of this minute", f"{share:.0%} of {n} coins crashed within half an hour, and this one fell {-hit[c]:.0f} times its usual hour. Forced selling "
                      "across the whole market often overshoots, then buyers return within hours", "no stop, only the clock: a stop here sells at the bottom", "sells after 4 hours", f"{usd:.2f} dollars of the {e:.2f} it has, nothing borrowed",
                      res, "price should be higher 4 hours later")
        x = price(c)
        F.buy(J, NAME, c, usd, x, now, now.floor("D"), plan, cost=COST)
        J["open"][-1]["due"] = (now + HOLD).isoformat()


def one(J, now, get, use):
    """one look at one moment. True while the market is falling hard enough to stay awake"""
    seen = {}

    def price(c):
        if c not in seen:
            seen[c] = float(get(c, "1m", 1).c.iloc[-1])
        return seen[c]
    sell_due(J, now, price)
    five = {}
    for c in F.COINS:
        try:
            s = get(c, "5m", 20).c
        except Exception as e:
            print("crash watch", c, "no prices:", type(e).__name__)
            continue
        if len(s) and now - s.index[-1] <= pd.Timedelta("12min"):
            five[c] = s
    hit, share, mid = look(five, use)
    J["last"] = dict(at=now.isoformat(), coins=len(five), share=round(share, 3), middle_hour=round(mid, 2))
    if share >= SHARE and not J.get("finished"):
        day = f"{now:%Y-%m-%d}"
        if day not in J["days"]:
            J["days"].append(day)
        buy_crash(J, hit, share, len(five), use, now, price)
    J["waiting"] = dict(day=f"{now:%Y-%m-%d}", list=[f"at least 6 of 29 coins fall about {(1 - np.exp(DROP * np.median(list(use.values())))) * 100:.0f}% or more within an hour (now the worst is {(1 - np.exp(min([0.] + [float(np.log(s.iloc[-1] / s.iloc[-13])) for s in five.values() if len(s) > 13]))) * 100:.1f}% down)"], more=0, none="") if use else {}
    return mid <= HOT or share >= SHARE


def main(state, awake=13., clock=None, sleep=time.sleep, get=None):
    clock = clock or (lambda: pd.Timestamp.now(tz="UTC"))
    now = begin = clock()
    if now < pd.Timestamp(F.START, tz="UTC"):
        return None
    root = Path(state) / "books"
    root.mkdir(parents=True, exist_ok=True)
    f = root / f"{NAME}.json"
    J = json.loads(f.read_text(encoding="utf-8")) if f.exists() else dict(F.fresh(NAME, TITLE, now), days=[])
    if J.get("finished"):
        return J
    J.pop("late", None)
    use, looks = {}, 0
    for c in F.COINS:
        try:
            u = usual((get or F.prices(now))(c, "1h", 722))
        except Exception as e:
            print("crash watch", c, "no history:", type(e).__name__)
            continue
        if u:
            use[c] = u
    while True:
        hot = one(J, now, get or F.prices(now), use)
        looks += 1
        if not hot or (clock() - begin) / pd.Timedelta("1min") >= awake:
            break
        sleep(max(0., 60 - (clock() - now).total_seconds()))
        now = clock()
    for p in J["open"]:
        try:
            p["mark"] = float((get or F.prices(now))(p["market"], "1m", 1).c.iloc[-1])
            p["best"], p["worst"] = max(p["best"], p["mark"]), min(p["worst"], p["mark"])
        except Exception:
            pass
    F.close_up(J, now, f"{now:%Y-%m-%d}")
    J["late"] = 0
    F.save(root, NAME, J, F.text(J, {}, now, STUDY))
    print(f"crash watch: {looks} looks, share {J['last']['share']}, middle coin's hour {J['last']['middle_hour']}")
    return J


if __name__ == "__main__":
    main(sys.argv[1], float(sys.argv[2]) if len(sys.argv) > 2 else 13.)
    F.rehearse(sys.argv[1], "crash_2", lambda t: main(t, 0.))
