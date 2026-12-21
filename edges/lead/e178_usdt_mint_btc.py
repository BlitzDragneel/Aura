"""E178 large USDT mints on Ethereum -> BTC (plan edges/plans/E178_usdt_mint_btc.md).
Mint list: edges/data/usdt_eth_mints.csv (Etherscan Issue logs, fetched 21 Dec 2026).
Usage: python -m edges.lead.e178_usdt_mint_btc <state_dir>"""
import json, sys
from pathlib import Path
import numpy as np, pandas as pd
from edges.lib import bt
from edges.lead.e168_abs_bigmove import frame

PLAN = "1af1097709003eede64e3a179fdedb23"
ROOT = Path(__file__).resolve().parents[1]
PER = dict(discovery=("2022-06-11", "2024-07-01"), validation=("2024-07-01", "2025-07-01"), final=("2025-07-01", "2100-01-01"))


def run(state):
    f = frame("BTCUSD", state)
    m = pd.read_csv(ROOT / "data" / "usdt_eth_mints.csv", parse_dates=["time_utc"])
    m = m[m.usdt >= 1e8].time_utc.sort_values()
    ev, last = [], None
    for t in m:
        if last is None or t - last >= pd.Timedelta("4h"):
            ev.append(t)
        last = t if last is None or t - last >= pd.Timedelta("4h") else last
    out = {}
    for H, bars in (("H4", 16), ("H24", 96)):
        ret = (f.o.shift(-bars) / f.o - 1) * 1e4           # open-to-open over the hold
        cost = 10.0 / f.o * 1e4
        rows = []
        for t in ev:
            i = f.index.searchsorted(t + pd.Timedelta("15min"))
            if i < len(f) and f.index[i] - t <= pd.Timedelta("2h") and not np.isnan(ret.iat[i]):
                rows.append((f.index[i], ret.iat[i], cost.iat[i]))
        r = pd.DataFrame(rows, columns=["t", "ret", "cost"]).set_index("t")
        res = {}
        for p, (a, b) in PER.items():
            x = r[(r.index >= a) & (r.index < b)]
            drift = float(ret[(ret.index >= a) & (ret.index < b)].mean())
            exc = x.ret - drift
            res[p] = dict(n=len(x), mean_net_bp=round(float((x.ret - x.cost).mean()), 1) if len(x) else None,
                          drift_bp=round(drift, 1), mean_excess_bp=round(float(exc.mean()), 1) if len(x) else None,
                          t=round(float(exc.mean() / exc.std(ddof=1) * np.sqrt(len(x))), 2) if len(x) > 2 else None,
                          up=round(float((x.ret > 0).mean()), 3) if len(x) else None)
            bt.log_attempt(PLAN, f"E178 {H}", p, res[p])
        out[H] = res
    ch = max(("H4", "H24"), key=lambda h: out[h]["discovery"]["mean_excess_bp"] or -1e9)
    ok = lambda s: s["n"] >= 20 and s["mean_net_bp"] > 0 and s["mean_excess_bp"] > 0 and (s["t"] or 0) >= 2
    out.update(events=len(ev), chosen=ch, PASS=bool(ok(out[ch]["validation"]) and ok(out[ch]["final"])))
    return out


if __name__ == "__main__":
    r = run(sys.argv[1])
    (ROOT / "results" / "E178_usdt_mint_btc.json").write_text(json.dumps(r, indent=1))
    print(json.dumps(r, indent=1))
