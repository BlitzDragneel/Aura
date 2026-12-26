"""Options Recorder, version 2 (BTC). Runs beside options_rec.py; the old files and columns stay as they are.
Why: from 10 November 2026 Deribit's public open interest is 8 hours old (its release note of that date), so the time
we asked is not the time the number describes. This version saves both, keeps a missing value missing (never 0), and
picks strikes from the chosen expiry's own forward price instead of the first option's.
File: <state>/recorder/options2_YYYY-MM-DD.csv. Nothing here trades, and it says nothing about who holds which side."""
from __future__ import annotations

import csv
import datetime as dt
from pathlib import Path

from edges.observer.options_rec import _exp

UTC = dt.timezone.utc
OI_DELAY_H = 8
COLS = ["v", "asked_utc", "got_utc", "server_utc", "quote_utc", "oi_asof_utc", "source", "n_opts", "oi_missing", "vol_missing",
        "pc_oi", "pc_vol", "exp14", "fwd14", "fwd14_name", "atm_k", "atm_iv", "skew10", "exp_near24", "maxpain24", "oi24",
        "exp_next", "hours_to_next", "maxpain_next", "oi_next"]


def _t(ms):
    return dt.datetime.fromtimestamp(ms / 1000, UTC).strftime("%Y-%m-%d %H:%M:%S") if ms else ""


def _num(x):
    return float(x) if isinstance(x, (int, float)) and not isinstance(x, bool) and x == x else None


def _ratio(opts, key):
    """Puts over calls; blank when any option of either side lacks the number, because a part-sum looks like a real one."""
    if any(o[key] is None for o in opts):
        return ""
    p, c = (sum(o[key] for o in opts if o["t"] == t) for t in "PC")
    return round(p / c, 4) if c else ""


def _pain(ne):
    if not ne or any(o["oi"] is None for o in ne):
        return "", ""
    ks, tot = sorted({o["k"] for o in ne}), sum(o["oi"] for o in ne)
    if not tot:
        return "", 0.0
    cost = {K: sum(o["oi"] * max((K - o["k"]) if o["t"] == "C" else (o["k"] - K), 0) for o in ne) for K in ks}
    return min(cost, key=cost.get), round(tot, 1)


def summarise(reply, asked, got):
    opts, stamps = [], []
    for x in reply["result"]:
        _, e, k, t = x["instrument_name"].split("-")
        opts.append(dict(exp=_exp(e), k=float(k), t=t, oi=_num(x.get("open_interest")), vol=_num(x.get("volume")), iv=_num(x.get("mark_iv")),
                         f=_num(x.get("underlying_price")), fn=x.get("underlying_index") or ""))
        if x.get("creation_timestamp"):
            stamps.append(x["creation_timestamp"])
    opts = [o for o in opts if o["exp"] > got]
    out = dict(v=2, asked_utc=asked.strftime("%Y-%m-%d %H:%M:%S"), got_utc=got.strftime("%Y-%m-%d %H:%M:%S"),
               server_utc=_t(reply.get("usOut", 0) // 1000), quote_utc=_t(min(stamps)) if stamps else "",
               oi_asof_utc=(asked - dt.timedelta(hours=OI_DELAY_H)).strftime("%Y-%m-%d %H:%M"), source="deribit book_summary BTC option",
               n_opts=len(opts), oi_missing=sum(o["oi"] is None for o in opts), vol_missing=sum(o["vol"] is None for o in opts))
    if not opts:
        return out
    out |= dict(pc_oi=_ratio(opts, "oi"), pc_vol=_ratio(opts, "vol"))
    exps = sorted({o["exp"] for o in opts})
    e14 = min(exps, key=lambda e: abs((e - got).total_seconds() - 14 * 86400))
    sub = [o for o in opts if o["exp"] == e14]
    out["exp14"] = e14.strftime("%Y-%m-%d")
    fs = sorted(o["f"] for o in sub if o["f"])
    if fs:
        F = fs[len(fs) // 2]                                                 # every option of one expiry quotes the same forward; the middle survives a bad row
        out |= dict(fwd14=round(F, 1), fwd14_name=next(o["fn"] for o in sub if o["f"] == F))
        iv = {(o["t"], o["k"]): o["iv"] for o in sub if o["iv"]}
        both = [k for t, k in iv if t == "C" and ("P", k) in iv]
        if both:
            k = min(both, key=lambda k: abs(k - F))
            out |= dict(atm_k=k, atm_iv=round((iv["C", k] + iv["P", k]) / 2, 2))
            p, c = (min((k for t, k in iv if t == s), key=lambda k: abs(k - m * F)) for s, m in (("P", 0.9), ("C", 1.1)))
            out["skew10"] = round(iv["P", p] - iv["C", c], 2)
    e24 = next((e for e in exps if (e - got).total_seconds() >= 86400), None)
    if e24:
        mp, oi = _pain([o for o in opts if o["exp"] == e24])
        out |= dict(exp_near24=e24.strftime("%Y-%m-%d"), maxpain24=mp, oi24=oi)
    mp, oi = _pain([o for o in opts if o["exp"] == exps[0]])
    return out | dict(exp_next=exps[0].strftime("%Y-%m-%d"), hours_to_next=round((exps[0] - got).total_seconds() / 3600, 2), maxpain_next=mp, oi_next=oi)


def record(c, state_dir, now=None):
    clock = (lambda: now) if now else (lambda: dt.datetime.now(UTC))
    asked = clock()
    try:
        r = c.get("https://www.deribit.com/api/v2/public/get_book_summary_by_currency", params=dict(currency="BTC", kind="option")).json()
        row = summarise(r, asked, clock())
    except Exception as e:
        row = dict(v=2, asked_utc=asked.strftime("%Y-%m-%d %H:%M:%S"), source=f"failed: {type(e).__name__}")
    d = Path(state_dir) / "recorder"; d.mkdir(parents=True, exist_ok=True)
    f = d / f"options2_{asked:%Y-%m-%d}.csv"
    new = not f.exists()
    with f.open("a", newline="") as h:
        w = csv.DictWriter(h, fieldnames=COLS)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in COLS})
    return row
