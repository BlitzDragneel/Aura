"""Options Recorder (BTC): every run saves option-market facts whose free history is short or absent, so they can be
tested later (Claude/Astra plan, 21 Dec 2026). Separate daily file <state>/recorder/options_YYYY-MM-DD.csv so the main
Recorder's columns never change. Source failing -> empty field, never a made-up value. Nothing here trades.
Fields: Deribit BTC options: put/call open interest and 24h volume ratios, ATM IV and 10%-OTM put-minus-call IV skew
for the expiry nearest 14 days, max-pain strike and OI of the nearest expiry >= 1 day away; OKX option OI and volume
put/call ratios (daily stat)."""
from __future__ import annotations

import csv
import datetime as dt
from collections import defaultdict
from pathlib import Path

COLS = ["utc", "under", "pc_oi", "pc_vol", "exp14", "atm_iv", "skew10", "exp_near", "maxpain", "near_oi", "okx_pc_oi", "okx_pc_vol"]
MON = dict(JAN=1, FEB=2, MAR=3, APR=4, MAY=5, JUN=6, JUL=7, AUG=8, SEP=9, OCT=10, NOV=11, DEC=12)


def _exp(code):
    return dt.datetime(2000 + int(code[-2:]), MON[code[-5:-2]], int(code[:-5]), 8, tzinfo=dt.timezone.utc)


def deribit(c, now):
    r = c.get("https://www.deribit.com/api/v2/public/get_book_summary_by_currency", params=dict(currency="BTC", kind="option"))
    rows = r.json()["result"]
    out = {}
    opts = []
    for x in rows:
        _, e, k, t = x["instrument_name"].split("-")
        opts.append(dict(exp=_exp(e), code=e, k=float(k), t=t, oi=x.get("open_interest") or 0, vol=x.get("volume") or 0,
                         iv=x.get("mark_iv"), u=x.get("underlying_price")))
    S = next(o["u"] for o in opts if o["u"])
    out["under"] = round(S, 1)
    p_oi = sum(o["oi"] for o in opts if o["t"] == "P"); c_oi = sum(o["oi"] for o in opts if o["t"] == "C")
    p_v = sum(o["vol"] for o in opts if o["t"] == "P"); c_v = sum(o["vol"] for o in opts if o["t"] == "C")
    out["pc_oi"] = round(p_oi / c_oi, 4) if c_oi else ""
    out["pc_vol"] = round(p_v / c_v, 4) if c_v else ""
    exps = sorted({o["exp"] for o in opts if o["exp"] > now})
    e14 = min(exps, key=lambda e: abs((e - now).total_seconds() - 14 * 86400))
    sub = [o for o in opts if o["exp"] == e14 and o["iv"]]
    near = lambda t, k: min((o for o in sub if o["t"] == t), key=lambda o: abs(o["k"] - k))
    out["exp14"] = e14.strftime("%Y-%m-%d")
    out["atm_iv"] = round((near("C", S)["iv"] + near("P", S)["iv"]) / 2, 2)
    out["skew10"] = round(near("P", 0.9 * S)["iv"] - near("C", 1.1 * S)["iv"], 2)
    en = next(e for e in exps if (e - now).total_seconds() >= 86400)
    ne = [o for o in opts if o["exp"] == en]
    ks = sorted({o["k"] for o in ne})
    pain = {K: sum(o["oi"] * (max(K - o["k"], 0) if o["t"] == "C" else max(o["k"] - K, 0)) for o in ne) for K in ks}
    out["exp_near"] = en.strftime("%Y-%m-%d")
    out["maxpain"] = min(pain, key=pain.get) if pain else ""
    out["near_oi"] = round(sum(o["oi"] for o in ne), 1)
    return out


def okx(c):
    r = c.get("https://www.okx.com/api/v5/rubik/stat/option/open-interest-volume-ratio", params=dict(ccy="BTC", period="1D"))
    d = r.json()["data"][0]
    return dict(okx_pc_oi=d[1], okx_pc_vol=d[2])


def record(c, state_dir, now=None):
    now = now or dt.datetime.now(dt.timezone.utc)
    row = {}
    for fn in (lambda: deribit(c, now), lambda: okx(c)):
        try:
            row.update(fn())
        except Exception:
            pass
    d = Path(state_dir) / "recorder"; d.mkdir(parents=True, exist_ok=True)
    f = d / f"options_{now:%Y-%m-%d}.csv"
    new = not f.exists()
    with f.open("a", newline="") as h:
        w = csv.DictWriter(h, fieldnames=COLS)
        if new:
            w.writeheader()
        w.writerow({k: row.get(k, "") for k in COLS} | {"utc": now.strftime("%Y-%m-%d %H:%M")})
    return row
