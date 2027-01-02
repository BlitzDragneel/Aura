"""Run the TESTED rules (edges/approved.json) on live, closed candles.

Uses the same strategy files the backtester and trading bot use (edges/bots/strategies/<id>.py, each exposing
STRATEGY with .id .tf .universe .lookback and .signals(bars, now)), so a live signal here is the backtest's signal.
Only rules listed in approved.json are run; nothing here places orders.
"""
from __future__ import annotations

import concurrent.futures as cf
from dataclasses import asdict, is_dataclass
from collections.abc import Mapping
import math
import importlib.util
import json
import os
import time
from pathlib import Path
from typing import TYPE_CHECKING

if TYPE_CHECKING:
    import pandas as pd          # loaded only when a rule is run: it is most of this service's memory

from .providers import TF_MS, Crypto, ProviderError

REPO = Path(os.environ.get("OMEGA_REPO", Path(__file__).resolve().parents[3]))
APPROVED = REPO / "edges" / "approved.json"
STRAT_DIR = REPO / "edges" / "bots" / "strategies"


def approved_rules() -> list[dict]:
    if not APPROVED.exists():
        return []
    try:
        rules = json.loads(APPROVED.read_text())
        if not isinstance(rules, list) or any(not isinstance(r, dict) or not isinstance(r.get("id"), str) for r in rules):
            return []
        if len({r["id"] for r in rules}) != len(rules):
            return []
        return rules
    except (json.JSONDecodeError, OSError):
        return []


def load_strategy(rule_id: str):
    if not rule_id.replace("_", "").isalnum():
        raise ValueError("bad rule id")
    f = STRAT_DIR / f"{rule_id}.py"
    if not f.exists():
        raise FileNotFoundError(f"no strategy file for {rule_id}")
    import sys
    if str(REPO) not in sys.path:
        sys.path.insert(0, str(REPO))
    spec = importlib.util.spec_from_file_location(f"omega_strategy_{rule_id}", f)
    mod = importlib.util.module_from_spec(spec)
    spec.loader.exec_module(mod)
    return mod.STRATEGY


def to_frame(candles: list[dict]) -> pd.DataFrame:
    import pandas as pd
    df = pd.DataFrame([c for c in candles if c.get("closed")])
    if df.empty:
        return df
    df.index = pd.to_datetime(df.pop("t"), unit="ms", utc=True)
    if not df.index.is_unique or not df.index.is_monotonic_increasing:
        raise ValueError("duplicate or unordered candle times")
    v = df[["o", "h", "l", "c", "v", "qv"]].apply(pd.to_numeric, errors="raise")
    import numpy as np
    if not np.isfinite(v.to_numpy()).all() or (v[["o","h","l","c"]] <= 0).any().any() or (v[["v","qv"]] < 0).any().any() or (v.h < v.l).any():
        raise ValueError("invalid candle values")
    return v


class LiveSignals:
    def __init__(self, crypto: Crypto, universe_size: int = 60, workers: int = 3):
        self.crypto = crypto
        self.n = universe_size
        self.workers = workers
        self._bars_cache: dict[tuple, tuple[int, dict]] = {}

    def bars(self, syms: list[str], tf: str, lookback: int) -> dict[str, pd.DataFrame]:
        """Closed candles per symbol. One fetch per symbol per bar is shared by every rule on that timeframe."""
        bar_id = int(time.time() * 1000) // TF_MS[tf]
        store = self._bars_cache.setdefault(tf, (bar_id, {}))
        if store[0] != bar_id:
            store = self._bars_cache[tf] = (bar_id, {})
        have = store[1]
        need = [s for s in syms if s not in have or len(have[s]) < min(lookback, 999)]

        def one(s):
            try:
                return s, to_frame(self.crypto.klines(s, tf, min(max(lookback, 720) + 1, 1000))["candles"])
            except (ProviderError, ValueError, TypeError, KeyError):
                return s, None
        with cf.ThreadPoolExecutor(self.workers) as ex:
            for s, df in ex.map(one, need):
                if df is not None and len(df):
                    have[s] = df
        return {s: have[s].iloc[-lookback:] for s in syms if s in have}

    def run(self, now=None) -> dict:
        import pandas as pd
        observed = pd.Timestamp.now(tz="UTC") if now is None else pd.Timestamp(now)
        if observed.tzinfo is None:
            raise ValueError("observation clock must be timezone aware")
        rules = approved_rules()
        res = dict(asof=int(observed.timestamp()*1000), rules=[], paper_only=True,
                   note="research observations only; coverage/clock must pass; no orders")
        for r in rules:
            entry = dict(id=r.get("id"), grade=r.get("grade"), status=r.get("status"), signals=[], error=None,
                         paper_only=True, qualified_for_live=False)
            try:
                st = load_strategy(r["id"])
                tf, lookback = st.tf, int(getattr(st, "lookback", 200))
                step = TF_MS[tf]
                entry["tf"] = tf
                bar = pd.Timestamp((int(observed.timestamp()*1000)//step-1)*step, unit="ms", tz="UTC")
                entry["bar_open"] = bar.isoformat()
                entry["bar_closed"] = (bar+pd.Timedelta(milliseconds=step)).isoformat()
                if not 0 < lookback <= 999:
                    raise ValueError("insufficient source history: strategy lookback exceeds 999 completed candles")
                if getattr(st, "source_tf", None) not in (None, tf):
                    raise ValueError("strategy requires different source timeframe; aggregation not verified by this reader")
                syms = list(dict.fromkeys(st.universe if isinstance(st.universe, list) else self.crypto.top_by_volume(self.n)))
                if not syms:
                    raise ValueError("no scoped universe available")
                entry["coins_expected"] = len(syms)
                bars = self.bars(syms, tf, lookback)
                grid = pd.date_range(end=bar, periods=lookback, freq=pd.Timedelta(milliseconds=step))
                bars = {sym:d for sym,d in bars.items() if d.index.equals(grid)}
                entry["coins_seen"] = len(bars)
                entry["coverage"] = len(bars)/len(syms)
                if not bars or (getattr(st,"needs_all",False) and len(bars)!=len(syms)):
                    raise ValueError("missing, stale, or incomplete closed candle history")
                # The strategy API takes the OPEN stamp of the completed bar,
                # not this observer's wall clock.
                got = []
                for sg in st.signals(bars, bar) or []:
                    if is_dataclass(sg):
                        raw = asdict(sg)
                    elif isinstance(sg, Mapping):
                        raw = dict(sg)
                    elif hasattr(sg, "__dict__"):
                        raw = vars(sg)
                    else:
                        raise ValueError("unsupported signal representation")
                    if not isinstance(raw.get("sym"),str) or raw["sym"] not in bars:
                        raise ValueError("signal for unobserved instrument")
                    record = {}
                    for k,v in raw.items():
                        if isinstance(v,float) and not math.isfinite(v):
                            raise ValueError("nonfinite signal value")
                        record[k] = v if isinstance(v,(int,float,str,bool,type(None))) else str(v)
                    got.append(record)
                entry["signals"] = got
            except Exception as e:  # one broken rule must not hide the others
                entry["signals"] = []
                entry["error"] = f"{type(e).__name__}: {e}"
            res["rules"].append(entry)
        return res
