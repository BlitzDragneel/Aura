"""HIGH RISK, ON PAPER ONLY: pretend 50 dollar accounts aimed at 10,000, each in a book of its own (books/fifty_*.json). No keys, no orders, no real money.

The study behind them says a pretend 50 will most likely be lost. They run side by side to see, on new days, which rule earns its place.
No winner is named before each has 30 finished trades. An account that ends stays ended. Rules frozen 24 Dec 2026; days end at 00:00 UTC (8 PM Trinidad).

trend  Trend riding, 29 coins: buy when a day closes above the highest close of the 20 days before; add a unit each time a day closes another average daily
       range (14 days) above the last buy, four at most; sell all of the coin after the first close under the lowest close of the 10 days before. 20 units, 5 times.
       Passed on 50 coins it had never seen (t 2.8 by month), but made nothing in 2025 and 2026.
boom   Explosion day, 75 coins: a day up 15% or more, closing in the top fifth of its range on 3 times its usual volume: buy; sell after the first close under
       the low of the day before, or after 10 days. 5 units, 3 times. Failed narrowly (t 1.9 on fresh coins, needed 2).
dip    First dip, 75 coins: a coin that rose 60% in 7 days on any of the last 5 days closes under the low of the day before: buy; sell after the first close above
       the highest close of the run, or after 7 days. 5 units, 5 times. Failed narrowly (t 1.8 on fresh coins, needed 2).
The fourth, the market crash buy, needs speed and lives in crash_watch.py.

Costs 0.18% a round trip, funding 0.01% each 8 hours. Every closed hour is checked at every coin's lowest price together: with 1% of the position or less left,
the exchange closes everything. Units under the exchange's smallest order (5 dollars, ether 20, bitcoin 100) are left out and written down.

  python -m edges.bots.fifty <state_dir>
"""
from __future__ import annotations

import json
import os
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from edges.alerts import plans as P

COINS = "AAVE ADA APT ARB ATOM AVAX BCH BNB BTC DOGE DOT ETC ETH FIL INJ LINK LTC NEAR OP PEPE SEI SOL SUI TIA TRX UNI WIF XLM XRP".split()
MORE = ("ALGO ICP GRT MANA THETA RUNE CRV SHIB VET SAND FET AXS XTZ LDO DYDX GALA LUNC ZEC DASH NEO QTUM CHZ APE SUSHI SNX COMP YFI ZIL KSM EGLD ENJ BAT GMT 1INCH "
        "CELO JASMY PENDLE WLD ORDI BONK FLOKI ENS IMX STX JUP PYTH").split()
THOUSAND = {"PEPE", "SHIB", "BONK", "FLOKI", "LUNC"}
COST, FUND_H, KEEP = .0018, .0001 / 8, .01
SMALLEST, MIN = {"BTC": 100., "ETH": 20.}, 5.
BEGIN, GOAL, GONE, START = 50., 10_000., 20., "2026-12-25"
HISTORY, LATE_H, JUDGE_AT = 300, 6, 30
NIL = "no fixed price, it rides until then"


# ---------------------------------------------------------------- the three daily rules
def trend_parts(d):
    h, l, c = d.h.values, d.l.values, pd.Series(d.c.values)
    return pd.Series(h - l).rolling(14).mean().values, c.shift(1).rolling(20).max().values, c.shift(1).rolling(10).min().values


def trend(d):
    """every unit bought on these finished days: (day number of the buy, of the sale or None, unit). A decision at a close is carried out at the next day's first price."""
    n, c, (rng, hi, lo) = len(d), d.c.values, trend_parts(d)
    out, i = [], 21
    while i < n:
        if not c[i] > hi[i]:
            i += 1
            continue
        buys, x, ref = [i + 1], i + 1, None
        while x < n and not c[x] < lo[x]:
            ref = d.o.values[i + 1] if ref is None else ref
            if len(buys) < 4 and c[x] >= ref + rng[i]:
                ref = c[x]
                buys.append(x + 1)
            x += 1
        out += [(b, x + 1 if x < n else None, k + 1) for k, b in enumerate(buys)]
        i = x + 1
    return out


