"""Day map: where today stands against its opening price, with odds measured in E187b. Info only, nothing is sent.

Open = 18:00 New York (Bitcoin: 00:00 UTC). At each checkpoint (03:00, 08:00, 10:00, 12:00 New York; Bitcoin 04, 08, 13, 16 UTC) it
logs the odds that the day closes on its current side and the odds of a trend day, then scores itself after the close.
Also the frozen paper rule F0 (E188, failed its confirmation; tracked, never sent).
Writes bigpicture/DAYMAP.md and bigpicture/daymap.json. Usage: python -m edges.observer.daymap <state_dir>"""
from __future__ import annotations

import json
import math
import sys
from pathlib import Path

import numpy as np
import pandas as pd

from edges.auditor.core import INSTR

P = json.loads(Path(__file__).with_name("daymap_params.json").read_text())
MK = {"XAUUSD": "Gold", "XAGUSD": "Silver", "BTCUSD": "Bitcoin", "NAS100": "NAS100", "US30": "US30"}
BUCK = [(.1, "0-.1"), (.25, ".1-.25"), (.5, ".25-.5"), (.75, ".5-.75"), (1e9, ">.75")]
RECLAIM = 0.63            # after a close back through the open from 0.3+ ADR away, the day closed on the new side (learn 62.6%, test 62.6%)
Q = pd.Timedelta("15min")


def clock(m, idx):
    if m == "BTCUSD":
        return idx.floor("D"), idx.hour, (4, 8, 13, 16), 24
    loc = idx.tz_convert("America/New_York").tz_localize(None) + pd.Timedelta("6h")
    return loc.floor("D"), loc.hour, (9, 14, 16, 18), 23


def split(m, f):
    d, hr, T, n = clock(m, f.index)
    f = f.assign(day=d, hr=hr); f = f[f.hr < n]
    wk = f.day.dt.dayofweek if m != "BTCUSD" else pd.Series(0, index=f.index)
    f = f[wk < 5]                                            # metals perps also trade at weekends: not a session
    return {k: g for k, g in f.groupby("day") if g.hr.iloc[0] == 0}, T, n


def sig(z):
    return 1 / (1 + math.exp(-z))


def read(g, prev, T, upto=None):
    """State of the day from its closed 15m bars (upto: only bars before this hour of the day)."""
    x = g if upto is None else g[g.hr < upto]
    rg = [float(p.h.max() - p.l.min()) for p in prev]
    adr, o, c = float(np.mean(rg[-14:])), float(g.o.iloc[0]), float(x.c.iloc[-1])
    hc = x.c.groupby(x.hr).last() - o; s = np.sign(hc.values); s = s[s != 0]
    ad, rng = abs(c - o) / adr, float(x.h.max() - x.l.min()) / adr
    v = [ad, rng, ad / max(rng, 1e-9), rg[-1] / adr, float(np.mean(rg[-5:])) / adr, int((np.diff(s) != 0).sum())]
    r = dict(open=o, price=c, adr=adr, side=int(np.sign(c - o)), ad=ad, rng=rng, high=float(x.h.max()), low=float(x.l.min()), far=float(max(hc.max(), -hc.min()) / adr))
    done = [j for j, t in enumerate(T) if (x.hr.iloc[-1] if upto is None else upto - 1) >= t - (0 if upto is None else 1)]
    if done:
        j = str(done[-1]); t = P["trend"][j]
        r.update(j=int(j), p_side=P["side"][j][next(b for hi, b in BUCK if ad <= hi)][0],
                 p_trend=sig(t["icpt"] + sum(w * (a - m) / sd for w, a, m, sd in zip(t["coef"], v, t["mu"], t["sd"]))))
        r["flipped"] = bool((hc * r["side"]).min() <= -.3 * adr)
    return r


def is_trend(g, adr):
    R = float(g.h.max() - g.l.min()); m = abs(float(g.c.iloc[-1] - g.o.iloc[0]))
    return float(m >= .6 * R and m >= .5 * adr)


def f0_result(m, g, p):
    x = g[g.index >= pd.Timestamp(p["from"])]
    if not len(x):
        return None
    e, d, stop = float(x.o.iloc[0]), p["side"], p["open"]
    if (e - stop) * d <= 0:
        return dict(p, status="void")
    hit = x[(x.l <= stop) if d == 1 else (x.h >= stop)]
    out = (min(stop, hit.o.iloc[0]) if d == 1 else max(stop, hit.o.iloc[0])) if len(hit) else float(x.c.iloc[-1])
    pts = (out - e) * d - INSTR[m]["spread"]
    return dict(p, status="closed", entry=e, exit=float(out), why="stopped at the open" if len(hit) else "held to the close", adr_net=round(pts / p["adr"], 3), R=round(pts / abs(e - stop), 3))


def words(r):
    t, up = r["p_trend"], "UP" if r["side"] > 0 else "DOWN"
    return f"TREND {up} likely" if t >= .5 else (f"leaning {up}, trend possible" if t >= .3 else ("RANGE / no trend yet" if r["ad"] < .25 else f"weak {up} lean, more likely a range"))


