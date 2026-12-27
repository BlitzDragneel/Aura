"""How often readings like this one really came true, in place of the chance a model states about itself.

Why: the stated chances ran ahead of what happened. On 27 Dec 2026 the candle memory's calls said 57% and were right 52% of the time; the desks'
4-hour scout readings above 40% were followed by a big move about 16% of the time.

rate(rows, said): rows are (day, stated chance, came true) that were all written down before the outcome. "Like it" means the stated chance was within `width` of
this one. With too few of those it uses every scored reading of the same maker; with too few of all it gives no rate at all, only the count. Nothing here changes
what a model decides, calls or trades.
"""
from __future__ import annotations

import csv
import json
from pathlib import Path

NEED, NEED_DAYS = 100, 20                  # scored readings, and different days they come from: below either one no rate is shown


def _ok(rows):
    return len(rows) >= NEED and len({r[0] for r in rows}) >= NEED_DAYS


def _share(rows):
    return round(sum(1 for r in rows if r[2]) / len(rows), 3)


def rate(rows, said=None, width=0.05):
    rows = list(rows)
    out = dict(rate=None, n=len(rows), like=False, all=_share(rows) if _ok(rows) else None, all_n=len(rows))
    near = [r for r in rows if said is not None and r[1] is not None and abs(r[1] - said) <= width + 1e-9]
    if _ok(near):
        return dict(out, rate=_share(near), n=len(near), like=True)
    return dict(out, rate=out["all"])


def desk_rows(folder, horizon):
    """a desk's scored readings (scores-YYYY-MM.jsonl)"""
    for f in sorted(Path(folder).glob("scores-*.jsonl")):
        for ln in open(f, encoding="utf-8"):
            try:
                r = json.loads(ln)
            except ValueError:
                continue
            if r.get("horizon") == horizon and r.get("p") is not None:
                yield r["t"][:10], float(r["p"]), bool(r["big"])


def upscout_rows(state):
    """UpScout's own picks (its top 2%) that are 24 hours old, and whether the big rise came"""
    f = Path(state) / "scouts" / "predictions.csv"
    if f.exists():
        with open(f, newline="", encoding="utf-8") as g:
            for r in csv.DictReader(g):
                if r.get("flag_up_move") in ("1", "1.0") and r.get("y_up_move") not in (None, "", "nan"):
                    yield r["time"][:10], float(r["p_up_move"]), float(r["y_up_move"]) > 0


def big_move(m, horizon):
    """words for a desk's scout reading"""
    if not m:
        return None
    if m.get("rate") is None:
        return f"only {m.get('n', 0)} readings scored, too few to say how often a big move follows"
    who = "readings like this" if m.get("like") else "readings here"
    return f"a big move in {horizon} followed {m['rate']:.0%} of {m['n']} {who}" + (f", {m['all']:.0%} of all" if m.get("like") and m.get("all") is not None else "")


def watch(f):
    """words for WATCH, from a desk's own forward record (JSON: forward.<horizon>)"""
    f = f or {}
    n, w, o = f.get("watch_readings") or 0, f.get("big_move_rate_when_watch"), f.get("big_move_rate_otherwise")
    if n < NEED or w is None:
        return f"Only {n} readings like this scored, too few to say how often a big move follows."
    return f"A big move followed {w:.0%} of {n} readings like this" + (f", and {o:.0%} at other times." if o is not None else ".")


def upscout(state):
    if not (Path(state) / "scouts" / "predictions.csv").exists():
        return None
    m = rate(upscout_rows(state))
    if m["rate"] is None:
        return f"Only {m['n']} of its picks are scored so far, too few for a hit rate"
    return f"That rise came after {m['rate']:.0%} of its {m['n']} scored picks"
