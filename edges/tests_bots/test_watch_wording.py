"""The gold and silver watch-list message is an observation: no buy, sell, stop or target (Astra, issue #3, 8203168528)."""
import pandas as pd
from edges.watch import oi_move


def test_observation_has_no_action_words(monkeypatch, tmp_path):
    bar = int(pd.Timestamp("2026-12-29 10:00", tz="UTC").timestamp() * 1000)
    monkeypatch.setattr(oi_move, "candles", lambda *a: pd.DataFrame(dict(o=[1.0], h=[1.0], l=[1.0], c=[3600.0]), index=[bar]))
    monkeypatch.setattr(oi_move, "oi_history", lambda *a: (pd.Series([1.0], index=[bar]), "okx"))
    monkeypatch.setattr(oi_move, "signal", lambda *a: dict(bar=bar, z_oi=2.5, r4_pct=0.8, atr=5.0, close=3600.0, dir=1))
    msgs, st = oi_move.step("XAU", tmp_path, None)
    m = [x for x in msgs if "observation" in x]
    assert len(m) == 1 and "not an entry; fill pending" in m[0] and "opened 29 Dec 10:00 UTC, closed 29 Dec 10:15 UTC" in m[0] and "source okx, instrument XAU-USDT-SWAP" in m[0]
    assert not any(w in m[0] for w in ("BUY", "SELL", "stop", "target"))
    assert st["open"]["entry"] is None and st["open"]["dir"] == 1      # the paper record itself is unchanged
