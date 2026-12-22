"""E185 forward paper ledger: gold 1-hour breakout confirmed by volume (rule E183 A2, frozen; plan edges/plans/E185_...md).
Writes siglab/volbreak.json. Nothing is sent. The practice account also trades these signals."""
from __future__ import annotations

import json

import numpy as np
import pandas as pd

from edges.auditor import core
from edges.lead.e183_volume_accum_dist import signals
from edges.siglab import lab

lab.SETUPS.setdefault("V1", "volume breakout")
HOUR = 3_600_000


def candles(client):
    r = client.get("https://www.okx.com/api/v5/market/candles", params=dict(instId="XAU-USDT-SWAP", bar="1H", limit="100"))
    r.raise_for_status()
    k = sorted((x for x in r.json()["data"] if x[8] == "1"), key=lambda x: int(x[0]))
    return pd.DataFrame([[float(v) for v in x[1:6]] for x in k], columns=list("ohlcv"), index=pd.to_datetime([int(x[0]) for x in k], unit="ms", utc=True))


def detect(x, now_ms):
    """Signal on the newest closed hourly bar, or None."""
    x = x[x.v > 0]
    end = int(x.index[-1].timestamp() * 1000) + HOUR
    if len(x) < 40 or now_ms - end > 40 * 60_000:
        return None
    sig, stop, rr, _ = signals(x)["A2"]
    d, px, s = int(sig[-1]), float(x.c.iloc[-1]), float(np.asarray(stop)[-1])
    if not d or not np.isfinite(s) or (px - s) * d <= 0:
        return None
    R, trend = abs(px - s), x.c.iloc[-10] - x.c.iloc[-18]
    return dict(id=f"XAUUSD-V1-{end}", symbol="XAUUSD", setup="V1", side="buy" if d == 1 else "sell", logged_ms=end, seen_ms=now_ms, ref_price=round(px, 2),
                stop=round(s, 2), targets=[round(px + 2 * R * d, 2)], R=round(R, 3), status="open", state=dict(with_trend=bool(trend * d > 0)),
                why=f"closed {'above' if d == 1 else 'below'} an 8-hour range on {x.v.iloc[-1] / x.v.iloc[-9:-1].mean():.1f}x its normal volume")


def run(root, px, now_ms):
    f = root / "volbreak.json"
    L = json.loads(f.read_text()) if f.exists() else []
    for s in L:
        if s["status"] != "open":
            continue
        bars, _ = px.bars("XAUUSD", s["seen_ms"], min(30, (now_ms - s["seen_ms"]) / HOUR + 0.1))
        r = core.score(core.Signal("XAUUSD", s["side"], s["seen_ms"], stop=s["stop"], targets=s["targets"]), bars, 1, 24)
        if r.get("fill") is not None and lab.too_late(s, r["fill"]):
            s.update(status="void", fill=r["fill"])
        elif r.get("status") == "closed":
            s.update(status="closed", fill=r["fill"], outcome=r["tp1"]["outcome"], R_net=r["tp1"]["R"], pips=r["tp1"]["pips"], closed_ms=r["tp1"]["exit_ms"], held_h=round((r["tp1"]["exit_ms"] - s["seen_ms"]) / HOUR, 2))
    if not any(s["status"] == "open" for s in L):
        n = detect(candles(px.c), now_ms)
        if n and all(n["id"] != s["id"] for s in L):
            L.append(n)
    f.write_text(json.dumps(L, indent=1))
    return L
