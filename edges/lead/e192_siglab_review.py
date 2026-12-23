"""E192: first full forward review of the Signal Lab, and what its record is worth from the moment signals were published."""
import concurrent.futures as cf, io, json, subprocess, sys, zipfile
from pathlib import Path
import httpx, numpy as np, pandas as pd
ROOT = Path(__file__).resolve().parents[2]; sys.path.insert(0, str(ROOT))
from edges.auditor import core
from edges.lib import bt
PLAN = "192f4088844bb68c45ca27cfb278b11f"; SNAP = "e5808f3888f4d580a1481663f2b139816d51437c"
CORE3 = ["XAUUSD", "XAGUSD", "BTCUSD"]; CACHE = Path("/home/user/data/um1m")
git = lambda *a: subprocess.run(["git", "-C", str(ROOT), *a], capture_output=True, text=True, check=True).stdout


def bars1m(sym, a, b):
    def get(day):
        f = CACHE / f"{sym}-{day}.parquet"
        if f.exists(): return pd.read_parquet(f)
        r = httpx.get(f"https://data.binance.vision/data/futures/um/daily/klines/{sym}T/1m/{sym}T-1m-{day}.zip", timeout=60)
        if r.status_code == 404: print("missing", sym, day); return None
        r.raise_for_status()
        raw = zipfile.ZipFile(io.BytesIO(r.content)); d = pd.read_csv(raw.open(raw.namelist()[0]), header=None, low_memory=False)
        d = d[pd.to_numeric(d[0], errors="coerce").notna()].iloc[:, :5].astype(float); d.columns = list("tohlc"); d["t"] = d.t.astype("int64")
        d.to_parquet(f); return d
    days = [x.strftime("%Y-%m-%d") for x in pd.date_range(a, b)]
    with cf.ThreadPoolExecutor(8) as ex: out = [x for x in ex.map(get, days) if x is not None]
    return pd.concat(out).sort_values("t").reset_index(drop=True)


def day_t(df, col):
    """mean and UTC-day-clustered t"""
    x = df[col] - df[col].mean(); g = x.groupby(df.day).sum()
    s = np.sqrt((g ** 2).sum()) / len(df)
    return float(df[col].mean()), float(df[col].mean() / s) if s > 0 else np.nan


def table(df, col):
    return {" ".join(k): dict(n=len(g), days=int(g.day.nunique()), avg=round(day_t(g, col)[0], 3), t=round(day_t(g, col)[1], 2),
            win=round(float((g[col] > 0).mean()), 3)) for k, g in df.groupby(["symbol", "setup", "side_tr"])}


def luck95(df, col, draws=2000, nmin=15):
    rng = np.random.default_rng(192); days = np.array(sorted(df.day.unique())); di = {d: i for i, d in enumerate(days)}
    M = []
    for _, g in df.groupby(["symbol", "setup", "side_tr"]):
        if len(g) < nmin: continue
        s = np.zeros(len(days)); c = np.zeros(len(days))
        for d, r in zip(g.day, g[col]): s[di[d]] += r; c[di[d]] += 1
        M.append((s, c))
    best = []
    for _ in range(draws):
        f = rng.choice([-1, 1], len(days)); m = []
        for s, c in M:
            mu = (f * s).sum() / c.sum(); e = f * s - mu * c
            m.append(mu * c.sum() / np.sqrt((e ** 2).sum()))
        best.append(max(m))
    return float(np.percentile(best, 95))