def main(state, now=None):
    now = now or pd.Timestamp.now(tz="UTC")
    root = Path(state) / "bigpicture"; root.mkdir(parents=True, exist_ok=True)
    jf = root / "daymap.json"
    J = json.loads(jf.read_text()) if jf.exists() else dict(calls={}, f0={})
    L = ["# Day map", "", f"Updated {now:%Y-%m-%d %H:%M} UTC. Odds from {P['days']:,} past days, not signals. Prices for NAS100 and US30 are futures: use the distances, not the exact level.", ""]
    for m, name in MK.items():
        f = Path(state) / "memory" / f"{m}_bars.csv"
        if not f.exists():
            continue
        x = pd.read_csv(f); x.index = pd.to_datetime(x.pop("t"), utc=True)
        x = x[~x.index.duplicated()].sort_index(); x = x[x.index + Q <= now]
        D, T, n = split(m, x); K = list(D)
        full = [k for k in K if len(D[k]) >= .85 * n * 4]
        today = clock(m, pd.DatetimeIndex([now]))[0][0]
        for key, c in list(J["calls"].items()):               # score finished days
            mm, d, j = key.split("|"); d = pd.Timestamp(d, tz=getattr(today, "tz", None))
            if mm == m and "same" not in c and d < today:
                if d in full:
                    g = D[d]; c.update(same=float(np.sign(g.c.iloc[-1] - g.o.iloc[0]) == c["side"]), trend=is_trend(g, c["adr"]))
                elif today - d > pd.Timedelta("4D"):
                    J["calls"].pop(key)
        for key, p in list(J["f0"].items()):
            mm, d = key.split("|"); d = pd.Timestamp(d, tz=getattr(today, "tz", None))
            if mm == m and p["status"] == "open" and d < today and d in full:
                J["f0"][key] = f0_result(m, D[d], p) or dict(p, status="void")
        prev = [D[k] for k in full if k < today]
        if today not in D or len(prev) < 14:
            L += [f"## {name}", "", "No session yet today." if len(prev) >= 14 else "Not enough history yet.", ""]; continue
        g = D[today]; r = read(g, prev, T); dec = 2 if r["price"] < 10000 else 0; day = str(today)[:10]
        for j, t in enumerate(T):                             # log each checkpoint once, on time only
            key = f"{m}|{day}|{j}"; last = int(g.hr.iloc[-1])
            if key in J["calls"] or last not in (t - 1, t) or not ((g.hr == t - 1).sum() == 4):
                continue
            q = read(g, prev, T, upto=t)
            if "j" not in q or not q["side"]:
                continue
            J["calls"][key] = {k: (round(q[k], 5) if isinstance(q[k], float) else q[k]) for k in ("side", "p_side", "p_trend", "ad", "adr")} | dict(made=str(now)[:16])
            if j == 0 and q["ad"] >= .25:
                J["f0"][f"{m}|{day}"] = {"status": "open", "side": q["side"], "open": q["open"], "adr": q["adr"], "from": str(now.ceil("15min"))}
        L += [f"## {name}", "", f"**Open {r['open']:,.{dec}f}** · now {r['price']:,.{dec}f} ({'above' if r['side'] > 0 else 'below'} by {abs(r['price'] - r['open']):,.{dec}f}) · a normal day moves {r['adr']:,.{dec}f} high to low, today {r['high'] - r['low']:,.{dec}f} so far", ""]
        if "j" not in r:
            L += ["Too early: the first reading comes at " + ("04:00 UTC." if m == "BTCUSD" else "03:00 New York."), ""]; continue
        L += [f"- **Day type:** {words(r)} (trend-day odds {r['p_trend'] * 100:.0f}%, normal is 24%)",
              f"- **Closes {'above' if r['side'] > 0 else 'below'} the open:** {r['p_side'] * 100:.0f}% of similar days did",
              f"- **What changes it:** a 1-hour close back {'below' if r['side'] > 0 else 'above'} {r['open']:,.{dec}f}. " + (f"From this far away, {RECLAIM * 100:.0f}% of days that did it closed on the new side." if r["ad"] >= .3 else "Price is still near the open, so the side can flip easily.")]
        if r["flipped"]:
            L.append(f"- **Already flipped today** from 0.3+ of a normal day on the other side. {RECLAIM * 100:.0f}% of those days closed on the new side.")
        q8 = P["range_q"][2]
        if r["rng"] >= q8:
            L += [f"- **Room left:** already a {r['rng']:.1f}x day. Only 2 in 10 days go past {q8:.1f}x, so this one is stretched, but that alone does not mean it turns", ""]
        else:
            L += [f"- **Room left:** 8 in 10 days end within {q8:.1f}x a normal range. For today that caps a high near {r['low'] + q8 * r['adr']:,.{dec}f} or a low near {r['high'] - q8 * r['adr']:,.{dec}f}", ""]
    S = [c for c in J["calls"].values() if "same" in c]
    L += ["## Live score", ""]
    L += [f"- {len(S)} calls scored: side said {np.mean([c['p_side'] for c in S]) * 100:.0f}%, happened {np.mean([c['same'] for c in S]) * 100:.0f}%; trend day said {np.mean([c['p_trend'] for c in S]) * 100:.0f}%, happened {np.mean([c['trend'] for c in S]) * 100:.0f}%"] if S else ["- No finished day yet."]
    F = [p for p in J["f0"].values() if p["status"] == "closed"]
    L += [f"- Paper rule F0 (follow the early side of the open): {len(F)} closed" + (f", average {np.mean([p['R'] for p in F]):+.2f}R" if F else "") + ". It failed its confirmation test: do not trade it.", "",
          "Being above the open makes closing above it likely mostly because price is already there. That alone does not make a trade profitable."]
    tmp = jf.with_suffix(".tmp"); tmp.write_text(json.dumps(J, indent=1)); tmp.replace(jf)
    (root / "DAYMAP.md").write_text("\n".join(L) + "\n")
    print(f"daymap: {len(J['calls'])} calls, {len(S)} scored, {len(J['f0'])} F0")
    return J


if __name__ == "__main__":
    main(sys.argv[1])