def boom(d):
    n, h, l, c = len(d), d.h.values, d.l.values, d.c.values
    v, mv = d.qv.values, d.qv.shift(1).rolling(20).mean().values
    out, i = [], 21
    while i < n:
        if not (c[i] / c[i - 1] - 1 >= .15 and h[i] > l[i] and (c[i] - l[i]) / (h[i] - l[i]) >= .8 and v[i] >= 3 * mv[i]):
            i += 1
            continue
        x = i + 1
        while x < n and x - i < 10 and not c[x] < l[x - 1]:
            x += 1
        out.append((i + 1, x + 1 if x < n else None, 1))
        i = x + 1
    return out


def dip_parts(d):
    c = pd.Series(d.c.values)
    return (c / c.shift(7) - 1).rolling(5, min_periods=1).max().values, c.rolling(15).max().values


def dip(d):
    n, l, c, (up, top) = len(d), d.l.values, d.c.values, dip_parts(d)
    out, i = [], 21
    while i < n:
        if not (up[i] >= .6 and c[i] < l[i - 1]):
            i += 1
            continue
        x = i + 1
        while x < n and x - i < 7 and not c[x] > top[i]:
            x += 1
        out.append((i + 1, x + 1 if x < n else None, 1))
        i = x + 1
    return out


def why_trend(d, unit, joined=False):
    rng, hi, lo = trend_parts(d)
    c, low = float(d.c.iloc[-1]), float(pd.Series(d.c.values).rolling(10).min().iloc[-1])
    first = f"closed at {P.px(c)}, above its 20-day high of {P.px(hi[-1])}" if unit == 1 else f"closed at {P.px(c)}, another day's range above the last buy" + (f". The trend was already running, so this account joins it at unit {unit}" if joined else f", so unit {unit} goes on the winner")
    return dict(why=first + ". A few coins make huge runs and this gets on early", out=f"a day closes under its 10-day low, now {P.px(low)} ({(low / c - 1) * 100:+.0f}%)", gain=NIL,
                holds=f"it should get another day's range higher, to {P.px(c + rng[-1])}", level=c + float(rng[-1]))


def why_boom(d, unit, joined=False):
    c, l, v = d.c.values, d.l.values, d.qv.values
    rng = float((d.h - d.l).iloc[-15:-1].mean())
    return dict(why=f"jumped {(c[-1] / c[-2] - 1) * 100:.0f}% in a day on {v[-1] / v[-21:-1].mean():.0f} times its usual volume. Attention brings late buyers", out=f"a day closes under the low of the day before, now {P.px(l[-1])} ({(l[-1] / c[-1] - 1) * 100:+.0f}%)",
                gain="no fixed price, 10 days at most", holds=f"it should get another usual day's range higher, to {P.px(c[-1] + rng)}", level=float(c[-1] + rng))


def why_dip(d, unit, joined=False):
    up, top = dip_parts(d)
    c = float(d.c.iloc[-1])
    return dict(why=f"rose {up[-1] * 100:.0f}% in a week, then closed under the low of the day before: the first dip, when late buyers are shaken out", out="no stop: sells after 7 days whatever the price",
                gain=f"a day closes above the top of the run, {P.px(top[-1])} ({(top[-1] / c - 1) * 100:+.0f}%)", holds=f"it should close above the top of the run, {P.px(top[-1])}", level=float(top[-1]))


def near_trend(c, d, lst):
    """what this coin waits for: (how far away, in words). In a running trend a new high is no signal: the next buy is one more daily range above the last"""
    now, run = float(d.c.iloc[-1]), [x for x in lst if x[1] is None]
    if not run:
        at, more = float(pd.Series(d.c.values).rolling(20).max().iloc[-1]), ""
    elif len(run) >= 4:
        return None                                                                  # four units is the most: nothing more to buy in this trend
    else:
        i, last = run[0][0] - 1, run[-1][0]
        if last >= len(d):                                                           # bought just now
            ref = float(d.c.values[last - 1])
        else:
            ref = float(d.o.values[last]) if len(run) == 1 else float(d.c.values[last - 1])
        at, more = ref + float(trend_parts(d)[0][i]), f", for unit {len(run) + 1} of a trend that is already running"
    return at / now - 1, f"{c} closes a day above {P.px(at)}{more} (now {P.px(now)}, {(at / now - 1) * 100:.1f}% away)"


