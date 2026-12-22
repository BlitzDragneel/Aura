"""OMEGA practice account: a virtual 1,000 USD account that trades the Signal Lab's setups on the owner's five markets,
day and night, on live prices, to learn. No broker, no real money, nothing is sent to Telegram.

An order is placed when the bot SEES the signal and fills at the first 1-minute price after that, so a late alert costs
what it would cost a person. Spread charged, stop first inside a bar, exits as in the Lab (part at each target, stop to
entry after TP1, 24 h limit). Overnight swap is not charged. Real lot steps: 0.01 lot minimum, trade skipped if even
that risks too much.
Rules: 1% risk, one position per market, three at most, no new trades after a 3% losing day.
Learning: a setup+trend-side that loses here is traded at half size after 8 trades and benched after 20 if clearly bad
(t <= -1). Size is never raised above 1%: a good streak this short proves nothing.
Writes siglab/practice.json and siglab/PRACTICE.md. Usage: python -m edges.siglab.practice <state_dir>
"""
from __future__ import annotations

import json
import sys
import time
from pathlib import Path

from edges.auditor import core
from edges.auditor.data import Prices
from edges.siglab import lab

START, RISK, MAX_RISK, MAX_OPEN, DAY_STOP, LATE_MS = 1000.0, 0.01, 0.02, 3, 0.03, 40 * 60_000


def day(ms):
    return time.strftime("%Y-%m-%d", time.gmtime(ms / 1000))


def cells(A):
    c = {}
    for t in A["closed"]:
        c.setdefault(t["cell"], []).append(t["R"])
    return {k: lab.stats(v) for k, v in c.items()}


def size_factor(st):
    if st and st["n"] >= 20 and st["avg_R"] < 0 and (st["t"] or 0) <= -1:
        return 0.0
    return 0.5 if st and st["n"] >= 8 and st["avg_R"] < 0 else 1.0


def settle(A, px, now_ms, ctx):
    still = []
    for t in A["open"]:
        s = t["signal"]
        try:
            bars, src = px.bars(s["symbol"], t["placed_ms"], min(30, (now_ms - t["placed_ms"]) / lab.H + 0.1))
        except Exception as e:
            print("practice data", s["symbol"], str(e)[:100]); still.append(t); continue
        r = core.score(core.Signal(s["symbol"], s["side"], t["placed_ms"], stop=s["stop"], targets=s["targets"]),
                       lab.at_basis(bars, src, s.get("basis")), 1, 24)
        if r.get("fill") is not None and lab.too_late(s, r["fill"]):
            A["skipped"].append(dict(id=s["id"], ms=now_ms, why="too late: price had passed the stop or first target")); continue
        if r.get("status") == "closed":
            spec = core.instrument(s["symbol"])[1]
            usd = round(r["ladder"]["usd_per_lot"] * t["lots"], 2)
            A["balance"] = round(A["balance"] + usd, 2)
            A["closed"].append(dict(id=s["id"], symbol=s["symbol"], side=s["side"], setup=s["setup"], cell=t["cell"], lots=t["lots"],
                                    placed_ms=t["placed_ms"], fill=r["fill"], stop=s["stop"], outcome=r["ladder"]["outcome"],
                                    closed_ms=r["ladder"]["exit_ms"], pips=r["ladder"]["pips"], usd=usd, balance=A["balance"],
                                    R=round(r["ladder"]["pips"] * spec["pip"] / s["R"], 3), why_in=s["why"], why_out=lab.review(s, r, ctx)))
        elif now_ms - t["placed_ms"] > 80 * lab.H:
            A["skipped"].append(dict(id=s["id"], ms=now_ms, why="no price data for the trade"))
        else:
            if r.get("fill") is not None:
                t["fill"] = r["fill"]
            still.append(t)
    A["open"] = still


def refuse(A, s, now_ms, record, adapt):
    """Reason not to take this signal, or (lots, cell)."""
    cell = lab.side_key(s)
    f = size_factor(record.get(cell))
    if (adapt.get(cell) or {}).get("state") == "muted" or f == 0:
        return f"benched: {lab.SETUPS.get(s['setup'], 'volume breakout')} {cell.split()[1]} the trend keeps losing"
    if any(t["signal"]["symbol"] == s["symbol"] for t in A["open"]):
        return "already in a trade on this market"
    if len(A["open"]) >= MAX_OPEN:
        return "three trades already open"
    if sum(t["usd"] for t in A["closed"] if day(t["closed_ms"]) == day(now_ms)) <= -DAY_STOP * A["balance"]:
        return "daily loss limit reached"
    lot_risk = abs(s["ref_price"] - s["stop"]) * core.instrument(s["symbol"])[1]["usd_per_unit_per_lot"]
    lots = int(RISK * f * A["balance"] / lot_risk * 100 + 1e-9) / 100
    if lots < 0.01:
        if 0.01 * lot_risk > MAX_RISK * f * A["balance"]:
            return f"stop too wide for this account: 0.01 lot would risk {0.01 * lot_risk:.2f} USD"
        lots = 0.01
    return lots, cell