def main():
    S = json.loads(git("show", f"{SNAP}:siglab/signals.json"))["signals"]
    commits = np.sort([int(x) * 1000 for x in git("log", "--format=%ct", SNAP, "--", "siglab/signals.json").split()])
    pr = json.loads((ROOT / "edges/siglab/priors.json").read_text())
    cl = [x for x in S if x["status"] == "closed" and x.get("R_ladder") is not None and x.get("state")]
    d = pd.DataFrame([dict(id=x["id"], symbol=x["symbol"], setup=x["setup"], side=x["side"], side_tr="with" if x["state"]["with_trend"] else "against",
        ms=x["logged_ms"], stop=x["stop"], targets=x["targets"], fill=x["fill"], R=x["R_ladder"], seen=x.get("seen_ms"), plan=bool(x.get("sent") and x.get("plan_sent"))) for x in cl])
    d["day"] = pd.to_datetime(d.ms, unit="ms").dt.strftime("%Y-%m-%d")
    idx = d[d.symbol.isin(["NAS100", "US30"])]; c = d[d.symbol.isin(CORE3)].copy()
    coins = d[~d.symbol.isin(CORE3 + ["NAS100", "US30"])]
    # A
    A = table(c, "R"); q = luck95(c, "R"); unmute = []
    for k, v in A.items():
        m, cell = k.split(" ", 1)
        v["muted"] = cell in pr["priors"].get(m, {}).get("muted", {}) or cell in pr["everywhere"]["muted"]
        if v["muted"] and v["n"] >= 30 and v["avg"] > 0: unmute.append(k)
    h1, h2 = table(c[c.day <= "2026-12-03"], "R"), table(c[c.day > "2026-12-03"], "R")
    both = [k for k in h1 if k in h2 and h1[k]["n"] >= 8 and h2[k]["n"] >= 8]
    rho = pd.Series([h1[k]["avg"] for k in both]).corr(pd.Series([h2[k]["avg"] for k in both]), method="spearman")
    # B
    rows = []
    for m in CORE3:
        b = bars1m(m, "2026-11-15", "2026-12-22"); recs = b.to_dict("records"); ts = b.t.values
        for s in c[c.symbol == m].itertuples():
            j = np.searchsorted(commits, s.ms + 60_000); pub = int(commits[j]) if j < len(commits) else None
            r = {}; risk0 = None
            for tag, t0 in (("B0", s.ms), ("B1", pub)):
                if t0 is None: r[tag] = "nodata"; continue
                i = np.searchsorted(ts, t0)
                if i >= len(ts) or ts[i] - t0 > 5 * 60_000: r[tag] = "nodata"; continue
                px = recs[i]["o"]; risk0 = abs(px - s.stop) if tag == "B0" else risk0; sg = 1 if s.side == "buy" else -1
                if (px - s.stop) * sg <= 0 or (s.targets[0] - px) * sg <= 0: r[tag] = "late"; continue
                z = core.score(core.Signal(symbol=m, side=s.side, logged_ms=t0, stop=s.stop, targets=s.targets), recs[i:i + 1600], 1, 24)
                r[tag] = z["ladder"]["R"] if z["status"] == "closed" else "nodata"
                if tag == "B1" and z["status"] == "closed" and risk0: r["fix"] = z["ladder"]["R"] * abs(px - s.stop) / risk0; r["shrink"] = abs(px - s.stop) / risk0
            rows.append(dict(id=s.id, delay=(pub - s.ms) / 60_000 if pub else np.nan, **r))
    B = c.merge(pd.DataFrame(rows), on="id"); num = lambda x: pd.to_numeric(x, errors="coerce")
    B["b0"], B["b1"] = num(B.B0), num(B.B1)
    e = B.dropna(subset=["b0"]); p = e.dropna(subset=["b1"]).copy(); p["diff"] = p.b1 - p.b0
    # AMENDMENT after seeing the registered result (B1 "better" than B0): R divides by the risk left at the late fill, so an entry
    # near the stop inflates R. Same trades, money measured in units of the risk at the candle close; late ones count as 0 (not taken).
    p["fdiff"] = p.fix - p.b0
    w = B.dropna(subset=["b0"]).copy(); w = w[(w.B1 == "late") | w.b1.notna()]; w["taken"] = np.where(w.B1 == "late", 0.0, w.fix); w["wd"] = w.taken - w.b0
    corr = float(e.R.corr(e.b0)); pm = lambda f, col: dict(zip(("avg", "t"), (round(v, 3) for v in day_t(f, col))), n=len(f))
    T1 = table(p, "b1"); q1 = luck95(p, "b1")
    ok = lambda v, qq: v["n"] >= 30 and v["avg"] > 0 and v["t"] >= 2 and v["t"] > qq
    out = dict(plan=PLAN, snapshot=SNAP, counts={k: int(v) for k, v in d.symbol.value_counts().items()},
        index_closed=len(idx), index_valid=int(idx.seen.notna().sum()), pooled3=pm(c, "R"), pooled_coins=pm(coins, "R"),
        per_market={m: pm(g, "R") for m, g in c.groupby("symbol")}, plans_sent=pm(d[d.plan], "R"),
        A1_unmute=unmute, A2_luck95=round(q, 2), A2_t2_cells=[k for k, v in A.items() if v["n"] >= 30 and v["avg"] > 0 and v["t"] >= 2],
        A2_pass=[k for k, v in A.items() if ok(v, q)], A3=dict(cells=len(both), spearman=round(float(rho), 3)),
        B=dict(corr_recorded=round(corr, 3), valid=corr >= .9, delay_min={str(k): round(float(B.delay.quantile(k)), 1) for k in (.1, .5, .9, .99)},
            late=int((B.B1 == "late").sum()), nodata=int((B.B1 == "nodata").sum()), b0_when_late=round(float(B[B.B1 == "late"].b0.mean()), 3),
            recorded_same=pm(p, "R"), B0=pm(p, "b0"), B1=pm(p, "b1"), diff=pm(p, "diff"), by_market={m: dict(B0=pm(g, "b0"), B1=pm(g, "b1"), diff=pm(g, "diff")) for m, g in p.groupby("symbol")},
            luck95=round(q1, 2), A2_pass=[k for k, v in T1.items() if ok(v, q1)]), cells=A, cells_B1=T1)
    TF = table(p, "fix"); qf = luck95(p, "fix")
    out["amendment_fixed_risk"] = dict(B1=pm(p, "fix"), diff=pm(p, "fdiff"), with_missed_as_zero=dict(B0=pm(w, "b0"), B1=pm(w, "taken"), diff=pm(w, "wd")),
        by_market={m: dict(B0=pm(g, "b0"), B1=pm(g, "taken"), diff=pm(g, "wd")) for m, g in w.groupby("symbol")}, luck95=round(qf, 2),
        A2_pass=[k for k, v in TF.items() if ok(v, qf)], risk_shrunk_below_half=int((p.shrink < .5).sum()), best_b1=[(a, round(b, 2), round(c_, 2)) for a, b, c_ in p.nlargest(5, "b1")[["id", "b1", "shrink"]].values.tolist()])
    out["cells_fixed"] = TF
    out["PASS"] = sorted(set(out["A2_pass"]) & set(out["B"]["A2_pass"]))
    B.drop(columns="targets").to_csv(CACHE / "e192_rows.csv", index=False)
    return out


if __name__ == "__main__":
    o = main()
    f = ROOT / "edges/results/E192_result.json"; old = json.loads(f.read_text()) if f.exists() else {}
    o = {**{k: old[k] for k in ("plan_name", "verdict", "A1_action") if k in old}, **o}   # keep the hand-written verdict
    f.write_text(json.dumps(o, indent=1))
    for lab, t in (("recorded", o["cells"]), ("published-time", o["cells_B1"]), ("fixed-risk", o["cells_fixed"])):
        for k, v in t.items(): bt.log_attempt(PLAN, f"E192 {lab} {k}", "forward", v)
    print(json.dumps({k: v for k, v in o.items() if not k.startswith("cells")}, indent=1))
    for k, v in sorted(o["cells"].items(), key=lambda x: -x[1]["avg"]): print(k, v, "| B1", o["cells_B1"].get(k))