def near_boom(c, d, lst):
    now, day = float(d.c.iloc[-1]), float(d.c.iloc[-1] / d.c.iloc[-2] - 1)
    return None if any(x[1] is None for x in lst) else (-day, f"{c} closes a day above {P.px(now * 1.15)}, up 15%, on heavy volume")


def near_dip(c, d, lst):
    up, _ = dip_parts(d)
    now, c5 = float(d.c.iloc[-1]), d.c.values
    run = max(c5[-k] / c5[-k - 7] - 1 for k in range(1, 5))
    return None if any(x[1] is None for x in lst) or run < .6 else (now / float(d.l.iloc[-1]) - 1, f"{c}, up {run * 100:.0f}% in a week, closes a day under {P.px(float(d.l.iloc[-1]))}")


ACCOUNTS = {
    "fifty_trend": dict(title="Trend riding, HIGH RISK pretend 50", coins=COINS, slots=20, size=5., units=trend, why=why_trend, near=near_trend, none="no coin is free to buy",
                        study="about 1 try in 40 reaches 10,000 within three years and 97 in 100 lose nearly everything (past gain cut by half)"),
    "fifty_boom": dict(title="Explosion day, HIGH RISK pretend 50", coins=COINS + MORE, slots=5, size=3., units=boom, why=why_boom, near=near_boom, none="",
                       study="about 1 try in 20 reaches 10,000 within three years and 4 in 5 lose nearly everything (past gain cut by half). The rule missed its pass mark"),
    "fifty_dip": dict(title="First dip, HIGH RISK pretend 50", coins=COINS + MORE, slots=5, size=5., units=dip, why=why_dip, near=near_dip, none="a coin that rises 60% in a week. None has now",
                      study="under 1 try in 300 reaches 10,000 within three years and nearly all lose everything (past gain cut by half). The rule missed its pass mark"),
}


# ---------------------------------------------------------------- the account
def equity(J, px=None):
    return J["cash"] + sum(p["usd"] * ((px or {}).get(p["market"], p["mark"]) / p["entry"] - 1) for p in J["open"])


def shut(J, p, px, now, why, cost=COST):
    r = px / p["entry"] - 1
    J["cash"] += p["usd"] * (r - cost / 2)
    J["open"].remove(p)
    t = dict(p, exit=px, closed=now.isoformat(), why=why, gained_usd=round(p["usd"] * (r - cost) - p["funding"], 4), result=round(100 * (r - cost - p["funding"] / p["usd"]), 3))
    t["verdict"] = P.verdict(t)
    J["closed"].append(t)


def buy(J, rule, c, usd, px, now, day, plan, unit=1, cost=COST, **more):
    J["cash"] -= usd * cost / 2
    J["open"].append(dict(id=f"{rule}-{c}-{now:%Y%m%d%H%M}-{unit}", market=c, side="long", unit=unit, day=day.isoformat(), opened=now.isoformat(), entry=px, mark=px, best=px, worst=px,
                          usd=round(usd, 4), funding=0., stop=None, target=None, due=None, plan=plan, **more))


