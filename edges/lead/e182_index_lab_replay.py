"""E182 live lab setups on clean NQ/YM 1-minute data (plan edges/plans/E182_index_lab_replay.md).
Usage: python -m edges.lead.e182_index_lab_replay <cme_repo_dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.auditor import core
from edges.lib import bt
from edges.siglab import lab

ROOT = Path(__file__).resolve().parents[1]
PLAN = "7e4bb92a90c37d9cb1d7f89dd603c2ac"
AGG = dict(o="first", h="max", l="min", c="last")


def load(p):
    f = pd.read_csv(p)
    f.index = pd.DatetimeIndex(pd.to_datetime(f.pop("datetime"), utc=True))
    f = f.rename(columns=dict(open="o", high="h", low="l", close="c"))[["o", "h", "l", "c"]]
    return f[~f.index.duplicated()].sort_index()


def replay(sym, fine):
    F, H1 = fine.resample("15min").agg(AGG).dropna(), fine.resample("1h").agg(AGG).dropna()
    ft = np.asarray((fine.index - pd.Timestamp(0, tz="UTC")) // pd.Timedelta("1ms"), dtype="int64")
    O, Hh, L, C = (fine[k].values for k in "ohlc")
    h1_end = (H1.index + pd.Timedelta("1h")).values
    seen, rows = set(), []
    for i in range(300, len(F) - 100):
        f = F.iloc[i - 299:i + 1]; end = f.index[-1] + pd.Timedelta("15min")
        k = np.searchsorted(h1_end, end.to_datetime64(), side="right")
        found, ctx = lab.detect(f, H1.iloc[max(0, k - 60):k])
        if not ctx:
            continue
        for setup, d, why in found:
            key = (setup, str(end.date()))
            if key in seen:
                continue
            seen.add(key)
            s = lab.make(sym, setup, d, why, ctx)
            for name, delay in (("D0", 0), ("D15", 900_000)):
                t0 = s["logged_ms"] + delay
                j = np.searchsorted(ft, t0)
                if j >= len(ft) or ft[j] - t0 > 600_000:       # market closed at the fill time
                    continue
                e = O[j]
                if (e - s["stop"]) * d <= 0 or (s["targets"][0] - e) * d <= 0:
                    continue
                bars = [dict(t=int(ft[q]), o=O[q], h=Hh[q], l=L[q], c=C[q]) for q in range(j, min(j + 1500, len(ft)))]
                r = core.score(core.Signal(sym, s["side"], t0, stop=s["stop"], targets=s["targets"]), bars, 1, 24)
                if r.get("status") == "closed":
                    # R in units of the PLANNED risk, so a late fill close to the stop cannot inflate it
                    rows.append(dict(day=str(end.date()), sym=sym, setup=setup, v=name, d=d,
                                     R=r["ladder"]["R"] * abs(e - s["stop"]) / s["R"], R1=r["tp1"]["R"] * abs(e - s["stop"]) / s["R"]))
    return pd.DataFrame(rows)


def st(x):
    if len(x) < 5:
        return dict(n=len(x))
    g = x.groupby("day").R.sum()
    return dict(n=len(x), days=len(g), mean_R=round(float(x.R.mean()), 3), tp1_R=round(float(x.R1.mean()), 3), win=round(float((x.R > 0).mean()), 3),
                R_day=round(float(g.mean()), 2), day_t=round(float(g.mean() / g.std(ddof=1) * len(g) ** .5), 2))


if __name__ == "__main__":
    src = Path(sys.argv[1])
    T = pd.concat([replay(s, load(src / k / f"{k}_1min_20260120_20260415.csv")) for s, k in (("NAS100", "NQ"), ("US30", "YM"))])
    out = {}
    for v in ("D0", "D15"):
        x = T[T.v == v]
        out[v] = dict(all=st(x), **{s: st(x[x.sym == s]) for s in ("NAS100", "US30")},
                      setups={f"{a} {b}": st(g) for (a, b), g in x.groupby(["sym", "setup"])})
        bt.log_attempt(PLAN, f"E182 {v}", "2026-01..04", out[v]["all"])
    p = out["D15"]
    out["PASS"] = bool(p["all"]["mean_R"] > 0 and p["all"]["day_t"] >= 2 and p["NAS100"]["mean_R"] > 0 and p["US30"]["mean_R"] > 0)
    (ROOT / "results" / "E182_index_lab_replay.json").write_text(json.dumps(out, indent=1))
    print(json.dumps(out, indent=0))