def volume_test(vol):
    if not vol:
        return []
    v = lab.stats([s["R_net"] for s in vol if s["status"] == "closed"])
    return [f"Gold volume-breakout test (E185): {v['n']} of 100 trades closed" + (f", average {v['avg_R']:+.2f}R" if v["n"] else "") + ". Judged only at 100.", ""]


def report(A, now_ms, vol=()):
    n = lab.stats([t["R"] for t in A["closed"]])
    today = [t for t in A["closed"] if day(t["closed_ms"]) == day(now_ms)]
    stamp = lambda ms: time.strftime("%d %b %H:%M", time.gmtime(ms / 1000))
    L = ["# OMEGA practice account (virtual money, live prices)", "", f"Updated {time.strftime('%Y-%m-%d %H:%M UTC', time.gmtime(now_ms / 1000))}. Started {day(A['started_ms'])} with {START:.0f} USD.", "",
         f"**Balance {A['balance']:.2f} USD** · today {sum(t['usd'] for t in today):+.2f} USD from {len(today)} closed trades · {len(A['open'])} open",
         f"All trades: {n['n']}" + (f", {n['win'] * 100:.0f}% won, average {n['avg_R']:+.2f}R, t {n['t']}" if n["n"] else ""), "",
         "Practice for learning. These setups have no proven edge: do not copy them with real money.", "", *volume_test(vol), "## Open now", ""]
    L += [f"- {t['signal']['symbol']} {t['signal']['side'].upper()} {t['lots']} lot, {lab.SETUPS.get(t['signal']['setup'], 'volume breakout')}, placed {stamp(t['placed_ms'])}, entry {t.get('fill') or 'filling'}, SL {t['signal']['stop']}, targets {t['signal']['targets']}" for t in A["open"]] or ["- none"]
    L += ["", "## What it has learned", "", "| setup | trades | won | avg R | size now |", "|---|---|---|---|---|"]
    L += [f"| {lab.SETUPS.get(k.split()[0], "volume breakout")}, {k.split()[1]} the trend | {v['n']} | {v['win'] * 100:.0f}% | {v['avg_R']:+.2f} | {({0.0: 'benched', 0.5: 'half', 1.0: 'normal'})[size_factor(v)]} |" for k, v in sorted(cells(A).items())]
    L += ["", "## Closed trades, newest first", ""]
    L += [f"- {stamp(t['closed_ms'])} {t['symbol']} {t['side'].upper()} {t['lots']} lot: {t['outcome']}, {t['pips']:+.0f} pips, {t['usd']:+.2f} USD. In because: {t['why_in']}. {t['why_out']}" for t in A["closed"][-60:][::-1]] or ["- none yet"]
    L += ["", "## Not taken, newest first", ""] + [f"- {stamp(x['ms'])} {x['id'].rsplit('-', 1)[0]}: {x['why']}" for x in A["skipped"][-30:][::-1]]
    return "\n".join(L) + "\n"


def main(state_dir, prices=None, now_ms=None):
    root = Path(state_dir) / "siglab"
    f = root / "practice.json"
    now_ms = now_ms or int(time.time() * 1000)
    A = json.loads(f.read_text()) if f.exists() else dict(started_ms=now_ms, balance=START, open=[], closed=[], skipped=[], seen=[])
    S = json.loads((root / "signals.json").read_text())
    px = prices or Prices()
    vol = []
    if prices is None:
        try:                                            # E185 forward ledger; a failure there must not stop the account
            from edges.siglab import volbreak
            vol = volbreak.run(root, px, now_ms)
        except Exception as e:
            print("volbreak error", type(e).__name__, str(e)[:160])
    settle(A, px, now_ms, S.get("record_by_context") or {})
    record, seen = cells(A), set(A["seen"])
    for s in vol + S["signals"]:
        if s["symbol"] not in lab.CORE or s["id"] in seen or s["status"] != "open" or now_ms - s["logged_ms"] > LATE_MS:
            continue
        A["seen"].append(s["id"])
        x = refuse(A, s, now_ms, record, S.get("adapt") or {})
        if isinstance(x, str):
            A["skipped"].append(dict(id=s["id"], ms=now_ms, why=x))
        else:
            keep = ("id", "symbol", "setup", "side", "why", "state", "logged_ms", "ref_price", "stop", "targets", "R", "basis")
            A["open"].append(dict(signal={k: s.get(k) for k in keep}, placed_ms=now_ms, lots=x[0], cell=x[1]))
    A["seen"], A["skipped"] = A["seen"][-500:], A["skipped"][-500:]
    tmp = f.with_suffix(".tmp")
    tmp.write_text(json.dumps(A, indent=1)); tmp.replace(f)
    (root / "PRACTICE.md").write_text(report(A, now_ms, vol))
    print(f"practice: balance {A['balance']}, {len(A['open'])} open, {len(A['closed'])} closed, {len(A['skipped'])} skipped")
    return A


if __name__ == "__main__":
    main(sys.argv[1])