def hours(J, bars, now):
    """go through every closed hour since the last look: funding, then the lowest prices of that hour together"""
    t = pd.Timestamp(J["hour"])
    while J["open"] and t + pd.Timedelta("1h") <= now.floor("h"):
        held = [p for p in J["open"] if pd.Timestamp(p["opened"]) < t + pd.Timedelta("1h")]
        if any(t not in bars[p["market"]].index for p in held):
            if now.floor("h") - t < pd.Timedelta("12h"):
                break                                                                # that hour isn't there yet: look again at the next run, never guess
            held = [p for p in held if t in bars[p["market"]].index]                 # half a day later it won't come any more
        tot = sum(p["usd"] for p in held)
        for p in held:
            p["funding"] += p["usd"] * FUND_H
        J["cash"] -= tot * FUND_H
        low = {p["market"]: float(bars[p["market"]].l[t]) for p in held}
        if held and equity(J, low) <= KEEP * sum(p["usd"] for p in J["open"]):
            for p in list(J["open"]):
                shut(J, p, low.get(p["market"], p["mark"]), t + pd.Timedelta("1h"), "the exchange would have closed everything")
            J["cash"], J["finished"] = 0., "gone"
        for p in J["open"]:
            if p in held:
                b = bars[p["market"]].loc[t]
                p["mark"], p["best"], p["worst"] = float(b.c), max(p["best"], float(b.h)), min(p["worst"], float(b.l))
        t += pd.Timedelta("1h")
    J["hour"] = (t if J["open"] else now.floor("h")).isoformat()


def day(J, A, days, price, now):
    """the daily decision, once, in the first run after 00:00 UTC that has the finished day"""
    today, U = now.floor("D"), {}

    def last(p):                                                                     # a coin whose prices stopped is carried and sold at the last one seen
        try:
            return price(p["market"])
        except Exception as e:
            print(J["rule"], p["market"], "no price now:", type(e).__name__)
            return p["mark"]
    for c in A["coins"]:
        d = days.get(c)
        if d is None or len(d) < 40 or d.index[-1] != today - pd.Timedelta("1D"):
            continue
        U[c] = A["units"](d), len(d), d
    for p in list(J["open"]):
        if p["market"] not in U:
            continue
        lst, n, d = U[p["market"]]
        i = d.index.get_indexer([pd.Timestamp(p["day"])])[0]
        mine = [s for b, s, k in lst if b == i and k == p["unit"]]
        if any(s is not None and s <= n for s in mine):
            shut(J, p, last(p), now, "its rule for getting out")
        elif not mine and i >= 0:                                                    # the exchange corrected its past prices: never keep a coin no rule watches
            shut(J, p, last(p), now, "corrected prices: its rule no longer shows this buy")
    for p in J["open"]:
        p["mark"] = last(p)
    if (now - today) / pd.Timedelta("1h") <= LATE_H:
        res = [t["result"] for t in J["closed"]]
        for c, (lst, n, d) in U.items():
            for b, s, k in lst:
                if b != n or len(J["open"]) >= A["slots"]:
                    continue
                e = equity(J)
                usd = e * A["size"] / A["slots"]
                if usd < SMALLEST.get(c, MIN):
                    J["left_out"].append(dict(day=f"{today:%Y-%m-%d}", market=c, usd=round(usd, 2), why="under the exchange's smallest order"))
                    continue
                y = A["why"](d, k, k > 1 and not any(p["market"] == c for p in J["open"]))                                                   # the plan comes first, only from finished days; the price is asked for afterwards
                plan = P.make(now.isoformat(), f"at the first price after the day closed at 8 PM, near {P.px(float(d.c.iloc[-1]))}", y["why"], y["out"], y["gain"],
                              f"{usd:.2f} dollars of coins, {A['size'] / A['slots']:.0%} of the {e:.2f} it has", res, y["holds"], y["level"])
                try:
                    x = price(c)
                except Exception as err:                                             # one coin without a price must not stop the others
                    J["left_out"].append(dict(day=f"{today:%Y-%m-%d}", market=c, usd=round(usd, 2), why=f"no price at that moment ({type(err).__name__})"))
                    continue
                buy(J, J["rule"], c, usd, x, now, today, plan, k)
    else:
        J["late"] += 1
    usd = equity(J) * A["size"] / A["slots"]
    w = sorted(x for x in (A["near"](c, d, lst) for c, (lst, n, d) in U.items() if usd >= SMALLEST.get(c, MIN)) if x)
    J["waiting"] = dict(day=f"{today:%Y-%m-%d}", list=[x[1] for x in w[:2]], more=max(0, len(w) - 2), none=A["none"])
    if len(J["open"]) >= A["slots"]:
        J["waiting"] = dict(day=f"{today:%Y-%m-%d}", list=[], more=0, none=f"all its {A['slots']} places are taken, so it buys nothing until it sells one")
    J["day"] = f"{today:%Y-%m-%d}"


