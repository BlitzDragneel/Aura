"""E179 index previous-day high/low sweep and reclaim (plan edges/plans/E179_index_pdh_sweep.md).
Usage: python -m edges.lead.e179_index_pdh_sweep <topstepx_repo_dir> <bot_state_memory_dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt

PLAN = "f566f9aa8f5e681a5818ba4e737eef61"
COST = dict(NAS100=2.5, US30=3.0)          # spread + 1 pt slippage, points per round trip
NY = "America/New_York"


def hourly_A(path):
    f = pd.read_csv(path)
    f.index = pd.DatetimeIndex(pd.to_datetime(f.pop("datetime"), utc=True)).tz_convert(NY)
    return f.rename(columns=dict(open="o", high="h", low="l", close="c"))[["o", "h", "l", "c"]]


def hourly_B(path):
    b = pd.read_csv(path, index_col=0, parse_dates=True)
    b.index = (b.index.tz_localize("UTC") if b.index.tz is None else b.index).tz_convert(NY)
    g = b.groupby(b.index.floor("h"))
    h = g.agg(o=("o", "first"), h=("h", "max"), l=("l", "min"), c=("c", "last"), n=("c", "size"))
    first = g.apply(lambda x: x.index.min().minute == 0)
    return h[(h.n == 4) & first][["o", "h", "l", "c"]]


def trades(f, sym):
    out = []
    days = sorted({d for d in f.index.normalize() if d.weekday() < 5})
    for i in range(1, len(days)):
        prev, d = days[i - 1], days[i]
        if (d - prev).days > 4:
            continue
        p = f[(f.index >= prev + pd.Timedelta("9h")) & (f.index <= prev + pd.Timedelta("15h"))]
        if len(p) != 7:
            continue
        pdh, pdl = p.h.max(), p.l.min()
        w = f[(f.index >= d + pd.Timedelta("10h")) & (f.index <= d + pd.Timedelta("16h"))]
        if len(w) != 7 or list(w.index.hour) != list(range(10, 17)):
            continue
        for j in range(5):                     # signal bars 10..14
            b = w.iloc[j]
            up = b.h > pdh and b.c < pdh
            dn = b.l < pdl and b.c > pdl
            if up and dn:
                break
            if up or dn:
                side = -1 if up else 1
                stop = b.h if up else b.l
                e = w.o.iloc[j + 1]; risk = abs(e - stop)
                if risk <= 0:
                    break
                ex = w.o.iloc[6]
                for k in range(j + 1, 6):
                    if (side < 0 and w.h.iloc[k] >= stop) or (side > 0 and w.l.iloc[k] <= stop):
                        ex = stop; break
                # FOLLOW control: opposite side, same stop distance
                fx = w.o.iloc[6]
                for k in range(j + 1, 6):
                    if (side > 0 and w.h.iloc[k] >= e + risk) or (side < 0 and w.l.iloc[k] <= e - risk):
                        fx = e + side * risk; break
                pts = side * (ex - e) - COST[sym]
                fpts = -side * (fx - e) - COST[sym]
                out.append(dict(day=str(d.date()), side=side, entry=e, stop=stop, exit=ex, pts=pts, R=pts / risk,
                                fR=fpts / risk, drift=(w.o.iloc[6] / w.o.iloc[0] - 1) * 1e4))
                break
    return pd.DataFrame(out)


def st(t):
    if len(t) < 2:
        return dict(n=len(t))
    tt = lambda x: round(float(x.mean() / x.std(ddof=1) * np.sqrt(len(x))), 2)
    return dict(n=len(t), mean_R=round(float(t.R.mean()), 3), win=round(float((t.R > 0).mean()), 3), t=tt(t.R),
                mean_pts=round(float(t.pts.mean()), 1), follow_R=round(float(t.fR.mean()), 3), drift_bp=round(float(t.drift.mean()), 1))


def run(srcA, memB):
    res = {}
    for sym, fA in (("NAS100", "NQ/NQ_1h_20250321_20260415.csv"), ("US30", "YM/YM_1h_20250321_20260415.csv")):
        A = trades(hourly_A(Path(srcA) / fA), sym)
        B = trades(hourly_B(Path(memB) / f"{sym}_bars.csv"), sym)
        disc = A[A.day <= "2025-10-31"]; val = A[A.day >= "2025-11-01"]; fin = B[(B.day >= "2026-09-09") & (B.day <= "2026-12-18")]
        r = dict(discovery=st(disc), validation=st(val), final=st(fin))
        both = pd.concat([val, fin])
        r["val_final_t"] = st(both).get("t")
        ok = lambda s: s.get("n", 0) >= 20 and s["mean_R"] > 0 and s["mean_R"] > s["follow_R"] and s["t"] >= 1.5
        r["PASS"] = bool(ok(r["validation"]) and ok(r["final"]) and (r["val_final_t"] or 0) >= 2)
        for k in ("discovery", "validation", "final"):
            bt.log_attempt(PLAN, f"E179 {sym}", k, r[k])
        res[sym] = r
    return res


if __name__ == "__main__":
    r = run(sys.argv[1], sys.argv[2])
    Path(__file__).resolve().parents[1].joinpath("results", "E179_index_pdh_sweep.json").write_text(json.dumps(r, indent=1))
    print(json.dumps(r, indent=1))
