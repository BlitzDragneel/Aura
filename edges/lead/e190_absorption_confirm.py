"""E190 frozen absorption rule W4 on unseen coins (plan edges/plans/E190_absorption_confirm.md).
Usage: python -m edges.lead.e190_absorption_confirm <dir with Binance 1m zips>"""
import json, sys
from concurrent.futures import ProcessPoolExecutor
import numpy as np, pandas as pd
from edges.lead import e189_whale_flow as w
from edges.lib import bt

PLAN = "d749a155532625aaef03fa48963ee35d"
COINS = ["ETH", "SOL", "BNB", "XRP", "DOGE", "ADA", "LINK", "LTC"]


def one(a):
    d, s = a; x = w.load(d, s + "USDT"); z = w.base(x); sig = w.signals(x, z)["W4"]; r = {}
    for h in (60, 240):
        t = w.trade(x, sig, h, 0.0); t["cost"] = .0003; t["net"] = t.gross - .0003; r[h] = t.assign(coin=s)
    return r


def main(d):
    with ProcessPoolExecutor(3) as ex:
        R = list(ex.map(one, [(d, s) for s in COINS]))
    out = {}
    for h in (60, 240):
        t = pd.concat([r[h] for r in R]).sort_values("time"); y = t.time.dt.year
        o = dict(all=w.st(t), first=w.st(t[y < 2024]), second=w.st(t[y >= 2024]), coins={s: [len(g), round(g.net.mean() * 1e4, 1)] for s, g in t.groupby("coin")}, best5pct_removed=round(t.net.sort_values()[:-max(1, len(t) // 20)].mean() * 1e4, 1))
        o["PASS"] = bool(o["all"]["bp"] > 0 and o["all"]["t"] >= 2.3 and o["first"]["bp"] > 0 and o["second"]["bp"] > 0 and sum(v[1] > 0 for v in o["coins"].values()) >= 5)
        out[f"{h // 60}h"] = o; bt.log_attempt(PLAN, f"E190 W4 {h}", "unseen coins", o); print(h, json.dumps(o, default=float))
    (w.ROOT / "results" / "E190_absorption_confirm.json").write_text(json.dumps(out, indent=1, default=float))


if __name__ == "__main__":
    main(sys.argv[1])