def text(J, A, now, study=None):
    e, c = equity(J), J["closed"]
    won = sum(x["gained_usd"] > 0 for x in c)
    L = [f"# {J['title']}", "", f"Updated {now:%Y-%m-%d %H:%M} UTC. **Paper only. No real money, no exchange account.**", f"What the study says: {study or A['study']}.", "",
         f"- Worth now: **{e:.2f} dollars** (started {J['start'][:10]} with 50.00; highest {J['peak']:.2f}, lowest {J['bottom']:.2f})",
         f"- Open: {len(J['open'])}, {sum(p['usd'] for p in J['open']):.0f} dollars of coins on {e:.0f} of its own" if J["open"] else "- Open: nothing",
         f"- Finished: {len(c)}, {won} ahead, {sum(x['gained_usd'] for x in c):+.2f} dollars. Compared with the other accounts only from {JUDGE_AT} finished trades" if c else "- Finished: none yet",
         f"- Left out as too small for the exchange: {len(J['left_out'])}. Days decided too late to buy: {J['late']}"]
    if J.get("finished"):
        L += ["", "**It made it to 10,000.**" if J["finished"] == "made it" else "**The 50 is gone. No second account starts by itself.**"]
    if J.get("waiting", {}).get("list"):
        L += ["", "Waiting for: " + "; ".join(J["waiting"]["list"]) + "."]
    if J["open"]:
        L += ["", "| Coin | Unit | Bought | At | Now | Dollars | Why | Out if |", "|---|---|---|---|---|---|---|---|"]
        L += [f"| {p['market']} | {p['unit']} | {p['opened'][:16]} | {P.px(p['entry'])} | {P.px(p['mark'])} | {p['usd']:.2f} | {p['plan']['why']} | {p['plan']['out']} |" for p in J["open"]]
    return "\n".join(L) + "\n"


def fresh(rule, title, now):
    return dict(rule=rule, title=title, start=now.isoformat(), cash=BEGIN, peak=BEGIN, bottom=BEGIN, hour=now.floor("h").isoformat(), day=None, tried=0, late=0, absent=[], open=[], closed=[], left_out=[], worth=[])


def close_up(J, now, today):
    """the account's own ends and its daily worth"""
    e = equity(J)
    J["peak"], J["bottom"] = max(J["peak"], e), min(J["bottom"], e)
    if not J["worth"] or J["worth"][-1][0] != today:
        J["worth"].append([today, round(e, 2)])
    if not J.get("finished") and (e >= GOAL or (e < GONE and not J["open"])):
        for p in list(J["open"]):
            shut(J, p, p["mark"], now, "the account reached 10,000")
        J["finished"] = "made it" if e >= GOAL else "gone"


def save(root, name, J, words):
    f = root / f"{name}.json"
    t = f.with_name(f.name + ".tmp")
    t.write_text(json.dumps(J, indent=1), encoding="utf-8")
    os.replace(t, f)
    (root / f"{name.upper()}.md").write_text(words, encoding="utf-8")


