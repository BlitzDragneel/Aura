from types import SimpleNamespace
import pandas as pd
from edges.bots.core import Signal
from omega_live import signals as S

NOW=pd.Timestamp("2027-01-02T13:00:32Z")
BAR=pd.Timestamp("2027-01-02T12:00:00Z")

def setup(monkeypatch,lookback=3,source_tf=None,needs_all=False,syms=None):
    syms=syms or ["BTCUSDT"]
    calls=[]
    def signal(bars,bar):
        calls.append(bar)
        return [Signal(sym="BTCUSDT",ref_close=100.)]
    st=SimpleNamespace(tf="1h",lookback=lookback,source_tf=source_tf,universe=syms,needs_all=needs_all,signals=signal)
    monkeypatch.setattr(S,"approved_rules",lambda:[dict(id="fixture",grade="C",status="paper")])
    monkeypatch.setattr(S,"load_strategy",lambda _:st)
    api=S.LiveSignals(SimpleNamespace())
    d=pd.DataFrame(dict(o=100.,h=101.,l=99.,c=100.,v=1.,qv=100.),index=pd.date_range(end=BAR,periods=3,freq="1h"))
    monkeypatch.setattr(api,"bars",lambda *a:{"BTCUSDT":d})
    return api,st,d,calls

def test_dataclass_serialization_and_closed_bar(monkeypatch):
    api,st,d,calls=setup(monkeypatch)
    r=api.run(NOW)["rules"][0]
    assert r["error"] is None and calls==[BAR] and r["signals"][0]["sym"]=="BTCUSDT"
    assert r["qualified_for_live"] is False and r["bar_closed"]=="2027-01-02T13:00:00+00:00"

def test_stale_or_missing_grid_never_runs_signal(monkeypatch):
    api,st,d,calls=setup(monkeypatch)
    monkeypatch.setattr(api,"bars",lambda *a:{"BTCUSDT":d.iloc[:-1]})
    r=api.run(NOW)["rules"][0]
    assert not r["signals"] and r["error"] and not calls

def test_long_history_blocked_explicitly(monkeypatch):
    api,st,d,calls=setup(monkeypatch,lookback=8640)
    r=api.run(NOW)["rules"][0]
    assert "lookback exceeds" in r["error"] and not calls

def test_source_tf_blocked_explicitly(monkeypatch):
    api,st,d,calls=setup(monkeypatch,source_tf="5m")
    assert "aggregation not verified" in api.run(NOW)["rules"][0]["error"] and not calls

def test_cross_sectional_missing_coin_blocks(monkeypatch):
    api,st,d,calls=setup(monkeypatch,needs_all=True,syms=["BTCUSDT","ETHUSDT"])
    r=api.run(NOW)["rules"][0]
    assert r["coins_seen"]==1 and r["coins_expected"]==2 and r["error"] and not calls
