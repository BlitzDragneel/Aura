"""E175 follow the BTC weekend move (plan edges/plans/E175_btc_weekend_follow.md).
Usage: python -m edges.lead.e175_btc_weekend_follow <binance_zip_dir> <state_dir>"""
import glob, io, json, sys, zipfile
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import frame

PLAN = "0afeea0bc2bed16ead73ef335e91560e"
SPREAD = 10.0


def binance(d):
    parts = []
    for z in sorted(glob.glob(f"{d}/BTCUSDT-15m-*.zip")):
        with zipfile.ZipFile(z) as zf:
            parts.append(pd.read_csv(io.BytesIO(zf.read(zf.namelist()[0])), header=None, usecols=[0, 1, 2, 3, 4]))
    D = pd.concat(parts); D.columns = ["t", "o", "h", "l", "c"]
    D["t"] = pd.to_datetime(D.t, unit="ms", utc=True)
    return D.drop_duplicates("t").set_index("t").sort_index().astype(float)


def weekends(F):
    rows = []
    for fr in pd.date_range(F.index[0].date(), F.index[-1].date(), freq="W-FRI"):
        tc = pd.Timestamp(f"{fr.date()} 16:00", tz="America/Chicago").tz_convert("UTC")
        to = pd.Timestamp(f"{(fr + pd.Timedelta(days=2)).date()} 17:00", tz="America/Chicago").tz_convert("UTC")
        bc = tc - pd.Timedelta("15min")
        if bc not in F.index or to not in F.index:
            continue
        pc, pe = float(F.c[bc]), float(F.o[to])
        gap = (pe - pc) / pc
        if abs(gap) < 0.01:
            continue
        j = F.index.get_loc(to); W = F.iloc[j:j + 288]
        if len(W) < 288:
            continue
        d = np.sign(gap); dist = abs(pe - pc)
        def bracket(stop, tgt):
            for k in range(len(W)):
                hi, lo = W.h.iloc[k], W.l.iloc[k]
                if (d == 1 and lo <= stop) or (d == -1 and hi >= stop):
                    return d * (stop - pe)
                if (d == 1 and hi >= tgt) or (d == -1 and lo <= tgt):
                    return d * (tgt - pe)
            return d * (W.c.iloc[-1] - pe)
        rows.append(dict(time=to, gap_pct=gap * 100, px=pe, F1=bracket(pc, pe + d * dist) / pe, F2=d * (W.c.iloc[95] - pe) / pe,
                         F3=bracket(pc, pe + 2 * d * dist) / pe))
    return pd.DataFrame(rows)


def st(x):
    x = np.asarray(x, float)
    return dict(n=len(x), avg_bp=round(float(x.mean()) * 1e4, 1), t=round(float(x.mean() / x.std(ddof=1) * np.sqrt(len(x))), 2) if len(x) > 2 else None,
                win=round(float((x > 0).mean()), 3)) if len(x) else dict(n=0)


def main(zdir, state):
    A = weekends(binance(zdir)); B = weekends(frame("BTCUSD", state))
    sets = {"disc": A[A.time < "2021-01-01"], "val": A[A.time >= "2021-01-01"], "seen_2022_26": B[B.time < "2026-12-20"],
            "forward": B[B.time >= "2026-12-20"]}
    res = {}
    for name, g in sets.items():
        res[name] = {}
        for r in ("F1", "F2", "F3"):
            res[name][r] = dict(net=st(g[r] - SPREAD / g.px), net_014=st(g[r] - 0.0014), gross=st(g[r]))
            if name in ("disc", "val"):
                bt.log_attempt(PLAN, f"E175 {r}", name, res[name][r]["net"])
    best = max(("F1", "F2", "F3"), key=lambda r: res["disc"][r]["net"].get("avg_bp", -1e9))
    v, d = res["val"][best]["net"], res["disc"][best]["net"]
    res["chosen"] = best
    res["PASS_to_forward"] = bool(d["avg_bp"] > 0 and v["avg_bp"] > 0 and (v["t"] or 0) >= 2)
    Path(__file__).resolve().parents[1].joinpath("results", "E175_btc_weekend_follow.json").write_text(json.dumps(res, indent=1))
    for name in sets:
        print(name, {r: (res[name][r]["net"].get("n"), res[name][r]["net"].get("avg_bp"), res[name][r]["net"].get("t"), res[name][r]["net"].get("win"), "0.14%:", res[name][r]["net_014"].get("avg_bp")) for r in ("F1", "F2", "F3")})
    print("chosen", best, "PASS_to_forward", res["PASS_to_forward"])


if __name__ == "__main__":
    main(sys.argv[1], sys.argv[2])