def account(root, name, A, now, get):
    f = root / f"{name}.json"
    J = json.loads(f.read_text(encoding="utf-8")) if f.exists() else fresh(name, A["title"], now)
    if J.get("finished"):
        return J
    was = json.dumps(J)
    if J["open"] and pd.Timestamp(J["hour"]) + pd.Timedelta("1h") <= now.floor("h"):
        n = int((now.floor("h") - pd.Timestamp(J["hour"])) / pd.Timedelta("1h")) + 1
        bars, bad = {}, None
        for c in {p["market"] for p in J["open"]}:
            try:
                bars[c] = get(c, "1h", n)
            except Exception as e:                                                   # one coin that stopped must not freeze the account
                bars[c], bad = pd.DataFrame(columns=list("ohlc"), index=pd.DatetimeIndex([], tz="UTC")), e
        if not any(len(b) for b in bars.values()):
            raise bad or RuntimeError("no hourly prices")                            # nothing at all: that is the connection, so look again next time
        hours(J, bars, now)
    today = f"{now:%Y-%m-%d}"
    if J["day"] != today and not J.get("finished"):
        days = {}
        for c in A["coins"]:
            try:
                days[c] = get(c, "1d", HISTORY)
            except Exception as e:                                                   # no price: that coin waits, nothing is guessed
                print(name, c, "no prices:", type(e).__name__)
        y = pd.Timestamp(today, tz="UTC") - pd.Timedelta("1D")
        missing = [c for c in A["coins"] if c not in days or not len(days[c]) or days[c].index[-1] != y]
        J["tried"] = J["tried"] + 1 if J.get("asked") == today else 1
        J["asked"] = today
        print(name, "finished days for", len(A["coins"]) - len(missing), "of", len(A["coins"]), "coins", "without: " + " ".join(missing) if missing else "")
        held = set(missing) & {p["market"] for p in J["open"]}                           # a coin it holds is waited for longer, but not for ever
        if set(missing) <= set(J["absent"]) or (J["tried"] >= (16 if held else 4) and len(missing) < len(A["coins"]) / 2):
            seen = {}

            def price(c):
                if c not in seen:
                    m = get(c, "1m", 1)
                    if now - m.index[-1] > pd.Timedelta("30min"):
                        raise LookupError(f"the newest price is from {m.index[-1]}")
                    seen[c] = float(m.c.iloc[-1])
                return seen[c]
            day(J, A, days, price, now)
            J["tried"], J["absent"] = 0, missing                                     # a coin that is gone is waited for only once
    if J["day"] == today or J.get("finished"):
        close_up(J, now, today)
    if json.dumps(J) != was:
        save(root, name, J, text(J, A, now))
    return J


def prices(now):
    from edges.bots.exchange_binance import MarketData
    M, kept = MarketData(), {}

    def get(c, tf, n):
        if (c, tf, n) not in kept:
            k = c in THOUSAND
            d = M.history(("1000" if k else "") + c + "USDT", tf, n, int(now.timestamp() * 1000))
            kept[c, tf, n] = d.assign(**{x: d[x] / 1000 for x in "ohlc"}) if k else d
        return kept[c, tf, n]
    return get


def main(state, now=None, get=None, only=None):
    now = now or pd.Timestamp.now(tz="UTC")
    if now < pd.Timestamp(START, tz="UTC"):
        return {}
    get = get or prices(now)
    root = Path(state) / "books"
    root.mkdir(parents=True, exist_ok=True)
    out = {}
    for name, A in ACCOUNTS.items():
        if only and name not in only:
            continue
        try:
            out[name] = account(root, name, A, now, get)
        except Exception as e:                                                       # one account's trouble must not stop the others
            print(name, "failed:", type(e).__name__, e)
    return out


def rehearse(state, name, run):
    """Before the start: once, with real prices, in a throwaway folder. Only what it said is kept, so nothing counts and nothing is sent."""
    import contextlib
    import io
    import tempfile
    f = Path(state) / "books" / f"rehearsal_{name}.txt"
    if pd.Timestamp.now(tz="UTC") >= pd.Timestamp(START, tz="UTC") or f.exists():
        return
    say = io.StringIO()
    with contextlib.redirect_stdout(say), tempfile.TemporaryDirectory() as t:
        try:
            globals()["START"] = "2026-12-24"
            run(t)
            for x in sorted((Path(t) / "books").glob("*.md")):
                print(x.read_text(encoding="utf-8"))
        except Exception as e:
            print("failed:", type(e).__name__, e)
    f.parent.mkdir(parents=True, exist_ok=True)
    f.write_text("A rehearsal before the start, on real prices. Nothing here counts.\n\n" + say.getvalue(), encoding="utf-8")


if __name__ == "__main__":
    main(sys.argv[1])
    g = prices(pd.Timestamp.now(tz="UTC"))
    rehearse(sys.argv[1], "accounts_2", lambda t: [main(t, get=g) for _ in range(4)])
